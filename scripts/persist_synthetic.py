"""Local relational persistence of verified built-in synthetic fixtures."""
import csv
import hashlib
import io
import json
import re
import sqlite3
from pathlib import Path

from acquire_synthetic import RESOURCE, HEADER, VARIANTS, MAX_BYTES, inspect_workspace

SCHEMA = (
    "CREATE TABLE snapshots (resource_id TEXT NOT NULL, sha256 TEXT NOT NULL, byte_count INTEGER NOT NULL, PRIMARY KEY(resource_id, sha256))",
    "CREATE TABLE acquisition_events (event_id TEXT PRIMARY KEY NOT NULL, resource_id TEXT NOT NULL, sha256 TEXT NOT NULL, manifest TEXT NOT NULL, FOREIGN KEY(resource_id, sha256) REFERENCES snapshots(resource_id, sha256))",
    "CREATE TABLE snapshot_rows (resource_id TEXT NOT NULL, sha256 TEXT NOT NULL, entity_id TEXT NOT NULL, period TEXT NOT NULL, amount TEXT NOT NULL, PRIMARY KEY(resource_id, sha256, entity_id, period), FOREIGN KEY(resource_id, sha256) REFERENCES snapshots(resource_id, sha256))",
)


def persist(workspace: Path, event_id: str, *, authorized: bool = False) -> dict:
    """Import one event; replay is a no-op. Trusted quiescent workspace only."""
    if authorized is not True:
        raise PermissionError("Synthetic persistence not authorized")
    if not re.fullmatch(r"[0-9a-f]{32}", event_id):
        raise ValueError("Invalid event identifier")
    workspace = workspace.resolve()
    if any((p / ".git").exists() for p in (workspace, *workspace.parents)):
        raise ValueError("Workspace must be outside Git working tree")
    if event_id not in inspect_workspace(workspace)["accepted_events"]:
        raise ValueError("Event not accepted")
    with (workspace / "events" / event_id / "manifest.json").open("rb") as stream:
        raw = stream.read(65537)
    if len(raw) > 65536:
        raise ValueError("Manifest too large")
    manifest = json.loads(raw)
    checksum = manifest["sha256"]
    path = workspace / "snapshots" / RESOURCE / checksum / "snapshot.csv"
    with path.open("rb") as stream:
        data = stream.read(max(map(len, VARIANTS.values())) + 1)
    if (data not in VARIANTS.values() or hashlib.sha256(data).hexdigest() != checksum
            or len(data) != manifest["byte_count"]):
        raise ValueError("Snapshot is not a verified built-in fixture")
    reader = csv.reader(io.StringIO(data.decode("utf-8")), strict=True)
    if next(reader) != HEADER:
        raise ValueError("Unexpected header")
    rows = sorted(tuple(row) for row in reader)
    identity = (RESOURCE, checksum)
    provenance = json.dumps(manifest, sort_keys=True, separators=(",", ":"))
    database = workspace / "synthetic.sqlite3"
    if database.is_symlink():
        raise ValueError("Database symlink rejected")
    conn = sqlite3.connect(database)
    try:
        conn.execute("PRAGMA foreign_keys = ON")
        conn.execute("BEGIN IMMEDIATE")
        version = conn.execute("PRAGMA user_version").fetchone()[0]
        objects = conn.execute("SELECT sql FROM sqlite_master WHERE name NOT LIKE 'sqlite_%' ORDER BY name").fetchall()
        if version == 0 and not objects:
            for statement in SCHEMA:
                conn.execute(statement)
            conn.execute("PRAGMA user_version = 1")
        elif version != 1 or sorted(x[0] or "" for x in objects) != sorted(SCHEMA):
            raise ValueError("Incompatible database schema")
        if conn.execute("PRAGMA foreign_key_check").fetchone():
            raise ValueError("Existing foreign key violation")
        existing = conn.execute("SELECT byte_count FROM snapshots WHERE resource_id=? AND sha256=?", identity).fetchone()
        if existing is None:
            conn.execute("INSERT INTO snapshots VALUES (?, ?, ?)", (*identity, len(data)))
            conn.executemany("INSERT INTO snapshot_rows VALUES (?, ?, ?, ?, ?)", [(*identity, *row) for row in rows])
        elif existing != (len(data),):
            raise ValueError("Conflicting snapshot metadata")
        stored = conn.execute("SELECT entity_id, period, amount FROM snapshot_rows WHERE resource_id=? AND sha256=? ORDER BY entity_id, period", identity).fetchall()
        if stored != rows:
            raise ValueError("Conflicting snapshot rows")
        previous = conn.execute("SELECT resource_id, sha256, manifest FROM acquisition_events WHERE event_id=?", (event_id,)).fetchone()
        if previous is None:
            conn.execute("INSERT INTO acquisition_events VALUES (?, ?, ?, ?)", (event_id, *identity, provenance))
        elif previous != (*identity, provenance):
            raise ValueError("Conflicting event provenance")
        conn.commit()
        return {"event_id": event_id, "sha256": checksum, "inserted": previous is None, "row_count": len(rows)}
    except BaseException:
        conn.rollback()
        raise
    finally:
        conn.close()

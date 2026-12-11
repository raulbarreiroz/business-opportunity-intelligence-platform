"""Read-only quality checks for the trusted, quiescent synthetic workspace."""
import csv
import hashlib
import io
import json
import os
import sqlite3
from pathlib import Path

from acquire_synthetic import RESOURCE, VARIANTS, inspect_workspace
from persist_synthetic import SCHEMA

FIXTURES = {hashlib.sha256(data).hexdigest(): data for data in VARIANTS.values()}


class ValidationError(Exception):
    """Fixed operational error code."""


def preflight(workspace):
    # Inspect lexical components before resolution, including paths containing "..".
    workspace = workspace.absolute()
    current = Path(workspace.anchor)
    for component in workspace.parts[1:]:
        current = current / component
        if current.is_symlink():
            raise ValidationError("UNSAFE_PATH")
    workspace = workspace.resolve()
    if any((p / ".git").exists() or (p / ".git").is_symlink()
           for p in (workspace, *workspace.parents)):
        raise ValidationError("UNSAFE_PATH")
    db = workspace / "synthetic.sqlite3"
    if db.is_symlink() or not db.is_file():
        raise ValidationError("DATABASE_UNAVAILABLE")
    if db.stat().st_size > 16 * 1024**2:
        raise ValidationError("LIMIT")
    for suffix in ("-wal", "-shm", "-journal"):
        sidecar = Path(str(db) + suffix)
        if sidecar.exists() or sidecar.is_symlink():
            raise ValidationError("JOURNAL")
    with db.open("rb") as stream:
        header = stream.read(100)
    if len(header) != 100 or header[:16] != b"SQLite format 3\x00" or header[18:20] != b"\x01\x01":
        raise ValidationError("HEADER")
    count = size = 0
    pending = [workspace]
    while pending:
        with os.scandir(pending.pop()) as entries:
            for entry in entries:
                count += 1
                if count > 1000:
                    raise ValidationError("LIMIT")
                if entry.is_symlink() or entry.name == ".git":
                    raise ValidationError("UNSAFE_PATH")
                if entry.is_dir(follow_symlinks=False):
                    pending.append(Path(entry.path))
                elif entry.is_file(follow_symlinks=False):
                    size += entry.stat(follow_symlinks=False).st_size
                    if size > 64 * 1024**2:
                        raise ValidationError("LIMIT")
                else:
                    raise ValidationError("UNSAFE_PATH")
    return workspace, db


def validate(workspace: Path, *, authorized=False):
    """Return report v1; never repair or create a database."""
    rules = [{"id": f"Q{i:02}", "status": "NOT_EVALUATED",
              "evaluated": None, "failed": None, "failure_fraction": None}
             for i in range(1, 9)]
    report = {"version": 1, "overall": "ERROR", "rules": rules,
              "unpersisted_accepted_events": None, "error_code": None}

    def record(index, outcomes):
        values = list(outcomes)
        n, f = len(values), values.count(False)
        rules[index - 1].update(status=("FAIL" if f else "PASS" if n else "NOT_EVALUATED"),
                                evaluated=n, failed=f, failure_fraction=f/n if n else None)

    def bounded(conn, query, limit):
        rows = conn.execute(query).fetchmany(limit + 1)
        if len(rows) > limit:
            raise ValidationError("LIMIT")
        return rows

    conn = None
    try:
        if authorized is not True:
            raise ValidationError("DENIED")
        workspace, db = preflight(Path(workspace))
        conn = sqlite3.connect(db.as_uri() + "?mode=ro", uri=True, timeout=1)
        budget = 0

        def progress():
            nonlocal budget
            budget += 1
            return int(budget >= 1000)

        conn.set_progress_handler(progress, 1000)
        conn.execute("PRAGMA query_only=ON")
        if conn.execute("PRAGMA journal_mode").fetchone()[0] != "delete":
            raise ValidationError("JOURNAL")
        conn.execute("BEGIN")
        schema = bounded(conn, "SELECT sql FROM sqlite_master WHERE name NOT GLOB 'sqlite_*'", 1000)
        record(1, [conn.execute("PRAGMA user_version").fetchone()[0] == 1
                   and sorted(x[0] or "" for x in schema) == sorted(SCHEMA)])
        if rules[0]["status"] == "PASS":
            integrity = conn.execute("PRAGMA integrity_check").fetchall()
            fk = conn.execute("PRAGMA foreign_key_check").fetchone()
            record(2, [integrity == [("ok",)] and fk is None])
            snapshots = bounded(conn, "SELECT * FROM snapshots", 1000)
            events = bounded(conn, "SELECT * FROM acquisition_events", 1000)
            rows = bounded(conn, "SELECT * FROM snapshot_rows", 10000)
            record(3, [bool(snapshots and events)])
            checks = []
            for population, key_size in ((snapshots, 2), (events, 1), (rows, 4)):
                counts = {}
                for row in population:
                    key = row[:key_size]
                    counts[key] = counts.get(key, 0) + 1
                checks.extend(all(v is not None and v != "" for v in row)
                              and counts[row[:key_size]] == 1 for row in population)
            record(4, checks)
            accepted = set(inspect_workspace(workspace)["accepted_events"])
            manifests = {}
            for event_id in accepted:
                with (workspace / "events" / event_id / "manifest.json").open("rb") as stream:
                    raw = stream.read(65537)
                if len(raw) > 65536:
                    raise ValidationError("LIMIT")
                manifests[event_id] = json.loads(raw)
            record(5, [eid in manifests and resource == RESOURCE
                       and manifests[eid]["sha256"] == digest
                       and provenance == json.dumps(manifests[eid], sort_keys=True, separators=(",", ":"))
                       for eid, resource, digest, provenance in events])
            report["unpersisted_accepted_events"] = len(accepted - {e[0] for e in events})
            grouped = {}
            for resource, digest, entity, period, amount in rows:
                grouped.setdefault((resource, digest), []).append((entity, period, amount))
            referenced = {(e[1], e[2]) for e in events}
            metadata, exact, lineage = [], [], []
            for resource, digest, size in snapshots:
                fixture = FIXTURES.get(digest)
                valid = resource == RESOURCE and fixture is not None
                actual = None
                if valid:
                    path = workspace / "snapshots" / RESOURCE / digest / "snapshot.csv"
                    if path.is_file():
                        with path.open("rb") as stream:
                            actual = stream.read(len(fixture) + 1)
                metadata.append(valid and actual == fixture and type(size) is int and size == len(fixture))
                expected = list(csv.reader(io.StringIO(fixture.decode("utf-8"))))[1:] if valid else []
                stored = grouped.get((resource, digest), [])
                matches = valid and all(all(type(v) is str for v in row) for row in stored) and sorted(stored) == sorted(map(tuple, expected))
                exact.append(matches)
                lineage.append(matches and (resource, digest) in referenced)
            record(6, metadata)
            record(7, exact)
            record(8, lineage)
        statuses = {r["status"] for r in rules}
        report["overall"] = "FAIL" if "FAIL" in statuses else "PASS" if statuses == {"PASS"} else "ERROR"
        if report["overall"] == "ERROR":
            report["error_code"] = "INCOMPLETE"
    except ValidationError as exc:
        report["error_code"] = str(exc)
    except (OSError, sqlite3.Error, ValueError, TypeError, KeyError, RecursionError, OverflowError):
        report["error_code"] = "INSPECTION_ERROR"
    finally:
        if conn is not None:
            conn.close()
    return report

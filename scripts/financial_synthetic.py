"""FIN-SYN-v1: bounded built-in fixtures and isolated SQLite persistence."""
import csv
import hashlib
import io
import re
import sqlite3
from pathlib import Path

HEADER = ("entity_id", "fiscal_year", "statement_scope", "sector_version",
          "sector_code", "currency", "revenue_cents", "net_income_cents",
          "closing_assets_cents", "closing_equity_cents", "closing_liabilities_cents",
          "employee_count")
ENTITIES = tuple(f"SYN-F{i:03}" for i in range(1, 7))
VERSION = "SYN-SECTOR-v1"
SCHEMA = (
    "CREATE TABLE snapshots (snapshot_sha256 TEXT PRIMARY KEY NOT NULL, contract_version TEXT NOT NULL, source_kind TEXT NOT NULL)",
    "CREATE TABLE entities (entity_id TEXT PRIMARY KEY NOT NULL)",
    "CREATE TABLE sectors (version TEXT NOT NULL, sector_code TEXT NOT NULL, label TEXT NOT NULL, PRIMARY KEY(version,sector_code))",
    "CREATE TABLE facts (snapshot_sha256 TEXT NOT NULL REFERENCES snapshots(snapshot_sha256), entity_id TEXT NOT NULL REFERENCES entities(entity_id), fiscal_year INTEGER NOT NULL, statement_scope TEXT NOT NULL, sector_version TEXT NOT NULL, sector_code TEXT NOT NULL, currency TEXT NOT NULL, revenue_cents INTEGER, net_income_cents INTEGER, closing_assets_cents INTEGER, closing_equity_cents INTEGER, closing_liabilities_cents INTEGER, employee_count INTEGER, PRIMARY KEY(snapshot_sha256,entity_id,fiscal_year,statement_scope), FOREIGN KEY(sector_version,sector_code) REFERENCES sectors(version,sector_code))",
)


def fixture(variant="baseline"):
    if variant not in ("baseline", "revision", "edge"):
        raise ValueError("VARIANT")
    rows = []
    for year, first in zip(range(2023, 2026), (100, 120, 144)):
        for i, revenue in enumerate((first, 80, 60, 40, 20, 50)):
            if variant == "revision" and year == 2025 and i == 0:
                revenue = 150
            cents = revenue * 100
            rows.append([ENTITIES[i], year, "standalone", VERSION,
                         "SYN-A" if i < 5 else "SYN-B", "USD",
                         cents, cents // 10, cents * 2, cents, cents, 10])
    if variant == "edge":
        rows[0][6:12] = [None, None, None, 0, 0, None]
        rows[1][6:12] = [0, -100, 0, -100, 100, 0]
        rows[-1][4] = "SYN-A"
    stream = io.StringIO(newline="")
    writer = csv.writer(stream, lineterminator="\n")
    writer.writerow(HEADER)
    writer.writerows(rows)
    return stream.getvalue().encode("utf-8")


def number(token, low, high):
    if token == "":
        return None
    if len(token) > 14 or not re.fullmatch(r"-?(0|[1-9][0-9]*)", token) or token == "-0":
        raise ValueError("NUMBER")
    value = int(token)
    if not low <= value <= high:
        raise ValueError("RANGE")
    return value


def parse(data):
    if not isinstance(data, bytes) or len(data) > 65536 or b"\r" in data or not data.endswith(b"\n"):
        raise ValueError("FORMAT")
    reader = csv.reader(io.StringIO(data.decode("utf-8"), newline=""), strict=True)
    if tuple(next(reader, ())) != HEADER:
        raise ValueError("HEADER")
    result, keys = [], set()
    for row in reader:
        if len(result) >= 18 or len(row) != len(HEADER):
            raise ValueError("ROWS")
        entity, year, scope, version, sector, currency = row[:6]
        if (entity not in ENTITIES or year not in ("2023", "2024", "2025")
                or scope != "standalone" or version != VERSION
                or sector not in ("SYN-A", "SYN-B") or currency != "USD"):
            raise ValueError("DIMENSION")
        key = (entity, year, scope)
        if key in keys:
            raise ValueError("DUPLICATE")
        keys.add(key)
        nums = [number(v, -10**12 if i in (1, 3) else 0,
                       10**6 if i == 5 else 10**12) for i, v in enumerate(row[6:])]
        assets, equity, liabilities = nums[2:5]
        if None not in (assets, equity, liabilities) and assets != equity + liabilities:
            raise ValueError("BALANCE")
        result.append((entity, int(year), scope, version, sector, currency, *nums))
    if len(result) != 18:
        raise ValueError("ROWS")
    return sorted(result)


def database(workspace):
    root = Path(workspace).absolute()
    if any(p.is_symlink() for p in (root, *root.parents)) or not root.is_dir():
        raise ValueError("WORKSPACE")
    db = root / "financial-synthetic.sqlite3"
    for path in (db, *(Path(str(db) + s) for s in ("-wal", "-shm", "-journal"))):
        if path.is_symlink() or (path != db and path.exists()):
            raise ValueError("PATH")
    if db.exists():
        if not db.is_file() or db.stat().st_size > 1024**2:
            raise ValueError("DATABASE")
        with db.open("rb") as stream:
            header = stream.read(100)
        if header[:16] != b"SQLite format 3\x00" or header[18:20] != b"\x01\x01":
            raise ValueError("DATABASE")
    return db


def check_schema(conn):
    if conn.execute("PRAGMA journal_mode").fetchone() != ("delete",):
        raise ValueError("JOURNAL")
    actual = tuple(row[0] for row in conn.execute(
        "SELECT sql FROM sqlite_master WHERE sql IS NOT NULL ORDER BY name"))
    if sorted(actual) != sorted(SCHEMA) or conn.execute("PRAGMA user_version").fetchone() != (1,):
        raise ValueError("SCHEMA")
    if conn.execute("SELECT COUNT(*) FROM snapshots").fetchone()[0] > 2:
        raise ValueError("LIMIT")
    if conn.execute("SELECT entity_id FROM entities ORDER BY entity_id").fetchall() != [(e,) for e in ENTITIES]:
        raise ValueError("DIMENSION")
    if conn.execute("SELECT version,sector_code,label FROM sectors ORDER BY sector_code").fetchall() != [(VERSION, s, s) for s in ("SYN-A", "SYN-B")]:
        raise ValueError("DIMENSION")
    if conn.execute("PRAGMA integrity_check").fetchone() != ("ok",) or conn.execute("PRAGMA foreign_key_check").fetchone():
        raise ValueError("INTEGRITY")


def reconcile(conn):
    snapshots = conn.execute("SELECT snapshot_sha256,contract_version,source_kind FROM snapshots").fetchall()
    for digest, version, source in snapshots:
        expected = next((parse(fixture(v)) for v in ("baseline", "revision", "edge")
                         if hashlib.sha256(fixture(v)).hexdigest() == digest), None)
        rows = conn.execute("SELECT " + ",".join(HEADER) +
                            " FROM facts WHERE snapshot_sha256=? ORDER BY entity_id,fiscal_year,statement_scope",
                            (digest,)).fetchmany(19)
        if (version, source) != ("FIN-SYN-v1", "synthetic") or expected is None or rows != expected:
            raise ValueError("QUALITY")


def persist(workspace, *, authorized=False, variant="baseline"):
    if authorized is not True:
        raise ValueError("DENIED")
    data = fixture(variant)
    rows = parse(data)
    digest = hashlib.sha256(data).hexdigest()
    db = database(workspace)
    new = not db.exists()
    conn = sqlite3.connect(db, timeout=1)
    try:
        conn.execute("PRAGMA foreign_keys=ON")
        if conn.execute("PRAGMA journal_mode").fetchone() != ("delete",):
            raise ValueError("JOURNAL")
        conn.execute("BEGIN IMMEDIATE")
        if new:
            for ddl in SCHEMA:
                conn.execute(ddl)
            conn.execute("PRAGMA user_version=1")
            conn.executemany("INSERT INTO entities VALUES (?)", [(e,) for e in ENTITIES])
            conn.executemany("INSERT INTO sectors VALUES (?,?,?)",
                             [(VERSION, s, s) for s in ("SYN-A", "SYN-B")])
        check_schema(conn)
        reconcile(conn)
        existing = conn.execute("SELECT snapshot_sha256 FROM snapshots LIMIT 3").fetchall()
        if (digest,) in existing:
            stored = conn.execute("SELECT " + ",".join(HEADER) +
                                  " FROM facts WHERE snapshot_sha256=? ORDER BY entity_id,fiscal_year,statement_scope",
                                  (digest,)).fetchmany(19)
            if stored != rows:
                raise ValueError("REPLAY")
            conn.rollback()
            return digest
        if len(existing) >= 2:
            raise ValueError("LIMIT")
        conn.execute("INSERT INTO snapshots VALUES (?,?,?)", (digest, "FIN-SYN-v1", "synthetic"))
        conn.executemany("INSERT INTO facts VALUES (" + ",".join("?" for _ in range(13)) + ")",
                         [(digest, *row) for row in rows])
        conn.commit()
        return digest
    except BaseException:
        conn.rollback()
        raise
    finally:
        conn.close()


def read(workspace, digest, *, authorized=False):
    if authorized is not True:
        raise ValueError("DENIED")
    if not isinstance(digest, str) or not re.fullmatch(r"[0-9a-f]{64}", digest):
        raise ValueError("DIGEST")
    db = database(workspace)
    conn = sqlite3.connect(db.as_uri() + "?mode=ro", uri=True, timeout=1)
    try:
        conn.execute("PRAGMA query_only=ON")
        conn.execute("BEGIN")
        check_schema(conn)
        if conn.execute("SELECT contract_version,source_kind FROM snapshots WHERE snapshot_sha256=?", (digest,)).fetchone() != ("FIN-SYN-v1", "synthetic"):
            raise ValueError("SNAPSHOT")
        rows = conn.execute("SELECT " + ",".join(HEADER) +
                            " FROM facts WHERE snapshot_sha256=? ORDER BY entity_id,fiscal_year,statement_scope",
                            (digest,)).fetchmany(19)
        reconcile(conn)
        # Reconcile exact values against the allowlisted source bytes, not merely schema.
        expected = next((parse(fixture(v)) for v in ("baseline", "revision", "edge")
                         if hashlib.sha256(fixture(v)).hexdigest() == digest), None)
        if expected is None or rows != expected:
            raise ValueError("QUALITY")
        return {"contract_version": "FIN-SYN-v1", "source_kind": "synthetic",
                "snapshot_sha256": digest, "rows": [dict(zip(HEADER, row)) for row in rows],
                "missing": {field: sum(row[i] is None for row in rows)
                            for i, field in enumerate(HEADER[6:], 6)},
                "balance_not_evaluable": sum(None in row[8:11] for row in rows)}
    finally:
        conn.close()

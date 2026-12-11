"""Read-only analytical selection of one validated synthetic snapshot."""
import hashlib
import re
import sqlite3
from pathlib import Path

from validate_synthetic import preflight, validate, ValidationError


def scaled_amount(value):
    if not isinstance(value, str) or len(value) > 21 or not re.fullmatch(
            r"-?(0|[1-9][0-9]*)\.[0-9]{2}", value) or value == "-0.00":
        raise ValidationError("AMOUNT")
    result = int(value.replace(".", ""))
    if not -(2**63) <= result < 2**63:
        raise ValidationError("AMOUNT")
    return result


def identity(workspace):
    _, db = preflight(Path(workspace))
    with db.open("rb") as stream:
        data = stream.read(16 * 1024**2 + 1)
    if len(data) > 16 * 1024**2:
        raise ValidationError("LIMIT")
    return db, hashlib.sha256(data).hexdigest()


def transform(workspace, event_id, *, authorized=False):
    """Return deterministic synthetic rows or a fixed error, never partial rows."""
    conn = None
    try:
        if authorized is not True:
            raise ValidationError("DENIED")
        if not isinstance(event_id, str) or not re.fullmatch(r"[0-9a-f]{32}", event_id):
            raise ValidationError("EVENT")
        db, digest = identity(workspace)
        quality = validate(Path(workspace), authorized=True)
        if (quality["version"] != 1 or quality["overall"] != "PASS"
                or [(r["id"], r["status"]) for r in quality["rules"]]
                != [(f"Q{i:02}", "PASS") for i in range(1, 9)]):
            raise ValidationError("QUALITY")
        if identity(workspace) != (db, digest):
            raise ValidationError("IDENTITY")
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
        rows = conn.execute(
            "SELECT r.resource_id,r.sha256,r.entity_id,r.period,r.amount "
            "FROM acquisition_events e JOIN snapshot_rows r "
            "ON e.resource_id=r.resource_id AND e.sha256=r.sha256 "
            "WHERE e.event_id=? ORDER BY r.entity_id,r.period", (event_id,)
        ).fetchmany(4)
        if not rows:
            raise ValidationError("EVENT")
        if len(rows) != 3:
            raise ValidationError("CARDINALITY")
        resource, snapshot = rows[0][:2]
        output = []
        for res, sha, entity, period, amount in rows:
            if (res, sha) != (resource, snapshot):
                raise ValidationError("IDENTITY")
            output.append({"entity_id": entity, "period": period,
                           "amount_text": amount, "amount_scaled": scaled_amount(amount)})
        conn.close()
        conn = None
        if identity(workspace) != (db, digest):
            raise ValidationError("IDENTITY")
        return {"version": 1, "status": "PASS", "source_kind": "synthetic",
                "event_id": event_id, "resource_id": resource, "sha256": snapshot,
                "database_sha256": digest, "scale": 100, "rows": output}
    except ValidationError as exc:
        return {"version": 1, "status": "ERROR", "error_code": str(exc), "rows": []}
    except (OSError, sqlite3.Error, ValueError, TypeError, KeyError, OverflowError):
        return {"version": 1, "status": "ERROR", "error_code": "TRANSFORM_ERROR", "rows": []}
    finally:
        if conn is not None:
            conn.close()

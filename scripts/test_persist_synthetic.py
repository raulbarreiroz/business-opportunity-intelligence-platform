import sqlite3
import tempfile
import unittest
from pathlib import Path
import hashlib
import json

from acquire_synthetic import acquire
from persist_synthetic import persist


class PersistenceTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.workspace = Path(self.temp.name)
        self.db = self.workspace / "synthetic.sqlite3"

    def event(self, variant="baseline"):
        return acquire(self.workspace, authorized=True,
                       authorization_reference="test", variant=variant)

    def load(self, event):
        return persist(self.workspace, event["event_id"], authorized=True)

    def counts(self):
        with sqlite3.connect(self.db) as conn:
            return tuple(conn.execute("SELECT COUNT(*) FROM " + table).fetchone()[0]
                         for table in ("acquisition_events", "snapshots", "snapshot_rows"))

    def test_baseline_replay_changed(self):
        event = self.event()
        self.assertTrue(self.load(event)["inserted"])
        self.assertEqual(self.counts(), (1, 1, 3))
        self.assertFalse(self.load(event)["inserted"])
        self.assertEqual(self.counts(), (1, 1, 3))
        self.load(self.event())
        self.assertEqual(self.counts(), (2, 1, 3))
        self.load(self.event("changed"))
        self.assertEqual(self.counts(), (3, 2, 6))
        with sqlite3.connect(self.db) as conn:
            rows = conn.execute("SELECT amount FROM snapshot_rows WHERE entity_id=? ORDER BY amount", ("SYN-001",)).fetchall()
            self.assertEqual(rows, [("100.00",), ("101.00",)])

    def test_denied(self):
        event = self.event()
        with self.assertRaises(PermissionError):
            persist(self.workspace, event["event_id"])
        self.assertFalse(self.db.exists())

    def test_invalid_event(self):
        with self.assertRaises(ValueError):
            persist(self.workspace, "../escape", authorized=True)
        self.assertFalse(self.db.exists())

    def test_corruption(self):
        event = self.event()
        (self.workspace / event["snapshot_reference"]).write_bytes(b"corrupt")
        with self.assertRaises(ValueError):
            self.load(event)
        self.assertFalse(self.db.exists())

    def test_manifest_corruption(self):
        event = self.event()
        (self.workspace / "events" / event["event_id"] / "manifest.json").write_text("{")
        with self.assertRaises(ValueError):
            self.load(event)
        self.assertFalse(self.db.exists())

    def test_profile_corruption(self):
        event = self.event()
        (self.workspace / event["profile_report_reference"]).write_bytes(b"{}")
        with self.assertRaises(ValueError):
            self.load(event)
        self.assertFalse(self.db.exists())

    def test_rehashed_nonfixture(self):
        event = self.event()
        data = b"entity_id,period,amount\nSYN-999,2025,100.00\n"
        digest = hashlib.sha256(data).hexdigest()
        path = self.workspace / "snapshots" / event["resource_id"] / digest / "snapshot.csv"
        path.parent.mkdir(parents=True)
        path.write_bytes(data)
        report_path = self.workspace / event["profile_report_reference"]
        report = json.loads(report_path.read_bytes())
        report.update(sha256=digest, input_bytes=len(data))
        report_path.write_text(json.dumps(report))
        event.update(sha256=digest, byte_count=len(data),
                     snapshot_reference=path.relative_to(self.workspace).as_posix(),
                     profile_sha256=hashlib.sha256(report_path.read_bytes()).hexdigest())
        (self.workspace / "events" / event["event_id"] / "manifest.json").write_text(json.dumps(event))
        from acquire_synthetic import inspect_workspace
        self.assertIn(event["event_id"], inspect_workspace(self.workspace)["accepted_events"])
        with self.assertRaisesRegex(ValueError, "built-in fixture"):
            self.load(event)
        self.assertFalse(self.db.exists())

    def test_conflicting_rows(self):
        event = self.event()
        self.load(event)
        with sqlite3.connect(self.db) as conn:
            conn.execute("UPDATE snapshot_rows SET amount='wrong'")
        with self.assertRaises(ValueError):
            self.load(event)
        self.assertEqual(self.counts(), (1, 1, 3))

    def test_rollback(self):
        event = self.event()
        self.load(event)
        changed = self.event("changed")
        with sqlite3.connect(self.db) as conn:
            conn.execute("UPDATE acquisition_events SET event_id=?", (changed["event_id"],))
        with self.assertRaises(ValueError):
            self.load(changed)
        self.assertEqual(self.counts(), (1, 1, 3))

    def test_foreign_key_violation(self):
        event = self.event()
        self.load(event)
        with sqlite3.connect(self.db) as conn:
            conn.execute("DELETE FROM snapshots")
        with self.assertRaises(ValueError):
            self.load(event)

    def test_git_workspace(self):
        event = self.event()
        (self.workspace / ".git").mkdir()
        with self.assertRaises(ValueError):
            self.load(event)
        self.assertFalse(self.db.exists())

    def test_incompatible_schema(self):
        event = self.event()
        with sqlite3.connect(self.db) as conn:
            conn.execute("CREATE TABLE unrelated (id INTEGER)")
        with self.assertRaises(ValueError):
            self.load(event)

    def test_incompatible_sqlite_prefix(self):
        event = self.event()
        with sqlite3.connect(self.db) as conn:
            conn.execute("CREATE TABLE sqliteX (id INTEGER)")
        with self.assertRaisesRegex(ValueError, "Incompatible database schema"):
            self.load(event)

    def test_concurrent_replay(self):
        from concurrent.futures import ThreadPoolExecutor
        events = [self.event(), self.event(), self.event("changed")]
        with ThreadPoolExecutor(max_workers=4) as pool:
            results = list(pool.map(self.load, events * 3))
        self.assertEqual(sum(r["inserted"] for r in results), 3)
        self.assertEqual(self.counts(), (3, 2, 6))

    def test_lineage(self):
        event = self.event()
        self.load(event)
        with sqlite3.connect(self.db) as conn:
            rows = conn.execute("""SELECT r.entity_id, r.period, r.amount
                FROM acquisition_events e JOIN snapshot_rows r
                ON e.resource_id=r.resource_id AND e.sha256=r.sha256
                WHERE e.event_id=? ORDER BY r.entity_id""", (event["event_id"],)).fetchall()
        self.assertEqual(rows, [("SYN-001", "2025", "100.00"),
                                ("SYN-002", "2025", "0.00"),
                                ("SYN-003", "2025", "-25.50")])


if __name__ == "__main__":
    unittest.main()

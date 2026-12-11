"""Regression tests for BOIP-P01-T005."""
from contextlib import closing
import json
import os
import sqlite3
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from acquire_synthetic import acquire
from persist_synthetic import persist, SCHEMA
from validate_synthetic import validate


class QualityTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="quality ?# ")
        self.addCleanup(self.temp.cleanup)
        self.workspace = Path(self.temp.name)
        self.db = self.workspace / "synthetic.sqlite3"

    def acquire(self, variant="baseline", imported=True):
        event = acquire(self.workspace, authorization_reference="test",
                        authorized=True, variant=variant)
        if imported:
            persist(self.workspace, event["event_id"], authorized=True)
        return event

    def report(self):
        return validate(self.workspace, authorized=True)

    def mutate(self, sql):
        with closing(sqlite3.connect(self.db)) as conn, conn:
            conn.execute(sql)

    def test_valid_replay_changed_and_read_only(self):
        event = self.acquire()
        persist(self.workspace, event["event_id"], authorized=True)
        self.acquire("changed")
        self.acquire(imported=False)
        before = {p.relative_to(self.workspace): p.read_bytes()
                  for p in self.workspace.rglob("*") if p.is_file()}
        entries = sorted(p.relative_to(self.workspace) for p in self.workspace.rglob("*"))
        report = self.report()
        self.assertEqual(report["overall"], "PASS")
        self.assertEqual(entries, sorted(p.relative_to(self.workspace) for p in self.workspace.rglob("*")))
        self.assertEqual(report["unpersisted_accepted_events"], 1)
        self.assertEqual(report, self.report())
        self.assertEqual(before, {p.relative_to(self.workspace): p.read_bytes()
                                 for p in self.workspace.rglob("*") if p.is_file()})

    def test_missing_denied(self):
        self.assertEqual(self.report()["overall"], "ERROR")
        self.assertFalse(self.db.exists())
        self.assertEqual(validate(self.workspace)["error_code"], "DENIED")

    def test_empty(self):
        with closing(sqlite3.connect(self.db)) as conn, conn:
            for sql in SCHEMA:
                conn.execute(sql)
            conn.execute("PRAGMA user_version=1")
        self.assertEqual(self.report()["overall"], "FAIL")
        self.assertEqual(self.report()["rules"][2]["status"], "FAIL")

    def test_schema(self):
        self.acquire()
        self.mutate("CREATE TABLE extra (x)")
        self.assertEqual(self.report()["rules"][0]["status"], "FAIL")

    def test_corrupt_rows(self):
        self.acquire()
        self.mutate("UPDATE snapshot_rows SET amount='wrong'")
        report = self.report()
        self.assertEqual(report["overall"], "FAIL")
        self.assertEqual(report["rules"][6]["failure_fraction"], 1)

    def test_extra_row(self):
        self.acquire()
        self.mutate("INSERT INTO snapshot_rows SELECT resource_id,sha256,'extra',period,amount FROM snapshot_rows LIMIT 1")
        self.assertEqual(self.report()["rules"][6]["status"], "FAIL")

    def test_orphan_snapshot(self):
        self.acquire()
        self.mutate("DELETE FROM acquisition_events")
        self.assertEqual(self.report()["rules"][7]["status"], "FAIL")

    def test_foreign_key(self):
        self.acquire()
        self.mutate("UPDATE acquisition_events SET sha256='bad'")
        self.assertEqual(self.report()["rules"][1]["status"], "FAIL")

    def test_provenance(self):
        self.acquire()
        self.mutate("UPDATE acquisition_events SET manifest='{}'")
        self.assertEqual(self.report()["rules"][4]["status"], "FAIL")

    def test_sidecar(self):
        self.acquire()
        Path(str(self.db) + "-wal").touch()
        self.assertEqual(self.report()["error_code"], "JOURNAL")

    def test_wal_header(self):
        self.acquire()
        self.mutate("PRAGMA journal_mode=WAL")
        self.assertEqual(self.report()["overall"], "ERROR")

    def test_limit(self):
        self.acquire()
        with self.db.open("ab") as stream:
            stream.truncate(16 * 1024**2 + 1)
        self.assertEqual(self.report()["error_code"], "LIMIT")

    def test_zero_denominator(self):
        with closing(sqlite3.connect(self.db)) as conn, conn:
            for sql in SCHEMA:
                conn.execute(sql)
            conn.execute("PRAGMA user_version=1")
        report = self.report()
        self.assertEqual(report["overall"], "FAIL")
        for rule in report["rules"][3:]:
            self.assertEqual((rule["status"], rule["evaluated"], rule["failed"],
                              rule["failure_fraction"]), ("NOT_EVALUATED", 0, 0, None))

    def test_mixed_fraction(self):
        self.acquire()
        self.acquire("changed")
        self.mutate("UPDATE snapshot_rows SET amount='wrong' WHERE sha256=(SELECT MIN(sha256) FROM snapshots)")
        report = self.report()
        self.assertEqual(report["overall"], "FAIL")
        rule = report["rules"][6]
        self.assertEqual((rule["evaluated"], rule["failed"], rule["failure_fraction"]), (2, 1, 0.5))

    def test_aggregate_includes_database(self):
        self.acquire()
        with (self.workspace / "padding").open("wb") as stream:
            stream.truncate(64 * 1024**2 - self.db.stat().st_size + 1)
        self.assertEqual(self.report()["error_code"], "LIMIT")

    def test_entry_limit(self):
        self.acquire()
        for i in range(1001):
            (self.workspace / f"extra-{i}").touch()
        self.assertEqual(self.report()["error_code"], "LIMIT")

    def test_nested_git(self):
        self.acquire()
        (self.workspace / "nested").mkdir()
        (self.workspace / "nested" / ".git").mkdir()
        self.assertEqual(self.report()["error_code"], "UNSAFE_PATH")

    def test_symlink(self):
        self.acquire()
        (self.workspace / "link").symlink_to(self.db)
        self.assertEqual(self.report()["error_code"], "UNSAFE_PATH")

    def test_empty_mandatory_value(self):
        self.acquire()
        self.mutate("UPDATE snapshot_rows SET amount=''")
        self.assertEqual(self.report()["rules"][3]["status"], "FAIL")

    def test_blob(self):
        self.acquire()
        self.mutate("UPDATE snapshot_rows SET amount=X'3132'")
        self.assertEqual(self.report()["rules"][6]["status"], "FAIL")

    def test_missing_manifest(self):
        event = self.acquire()
        (self.workspace / "events" / event["event_id"] / "manifest.json").unlink()
        self.assertEqual(self.report()["rules"][4]["status"], "FAIL")

    def test_changed_snapshot_bytes(self):
        self.acquire()
        path = next(self.workspace.glob("snapshots/*/*/snapshot.csv"))
        path.write_bytes(b"changed")
        self.assertEqual(self.report()["rules"][5]["status"], "FAIL")

    def test_relational_processing_ceilings(self):
        cases = (
            ("snapshots", 1000, "INSERT INTO snapshots VALUES (?, ?, ?)",
             lambda i: ("invalid", str(i), 1)),
            ("acquisition_events", 1000, "INSERT INTO acquisition_events VALUES (?, ?, ?, ?)",
             lambda i: (f"invalid-{i}", "invalid", "invalid", "{}")),
            ("snapshot_rows", 10000, "INSERT INTO snapshot_rows VALUES (?, ?, ?, ?, ?)",
             lambda i: ("invalid", "invalid", str(i), "2026", "1")),
        )
        for table, limit, sql, values in cases:
            with self.subTest(table=table), tempfile.TemporaryDirectory() as directory:
                workspace = Path(directory)
                db = workspace / "synthetic.sqlite3"
                with closing(sqlite3.connect(db)) as conn, conn:
                    for statement in SCHEMA:
                        conn.execute(statement)
                    conn.execute("PRAGMA user_version=1")
                    conn.executemany(sql, (values(i) for i in range(limit)))
                report = validate(workspace, authorized=True)
                self.assertEqual(report["overall"], "FAIL", report)
                with closing(sqlite3.connect(db)) as conn, conn:
                    conn.execute(sql, values(limit))
                report = validate(workspace, authorized=True)
                self.assertEqual(report["overall"], "ERROR", report)
                self.assertEqual(report["error_code"], "LIMIT")

    def inventory(self):
        return {p.relative_to(self.workspace): (p.read_bytes() if p.is_file() else None)
                for p in self.workspace.rglob("*")}

    def test_altered_manifest_and_failure_immutability(self):
        event = self.acquire()
        path = self.workspace / "events" / event["event_id"] / "manifest.json"
        manifest = json.loads(path.read_text())
        manifest["authorization_reference"] = "altered"
        path.write_text(json.dumps(manifest))
        before = self.inventory()
        report = self.report()
        self.assertEqual(report["overall"], "FAIL")
        self.assertEqual(report["rules"][4]["status"], "FAIL")
        self.assertEqual(before, self.inventory())

    def test_nonregular_entry(self):
        self.acquire()
        fifo = self.workspace / "fifo"
        os.mkfifo(fifo)
        self.assertEqual(self.report()["error_code"], "UNSAFE_PATH")
        self.assertTrue(fifo.exists())

    def test_error_immutability(self):
        self.acquire()
        Path(str(self.db) + "-journal").touch()
        before = self.inventory()
        self.assertEqual(self.report()["overall"], "ERROR")
        self.assertEqual(before, self.inventory())

    def test_git_ancestor(self):
        self.acquire()
        (self.workspace / ".git").touch()
        self.assertEqual(self.report()["error_code"], "UNSAFE_PATH")

    def test_symlink_ancestor_before_resolution(self):
        self.acquire()
        before = self.inventory()
        with tempfile.TemporaryDirectory() as directory:
            link = Path(directory) / "alias"
            link.symlink_to(self.workspace.parent, target_is_directory=True)
            for candidate in (link / self.workspace.name,
                              link / self.workspace.name / ".." / self.workspace.name):
                with self.subTest(candidate=candidate):
                    report = validate(candidate, authorized=True)
                    self.assertEqual(report["overall"], "ERROR")
                    self.assertEqual(report["error_code"], "UNSAFE_PATH")
            self.assertTrue(link.is_symlink())
        self.assertEqual(before, self.inventory())


if __name__ == "__main__":
    unittest.main()

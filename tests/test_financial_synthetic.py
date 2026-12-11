import hashlib
import sqlite3
import sys
import tempfile
import unittest
from contextlib import closing
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from financial_synthetic import fixture, parse, persist, read, database


class FinancialTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)

    def load(self, variant="baseline"):
        return persist(self.root, authorized=True, variant=variant)

    def report(self, digest):
        return read(self.root, digest, authorized=True)

    def test_baseline(self):
        digest = self.load()
        report = self.report(digest)
        self.assertEqual(digest, hashlib.sha256(fixture()).hexdigest())
        self.assertEqual(len(report["rows"]), 18)
        a = [r for r in report["rows"] if r["sector_code"] == "SYN-A" and r["fiscal_year"] == 2023]
        self.assertEqual(sum(r["revenue_cents"] for r in a), 30000)
        self.assertEqual(sum(r["revenue_cents"]**2 for r in a)*45, 30000**2*11)
        self.assertEqual(sum(sorted((r["revenue_cents"] for r in a), reverse=True)[:4]), 28000)
        self.assertEqual(report["balance_not_evaluable"], 0)

    def test_revision_replay_limit(self):
        a = self.load()
        before = self.report(a)
        self.assertEqual(self.load(), a)
        b = self.load("revision")
        self.assertNotEqual(a, b)
        self.assertEqual(self.report(a), before)
        self.assertEqual(sum(x != y for x,y in zip(before["rows"], self.report(b)["rows"])), 1)
        with self.assertRaisesRegex(ValueError, "LIMIT"):
            self.load("edge")
        self.assertEqual(self.report(a), before)

    def test_edges(self):
        report = self.report(self.load("edge"))
        self.assertEqual(report["missing"]["revenue_cents"], 1)
        self.assertEqual(report["balance_not_evaluable"], 1)
        self.assertTrue(any(r["closing_equity_cents"] == -100 for r in report["rows"]))
        self.assertTrue(any(r["employee_count"] == 0 for r in report["rows"]))
        self.assertTrue(any(r["entity_id"] == "SYN-F006" and r["fiscal_year"] == 2025 and r["sector_code"] == "SYN-A" for r in report["rows"]))

    def test_invalid_inputs(self):
        data = fixture()
        lines = data.splitlines(keepends=True)
        for bad in (data.replace(b"USD", b"EUR", 1), data.replace(b"SYN-A", b"SYN-X", 1),
                    data.replace(b",20000,", b",20001,", 1),
                    data.replace(b",10000,", b",010000,", 1),
                    data.replace(b",10000,", b",1000000000001,", 1),
                    data.replace(b"entity_id", b"unknown", 1),
                    b"".join(lines[:2]+[lines[1]]+lines[2:]),
                    b"x"*65537):
            with self.subTest(bad=bad[:80]), self.assertRaises(ValueError):
                parse(bad)

    def test_denied_and_read_only(self):
        with self.assertRaisesRegex(ValueError, "DENIED"):
            persist(self.root)
        self.assertEqual(list(self.root.iterdir()), [])
        digest = self.load()
        db = database(self.root)
        before = db.read_bytes()
        self.assertEqual(self.report(digest), self.report(digest))
        self.assertEqual(db.read_bytes(), before)
        self.assertEqual(list(self.root.iterdir()), [db])
        with self.assertRaisesRegex(ValueError, "SNAPSHOT"):
            self.report("f"*64)

    def test_tamper(self):
        digest = self.load()
        with closing(sqlite3.connect(database(self.root))) as conn, conn:
            conn.execute("UPDATE facts SET revenue_cents=1")
        with self.assertRaisesRegex(ValueError, "QUALITY"):
            self.report(digest)
        with self.assertRaisesRegex(ValueError, "QUALITY"):
            self.load()

    def test_isolation(self):
        old = self.root / "synthetic.sqlite3"
        old.write_bytes(b"untouched")
        self.load()
        self.assertEqual(old.read_bytes(), b"untouched")

    def test_incomplete_and_dimension_tamper(self):
        with self.assertRaisesRegex(ValueError, "ROWS"):
            parse(b"".join(fixture().splitlines(keepends=True)[:-1]))
        digest = self.load()
        with closing(sqlite3.connect(database(self.root))) as conn, conn:
            conn.execute("UPDATE sectors SET label='wrong'")
        with self.assertRaisesRegex(ValueError, "DIMENSION"):
            self.report(digest)

    def test_other_snapshot_corruption(self):
        a = self.load()
        b = self.load("revision")
        with closing(sqlite3.connect(database(self.root))) as conn, conn:
            conn.execute("UPDATE snapshots SET source_kind='unknown' WHERE snapshot_sha256=?", (b,))
        with self.assertRaisesRegex(ValueError, "QUALITY"):
            self.report(a)
        with self.assertRaisesRegex(ValueError, "QUALITY"):
            self.load()
    
    def test_transaction_rollback(self):
        from unittest.mock import patch
        a = self.load()
        before = database(self.root).read_bytes()
        with patch("financial_synthetic.reconcile", side_effect=ValueError("INJECTED")):
            with self.assertRaisesRegex(ValueError, "INJECTED"):
                self.load("revision")
        self.assertEqual(database(self.root).read_bytes(), before)
        self.assertEqual(len(self.report(a)["rows"]), 18)

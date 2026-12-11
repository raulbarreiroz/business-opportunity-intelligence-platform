"""Regression tests for BOIP-P01-T006."""
from contextlib import closing
import sqlite3
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from acquire_synthetic import acquire
from persist_synthetic import persist
from transform_synthetic import transform, scaled_amount, identity
from validate_synthetic import ValidationError


class TransformationTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(prefix="transform ?# ")
        self.addCleanup(temp.cleanup)
        self.workspace = Path(temp.name)

    def event(self, variant="baseline", imported=True):
        eid = acquire(self.workspace, authorization_reference="test",
                      authorized=True, variant=variant)["event_id"]
        if imported:
            persist(self.workspace, eid, authorized=True)
        return eid

    def run_transform(self, eid):
        return transform(self.workspace, eid, authorized=True)

    def assert_error(self, result, code):
        self.assertEqual(result, {"version": 1, "status": "ERROR",
                                  "error_code": code, "rows": []})

    def test_baseline_changed_replay(self):
        a = self.event()
        persist(self.workspace, a, authorized=True)
        b = self.event("changed")
        c = self.event()
        x, y, z = map(self.run_transform, (a, b, c))
        self.assertEqual([r["amount_scaled"] for r in x["rows"]], [10000, 0, -2550])
        self.assertEqual([r["amount_scaled"] for r in y["rows"]], [10100, 0, -2550])
        self.assertEqual(x["rows"], z["rows"])
        self.assertEqual(x["sha256"], z["sha256"])
        self.assertNotEqual(x["event_id"], z["event_id"])
        self.assertNotEqual(x["sha256"], y["sha256"])
        self.assertEqual(x["source_kind"], "synthetic")
        self.assertEqual(x["scale"], 100)
        self.assertEqual(x["database_sha256"], identity(self.workspace)[1])
        self.assertEqual([r["entity_id"] for r in x["rows"]], ["SYN-001", "SYN-002", "SYN-003"])

    def test_determinism_and_immutability(self):
        eid = self.event()
        def inventory():
            return {str(p.relative_to(self.workspace)): p.read_bytes() if p.is_file() else None
                    for p in self.workspace.rglob("*")}
        before = inventory()
        first = self.run_transform(eid)
        self.assertEqual(first["status"], "PASS")
        self.assertEqual(first, self.run_transform(eid))
        self.assertEqual(before, inventory())

    def test_unknown_unpersisted_and_denied(self):
        eid = self.event()
        self.assert_error(transform(self.workspace, eid), "DENIED")
        self.assert_error(self.run_transform("bad"), "EVENT")
        self.assert_error(self.run_transform("f"*32), "EVENT")
        self.assert_error(self.run_transform(self.event(imported=False)), "EVENT")

    def test_quality_failure(self):
        eid = self.event()
        with closing(sqlite3.connect(self.workspace / "synthetic.sqlite3")) as conn, conn:
            conn.execute("UPDATE snapshot_rows SET amount='wrong'")
        self.assert_error(self.run_transform(eid), "QUALITY")

    def test_quality_error(self):
        eid = self.event()
        with patch("transform_synthetic.validate", return_value={"version": 1, "overall": "ERROR"}):
            self.assert_error(self.run_transform(eid), "QUALITY")

    def test_numeric_contract(self):
        for value, expected in [("0.00", 0), ("-25.50", -2550),
                                ("92233720368547758.07", 2**63-1),
                                ("-92233720368547758.08", -2**63)]:
            self.assertEqual(scaled_amount(value), expected)
        for value in ["-0.00", "01.00", "1.0", "1e2", "+1.00", " 1.00", "١.00",
                      "1.00\n", "92233720368547758.08", "-92233720368547758.09", None]:
            with self.subTest(value=value), self.assertRaises(ValidationError):
                scaled_amount(value)

    def test_identity_mismatch(self):
        eid = self.event()
        db, digest = identity(self.workspace)
        for sequence in [[(db,digest),(db,"changed")],
                         [(db,digest),(db,digest),(db,"changed")]]:
            with patch("transform_synthetic.identity", side_effect=sequence):
                self.assert_error(self.run_transform(eid), "IDENTITY")

    def test_cardinality_defense(self):
        eid = self.event()
        with closing(sqlite3.connect(self.workspace / "synthetic.sqlite3")) as conn, conn:
            conn.execute("INSERT INTO snapshot_rows SELECT resource_id,sha256,'extra',period,amount FROM snapshot_rows LIMIT 1")
        # Isolate the defensive query bound; real T005 rejects this fixture.
        report = {"version": 1, "overall": "PASS",
                  "rules": [{"id": f"Q{i:02}", "status": "PASS"} for i in range(1,9)]}
        with patch("transform_synthetic.validate", return_value=report):
            self.assert_error(self.run_transform(eid), "CARDINALITY")

    def test_operational_error(self):
        eid = self.event()
        # The sqlite3 module is shared by T005 and T006. Fail each stage separately.
        real_connect = sqlite3.connect
        with patch("transform_synthetic.sqlite3.connect", side_effect=sqlite3.OperationalError):
            self.assert_error(self.run_transform(eid), "QUALITY")
        with patch("transform_synthetic.sqlite3.connect",
                   side_effect=[real_connect((self.workspace / "synthetic.sqlite3").as_uri() + "?mode=ro",
                                             uri=True, timeout=1), sqlite3.OperationalError]):
            self.assert_error(self.run_transform(eid), "TRANSFORM_ERROR")

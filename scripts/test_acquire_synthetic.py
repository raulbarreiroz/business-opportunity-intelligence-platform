"""Synthetic-only acquisition tests."""
import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from unittest.mock import patch
import acquire_synthetic as engine


class TestAcquisition(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name) / "workspace"

    def run_acquire(self, **kwargs):
        return engine.acquire(self.root, authorized=True,
                              authorization_reference="synthetic-test", **kwargs)

    def test_denied(self):
        with patch.object(engine, "_chunks") as source:
            with self.assertRaises(PermissionError):
                engine.acquire(self.root, authorization_reference="test")
            source.assert_not_called()
        self.assertFalse(self.root.exists())

    def test_success(self):
        m = self.run_acquire()
        self.assertEqual(m["acquisition_status"], "SYNTHETIC_COMPLETED")
        self.assertEqual(engine._digest(self.root / m["snapshot_reference"], engine.MAX_BYTES),
                         (m["sha256"], m["byte_count"]))
        self.assertEqual(engine.inspect_workspace(self.root)["accepted_events"], [m["event_id"]])

    def test_deduplication(self):
        a, b = self.run_acquire(), self.run_acquire()
        self.assertEqual(a["snapshot_reference"], b["snapshot_reference"])
        self.assertNotEqual(a["event_id"], b["event_id"])

    def test_changed(self):
        self.assertNotEqual(self.run_acquire()["sha256"],
                            self.run_acquire(variant="changed")["sha256"])

    def test_limit(self):
        with self.assertRaises(ValueError):
            self.run_acquire(max_bytes=1)
        self.assertFalse(engine.inspect_workspace(self.root)["accepted_events"])

    def test_interrupted(self):
        def broken(_):
            yield b"partial"
            raise OSError("synthetic interruption")
        with patch.object(engine, "_chunks", broken):
            with self.assertRaises(OSError):
                self.run_acquire()
        self.assertFalse(engine.inspect_workspace(self.root)["accepted_events"])

    def test_corruption(self):
        m = self.run_acquire()
        (self.root / m["snapshot_reference"]).write_bytes(b"corrupted")
        with self.assertRaises(ValueError):
            self.run_acquire()
        self.assertFalse(engine.inspect_workspace(self.root)["accepted_events"])

    def test_invalid_csv(self):
        with patch.object(engine, "_chunks", return_value=iter([b'entity_id,period,amount\n"broken'])):
            with self.assertRaises(Exception) as error:
                self.run_acquire()
            import csv
            self.assertIsInstance(error.exception, csv.Error)
        self.assertFalse(engine.inspect_workspace(self.root)["accepted_events"])

    def test_contract(self):
        with patch.object(engine, "_chunks", return_value=iter([b"entity_id,period,amount\nA,2025,1\nA,2025,2\n"])):
            with self.assertRaisesRegex(ValueError, "contract"):
                self.run_acquire()

    def test_concurrency(self):
        with ThreadPoolExecutor(max_workers=4) as pool:
            results = list(pool.map(lambda _: self.run_acquire(), range(8)))
        self.assertEqual(len({m["snapshot_reference"] for m in results}), 1)
        self.assertEqual(len({m["event_id"] for m in results}), 8)
        self.assertEqual(len(engine.inspect_workspace(self.root)["accepted_events"]), 8)

    def test_recovery(self):
        original = engine.os.link
        def fail_manifest(source, target):
            if Path(target).name == "manifest.json":
                raise OSError("synthetic publication failure")
            return original(source, target)
        with patch.object(engine.os, "link", fail_manifest):
            with self.assertRaises(OSError):
                self.run_acquire()
        inventory = engine.inspect_workspace(self.root)
        self.assertEqual(len(inventory["incomplete_events"]), 1)
        self.assertEqual(len(inventory["orphan_snapshots"]), 1)
        self.assertFalse(inventory["accepted_events"])
        self.run_acquire()
        inventory = engine.inspect_workspace(self.root)
        self.assertEqual(len(inventory["accepted_events"]), 1)
        self.assertFalse(inventory["orphan_snapshots"])

    def test_preprofile_digest_mismatch(self):
        with patch.object(engine, "_digest", return_value=("0" * 64, 0)):
            with patch.object(engine, "profile") as profiler:
                with self.assertRaisesRegex(ValueError, "integrity mismatch"):
                    self.run_acquire()
                profiler.assert_not_called()
        self.assertFalse(engine.inspect_workspace(self.root)["accepted_events"])

    def test_git_workspace_rejected(self):
        self.root.mkdir()
        (self.root / ".git").mkdir()
        with patch.object(engine, "_chunks") as source:
            with self.assertRaisesRegex(ValueError, "Git working tree"):
                engine.acquire(self.root / "nested", authorized=True,
                               authorization_reference="test")
            source.assert_not_called()

    def test_profile_corruption(self):
        m = self.run_acquire()
        p = self.root / m["profile_report_reference"]
        p.write_text(p.read_text() + " ", encoding="utf-8")
        self.assertFalse(engine.inspect_workspace(self.root)["accepted_events"])

    def test_missing_manifest_field(self):
        import json
        m = self.run_acquire()
        p = self.root / "events" / m["event_id"] / "manifest.json"
        del m["authorization_reference"]
        p.write_text(json.dumps(m), encoding="utf-8")
        self.assertFalse(engine.inspect_workspace(self.root)["accepted_events"])

    def test_invalid_profiler_digest(self):
        import json
        m = self.run_acquire()
        p = self.root / "events" / m["event_id"] / "manifest.json"
        m["profiler_version"] = "z" * 64
        p.write_text(json.dumps(m), encoding="utf-8")
        self.assertFalse(engine.inspect_workspace(self.root)["accepted_events"])

    def test_oversized_manifest(self):
        m = self.run_acquire()
        p = self.root / "events" / m["event_id"] / "manifest.json"
        with p.open("ab") as stream:
            stream.write(b" " * (64 * 1024))
        self.assertFalse(engine.inspect_workspace(self.root)["accepted_events"])

    def test_json_limit_before_parse(self):
        self.root.mkdir()
        p = self.root / "oversized.json"
        p.write_bytes(b" " * 17)
        with patch.object(engine.json, "loads") as parser:
            with self.assertRaisesRegex(ValueError, "JSON byte limit"):
                engine._read_json(p, 16)
            parser.assert_not_called()

    def test_unknown_source(self):
        with patch.object(engine, "_chunks") as source:
            with self.assertRaises(ValueError):
                self.run_acquire(variant="https://invalid.example")
            source.assert_not_called()


if __name__ == "__main__":
    unittest.main()

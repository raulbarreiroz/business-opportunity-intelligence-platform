import contextlib
import io
import sys
import unittest
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import audit_publication

class AuditTests(unittest.TestCase):
    def run_audit(self, shallow=b"false"):
        secret = b"ghp_" + b"A" * 36
        def git(*args):
            return {
                ("for-each-ref", "--format=%(refname) %(objectname)"): b"refs/heads/test abc",
                ("rev-list", "--objects", "--all"): b"abc file",
                ("ls-tree", "-r", "-l", "HEAD"): b"file",
                ("cat-file", "-t", "abc"): b"blob",
                ("cat-file", "-s", "abc"): str(len(secret)).encode(),
                ("cat-file", "blob", "abc"): secret,
                ("rev-parse", "--is-shallow-repository"): shallow,
                ("rev-parse", "HEAD"): b"abc",
            }[args]
        out = io.StringIO()
        with patch.object(audit_publication, "git", side_effect=git), contextlib.redirect_stdout(out):
            report = audit_publication.main()
        self.assertNotIn(secret.decode(), out.getvalue())
        return report

    def test_redaction(self):
        report = self.run_audit()
        self.assertEqual(report["findings"], [{"object":"abc","category":"github_token"}])
        self.assertEqual(report["scanned_blobs"], 1)

    def test_shallow_rejected(self):
        with self.assertRaises(RuntimeError):
            self.run_audit(b"true")

import tempfile
import unittest
from pathlib import Path
from validate_governance import validate

class GovernanceTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.write("scripts/governance-required.txt", "README.md\n")
        self.write("README.md", "# Example")
        self.write(".agents/skills/example/SKILL.md", "---\nname: example\ndescription: Example\n---\nBody")
    def write(self, name, text):
        p = self.root / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")
    def test_valid(self):
        self.assertEqual(validate(self.root), [])
    def test_missing(self):
        (self.root / "README.md").unlink()
        self.assertTrue(validate(self.root))
    def test_empty(self):
        self.write("README.md", " ")
        self.assertTrue(validate(self.root))
    def test_new_skill(self):
        self.write(".agents/skills/new/SKILL.md", "---\nname: new\ndescription: New\n---")
        self.assertEqual(validate(self.root), [])
    def test_bad_skill(self):
        self.write(".agents/skills/new/SKILL.md", "---\nname: wrong\ndescription: New\n---")
        self.assertTrue(validate(self.root))
    def test_missing_skill(self):
        (self.root / ".agents/skills/new").mkdir()
        self.assertTrue(validate(self.root))
    def test_link(self):
        self.write("templates/example.md", "[bad](missing.md)")
        self.assertTrue(validate(self.root))
    def test_external_link(self):
        self.write("README.md", "[external](https://example.com)")
        self.assertEqual(validate(self.root), [])
    def test_metadata(self):
        self.write("docs/example.md", "---\nid: BOIP-DOC-001\n---")
        self.assertTrue(validate(self.root))
    def test_duplicate_id(self):
        content = "---\nid: BOIP-DOC-001\ntitle: Example\nversion: 1.0.0\nstatus: proposed\ntype: guide\nowner: maintainer\n---"
        self.write("docs/a.md", content)
        self.assertEqual(validate(self.root), [])
        self.write("docs/b.md", content)
        self.assertTrue(validate(self.root))
    def test_escape(self):
        self.write("README.md", "[outside](../outside)")
        self.assertTrue(validate(self.root))

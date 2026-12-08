import unittest
from validate_naming import validate

class NamingTests(unittest.TestCase):
    def setUp(self):
        self.pr = {"title": "docs(governance): define rules", "head": {"ref": "docs/BOIP-GOV-003-naming"}, "body": "Task ID: BOIP-GOV-003"}
        self.commits = [("abc", "parent", "docs(governance): define rules")]
    def test_valid(self):
        self.assertEqual(validate(self.pr, self.commits), [])
    def test_title(self):
        self.pr["title"] = "invalid"
        self.assertTrue(validate(self.pr, self.commits))
    def test_branch(self):
        self.pr["head"]["ref"] = "docs/random"
        self.assertTrue(validate(self.pr, self.commits))
    def test_type_mismatch(self):
        self.pr["title"] = "fix(governance): define rules"
        self.assertTrue(validate(self.pr, self.commits))
    def test_task_mismatch(self):
        self.pr["body"] = "Task ID: BOIP-GOV-004"
        self.assertTrue(validate(self.pr, self.commits))
    def test_commit(self):
        self.assertTrue(validate(self.pr, [("abc", "parent", "bad")]))
    def test_merge_exemption(self):
        self.assertEqual(validate(self.pr, [("abc", "a b", "Merge branch")]), [])

if __name__ == "__main__":
    unittest.main()

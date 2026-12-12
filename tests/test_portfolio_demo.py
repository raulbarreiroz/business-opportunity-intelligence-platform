import sys
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
from portfolio_demo import demo

class PortfolioDemoTests(unittest.TestCase):
    def test_reproducible(self):
        a=demo()
        self.assertEqual(a,demo())
        self.assertTrue(a["replay_same_digest"])
        self.assertEqual(a["source_kind"],"synthetic")
        self.assertEqual(len(a["baseline"]["rows"]),18)
        self.assertEqual(len(a["revision"]["rows"]),18)
        self.assertNotEqual(a["baseline"]["snapshot_sha256"],a["revision"]["snapshot_sha256"])

        self.assertEqual(a["metrics"]["revenue_cents"],34400)
        self.assertEqual(a["revision_metrics"]["revenue_cents"],35000)
        self.assertEqual(a["metrics"]["growth"]["cagr"],"0.070825226947")
        self.assertEqual(a["metrics"]["snapshot_sha256"],a["baseline"]["snapshot_sha256"])

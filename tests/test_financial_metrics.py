import sys
import tempfile
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
from financial_synthetic import persist, database
from financial_metrics import calculate, ratio

class MetricTests(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root=Path(tmp.name)
    def load(self,variant="baseline"):
        return persist(self.root,authorized=True,variant=variant)
    def run_metric(self,digest,year=2023,sector="SYN-A",start_year=None):
        return calculate(self.root,digest,year,sector,authorized=True,start_year=start_year)
    def test_baseline(self):
        x=self.run_metric(self.load())
        self.assertEqual(x["company_count"],5)
        self.assertEqual(x["revenue_cents"],30000)
        self.assertEqual(x["hhi"],ratio(11,45))
        self.assertEqual(x["cr4"],ratio(14,15))
        a=x["companies"][0]
        for k,n,d in [("roa",1,20),("roe",1,10),("net_margin",1,10),("debt_ratio",1,2),("revenue_cents_per_employee",1000,1),("share",1,3)]:
            self.assertEqual(a[k],{"numerator":n,"denominator":d})
    def test_growth(self):
        d=self.load()
        x=self.run_metric(d,2024,start_year=2023)["growth"]
        self.assertEqual(x["annual_growth"],{"numerator":1,"denominator":15})
        self.assertEqual(x["matched_count"],5)
        y=self.run_metric(d,2025,start_year=2023)["growth"]
        self.assertIsNone(y["annual_growth"])
        self.assertEqual(y["cagr"],"0.070825226947")
    def test_edges(self):
        d=self.load("edge")
        x=self.run_metric(d)
        self.assertEqual(x["coverage"],{"observed":4,"expected":5,"status":"PARTIAL"})
        self.assertIsNone(x["hhi"])
        self.assertIsNone(x["cr4"])
        self.assertIsNone(x["companies"][1]["roe"])
        self.assertIsNone(x["companies"][1]["revenue_cents_per_employee"])
        y=self.run_metric(d,2025,start_year=2023)["growth"]
        self.assertEqual(y["matched_count"],4)
        self.assertEqual(y["status"],"PARTIAL")
        z=self.run_metric(d,2025,"SYN-B")
        self.assertEqual(z["coverage"]["status"],"EMPTY")
        self.assertIsNone(z["revenue_cents"])
    def test_revision_and_readonly(self):
        a=self.load()
        b=self.load("revision")
        before=database(self.root).read_bytes()
        self.assertEqual(self.run_metric(a,2025)["revenue_cents"],34400)
        self.assertEqual(self.run_metric(b,2025)["revenue_cents"],35000)
        self.assertEqual(database(self.root).read_bytes(),before)
    def test_selection(self):
        d=self.load()
        with self.assertRaises(ValueError):
            calculate(self.root,d,2023,"SYN-A")
        with self.assertRaises(ValueError):
            self.run_metric(d,2023,start_year=2023)
        with self.assertRaises(ValueError):
            self.run_metric(d,sector="UNKNOWN")
    def test_single_company(self):
        x=self.run_metric(self.load(),sector="SYN-B")
        self.assertEqual(x["hhi"],{"numerator":1,"denominator":1})
        self.assertEqual(x["cr4"],x["hhi"])

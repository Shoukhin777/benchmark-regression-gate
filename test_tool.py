# Created and owned by Shoukhin.
import unittest
from tool import compare
class Tests(unittest.TestCase):
    def test_higher_pass(self):
        r=compare([100]*5,[95]*5,"higher",5)
        self.assertTrue(r["passed"])
        self.assertAlmostEqual(r["regression_percent"],5)
    def test_higher_fail(self):
        self.assertFalse(compare([100]*5,[90]*5,"higher",5)["passed"])
    def test_lower_fail(self):
        self.assertFalse(compare([100]*5,[106]*5,"lower",5)["passed"])
    def test_improvement(self):
        self.assertLess(compare([100]*5,[80]*5,"lower",0)["regression_percent"],0)
    def test_median_robustness(self):
        r=compare([1,1,1,1,100000],[1,1,1,1,2],"higher",0)
        self.assertTrue(r["passed"])
        self.assertEqual(r["baseline_median"],1)
    def test_large_even_samples(self):
        r=compare([1e308,1e308],[1e308,1e308],"higher",0,2)
        self.assertEqual(r["baseline_median"],1e308)
        self.assertTrue(r["passed"])
    def test_invalid(self):
        for b,c,d,t,m in [([1],[1],"higher",5,2),([True]*5,[1]*5,"higher",5,5),([0]*5,[1]*5,"higher",5,5),([float("inf")]*5,[1]*5,"higher",5,5),([1]*5,[1]*5,"other",5,5),([1]*5,[1]*5,"higher",-1,5),([1]*5,[1]*5,"higher",5,True)]:
            with self.assertRaises(ValueError): compare(b,c,d,t,m)

# Created and owned by Shoukhin.
import unittest
from tool import compare

class Tests(unittest.TestCase):
    def test_medians(self):
        r=compare({"idle":[10,12,11,10],"download":[25,28,30,21],"minimum_successes":4})
        self.assertEqual(r["idle"]["median_ms"],10.5)
        self.assertEqual(r["loaded"]["download"]["median_excess_ms"],16)
        self.assertTrue(r["all_phases_comparable"])
    def test_nearest_rank(self):
        r=compare({"idle":list(range(1,21)),"upload":list(range(11,31))})
        self.assertEqual(r["idle"]["p95_ms"],19)
        self.assertEqual(r["loaded"]["upload"]["p95_excess_ms"],10)
    def test_loss(self):
        r=compare({"idle":[10,None],"upload":[20,None,None],"minimum_successes":1})
        self.assertEqual(r["idle"]["loss_percent"],50)
        self.assertEqual(r["loaded"]["upload"]["loss_count"],2)
    def test_insufficient(self):
        r=compare({"idle":[1,2],"download":[10],"minimum_successes":2})
        self.assertFalse(r["all_phases_comparable"])
        self.assertIsNone(r["loaded"]["download"]["median_excess_ms"])
    def test_all_loss(self):
        r=compare({"idle":[None,None],"upload":[10],"minimum_successes":1})
        self.assertIsNone(r["idle"]["median_ms"])
        self.assertIsNone(r["loaded"]["upload"]["p95_excess_ms"])
    def test_empty(self):
        r=compare({"idle":[],"download":[]})
        self.assertIsNone(r["idle"]["loss_percent"])
        self.assertFalse(r["all_phases_comparable"])
    def test_negative_excess(self):
        r=compare({"idle":[20],"upload":[10],"minimum_successes":1})
        self.assertEqual(r["loaded"]["upload"]["median_excess_ms"],-10)
    def test_both_phases(self):
        r=compare({"idle":[1],"download":[2],"upload":[3],"minimum_successes":1})
        self.assertEqual(set(r["loaded"]),{"download","upload"})
        self.assertTrue(r["all_phases_comparable"])
    def test_invalid(self):
        for sample in ([True],[-1],[float("nan")],[float("inf")],["1"],[10**13],None):
            with self.assertRaises(ValueError):compare({"idle":sample,"upload":[1]})
        for obj in (None,{"idle":[1]},{"idle":[1],"upload":[1],"minimum_successes":0}):
            with self.assertRaises(ValueError):compare(obj)

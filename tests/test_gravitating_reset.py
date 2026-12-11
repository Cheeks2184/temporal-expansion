"""Check all archived matched launches without an external evolution solver."""
import csv
from pathlib import Path
import unittest


class ResetTest(unittest.TestCase):
    def test_registered_hierarchy(self):
        path = Path(__file__).resolve().parents[1]/"data/gravitating-reset-replay.csv"
        with path.open() as stream:
            rows = [{k:float(v) for k,v in r.items()} for r in csv.DictReader(stream)]
        self.assertEqual(len(rows),24)
        for f in (0,.41,1):
            for u in (.5,.125,1/32,1/128):
                pair = [r for r in rows if r["f"]==f and r["u"]==u]
                self.assertEqual([(r["ell"],r["start"]) for r in pair],[(8,1e-5),(16,1e-6)])
                for r in pair:
                    self.assertTrue(.043 < r["clock"] < .117)
                    self.assertLess(abs(r["weyl"]),.117)
                    self.assertTrue(-.505 < r["entropy"] < -.31)
                    for key in ("growing_error","reset_error"):
                        self.assertTrue(0 <= r[key] < 1e-7)
                for key in ("entropy","clock","weyl"):
                    self.assertLess(abs(pair[0][key]-pair[1][key]),1e-5)

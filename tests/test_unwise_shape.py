"""Offline checks on the blinded template gates, without a survey checkout."""
import csv
from pathlib import Path
import unittest


def rows(name):
    with (Path(__file__).resolve().parents[1]/"data"/("unwise-"+name+".csv")).open() as source:
        return list(csv.DictReader(source))


class ShapeTest(unittest.TestCase):
    def test_distinct_prefixes(self):
        grid = rows("asymmetric-cuts")
        self.assertEqual(len(grid), 98)
        passing = set()
        for b in range(1,8):
            for g in range(1,8):
                pair = [r for r in grid if int(r["blue"])==b and int(r["green"])==g]
                self.assertEqual({r["model"] for r in pair}, {"takahashi","mead2020"})
                dimension = b+g-min(2,b)-min(2,g)
                for r in pair:
                    self.assertEqual(int(r["orthogonal"]), dimension)
                    if b == g:
                        old, = [s for s in rows("linear-cuts") if int(s["n"])==b and s["model"]==r["model"]]
                        for key in ("central","worst","off_grid"):
                            self.assertAlmostEqual(float(r[key]),float(old[key]),delta=1e-7)
                if dimension and all(max(float(r["central"]),float(r["off_grid"])) <= .5 for r in pair):
                    passing.add((b,g))
                    self.assertTrue(any(float(r["worst"])>.5 for r in pair))
        self.assertEqual(passing, {(1,3),(1,4),(2,3),(2,4)})

    def test_shape_enclosure(self):
        grid = rows("shape-only")
        self.assertEqual(len(grid),10)
        passing = []
        for r in grid:
            self.assertLess(float(r["leakage"]),1e-10)
            self.assertEqual(int(r["dimension"]),int(r["n"])-2)
            bound = max(float(r["takahashi"]),float(r["mead2020"]))+float(r["off_grid"])
            self.assertAlmostEqual(float(r["bound"]),bound)
            if bound <= .5:
                passing.append((r["sample"],int(r["n"])))
        self.assertEqual(passing,[("green",3),("green",4)])

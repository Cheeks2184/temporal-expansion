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

    def test_reciprocal_control_and_known_amplitudes(self):
        grid = rows("shape-leverage")
        camb = [float(r["total"]) for r in rows("nonlinear-bands")
                if r["sample"]=="green" and r["model"]=="linear"]
        self.assertEqual(len(grid),8)
        for model in ("vacuum","lapse"):
            for n in (3,4):
                pair = [r for r in grid if r["reference"]==model and int(r["n"])==n]
                self.assertEqual([r["fine"] for r in pair],["0","1"])
                for key in ("central","maximum"):
                    self.assertAlmostEqual(float(pair[0][key]),float(pair[1][key]),delta=.01)
                    self.assertLess(float(pair[1][key]),.5)
                for i in range(2*n):
                    key = f"band{i//2+1}_"+("density","magnification")[i%2]
                    self.assertLess(abs(float(pair[0][key])/float(pair[1][key])-1),.002)
                    if model=="vacuum":
                        for r in pair:
                            self.assertLess(abs(float(r[key])/camb[i]-1),.01)
        for n in (3,4):
            a,b = [r for r in rows("perfect-calibration") if int(r["n"])==n]
            for key in ("central","maximum","vertex1","vertex2","vertex3","vertex4"):
                self.assertAlmostEqual(float(a[key]),float(b[key]),delta=.01)
            self.assertEqual(float(b["maximum"]),max(float(b[f"vertex{i}"]) for i in range(1,5)))
            self.assertEqual(float(b["maximum"])>.5,n==4)
            self.assertLess(float(b["central"]),.5)

"""Offline checks of the rational uniform restart bound and its ledger inputs."""
import csv
from fractions import Fraction
from pathlib import Path
import unittest

from experiments.thermal_restart_margin import remainder


class RestartTest(unittest.TestCase):
    def test_certificate_and_margins(self):
        bound = remainder()
        self.assertGreater(bound, 0)
        self.assertLess(bound, Fraction(14, 10**6))
        root = Path(__file__).resolve().parents[1]/"data"
        with (root/"thermal-cold-seed.csv").open() as stream:
            endpoints = {(r["model"],r["mu"]):Fraction(r["response"])
                         for r in csv.DictReader(stream) if r["panels"] == "256"}
        self.assertEqual(len(endpoints), 6)
        with (root/"thermal-uniform-memory.csv").open() as stream:
            rows = list(csv.DictReader(stream))
        self.assertEqual(set(endpoints), {(r["model"],r["mu"]) for r in rows})
        for r in rows:
            self.assertLessEqual(Fraction(r["phase_bound"]), Fraction(91,100))
            self.assertLessEqual(Fraction(r["seed_bound"]), Fraction(189,100))
            margin = abs(abs(endpoints[r["model"],r["mu"]])-Fraction(1,4000))
            self.assertGreater(margin, bound+Fraction(9,10**6))

    def test_mass_projection_refinements(self):
        root = Path(__file__).resolve().parents[1]/"data"
        with (root/"neutral-pair-continuum.csv").open() as stream:
            rows = list(csv.DictReader(stream))
        self.assertEqual(len(rows), 9)
        for r in rows:
            error = max(abs(float(r["elastic"])/float(r["reduced"])),
                        float(r["relative_difference"]))
            self.assertEqual(error < 1e-7, int(r["order"]) > 10)
            self.assertGreater(float(r["reduced"]), 0)

    def test_frozen_collision_controls(self):
        root = Path(__file__).resolve().parents[1]/"data"
        def table(name):
            with (root/(name+".csv")).open() as stream:
                return [dict((k, float(v)) for k, v in row.items())
                        for row in csv.DictReader(stream)]
        number = table("electron-pair-continuum")
        norm = table("weak-launch-norm")
        self.assertEqual((len(number), len(norm)), (9, 4))
        for row in norm:
            self.assertAlmostEqual(row["norm_rate"], sum(row[k] for k in
                                   ("neutral", "annihilation", "scattering")), places=9)
            self.assertAlmostEqual(row["squared_rate"], 2*row["norm_rate"])
        rows = table("frozen-weak-galerkin")
        steps = (0., .001, .01, .05, .1)
        grid = {(r["order"], r["size"], r["time"]):r for r in rows}
        self.assertEqual((len(rows), len(grid)), (30, 30))
        for order in (16, 24):
            for size in (4, 8, 12):
                last = 2.
                for step in steps:
                    r = grid[order, size, step]
                    self.assertLess(r["defect"], 1e-5)
                    self.assertLess(r["largest"], 1e-7)
                    self.assertLess(abs(r["elastic"]), 1e-6)
                    self.assertAlmostEqual(r["number_rate"], number[-1]["rate"], delta=1e-5)
                    self.assertAlmostEqual(r["norm_rate"], norm[-1]["norm_rate"], delta=1e-5)
                    self.assertTrue(0 < r["norm"] < last)
                    last = r["norm"]
                    if step == 0:
                        self.assertAlmostEqual(r["number"], 1)
                        self.assertAlmostEqual(last, 1)
                    else:
                        self.assertEqual(r["number"] > 1, step == .001)
                    if size >= 8:
                        for key in ("number", "norm"):
                            self.assertAlmostEqual(r[key], grid[24,12,step][key], delta=.001)

    def test_single_insertion(self):
        with (Path(__file__).resolve().parents[1]/"data/weak-vacuum-average.csv").open() as stream:
            rows = list(csv.DictReader(stream))
        self.assertEqual({(r["order"],r["size"]) for r in rows},
                         {(o,n) for o in ("16","24") for n in ("8","12")})
        w = (.69*.9776, .31*.9776, .0224)
        v = (w[1]-w[2], w[2]-w[0], w[0]-w[1])
        projection = 2*sum(x*x*y for x,y in zip(w,v))/v[2]
        for r in rows:
            self.assertAlmostEqual(float(r["mass"]), .110177637, delta=1e-5)
            self.assertLess(abs(float(r["zero"])), 1e-12)
            self.assertAlmostEqual(float(r["fast"]), projection*float(r["difference"]))
            self.assertAlmostEqual(float(r["fast"]), .0400152, delta=1e-6)
            self.assertAlmostEqual(float(r["error100"]), 10*float(r["error1000"]))
            self.assertGreater(float(r["error1000"]), .1*abs(float(r["fast"])))

    def test_phase_refinement_keeps_the_coarse_failure(self):
        def load(name):
            with (Path(__file__).resolve().parents[1]/"data"/name).open() as source:
                return {(int(r["order"]),int(r["size"]),int(r["phase"])):r
                        for r in csv.DictReader(source)}
        coarse = load("weak-inverse-phase.csv")
        fine = load("weak-phase-refinement.csv")
        self.assertEqual((len(coarse),len(fine)),(8,12))
        self.assertGreater(abs(float(coarse[24,8,100]["correction"])-
                               float(coarse[24,12,100]["correction"])),1e-4)
        for phase in (100,1000):
            values = []
            for order in (24,32):
                for size in (12,16,20):
                    r = fine[order,size,phase]
                    value = float(r["correction"])
                    values.append(value)
                    self.assertLess(float(r["reconstruction"]),1e-7)
                    self.assertAlmostEqual(float(r["fast"]),.0400152,delta=1e-6)
                    self.assertAlmostEqual(value,float(r["alternate"]),delta=1e-7)
                    self.assertLess(abs(value/float(r["fast"])),.1)
                    if phase==1000:
                        self.assertGreater(abs(float(r["sampled"])/float(r["fast"])),.1)
            self.assertLess(max(values)-min(values),1e-4)
            self.assertAlmostEqual(values[0], .00333035756 if phase==100 else 0., delta=1e-7)

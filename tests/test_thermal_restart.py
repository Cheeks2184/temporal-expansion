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

"""Short offline checks for the clock window and the paired PP decision."""
import contextlib
import csv
from fractions import Fraction
import io
from pathlib import Path
import unittest

from experiments.clock_planck_paired import paired
from experiments.clock_quartet_band import classify, corner


class PreparationTest(unittest.TestCase):
    def test_opposite_concentration_decisions(self):
        lo, hi = Fraction(11083,4096), Fraction(5543,2048)
        self.assertEqual((classify(lo),classify(hi)),(-1,1))
        for n in (64,None):
            self.assertTrue(13.825 < corner(hi,n) < corner(lo,n) < 14.049)

    def test_paired_power_and_absolute_scores(self):
        path = Path(__file__).resolve().parents[1]/'data/clock-planck-pp.csv'
        with path.open() as stream:
            values = {r[0]:tuple(map(float,r[2:])) for r in csv.reader(stream)
                      if r[1]=='refined'}
        for model,expected in [('induced',10.036609),('vacuum',9.283485)]:
            self.assertEqual(len(values[model]),9)
            self.assertAlmostEqual(sum(x*x for x in values[model]),expected,places=6)
        with contextlib.redirect_stdout(io.StringIO()):
            stats,decisions = paired(values['induced'],values['vacuum'])
        self.assertAlmostEqual(stats[1],.983057,places=6)
        self.assertEqual(decisions,((False,False),)*3)

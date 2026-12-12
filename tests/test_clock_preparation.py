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

    def test_calibration_witnesses(self):
        try:
            import numpy as np
            import scipy
        except ImportError:
            self.skipTest("Calibration replay requires NumPy and SciPy")
        from experiments.clock_planck_information import bounds
        from experiments.clock_planck_invariant import grid, project

        values = grid()
        for full, size in [(False,7),(True,5)]:
            out, _ = project(values,full)
            self.assertEqual(out.shape,(2,2,3,size))
            self.assertLess(np.linalg.norm(out-out[:,:,1:2],axis=-1).max(),.000204)
            raw = values[:,0,1]-values[:,1,1]
            kept = out[:,0,1]-out[:,1,1]
            self.assertLess(((kept**2).sum(1)/(raw**2).sum(1)).max(),.000401)
        for block, fraction, cost in zip(values,(.026181,.026203),(.517363,.517271)):
            with contextlib.redirect_stdout(io.StringIO()):
                active, maximum, minimum = bounds(block)
            self.assertEqual(active,3)
            self.assertAlmostEqual(maximum,fraction,places=6)
            self.assertAlmostEqual(minimum,cost,places=6)

    def test_external_and_marginal_calibration(self):
        try:
            import numpy as np
            import scipy
        except ImportError:
            self.skipTest("Mixture replay requires NumPy and SciPy")
        from experiments.clock_planck_external import threshold
        from experiments.clock_planck_mixture import calibration, grid, replay

        for block, primary in zip(grid(),calibration()):
            active, sigma, costs, separation, power = threshold(block)
            self.assertEqual(active,3)
            self.assertTrue(.013527 < sigma < .013530 and power < .638)
            for prior in ([1,4,1],[1,1,1]):
                weights, loss = replay(block,primary,prior)
                np.testing.assert_allclose(weights.sum(axis=1),1)
                self.assertTrue(.23 < loss[0] < .31)
                self.assertTrue(.03 < loss[1] < .05)
                self.assertGreater(loss[2],.69)

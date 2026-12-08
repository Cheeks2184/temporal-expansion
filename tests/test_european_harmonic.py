import unittest

from experiments.european_harmonic import fit, load


class EuropeanHarmonicTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = load()

    def test_released_joint_fit(self):
        beta, cov, improvement, residual, degrees = fit(self.rows)
        self.assertEqual(degrees, 426)
        self.assertAlmostEqual(improvement, 0.98995027, places=7)
        self.assertAlmostEqual(residual, 489.3604, places=3)
        self.assertAlmostEqual(cov[0][1], 0.26547594, places=7)
        self.assertAlmostEqual(beta[1], 3.2452715, places=7)

    def test_signed_injection_with_offsets(self):
        rows = [(t, w, 113 + 2*w[0] - 7*w[1] + 3*w[2] + 14*w[5] + 8*(t[0]//86400))
                for t, w, _ in self.rows]
        beta, _, _, residual, _ = fit(rows, daily=True, trend=True)
        self.assertAlmostEqual(beta[0], 2)
        self.assertAlmostEqual(beta[1], -7)
        self.assertLess(residual, 1e-19)

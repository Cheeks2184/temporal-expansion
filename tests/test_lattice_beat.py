import unittest
from math import cos, hypot, sin, sqrt

from experiments.lattice_beat import beat_ratio, center_carrier


class LatticeBeatTests(unittest.TestCase):
    def test_rest_continuum_and_merger(self):
        self.assertEqual(beat_ratio(1, 2, 0, 0.1), 1)
        self.assertAlmostEqual(beat_ratio(1, 2, 0.6, 0), 0.8)
        with self.assertRaises(ValueError):
            beat_ratio(1, 2, 0.9, 0.2)

    def test_equal_velocity_preparation(self):
        # Pick a low-branch momentum first, then evaluate its actual group speed.
        tau, gap, phase = 0.2, 2, 0.1  # phase is k*ell
        omega = hypot(gap, 2 * sin(phase / 2) / tau)
        beta = 2 * sin(phase / 2) * cos(phase / 2) / (tau * omega)
        self.assertAlmostEqual(center_carrier(gap, beta, tau), omega - beta * phase / tau)

    def test_equal_rest_pairs_and_small_spacing_coefficient(self):
        beta, tau = 0.6, 0.003
        h = sqrt(1 - beta**2)
        lower = beat_ratio(1, 2, beta, tau)
        higher = beat_ratio(2, 3, beta, tau)
        self.assertLess(higher, lower)
        self.assertLess(lower, h)
        self.assertAlmostEqual((lower-higher) / tau**2, 12 * beta**4 / (24*h**3), places=5)

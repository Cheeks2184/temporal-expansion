import math
import unittest

from experiments.disformal import acceleration_ceiling_light_seconds, speed_ratio, stiff_kernel


class DisformalTiming(unittest.TestCase):
    def test_acceleration_threshold_and_signature(self):
        self.assertAlmostEqual(3 * speed_ratio(-2)**2, 1)
        self.assertLess(speed_ratio(-3), 1 / math.sqrt(3))
        self.assertGreater(speed_ratio(0.5), 1)
        with self.assertRaises(ValueError):
            speed_ratio(1)

    def test_kernel_against_exact_conformal_integrand(self):
        # For H_E/H_0=(1+z)^3 the derivative of (1-b)/H_E is (1+z)^3/2.
        split = 1e-8
        bins = 1000
        integral = 0
        for i in range(bins):
            u = 1 + (i + 0.5) / bins
            # Rationalized divided difference remains accurate at tiny split.
            integral += u**3 / (1 + math.sqrt(1 - split * u**6)) / bins
        self.assertAlmostEqual(integral, stiff_kernel(1, 1), delta=1e-6)
        self.assertAlmostEqual(stiff_kernel(1e-14, 1), 0.5e-14, delta=1e-27)

    def test_exact_arrival_order_ceiling(self):
        self.assertAlmostEqual(acceleration_ceiling_light_seconds(10), 13.660254, places=6)

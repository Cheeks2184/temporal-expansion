import unittest
from math import exp, log

from experiments.calibrated_circumference import affine_moments, matched_circumference


class CalibratedCircumferenceTests(unittest.TestCase):
    def test_matched_extrema(self):
        for sound_squared, expected in [(0, 0.69616806638), (1, 0.70296169016)]:
            fraction, length = matched_circumference(2, sound_squared)
            self.assertAlmostEqual(length, expected, places=9)
            # Refine the grid independently of the duration root.
            duration, refined = affine_moments(log(2), sound_squared, fraction, panels=512)
            self.assertAlmostEqual(duration, 1, places=9)
            self.assertAlmostEqual(refined, length, places=9)

    def test_short_return_scaling(self):
        zlog = 0.015
        for sound_squared in (0, 1):
            _, length = matched_circumference(exp(zlog), sound_squared)
            ratio = (length - zlog) * 72 / ((1 + 3 * sound_squared) * zlog**4)
            self.assertAlmostEqual(ratio, 1, delta=0.02)

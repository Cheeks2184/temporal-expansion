import unittest
from math import sqrt

from experiments.shear_chart import mixed_coefficient_shift


class ShearChartTests(unittest.TestCase):
    def test_oblique_coefficient_and_degree_zero(self):
        shear = (0.02, -0.01, -0.01)
        for w in (2/3, 5/6):
            a, d = 0.01, 3*w
            shift = mixed_coefficient_shift(a, w, shear, (1,2,3))
            expected = -(0.02-0.04-0.09)*sqrt(6)/(14*d)
            self.assertAlmostEqual(shift/a**d, expected, places=6)
            self.assertAlmostEqual(shift, mixed_coefficient_shift(a,w,shear,(-2,-4,-6)))
        self.assertEqual(mixed_coefficient_shift(a,w,(0,0,0),(1,2,3)), 0)

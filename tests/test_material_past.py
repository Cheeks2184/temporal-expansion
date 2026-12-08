import unittest
from math import sqrt

from experiments.material_past import axis_curvature


class MaterialPastTests(unittest.TestCase):
    def test_isotropic_zero_charge(self):
        a = 0.3
        hubble, ricci = axis_curvature(a, 1/3, (0, 0, 0))
        self.assertAlmostEqual(6*hubble**2, 1+a**8)
        self.assertAlmostEqual(ricci, -8*a**8/6)

    def test_radiation_tidal_coefficient(self):
        a = 1e-5
        shear = (0.01, -0.01, 0)
        for axis in (0, 1):
            _, ricci = axis_curvature(a, 1/3, shear, axis)
            self.assertAlmostEqual(ricci/a, 4*shear[axis]/sqrt(6), places=7)

"""Checks of the dimensionless annular readout, without observational inputs."""
from fractions import Fraction as F
import unittest

from experiments.annular_ricci import CALIBRATIONS, coefficients


class AnnularTest(unittest.TestCase):
    def test_rolled_and_vacuum(self):
        for name, expected in (("shared", .24414973293), ("split", .13235291028)):
            vacuum, rolling = CALIBRATIONS[name]
            self.assertEqual(coefficients(*vacuum)[1:], (0,0))
            density, pressure, ratio = coefficients(*rolling)
            self.assertAlmostEqual(float(ratio), expected, places=10)
            self.assertEqual(pressure, density*ratio)
            self.assertEqual(density, 1-(1-F(str(rolling[0])))*F(str(rolling[1])))

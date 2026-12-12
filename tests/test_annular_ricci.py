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

    def test_equal_density_and_radiation(self):
        for name, expected in (("shared", .976599), ("split", .529412)):
            density, pressure, ratio = coefficients(*CALIBRATIONS[name][1])
            for ordinary in (F(0), F(1,7)):
                time_slope = (ordinary/3-3*pressure)/(density+ordinary)
                matched = pressure+ordinary/3-time_slope*(density+ordinary)
                self.assertEqual(matched,4*pressure)
            self.assertAlmostEqual(float(4*ratio),expected,places=6)
        for f in (F(1,10), F(1,2), F(9,10)):
            extra = F(3,5)*f
            ratio = ((1-f)/3)*extra/(1+extra)
            self.assertEqual(1/ratio,5/f+8/(1-f))
            self.assertTrue(0 < ratio < F(39,1000))

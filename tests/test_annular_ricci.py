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

    def test_canonical_limit(self):
        from experiments.annular_canonical import match, kinetic
        for _, point in CALIBRATIONS.values():
            dust, limit = match(*point)
            density, pressure, _ = coefficients(*point)
            self.assertAlmostEqual(dust+kinetic(1,*point), float(density))
            self.assertAlmostEqual(kinetic(1,*point), float(pressure))
            self.assertAlmostEqual(kinetic(limit,*point), 0.)
            self.assertLess(kinetic(.5,*point), 0.)
            self.assertGreater(kinetic(limit+.001,*point), 0.)
            self.assertLess(kinetic(limit-.001,*point), 0.)

    def test_canonical_extreme_inputs(self):
        from experiments.annular_canonical import match, kinetic
        self.assertAlmostEqual(match(.3, 1e-19)[1], (.6)**(1/6))
        self.assertLess(kinetic(.001, .3, 1-1e-12), 0.)

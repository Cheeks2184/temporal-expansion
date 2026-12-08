import unittest
from math import sqrt

from experiments.fluid_cones import compressed_state, fluid_point


class FluidConesTests(unittest.TestCase):
    def test_uncoupled_and_dust(self):
        point = fluid_point(0, 1, 2, 0.5, 0.25)
        self.assertEqual(point.speeds, (1, 1, 1, 0.5))
        self.assertAlmostEqual(point.deceleration, 1.1)
        for s in (0.2, 0.75, 0.9):
            # Rolling zero-charge dust has Einstein density one in k=1 units.
            point = fluid_point(-1, sqrt(1 / s - 1), 1 / sqrt(s), 0, 0)
            self.assertAlmostEqual(point.kinetic, 1 - s)
            self.assertAlmostEqual(point.deceleration, -1 - 3 * s / (1 + s))

    def test_pressure_gradient_instability(self):
        with self.assertRaises(ValueError):
            fluid_point(1, 0.5, 2, 1, 1)

    def test_compressed_limit(self):
        self.assertAlmostEqual(compressed_state(0).deceleration, 0)
        d = 1e-6
        point = compressed_state(d)
        tensor, light, scalar, sound = point.speeds
        self.assertLess(tensor, sound)
        self.assertLess(sound, light)
        self.assertLess(light, scalar)
        self.assertAlmostEqual(point.deceleration / d, -8 / 15, delta=0.0001)
        self.assertGreater(scalar / tensor, 2 / sqrt(3))

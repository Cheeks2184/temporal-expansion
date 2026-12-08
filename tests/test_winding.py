from math import exp, pi
import unittest

from experiments.winding_clocks import perturbed


class WindingSignals(unittest.TestCase):
    def test_coasting_echo_with_distinct_tidal_acceleration(self):
        for y, expected in ((0, 1/11), (pi, -1/9)):
            first = perturbed(exp(y))
            self.assertAlmostEqual(first["t2_acceleration"], expected)
            for n in (1, 2, 3):
                last = perturbed(exp(y+2*pi*n))
                self.assertAlmostEqual(last["conformal_distance"]-first["conformal_distance"], 2*pi*n)
                self.assertAlmostEqual(last["scale"]/(first["scale"]*exp(2*pi*n)), 1)
        for i in range(90):
            state = perturbed(exp(i/16))
            self.assertTrue(0 < -state["t2_Hdot"] < 3*state["tH"]**2)

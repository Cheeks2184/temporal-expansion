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


class EchoStability(unittest.TestCase):
    def test_inverse_by_bisection_vs_bounds(self):
        from math import expm1, log, sqrt
        from experiments.winding_stability import bounds, state
        for n in (1, 7, 100):
            self.assertAlmostEqual(state(n, 0)[-1], 3/50)
            duration_bound, redshift_bound = bounds(n)
            for y in (-1.1, 0, 0.6):
                start, g, j, hdot, _ = state(n, y)
                self.assertTrue(0 < -hdot < 3*j*j)
                for length in (0.0001, 1, sqrt(2), 7):
                    # Invert the positive conformal primitive, independently of the bounds.
                    left, right = y, y+2*length
                    for _ in range(60):
                        end = (left + right)/2
                        if state(n, end)[0]-start < length:
                            left = end
                        else:
                            right = end
                    end = (left + right)/2
                    elapsed = log(expm1(end-y)/expm1(length))
                    redshift = end-y-length+log(g/state(n,end)[1])
                    self.assertLessEqual(abs(elapsed), duration_bound)
                    self.assertLessEqual(abs(redshift), redshift_bound)

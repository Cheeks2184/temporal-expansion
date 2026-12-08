from fractions import Fraction
import math
import unittest

from experiments.disformal_dust import rolling_zero_charge, sustained_ceiling_light_seconds


class GravitatingDust(unittest.TestCase):
    def test_angular_distance_bound_and_small_redshift(self):
        self.assertAlmostEqual(sustained_ceiling_light_seconds(0.0098, 10), 4108.36704, places=4)
        self.assertAlmostEqual(sustained_ceiling_light_seconds(1e-15, 1) * 1e-15, 4)
        with self.assertRaises(ValueError):
            sustained_ceiling_light_seconds(0, 10)

    def test_rolling_solution_against_constraints(self):
        # Units k=mu=M=1. Evaluate the charge and the independent Friedmann equation.
        for a in (0.4, 0.9, 0.999999):
            r = a**3
            u = math.sqrt(1/r**2 - 1)
            b = math.sqrt(1 + u*u)
            self.assertAlmostEqual(u * (a**3 - 1/b), 0)
            density = 1/(a**3 * b)
            self.assertAlmostEqual(r*r*(density + u*u/2)/3, (1+r*r)/6)
            kinetic, q_m = rolling_zero_charge(r)
            self.assertGreater(kinetic, 0)
            q_e = (density + 2*u*u) / (2*density + u*u)
            self.assertAlmostEqual(q_e + 3*(r*r-1)/kinetic, q_m, places=8)
            self.assertLess(q_m, 0)

    def test_acceleration_polynomial_against_dynamics(self):
        # Exact rational checks on both sides of the speed threshold and on the
        # coefficient transformation used to count roots. The proof is analytic.
        for p in map(Fraction, ("1/10", "1", "3", "7")):
            for x in map(Fraction, ("1/10", "1/2", "9/10")):
                den_e = 2 - x*x + p*x
                den_s = p + x**3
                q_e = (1 + x*x + 2*p*x) / den_e
                slope = 3*x*x*(p+x) / den_s
                numerator = (slope-q_e)*den_e*den_s
                t = x/(1-x)
                coefficients = [-p, -5*p-2*p*p, -5*p-8*p*p, 5*p+5-9*p*p,
                                8*p+10-2*p*p, (p+1)**2]
                self.assertEqual(numerator*(1+t)**5,
                                 sum(c*t**i for i, c in enumerate(coefficients)))

from math import expm1, log
import unittest

from experiments.return_interval import duration_envelope, feasible_interval, linearized_error


class ReturnInterval(unittest.TestCase):
    def test_constant_q_and_limit(self):
        z = log(2)
        for q in (-1.0, -0.3, 0, 1, 2):
            w = expm1((1+q)*z)/(1+q) if q != -1 else z
            self.assertAlmostEqual(duration_envelope(q,z,0)[0], w)
            for endpoint in feasible_interval(w,z,0):
                self.assertAlmostEqual(endpoint, q)
        with self.assertRaises(ValueError):
            feasible_interval(z/2,z,0.5)

    def test_response_when_ceiling_caps_a_ramp(self):
        q, z, slope = 1.9, log(2), 0.5
        w, dq, _ = duration_envelope(q, z, slope)
        step = 1e-5
        diff = duration_envelope(q+step,z,slope)[0]-duration_envelope(q-step,z,slope)[0]
        self.assertAlmostEqual(diff/(2*step), dq, places=7)
        self.assertAlmostEqual(feasible_interval(w,z,slope)[0], q)
        self.assertLess(linearized_error(q,z,slope,0.01,0.003,0.8),
                        linearized_error(q,z,slope,0.01,0.003,-0.8))

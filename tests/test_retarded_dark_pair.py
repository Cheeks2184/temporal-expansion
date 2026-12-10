import cmath
import math
import unittest

from experiments.retarded_dark_pair import quartet


class RetardedDarkPairTest(unittest.TestCase):
    def test_projection_against_time_domain_solution(self):
        duration = 7
        samples = 4096
        d = math.sqrt(2)
        total = 0j
        for i in range(samples):
            z = duration * (i + 0.5) / samples
            # Direct zero-data time-domain solution, including both static pairs.
            summed = (cmath.exp(-2j * z) - math.cos(d * z)
                      + 1j * d * math.sin(d * z)) / -2
            total += cmath.exp(2j * z) * summed + 2 * (1 - math.cos(z))
        self.assertLess(abs(total / samples - quartet(duration)), 1e-6)

    def test_many_cycle_estimate(self):
        for duration in (10, 30, 100, 1000):
            self.assertLess(abs(quartet(duration) - 1.5),
                            (4 + 3 / math.sqrt(2)) / duration)

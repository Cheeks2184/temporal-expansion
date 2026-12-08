from collections import defaultdict
import math
import unittest

from experiments.repeated_phase import DAY, SPEEDS, covariances, design, dot, inputs, retained_power


class RepeatedPhaseTest(unittest.TestCase):
    def test_exact_nuisance_cancellation_and_lunar_recovery(self):
        _, mask = inputs()
        times, counts, weights, inv, _ = design(mask)
        self.assertEqual(sum(n > 1 for n in counts), 65887)
        omega = math.radians(SPEEDS[0])/3600
        # Non-sinusoidal repeated disturbance and deliberately irregular daily jumps.
        y = [2*math.cos(omega*t)-7*math.sin(omega*t) + 8*((t%DAY)%197 < 20)
             + 12*(t//DAY)**2 for t in times]
        self.assertAlmostEqual(dot(weights[0], y), 2.)
        self.assertAlmostEqual(dot(weights[1], y), -7.)
        for h in weights:
            sums = defaultdict(float)
            for t, w in zip(times, h):
                sums[t%DAY] += w
            self.assertLess(max(map(abs, sums.values())), 1e-14)
        low, high = retained_power(times, inv)
        self.assertAlmostEqual(low, 0.15153771, places=7)
        self.assertAlmostEqual(high, 0.16209312, places=7)
        _, drift = covariances(times, weights, inv)
        self.assertAlmostEqual(drift[1][1], 13.68498388, places=6)

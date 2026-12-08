import math
import unittest

from experiments.yukawa import speed_derivative, split_transfer


class YukawaFlow(unittest.TestCase):
    def test_weak_coupling_and_independent_full_flow(self):
        self.assertEqual(split_transfer(0, 150), 1)
        self.assertEqual(split_transfer(0.01, 0), 1)
        # The independent full one-loop integration used initial splits ±1e−5.
        transfer = split_transfer(0.01, 16 * math.log(10))
        self.assertLess(0.48645115, transfer)
        self.assertLess(transfer, 0.48645188)

    def test_conservation_and_dissipation(self):
        x, b, k = [3, -2, 1], 4, [0.1, 0.4, 1.3]
        dx, db = speed_derivative(x, b, k)
        self.assertAlmostEqual(6 * sum(dx) + db, 0)
        self.assertAlmostEqual(6 * sum(v*d for v, d in zip(x, dx)) + b*db,
                               -6 * sum(r*(v-b)**2 for v, r in zip(x, k)))

    def test_two_equal_strength_species(self):
        self.assertEqual(speed_derivative([1, -1], 0, [1, 1]), ([-1, 1], 0))
        self.assertEqual(speed_derivative([1, 1], -12, [1, 1]), ([-13, -13], 156))

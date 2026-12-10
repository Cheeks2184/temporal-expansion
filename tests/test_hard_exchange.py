import unittest
from fractions import Fraction

from experiments.hard_exchange import direct_exchange, radiation_particular


class HardExchangeTest(unittest.TestCase):
    def test_crossed_channels_use_the_trace_subtraction(self):
        self.assertEqual(direct_exchange((2, -1, -1)), Fraction(9, 2))

    def test_sum_and_conjugated_difference_sources(self):
        k1, k2, k3 = (1, 0, 1), (-1, 0, 1), (0, 1, 1)
        self.assertEqual(radiation_particular(k1, k2, 1), Fraction(4, 5))
        self.assertEqual(radiation_particular(k1, k3, -1), 8)
        self.assertEqual(radiation_particular(k2, k3, -1), 8)
        with self.assertRaises(ValueError):
            radiation_particular(k1, k1, -1)

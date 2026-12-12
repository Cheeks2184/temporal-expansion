import unittest

from experiments.clock_offset_interactions import bounds


class OffsetInteractions(unittest.TestCase):
    def test_registered_diagnostics(self):
        result = bounds()
        self.assertGreater(result["radius_over_E"], 76)
        self.assertLess(result["potential_tail"], 2.33e-7)
        self.assertLess(result["mass_ratio"], .0291)
        self.assertLess(result["gradient_ratio"], 1.1e-43)
        self.assertTrue(3.623e-11 < result["minimum_a"] < 3.624e-11)

import json
import unittest

from experiments.boulder_ratios import DATA, log_change, projection


class BoulderRatiosTests(unittest.TestCase):
    def test_sub_float_shift_and_orientation(self):
        self.assertAlmostEqual(log_change("2", "2.000000000000000002"), 1)
        self.assertAlmostEqual(log_change("2.000000000000000002", "2"), -1)

    def test_null_weight_and_covariance(self):
        result = projection(json.loads(DATA.read_text()))
        self.assertAlmostEqual(-0.302 * result["weight"] + 0.25, 0)
        self.assertAlmostEqual(result["T"], -117.310094097, places=7)
        self.assertAlmostEqual(result["independent_sd"], 7.829473233, places=7)
        self.assertAlmostEqual(result["max_sd"], 9.643808651, places=7)

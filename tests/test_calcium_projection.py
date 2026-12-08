import json
import unittest

from experiments.calcium_projection import CALCIUM, SOURCE, compare, projected_error_range


class CalciumProjectionTests(unittest.TestCase):
    def test_extremal_correlation_geometry(self):
        self.assertEqual(projected_error_range([-4, 1, 1]), (2, 6))
        self.assertEqual(projected_error_range([3, -4, 5]), (0, 12))

    def test_selection_units_and_covariance(self):
        ion = json.loads(CALCIUM.read_text())
        row = ion["selected_row"]
        self.assertEqual(max(map(abs, ion["table_1_xy_loadings"])), abs(row["weights"][1]))
        result = compare(json.loads(SOURCE.read_text()), ion)
        self.assertAlmostEqual(result["observed"], 0.007)
        self.assertAlmostEqual(result["residual"], 1.57939646, places=7)
        self.assertAlmostEqual(result["berlin_error"], 4.43213251, places=7)
        self.assertEqual(result["arbitrary_site_prediction_error"][0], 0)

import json
import unittest

from experiments.rotating_cavities import SOURCE, reconstruct, site_weights, standard_error


class RotatingCavityTests(unittest.TestCase):
    def test_published_xy_rounding(self):
        data = json.loads(SOURCE.read_text())
        for electron, photon, published, error in [(1, 0, 2.1, 0.9), (0, 1, 7.7, 4.0)]:
            value, term_b, term_p = reconstruct(data, "XY", electron=electron, photon=photon)
            self.assertEqual(round(value, 1), published)
            self.assertEqual(round(standard_error(term_b, term_p, 0), 1), error)
            self.assertAlmostEqual(standard_error(term_b, term_p, -1), abs(term_b) + abs(term_p))

    def test_unidentified_common_response(self):
        with self.assertRaises(ValueError):
            site_weights(-2, -2, 1, 0)

    def test_weight_map(self):
        b, p = site_weights(-5.92, -2.25, 3, -0.7)
        self.assertAlmostEqual(b + p, -0.7)
        self.assertAlmostEqual(-5.92 * b - 2.25 * p, 3)

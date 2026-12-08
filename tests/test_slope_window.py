import unittest

from experiments.optical_microwave import report
from models.slope_window import SlopeWindow, window_distance


class WindowTests(unittest.TestCase):
    def test_two_date_cdf_and_identical_kernel(self):
        w = SlopeWindow.from_epochs([2, 5], [3, 7])
        for t, expected in [(0, 0), (2, 0), (3, 1/3), (5, 1), (7, 1)]:
            self.assertAlmostEqual(w.cdf(t), expected)
        repeated = SlopeWindow.from_epochs([5, 2, 5], [3, 1, 10])
        self.assertAlmostEqual(window_distance(w, repeated), 0)

    def test_equal_means_can_hide_window_mismatch(self):
        a = SlopeWindow.from_epochs([0, 4], [1, 1])
        b = SlopeWindow.from_epochs([1, 3], [1, 1])
        self.assertAlmostEqual(window_distance(a, b), 0.5)

    def test_degenerate_times(self):
        with self.assertRaises(ValueError):
            SlopeWindow.from_epochs([3, 3], [1, 1])

    def test_verified_release_and_projection(self):
        results = report()
        windows = results["point_epoch_diagnostic"]
        self.assertEqual((windows["optical_rows"], windows["microwave_rows"]), (11, 82))
        self.assertAlmostEqual(windows["window_distance_years"], 1.82363264123024)
        fit = results["constant_rate_projection"]
        self.assertAlmostEqual(fit["mass_to_Cs_effective_nuclear_factor_log_rate_per_year"]
                               * 1e18, -22.41, places=2)
        lo, hi = fit["uniform_correlation_gaussian_95_interval_per_year"]
        self.assertLess(lo, -1e-16)
        self.assertGreater(hi, 0)
        self.assertLess(hi, 1e-16)

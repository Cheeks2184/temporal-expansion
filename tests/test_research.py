import math
import unittest

from experiments import clock_transfer, ptb_clock
from experiments.propagation import cone_split, lattice_leading_coefficient
from models.clock import fit_drift


class ClockTests(unittest.TestCase):
    def test_calibrated_line_and_intercept(self):
        fit = fit_drift([20, 21, 22], [11, 14, 17], [2, 2, 2])
        self.assertEqual(fit.rate, 3)
        self.assertAlmostEqual(fit.uncertainty, math.sqrt(2))
        self.assertEqual(fit.chi2, 0)

    def test_invalid_inputs(self):
        for inputs in (([0] * 3, [0] * 3, [1] * 3),
                       ([0, 1, 2], [0, 1, 2], [1, 0, 1]),
                       ([0, 1, 2], [0, 1], [1] * 3)):
            with self.assertRaises(ValueError):
                fit_drift(*inputs)

    def test_published_table_ii(self):
        rows = ptb_clock.campaigns()
        self.assertEqual((len(rows), rows[0][0], rows[-1][0]), (11, 57527, 59081))
        result = ptb_clock.analyze(rows)
        self.assertEqual(round(result.rate * 1e18, 1), -6.8)
        self.assertEqual(round(result.uncertainty * 1e18, 1), 7.5)
        self.assertAlmostEqual(result.chi2_constant - result.chi2,
                               (result.rate / result.uncertainty) ** 2)

    def test_common_covariance_sensitivity(self):
        rows = ptb_clock.campaigns()
        self.assertLess(ptb_clock.analyze(rows, 1).uncertainty,
                        ptb_clock.analyze(rows, 0).uncertainty)
        with self.assertRaises(ValueError):
            ptb_clock.check_archive(b"corrupt")

    def test_two_epoch_stress(self):
        fit = ptb_clock.two_epoch_stress(ptb_clock.campaigns())
        self.assertEqual(fit["split_mjd"], 58267)
        self.assertAlmostEqual(fit["rate"] * 1e18, 0.86, delta=0.01)
        self.assertAlmostEqual(fit["uncertainty"] * 1e18, 8.75, delta=0.01)

    def test_independent_transfer(self):
        result = clock_transfer.report()
        self.assertGreater(result["alpha_rate_per_year"], 0)
        self.assertAlmostEqual(result["transfer_standardized_residual"], -0.712, places=3)
        self.assertAlmostEqual(result["zero_drift_standardized_residual"], -0.671, places=3)


class GeometryTests(unittest.TestCase):
    def test_null_distance_and_hubble_under_relabeling(self):
        # A(tau)=tau, tau=t^2 in normalized units. Compare the transformed
        # null integral with the closed-form cosmic-time path length.
        n = 2000
        integrand = [2 / (1 + (j + 0.5) / n) for j in range(n)]
        self.assertAlmostEqual(sum(integrand) / n, math.log(4), places=6)
        for t in (1, 2, 3):
            self.assertEqual((2 * t) / (2 * t * t**2), 1 / t**2)

    def test_chain_is_outside_strict_cone(self):
        for site in (0, 1, 3, 12):
            self.assertEqual(lattice_leading_coefficient(site),
                             (1, math.factorial(2 * site)))

    def test_gw_window_and_equal_emission_arrival_lags(self):
        self.assertEqual(cone_split(1.74, 1.74, 26), 0)
        self.assertAlmostEqual(cone_split(1.74, 0, 26) * 1e16, 6.502, delta=0.02)
        self.assertAlmostEqual(cone_split(1.74, 10, 26) * 1e15, -3.087, delta=0.01)

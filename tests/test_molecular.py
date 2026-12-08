import unittest

from experiments.molecular_clock import report


class MolecularTests(unittest.TestCase):
    def test_reported_slope_and_separate_uncertainties(self):
        result = report()
        self.assertAlmostEqual(result["effective_molecular_mass_over_electron_log_rate_per_year"]
                               * 1e14, -3.80504, places=5)
        self.assertAlmostEqual(result["molecular_statistical_error_contribution_per_year"] * 1e14, 0.24)
        self.assertAlmostEqual(result["molecular_systematic_error_scale_per_year"] * 1e14, 5.4)

    def test_alpha_and_cs_terms_cancel(self):
        # Mixed test values in arbitrary common rate units. A nonzero nuclear
        # mass/proton drift survives as an effective-mass/electron response.
        a, u, h, b = 2, 3, 5, 7
        optical, mixed = -6.95 * a, -8.78 * a + u - h
        molecular = -2.83 * a + 0.5 * u - h - 0.5 * b
        inferred = -2 * (molecular - mixed - 5.95 * optical / -6.95)
        self.assertAlmostEqual(inferred, u + b)

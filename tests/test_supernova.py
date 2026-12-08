import unittest

from experiments.supernova_aging import compare, report


class AgingTests(unittest.TestCase):
    def test_exact_scaled_reciprocal(self):
        rows = [(str(i), z, 2/(1+z), 0.1) for i, z in enumerate((0.1, 0.5, 0.9))]
        fit = compare(rows, 1)
        self.assertAlmostEqual(fit["common_scale"], 2)
        self.assertAlmostEqual(fit["scale_profiled_chi2"], 0)
        self.assertGreater(fit["fixed_chi2"], 0)

    def test_published_table_four(self):
        fit = report()
        self.assertEqual(fit["objects"], 13)
        # The input table is rounded; the paper fits higher-precision rates.
        self.assertAlmostEqual(fit["unit_rate"]["fixed_chi2"], 123.4, delta=0.3)
        self.assertAlmostEqual(fit["reciprocal"]["fixed_chi2"], 3.6, delta=0.06)
        self.assertAlmostEqual(fit["unit_rate"]["scale_profiled_chi2"], 5.12243, places=5)

import unittest

from experiments.restricted_eg import growth_rate, vacuum_integral_rate


class GrowthResponseTest(unittest.TestCase):
    def test_vacuum_and_dust_limits(self):
        self.assertAlmostEqual(growth_rate(1, 1, .01, .004), 1, places=12)
        self.assertAlmostEqual(growth_rate(.30605, 1, .005, .002),
                               vacuum_integral_rate(.30605), places=7)

    def test_rolling_endpoint_is_evolved(self):
        # A constant-w substitution at this same w0 gives f=0.65247.
        rate = growth_rate(.30711, .80812, .005, .002)
        self.assertAlmostEqual(rate, .66994111, places=7)

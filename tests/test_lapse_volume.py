"""Regression checks for the review's seed calculations."""
import unittest
from math import sqrt

from experiments.lapse_volume import (
    disformal_hubble_ratio, fixed_lapse_fluid, is_stable, logistic_family,
    minimum_slope, omega, sound_speed_squared)


class LapseVolume(unittest.TestCase):
    def test_fixed_lapse_gives_fluid(self):
        # Unimodular (m=-3) gives a constant density; a fixed proper-time
        # lapse (m=0) gives dust. A coarser step keeps the test fast.
        for m in (-3.0, -1.5, 0.0, 1.0):
            w, drift = fixed_lapse_fluid(m, a_end=3.0, step=1e-3)
            self.assertAlmostEqual(w, m/3, places=4)
            self.assertLess(drift, 1e-6)

    def test_constant_dark_energy_is_unstable(self):
        # With w' = 0, Omega = 1+w > 0 while w < 0, so w/Omega < 0.
        for w in (-0.99, -0.6, -0.2):
            self.assertFalse(is_stable(w, 0.0))

    def test_stability_and_sound_thresholds(self):
        for w in (-0.95, -0.803, -0.5):
            stable, subluminal = minimum_slope(w)
            self.assertAlmostEqual(omega(w, stable), 0.0, places=12)
            self.assertAlmostEqual(sound_speed_squared(w, subluminal), 1.0, places=12)
            # Subluminal sound is the stronger requirement.
            self.assertGreater(subluminal, stable)

    def test_subluminal_band_above_quintessence_band(self):
        # 3|w|(1+w)(1+|w|) > 3(1+w) exactly when |w|(1+|w|) > 1.
        for w in (-0.99, -0.9, -0.803, -0.7):
            self.assertGreater(minimum_slope(w)[1], 3*(1+w))

    def test_logistic_family(self):
        for kappa in (1.5, 2.0, 4.0):
            for a in (0.2, 1.0, 5.0):
                w, w_prime, density = logistic_family(a, 0.8, kappa)
                self.assertTrue(is_stable(w, w_prime))
                self.assertAlmostEqual(
                    sound_speed_squared(w, w_prime), -w/(kappa-1), places=10)
            # Density falls monotonically: the fluid never becomes phantom.
            early = logistic_family(0.1, 0.8, kappa)[2]
            late = logistic_family(10.0, 0.8, kappa)[2]
            self.assertGreater(early, late)

    def test_disformal_branch_never_decelerated(self):
        # The material Hubble rate rises into the past but stays below
        # sqrt(3/2) of today's value for every admissible split.
        for s_now in (-2.0001, -5.0, -100.0):
            previous = 1.0
            for z in (0.1, 0.51, 2.33):
                ratio = disformal_hubble_ratio(z, s_now)
                self.assertGreater(ratio, previous)
                self.assertLess(ratio, sqrt(1.5))
                previous = ratio
            # At high redshift the ratio saturates in binary64, so only the
            # ceiling and the absence of a decrease are checked there.
            for z in (1e3, 1e6):
                ratio = disformal_hubble_ratio(z, s_now)
                self.assertGreaterEqual(ratio, previous)
                self.assertLess(ratio, sqrt(1.5))
                previous = ratio
        # Two redshifts where baryon-acoustic surveys measure the Hubble
        # distance: the branch allows at most a 2.1% change between them.
        change = disformal_hubble_ratio(2.33, -2.0001)/disformal_hubble_ratio(0.51, -2.0001)
        self.assertLess(change, 1.021)


if __name__ == "__main__":
    unittest.main()

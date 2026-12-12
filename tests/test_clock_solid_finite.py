"""Optional scientific replay of 660, including the scale-factor regression."""
import unittest
from importlib.util import find_spec


@unittest.skipUnless(find_spec("scipy") and find_spec("numpy"), "requires SciPy and NumPy")
class CompressionTest(unittest.TestCase):
    def test_constraints_and_finite_gain(self):
        from experiments.clock_solid_finite import evolve

        # The original momentum error moved the cold gain by only .009,
        # yet violated the density constraint by more than five percent.
        for ratio, shifted, expected in (
            (0, False, 2662.84767),
            (.003, True, 2397.20773),
            (.03, True, 75.75299),
            (.3, True, 1.10431),
            (.3, False, -.03295),
        ):
            with self.subTest(ratio=ratio, shifted=shifted):
                endpoint, residual, _ = evolve(ratio, shifted, 1e-9)
                self.assertLess(residual, 1e-6)
                self.assertAlmostEqual(endpoint[0], expected, delta=2e-5)

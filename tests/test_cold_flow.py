"""Short exact checks complementary to the expensive Fourier and CLASS runs."""
from contextlib import redirect_stdout
from fractions import Fraction as Q
from io import StringIO
import unittest

from experiments.cold_moving_wave import remainder
from experiments.cold_volume_flow import check


class ColdFlow(unittest.TestCase):
    def test_third_harmonic_and_sum_tail(self):
        for angle in (-Q(1,2),Q(0),Q(1,2)):
            for control in (False, True):
                density, infall = remainder(angle,control)
                self.assertTrue(0 < density < Q(14,10**6))
                self.assertTrue(0 < infall < Q(105,10**6))

    def test_volume_barriers(self):
        with redirect_stdout(StringIO()):
            for n in (16,20):
                for seed in (Q(3,10),Q(2,5)):
                    check(seed,n)

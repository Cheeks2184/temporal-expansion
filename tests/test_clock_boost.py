"""Offline arithmetic checks for the independent curvature and paired rms margins."""
from math import exp, log, sqrt
import unittest


class ClockBoost(unittest.TestCase):
    def test_geometry(self):
        seed, k = .026, 6.23e-6
        start = exp(2*seed)*(4*k*k*seed + 2*(k*seed)**2)/6
        self.assertLess(start, 7.5e-13)
        self.assertLess((1e-12 + 1e-10/9)*.3**-9, 1e-6)
        self.assertLess(sqrt(3)*1.055*200*21e-6, .00768)

    def test_paired(self):
        x = .3
        normal = 1.2*x**5 + .0002 + 1.2*.00014 + .020/3 + .0004*log(1/x)
        spatial = (.219-.029)*exp(-.026)/sqrt(1.00001)
        self.assertLess(normal*1.00001/x**2, .117)
        self.assertGreater(spatial, .184)
        self.assertGreater(1-.000221-2*.000284, .99921)

import math
import unittest

from experiments.shift_information import GaussianBin, Pixel, ceiling_bracket, epoch_pixels


class ShiftInformation(unittest.TestCase):
    def test_release_and_continuous_bracket(self):
        pixels = epoch_pixels()
        self.assertEqual(len(pixels), 327)
        lo, hi = ceiling_bracket(pixels)
        self.assertAlmostEqual(lo, 203.73447, places=4)
        self.assertLess(hi - lo, 0.28)
        self.assertGreater(1000/math.sqrt(hi), 70.0)

    def test_pixel_edge_derivative_from_integrated_flux(self):
        sigma, width, x = 1.2, 0.8, 1.0
        model = GaussianBin(-width/2, width/2, -0.5/sigma**2,
                            1/(2*math.pi*sigma**2*width**2))

        def flux(u):
            t = math.sqrt(2)*sigma
            return (math.erf((width/2-u)/t) - math.erf((-width/2-u)/t))/(2*width)

        delta = 1e-5
        derivative = (flux(x+delta)-flux(x-delta))/(2*delta)
        self.assertAlmostEqual(derivative**2, model.information(x), places=10)
        # A translated spectrum and velocity origin have identical information.
        a = ceiling_bracket([Pixel(0, width, 1, sigma)])
        b = ceiling_bracket([Pixel(20, width, 1, sigma)])
        for left, right in zip(a, b):
            self.assertAlmostEqual(left, right)

import json
import math
import unittest

from experiments.absorber import C_M_S
from experiments.uves_blue import MANIFEST, line_contrast, read_pixels, window_statistics


class BlueWindow(unittest.TestCase):
    def test_pinned_pixels_and_continuum(self):
        meta = json.loads(MANIFEST.read_text())
        pixels = list(read_pixels(meta))
        step = C_M_S / 1000 * math.log(10) * meta["cd1_1"]
        fit = window_statistics(pixels, step)
        self.assertEqual(fit["valid_count"], 93)
        self.assertAlmostEqual(fit["area_km_s"], 0.99617, places=5)
        self.assertAlmostEqual(fit["diagonal_error_km_s"], 0.09587, places=5)
        continuum = 1 - fit["continuum_reduction"]
        corrected = [(f/continuum, e/continuum, mask) for f, e, mask in pixels]
        self.assertAlmostEqual(window_statistics(corrected, step)["area_km_s"], 0)

    def test_contrast_and_arm_slope(self):
        meta = json.loads(MANIFEST.read_text())
        lines, z = meta["lines_wave_q_halfwidth"], meta["reference_redshift"]
        contrast, width, slope = line_contrast(lines, z)
        self.assertGreater(contrast-width, 0)
        self.assertAlmostEqual(contrast, 24.084, places=3)
        self.assertAlmostEqual(slope * (lines[0][0]-lines[1][0]) * (1+z), contrast)

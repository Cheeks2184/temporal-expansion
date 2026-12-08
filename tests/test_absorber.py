import json
import unittest

from experiments.absorber import SOURCE, redward_response, residual_norm


class AbsorberDesign(unittest.TestCase):
    def test_nominal_weighted_contrast(self):
        lines = json.loads(SOURCE.read_text())["lines"]
        self.assertAlmostEqual(redward_response(*lines[1][:2]), -19.32638, places=5)
        self.assertAlmostEqual(1 / residual_norm(lines), 11.740, places=3)
        self.assertAlmostEqual(1 / residual_norm(lines, affine=True), 13.282, places=3)

    def test_atomic_ranges_admit_affine_response(self):
        data = json.loads(SOURCE.read_text())
        witness = []
        for (wave, q, sigma), width in zip(data["lines"], data["atomic_q_halfwidth_per_cm"], strict=True):
            affine_q = (0.03655 + 0.000006 * (wave - 2400)) * 1e8 / wave
            self.assertLess(abs(affine_q - q), width)
            if wave > 2300:
                self.assertLess(abs(0.037 * 1e8 / wave - q), width)
            witness.append((wave, affine_q, sigma))
        self.assertLess(residual_norm(witness, affine=True), 1e-13)

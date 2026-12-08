"""Local Fe II response to one ppm in alpha, in redward m/s."""
import json
from math import sqrt
from pathlib import Path

SOURCE = Path(__file__).resolve().parents[1] / "data" / "espresso-feii.json"
C_M_S = 299_792_458


def redward_response(wavelength_angstrom, q_per_cm):
    return -2 * C_M_S * 1e-6 * q_per_cm * wavelength_angstrom * 1e-8


def residual_norm(lines, *, affine=False):
    """Project the response off one shared offset and optionally a wavelength slope."""
    weights = [1 / sigma**2 for _, _, sigma in lines]
    xs = [wave for wave, _, _ in lines]
    ys = [redward_response(wave, q) for wave, q, _ in lines]

    def centered(values):
        mean = sum(w * v for w, v in zip(weights, values)) / sum(weights)
        return [v - mean for v in values]

    xs, ys = centered(xs), centered(ys)
    slope = 0
    if affine:
        slope = sum(w*x*y for w, x, y in zip(weights, xs, ys)) / sum(
            w*x*x for w, x in zip(weights, xs)
        )
    return sqrt(sum(w * (y - slope*x)**2 for w, x, y in zip(weights, xs, ys)))


if __name__ == "__main__":
    lines = json.loads(SOURCE.read_text())["lines"]
    for wave, q, sigma in lines:
        print(f"Fe II {wave:.3f} Å: {redward_response(wave, q):.3f} m/s per ppm, weight from {sigma:.1f} m/s")
    for affine in (False, True):
        norm = residual_norm(lines, affine=affine)
        print(f"Affine slope {affine}: norm {norm:.6f} /ppm, inverse {1/norm:.3f} ppm")

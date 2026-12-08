"""Fixed-window flux integral for the weak blue Fe II transition."""
import hashlib
import json
from math import log, sqrt
from pathlib import Path
import struct

from experiments.absorber import C_M_S, redward_response

MANIFEST = Path(__file__).resolve().parents[1] / "data" / "uves-fe1611.json"


def read_pixels(meta):
    raw = MANIFEST.with_suffix(".bin").read_bytes()
    if hashlib.sha256(raw).hexdigest() != meta["subset_sha256"]:
        raise ValueError("UVES spectrum subset failed its checksum")
    first, last = meta["pixel_range_zero_based_inclusive"]
    count = last - first + 1
    values = struct.unpack(f">{3*count}d", raw)
    return zip(values[:count], values[count:2*count], values[2*count:], strict=True)


def window_statistics(pixels, step_km_s):
    valid = [(flux, err) for flux, err, status in pixels if status == 1 and err > 0]
    if not valid or step_km_s <= 0:
        raise ValueError("A nonempty valid window and positive velocity step are required")
    decrement = sum(1 - flux for flux, _ in valid)
    return {
        "valid_count": len(valid),
        "area_km_s": step_km_s * decrement,
        "diagonal_error_km_s": step_km_s * sqrt(sum(err**2 for _, err in valid)),
        "max_correlated_error_km_s": step_km_s * sum(err for _, err in valid),
        "continuum_reduction": decrement / len(valid),
    }


def line_contrast(lines, z):
    (wave_a, q_a, dq_a), (wave_b, q_b, dq_b) = lines
    contrast = redward_response(wave_a, q_a) - redward_response(wave_b, q_b)
    box_width = abs(redward_response(wave_a, dq_a)) + abs(redward_response(wave_b, dq_b))
    # In ascending wavelength the 1611-minus-1608 velocity has opposite sign.
    mimicking_slope = -contrast / ((1 + z) * (wave_b - wave_a))
    return contrast, box_width, mimicking_slope


if __name__ == "__main__":
    meta = json.loads(MANIFEST.read_text())
    step = (C_M_S / 1000) * log(10) * meta["cd1_1"]
    for key, value in window_statistics(read_pixels(meta), step).items():
        print(f"{key}: {value:.7g}")
    contrast, width, slope = line_contrast(meta["lines_wave_q_halfwidth"], meta["reference_redshift"])
    print(f"1608 minus 1611 response: {contrast:.3f} m/s per ppm")
    print(f"Atomic box interval: [{contrast-width:.3f}, {contrast+width:.3f}] m/s per ppm")
    print(f"Equivalent calibration slope: {slope:.3f} (m/s)/observed Å per ppm")

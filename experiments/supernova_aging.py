"""Replay Table 3 spectral aging and profile a global template calibration."""

import json
from math import fsum, sqrt
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data" / "blondin-2008.json"


def compare(epochs, exponent):
    # Work in observed aging-rate space. Taking reciprocals changes the errors.
    design = [((1 + z)**(-exponent), rate, err) for _, z, rate, err in epochs]
    info = fsum((x / e)**2 for x, _, e in design)
    scale = fsum(x * y / e**2 for x, y, e in design) / info
    return {
        "fixed_chi2": fsum(((y - x) / e)**2 for x, y, e in design),
        "common_scale": scale,
        "common_scale_error": 1 / sqrt(info),
        "scale_profiled_chi2": fsum(((y - scale*x) / e)**2 for x, y, e in design),
    }


def report():
    rows = json.loads(DATA.read_text())["measurements"]
    return {"objects": len(rows), "reciprocal": compare(rows, 1), "unit_rate": compare(rows, 0)}


if __name__ == "__main__":
    print(json.dumps(report(), indent=2))

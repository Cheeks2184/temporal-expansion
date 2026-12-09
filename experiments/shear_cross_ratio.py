"""Evaluate the registered four-plane weak-shear geometry without survey data."""
import json
from math import log, sqrt

from .restricted_lens_geometry import distances
from .restricted_redshift_drift import FITS


def log_double_ratio(params, y0, panels):
    # distances returns D_s/D_ls in its last slot. Its reciprocal is efficiency.
    log_efficiency = [
        [-log(distances(params, y0, lens, source, panels)[-1])
         for source in (0.80, 1.50)]
        for lens in (0.25, 0.50)
    ]
    first, second = log_efficiency
    return first[0] + second[1] - first[1] - second[0]


def main():
    models = json.loads(FITS.read_text())["sets"]["refined"]["models"]
    results = {}
    refinement = []
    for name in ("vacuum", "induced"):
        params = models[name]["params"]
        y0 = 1.0 if name == "vacuum" else params[6]
        coarse = log_double_ratio(params, y0, 4096)
        fine = log_double_ratio(params, y0, 8192)
        results[name] = fine
        refinement.append(abs(fine - coarse))
        print(f"{name}: L = {fine:.10f}")
    delta = results["induced"] - results["vacuum"]
    print(f"restricted minus vacuum: {delta:+.10f}")
    print(f"maximum endpoint refinement change: {max(refinement):.3g}")
    print(f"standard deviation for six: {abs(delta)/sqrt(6):.10f}")
    print(f"expected chi-square difference at s=0.01: {(delta/0.01)**2:.8f}")


if __name__ == "__main__":
    main()

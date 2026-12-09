"""Replay the registered single-plane SN H0pe geometry, without event fluxes."""
import json
from math import log, sqrt

from .restricted_lens_geometry import distances
from .restricted_redshift_drift import FITS


def main():
    # Cluster mean and the higher precision Arc 2c host spectrum (Frye et al.).
    zd, zs = 0.348, 1.7834
    models = json.loads(FITS.read_text())["sets"]["refined"]["models"]
    contrasts = []
    for panels in (4096, 8192):
        ratios = {}
        for name in ("vacuum", "induced"):
            params = models[name]["params"]
            y0 = params[6] if name == "induced" else 1.0
            _, ds, _, delay_distance, _ = distances(params, y0, zd, zs, panels)
            ratios[name] = delay_distance / ((1 + zs)**2 * ds)
        contrast = log(ratios["induced"] / ratios["vacuum"])
        contrasts.append(contrast)
        print(panels, ratios, "log contrast", contrast)
    sigma = abs(contrasts[-1]) / sqrt(6)
    print("refinement in log contrast", abs(contrasts[1] - contrasts[0]))
    print("maximum Gaussian log error", sigma, "magnitude-only error", 5 * sigma / log(10))


if __name__ == "__main__":
    main()

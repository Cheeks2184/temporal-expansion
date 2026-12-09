"""Registered main-plane distance predictions at the published lens redshifts."""
import json
from math import log
from .local_current import midpoint_integral
from .restricted_redshift_drift import FITS, expansion_rate


def distances(params, y0, zd, zs, panels):
    # Integrate the deflector-source leg directly to preserve small separations.
    def kernel(z):
        return 299792.458 / expansion_rate(params, y0, z)

    rd = midpoint_integral(kernel, 0, zd, panels)
    rds = midpoint_integral(kernel, zd, zs, panels)
    rs = rd + rds
    return (rd / (1 + zd), rs / (1 + zs), rds / (1 + zs), rd * rs / rds, rs / rds)


def main():
    sample = json.loads((FITS.parent / "tdcosmo-2026-redshifts.json").read_text())["lenses"]
    fit = json.loads(FITS.read_text())["sets"]["refined"]["models"]
    vacuum, induced = (fit[name]["params"] for name in ("vacuum", "induced"))
    delays, ratios = [], []
    largest_change = 0.
    print("lens  model  Dd Ds Dds D_delay [Mpc]  Ds/Dds")
    for name, (zd, zs) in sample.items():
        values = []
        for model, params, y0 in (("vacuum", vacuum, 1.), ("induced", induced, induced[6])):
            coarse = distances(params, y0, zd, zs, 4096)
            fine = distances(params, y0, zd, zs, 8192)
            largest_change = max(largest_change, *(abs(log(a/b)) for a, b in zip(coarse, fine)))
            print(name, model, *(f"{v:.7f}" for v in fine))
            values.append(fine)
        baseline, candidate = values
        delays.append(log(candidate[3] / baseline[3]))
        ratios.append(log(candidate[4] / baseline[4]))
        print(f"  log contrasts: {delays[-1]:+.9f} {ratios[-1]:+.9f}")
    print(f"log delay range {min(delays):+.9f} to {max(delays):+.9f}")
    print(f"log ratio range {min(ratios):+.9f} to {max(ratios):+.9f}")
    print(f"centered delay radius {(max(delays)-min(delays))/2:.9f}")
    print(f"largest refinement change in log distance or ratio {largest_change:.3g}")


if __name__ == "__main__":
    main()

"""Local shift-information ceiling for a common fixed-area absorption profile."""
import csv
import hashlib
import json
from dataclasses import dataclass
from math import ceil, exp, log, pi, sqrt
from typing import NamedTuple


from experiments.absorber import C_M_S
from experiments.uves_blue import MANIFEST, line_contrast


class Pixel(NamedTuple):
    center: float      # c ln(lambda / lambda_ref), km/s
    width: float       # km/s
    error: float       # normalized flux
    sigma: float       # Gaussian width in km/s


@dataclass(frozen=True)
class GaussianBin:
    left: float
    right: float
    exponent: float
    weight: float

    def information(self, velocity):
        # Leibniz' rule for the derivative of a pixel-averaged Gaussian.
        a = exp(self.exponent * (self.left - velocity)**2)
        b = exp(self.exponent * (self.right - velocity)**2)
        return self.weight * (a - b)**2


def ceiling_bracket(pixels, step=0.01):
    """Bracket sup_u sum_i K_i'(u)^2 / error_i^2 for unit velocity area."""
    if not pixels or step <= 0:
        raise ValueError("Require pixels and a positive search spacing")
    bins = []
    curvature = 0.0
    for x, h, err, s in pixels:
        if min(h, err, s) <= 0:
            raise ValueError("Pixel width, error and Gaussian width must be positive")
        g0 = 1 / (sqrt(2*pi) * s)
        bins.append(GaussianBin(x-h/2, x+h/2, -0.5/s**2, (g0/(h*err))**2))
        # Uniform derivative bounds on a Gaussian also bound its bin averages.
        d1 = g0 * exp(-0.5) / s
        d2 = g0 / s**2
        d3 = g0 * (3*exp(-0.5) + 3**1.5*exp(-1.5)) / s**3
        curvature += 2 * (d2**2 + d1*d3) / err**2

    # Beyond either boundary all averaged |G'| terms decrease outwards.
    lo = min(x-h/2-s for x, h, _, s in pixels)
    hi = max(x+h/2+s for x, h, _, s in pixels)
    count = ceil((hi-lo)/step)
    spacing = (hi-lo)/count
    sampled = max(sum(b.information(lo + j*spacing) for b in bins) for j in range(count+1))
    # Linear interpolation error for a twice differentiable function.
    return sampled, sampled + curvature * spacing**2 / 8


def epoch_pixels():
    source = MANIFEST.with_name("uves-1611-epochs.json")
    meta = json.loads(source.read_text())
    subset = source.with_suffix(".csv")
    if hashlib.sha256(subset.read_bytes()).hexdigest() != meta["subset_sha256"]:
        raise ValueError("UVES epoch spectrum subset failed its checksum")
    lo, hi = meta["window_angstrom_center_inclusive"]
    c = C_M_S / 1000
    pixels = []
    with subset.open(newline="") as rows:
        for row in csv.DictReader(rows):
            wave = float(row["wavelength_center_vacuum_observed_A"])
            error = float(row["error_normalized_marginal"])
            if not lo <= wave <= hi or int(row["status_raw"]) != 1 or error <= 0:
                continue
            epoch = meta["epochs"][row["epoch"]]
            width = c * log(10) * float(epoch["fits_header"]["CD1_1"])
            pixels.append(Pixel(c*log(wave/lo), width, error, epoch["fiducial_vsig_km_s"]))
    return pixels


if __name__ == "__main__":
    pixels = epoch_pixels()
    lower, upper = ceiling_bracket(pixels)
    atomic = json.loads(MANIFEST.read_text())
    contrast, _, _ = line_contrast(atomic["lines_wave_q_halfwidth"], atomic["reference_redshift"])
    print(f"Valid epoch pixels: {len(pixels)}")
    print(f"Unit-area supremum bracket: [{lower:.6f}, {upper:.6f}] (km/s)^-4")
    print(f"Unit-area shift floor: at least {1000/sqrt(upper):.3f} m/s")
    print(f"Unit-area alpha floor at nominal contrast: at least {1000/(sqrt(upper)*contrast):.3f} ppm")

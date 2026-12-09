"""Enclose the analytic NFW projections at frozen binary64 inputs near x=1."""
import argparse
from decimal import Decimal, localcontext
from fractions import Fraction
import math
from pathlib import Path
import subprocess

import numpy as np

from .cluster_reference_likelihood import catalog, release_reader, trained_background


def projection_bounds(value):
    """Return rational midpoint and error bound in each native normalization."""
    x = Fraction(value)
    t = x*x - 1
    # Local surface density is the regular divided difference
    # (1 - integral_0^1 du/(1+t*u^2))/t, including t=0.
    if x <= 0 or abs(t) >= 1:
        raise ValueError("Endpoint outside the convergent unit-radius patch")
    terms = 32
    local = sum((-t)**j / (2*j+3) for j in range(terms))
    err_local = abs(t)**terms / ((2*terms+3)*(1-abs(t)))

    # log(x/2) = 2 atanh((x-2)/(x+2)). Both series have geometric tail bounds.
    z = (x-2)/(x+2)
    log_half = 2*sum(z**(2*j+1)/(2*j+1) for j in range(terms))
    err_log = 2*abs(z)**(2*terms+1)/((2*terms+1)*(1-z*z))
    shear = 4*(log_half + 1-t*local)/(x*x) - 2*local
    err_shear = 4*err_log/(x*x) + abs(4*t/(x*x) + 2)*err_local
    return ((local, err_local), (shear, err_shear))


def closest_endpoints(release):
    grid = np.linspace(30, 39, 1025)
    for endpoint in ("vacuum", "induced"):
        lenses = 0
        for name, _, _, lens in catalog(release, trained_background(endpoint)):
            if lens is None:
                continue
            lenses += 1
            # Each draw/radius sequence decreases with log mass. The two grid
            # edges straddling one (or an outer edge) exhaust its nearest values.
            all_scales = lens.scale_radius(grid[:, None])
            best = None
            for draw, scales in enumerate(all_scales.T):
                for radius, observed in enumerate(lens.radii):
                    edge = np.searchsorted(scales, observed)
                    for j in {max(0, edge-1), min(len(scales)-1, edge)}:
                        x = float(observed / scales[j])
                        candidate = (abs(x-1), draw, radius, j, x)
                        if best is None or candidate < best:
                            best = candidate
            _, draw, radius, j, x = best
            yield f"{endpoint}/{name}/{draw}/{radius}/{j}", x
        if lenses != 12:
            raise ValueError("Expected twelve registered lenses")


def run(release, native):
    _, read = release_reader(release)
    for source in ("src/clusters.cpp", "src/clusters.hpp", "src/util.hpp"):
        read(source)
    points = list(closest_endpoints(release))
    points.extend((label, x) for label, x in (
        ("below", math.nextafter(1., 0.)), ("one", 1.),
        ("above", math.nextafter(1., 2.))))
    result = subprocess.run([str(native.resolve()), "--projection-endpoints"],
                            input="".join(f"{x!r}\n" for _, x in points),
                            text=True, capture_output=True, check=True)
    for (label, x), line in zip(points, result.stdout.splitlines(), strict=True):
        literal = list(map(float, line.split()))
        widths, deviations = [], []
        if x == 1.:
            (kappa, error_kappa), (shear, error_shear) = projection_bounds(x)
            # Decimal.ln is correctly rounded to nearest. Use a conservative
            # absolute error for 4*ln(2) at this independent 70-digit check.
            with localcontext() as ctx:
                ctx.prec = 70
                limit = Fraction(10, 3) - 4*Fraction(Decimal(2).ln())
            if kappa != Fraction(1, 3) or error_kappa or abs(shear-limit) + Fraction(1, 10**68) > error_shear:
                raise ArithmeticError("Continuous unit-radius limits failed")
        for approx, (center, error) in zip(literal, projection_bounds(x), strict=True):
            width = 2*error
            if width >= Fraction(1, 10**20):
                raise ArithmeticError(f"Projection width exceeded at {label}")
            widths.append(Decimal(width.numerator) / Decimal(width.denominator))
            # Absolute error is enclosed by distance to the midpoint plus/minus
            # the rational remainder. Report its upper endpoint for comparison.
            deviations.append(float(abs(Fraction(approx)-center) + error))
        print(label, x.hex(), *(f"{v:.9g}" for v in widths + deviations))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("release", type=Path)
    parser.add_argument("native", type=Path)
    args = parser.parse_args()
    run(args.release, args.native)

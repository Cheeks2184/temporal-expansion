"""Registered mean-dispersion design for the two archived expansion histories."""
import json
from math import exp, log

from .local_current import midpoint_integral
from .restricted_redshift_drift import FITS, expansion_rate


def main():
    fits = json.loads(FITS.read_text())["sets"]["refined"]["models"]
    vacuum, restricted = (fits[name]["params"] for name in ("vacuum", "induced"))

    # Remove the common dimensional constant. The physical baryon density already
    # includes h squared, so the remaining factor is the dimensional H(z).
    def slope(params, y0, z):
        return params[1] * (1 + z) / expansion_rate(params, y0, z)

    def ratio(z):
        return slope(vacuum, 1., z) / slope(restricted, restricted[6], z)

    ratios = [ratio(i / 10) for i in range(11)]
    for i, value in enumerate(ratios):
        print(f"z={i / 10:.1f}   restricted/vacuum electron fraction={value:.9f}")
    lower, upper = log(min(ratios)), log(max(ratios))
    radius = (upper - lower) / 2
    print(f"node log range [{lower:.9f}, {upper:.9f}]")
    print(f"centered node radius {radius:.9f}, factor {exp(radius):.9f}")

    # Smooth, strictly positive fractions below 0.9 for any positive ratio.
    # The histories witness a degeneracy. They are not measured gas fractions.
    def vacuum_fraction(z):
        return 0.9 / (1 + ratio(z)**8)**(1 / 8)

    def restricted_fraction(z):
        return ratio(z) * vacuum_fraction(z)

    for z in (0.25, 0.5, 1.):
        vacuum_column = midpoint_integral(
            lambda t: slope(vacuum, 1., t) * vacuum_fraction(t), 0, z, 2048)
        restricted_column = midpoint_integral(
            lambda t: slope(restricted, restricted[6], t) * restricted_fraction(t), 0, z, 4096)
        difference = abs(restricted_column / vacuum_column - 1)
        print(f"z={z:.2f}   integrated relative difference={difference:.3g}")
        assert difference < 1e-7


if __name__ == "__main__":
    main()

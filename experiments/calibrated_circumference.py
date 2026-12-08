"""Duration-matched affine barotropes and the circumference of one light return."""
from math import exp, expm1, log, sqrt

from experiments.return_interval import _simpson


def affine_moments(zlog, stiffness, fraction, panels=256):
    """stiffness is dp/d(rho); fraction is B in the normalized density."""
    if zlog <= 0 or not 0 <= stiffness <= 1 or not 0 <= fraction <= 1:
        raise ValueError("Require positive log redshift and an admissible affine fluid")
    if panels <= 0 or panels % 2:
        raise ValueError("Composite Simpson quadrature requires positive even panel count")

    def inverse_hubble(u):
        # The sum of positive densities stays accurate near the B=1 endpoint.
        return 1 / sqrt((1 - fraction) + fraction * exp(-3 * (1 + stiffness) * u))

    return (_simpson(inverse_hubble, 0, zlog, panels),
            _simpson(lambda u: exp(-u) * inverse_hubble(u), 0, zlog, panels))


def matched_circumference(redshift_factor, stiffness, panels=256):
    zlog = log(redshift_factor)
    duration = expm1(zlog)
    low, high = 0.0, 1.0
    for _ in range(53):
        fraction = (low + high) / 2
        trial, _ = affine_moments(zlog, stiffness, fraction, panels)
        if trial < duration:
            low = fraction
        else:
            high = fraction
    fraction = (low + high) / 2
    return fraction, affine_moments(zlog, stiffness, fraction, panels)[1]


if __name__ == "__main__":
    for stiffness in (0, 0.5, 1):
        fraction, length = matched_circumference(2, stiffness)
        print(f"R=2  dp/drho={stiffness:g}  B={fraction:.9f}  V={length:.9f}  "
              f"gap={length-log(2):.9f}")

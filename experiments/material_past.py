"""Exact zero-charge, constant-w Bianchi I control in k=M=B=1 units."""
from math import sqrt


def axis_curvature(scale, sound_squared, shear, axis=0):
    """Return H_m and a_i² Ric(l,l) for unit conserved axis momentum."""
    if not 0 < scale < 1 or not 0 < sound_squared < 1:
        raise ValueError("Require a rolling high-density point and 0 < w < 1")
    if len(shear) != 3 or abs(sum(shear)) > 1e-14 * max(map(abs, shear)):
        raise ValueError("Require three trace-free shear constants")
    exponent = 3 * sound_squared
    mode = scale**exponent
    lapse_ratio_squared = scale**(6+2*exponent)
    shear_squared = sum(c*c for c in shear) * mode**2
    hubble = sqrt((1+lapse_ratio_squared+shear_squared)/6)
    hubble_dot = ((3+exponent)*lapse_ratio_squared + exponent*shear_squared)/6
    ricci = (3+exponent)*hubble*shear[axis]*mode - 2*hubble_dot - shear_squared
    return hubble, ricci


if __name__ == "__main__":
    # a_i/a tends to a positive constant. The second output tends to the
    # coefficient of the divergent Ricci term after normalization by a_i/a.
    for a in (0.1, 0.01, 0.001):
        hubble, ricci = axis_curvature(a, 1/3, (0.01, -0.01, 0))
        print(f"a={a:g}, H={hubble:.9f}, a_i^2 Ric(l,l)/a={ricci/a:.9f}")

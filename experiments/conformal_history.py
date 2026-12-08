"""Sharp conformal-factor excursion for an illustrative accelerating expansion."""
from math import expm1, log1p, sqrt


def illustrative_hubble(z):
    """H/H0 for flat expansion with a 0.3 matter fraction."""
    return sqrt(0.3 * (1 + z)**3 + 0.7)


def distance(z, panels=256):
    """Comoving distance in units of c/H0 by composite Simpson quadrature."""
    if panels <= 0 or panels % 2:
        raise ValueError("Simpson quadrature requires a positive even panel count")
    step = z / panels
    total = 1 + 1 / illustrative_hubble(z)
    for index in range(1, panels):
        total += (4 if index % 2 else 2) / illustrative_hubble(index * step)
    return total * step / 3


def extremum(z_end, panels=256):
    length = log1p(z_end)
    distance_end = distance(z_end, panels)
    slope = length / distance_end
    low, high = 0.0, z_end
    # A strictly accelerating material history has decreasing H(z)/(1+z).
    for _ in range(55):
        z = (low + high) / 2
        if illustrative_hubble(z) / (1 + z) > slope:
            low = z
        else:
            high = z
    return z, log1p(z) - slope * distance(z, panels), slope


if __name__ == "__main__":
    z, gap, slope = extremum(0.6)
    z_refined, gap_refined, _ = extremum(0.6, 512)
    assert abs(z_refined - z) < 1e-10 and abs(gap_refined - gap) < 1e-10
    assert abs(gap - 0.00843753130248) < 1e-10
    beta = (1 / slope - 1) / sqrt(2)
    gamma_shift = -4 * beta**2 / (1 + 2 * beta**2)
    print(f"maximum at z={z:.8f}, log excursion={gap:.10f}")
    print(f"fractional A range={expm1(gap):.8f}, tensor G range={expm1(2*gap):.8f}")
    print(f"coasting unscreened example: beta0={beta:.7f}, gamma-1={gamma_shift:.7f}")

"""Independent numerical replay of the unsquared rolling charge law (k=M=B=1)."""
from math import sqrt

from experiments.material_past import axis_curvature


def outer_root(scale, d, signed_charge):
    """Bracket the near-unit lapse ratio on the early-time outer branch."""
    mode = scale**d
    z = scale**(6 + 2*d)
    # E^(1/3) is the lapse at the fold. Evaluate there and grow the upper bound.
    lower = z**(1/3)
    def residual(x):
        return (x - 1)*sqrt(max(0, 1 - z/x**2)) - signed_charge*mode
    if residual(lower) >= 0:
        raise ValueError("Selected outer root is absent or at its fold")
    upper = max(2, 2 + abs(signed_charge)*mode)
    while residual(upper) < 0:
        upper *= 2
    for _ in range(80):
        mid = (lower + upper)/2
        if residual(mid) < 0:
            lower = mid
        else:
            upper = mid
    return (lower + upper)/2


def axis_coefficient(scale, w, charge, shear):
    """Return a_i² Ric(l,l)/a^d by differentiating the exact charged constraint."""
    d = 3*w
    mode = scale**d
    z = scale**(6 + 2*d)
    x = outer_root(scale, d, charge)
    speed = sqrt(1 - z/x**2)
    zprime = (6 + 2*d)*z
    # Primes here are derivatives with respect to log a.
    xprime = (d*charge*mode + (x-1)*zprime/(2*x*x*speed)) / (
        speed + (x-1)*z/(x**3*speed))
    shear2 = sum(c*c for c in shear)*(mode/x)**2
    fluid = 2/x**3 - 1/x**2
    h2 = (1 + z*fluid + shear2)/6
    h2prime = (zprime*fluid + z*(2/x**3 - 6/x**4)*xprime
               + 2*shear2*(d-xprime/x))/6
    return ((3+d-xprime/x)*sqrt(h2)*shear[0]/x - (h2prime+shear2)/mode)


if __name__ == "__main__":
    shear = (0.12, -0.05, -0.07)
    for w in (1/3, 2/3, 0.8):
        a = 0.001
        neutral = axis_curvature(a, w, shear)[1]/a**(3*w)
        assert abs(axis_coefficient(a, w, 0, shear) - neutral) < 1e-12
        limit = (3+3*w)*shear[0]/sqrt(6)
        for charge in (-2, 2):
            values = [axis_coefficient(scale, w, charge, shear) for scale in (a, a/10)]
            assert abs(values[1]-limit) < abs(values[0]-limit)
            print(f"w={w:.4f}, signed charge {charge:+d}, scaled axis Ricci "
                  f"{values[0]:.10f} -> {values[1]:.10f}, limit {limit:.10f}")

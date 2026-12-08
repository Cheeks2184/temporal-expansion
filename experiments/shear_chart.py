"""Oblique-ray coefficient in the exact zero-charge shear family, k=M=B=1."""
from math import expm1, log1p, sqrt

from experiments.material_past import axis_curvature


def mixed_coefficient_shift(scale, w, shear, momentum, steps=256):
    """Compute g_lambda,v + 1. Integrate d(log l_i) after t=(a'/a)^(3w)."""
    norm = sqrt(sum(p*p for p in momentum))
    if len(momentum) != 3 or not norm or steps < 1:
        raise ValueError("Require a nonzero spatial momentum and positive panel count")
    d = 3*w
    # After this substitution all stations share one bounded scalar integral.
    reciprocal_h = []
    for j in range(steps):
        t = (j+0.5)/steps
        hubble, _ = axis_curvature(scale*t**(1/d), w, shear)
        reciprocal_h.append(1/hubble)
    integral = scale**d * sum(reciprocal_h)/(d*steps)
    # Avoid loss of the anisotropic difference from -1 near the null surface.
    chi_squared_minus_one = sum((p/norm)**2 * expm1(-2*c*integral)
                                for p,c in zip(momentum, shear))
    return -expm1(-0.5*log1p(chi_squared_minus_one))


if __name__ == "__main__":
    for w in (2/3, 5/6):
        d = 3*w
        for a in (0.1, 0.03, 0.01):
            shift = mixed_coefficient_shift(a, w, (0.02,-0.01,-0.01), (1,2,3))
            print(f"w={w:.5f}, a={a:g}, (g_lambda,v+1)/a^d={shift/a**d:.9f}")

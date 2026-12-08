"""Oblique affine tides for the zero-charge bounded oscillatory critical law."""
from math import cosh, exp, sqrt, tanh

from experiments.critical_density import oscillating_law


def background(log_scale, shear, epsilon):
    # H*=1, X=1. Differentiate H² with respect to ln(a) to obtain 2 Hdot.
    ratio, w, _ = oscillating_law(log_scale, epsilon)
    q = exp(-2*log_scale)*ratio
    z = exp(-6*log_scale)*q*q
    hubble = sqrt(1 + z + shear**2*q*q/3)
    hubble_dot = 3*(1+w)*z + w*shear**2*q*q
    return q, hubble, hubble_dot, w


def scaled_tides(log_scale, shear=0.7, epsilon=0.3):
    q, hubble, hubble_dot, w = background(log_scale, shear, epsilon)
    # β=∫_L^∞ q/H dL. Integrate β/q(L) for numerical dynamic range.
    intervals, span = 1024, 24
    integrand = []
    for i in range(intervals + 1):
        other_q, other_h, _, _ = background(log_scale+span*i/intervals, shear, epsilon)
        weight = 1 if i in (0, intervals) else (4 if i % 2 else 2)
        integrand.append(weight * other_q / (q * other_h))
    beta = q * sum(integrand)*span/(3*intervals)
    d_over_q = -shear*tanh(2*shear*beta)/q
    chi2 = cosh(2*shear*beta)
    first = -hubble_dot/q**2 + hubble*d_over_q
    second = -hubble_dot/q**2 + (3*w+2)*hubble*d_over_q - 2*shear**2
    return chi2*first/shear**2, chi2*second/shear**2


if __name__ == "__main__":
    for log_scale in (7, 30, 90):
        result = scaled_tides(log_scale)
        print("ln(1/a)", log_scale, "affine tides / (s² a² R²)", result)
    assert abs(result[0]+5/3) < 0.001 and abs(result[1]+20/3) < 0.001

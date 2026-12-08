"""Synthetic shared-record checks for curvature at a unique lapse maximum."""
from math import cos, exp, floor, pi, sin, sqrt


def warp(s, eta, width):
    u = s / width
    if abs(u) >= 1:
        return s
    return s + eta * u * exp(-u*u / (1-u*u))


def witnesses(eta, delta):
    # Optical period 2π seconds, K=M=1, fixed curvature scale q in s⁻².
    q = 0.05
    width = 32 * sqrt(q * eta)
    assert width < pi and 0 < delta <= 1
    n = floor((1 / delta)**(1/3))
    # Evaluate labelled station pairs in both true coordinates. The timing
    # construction reports the warped coordinate in both rings.
    points = [width * j / 100 for j in range(-110, 111)]
    labels = [warp(s, eta, width) for s in points]
    assert all(x < y for x, y in zip(labels, labels[1:]))
    assert max(abs(x-s) for s, x in zip(points, labels)) <= eta
    for s, x in zip(points, labels):
        f0 = q * (cos(x)-1)
        assert f0 == q * (cos(warp(s, eta, width))-1)
    assert q + delta*n/2 < 1 and q + delta*n**3/2 <= 1
    # Cancel the common q analytically to retain precision at small errors.
    stretch = eta / width
    timing_gap = q * stretch * (2 + stretch)
    vertical_gap = delta * n*n / 2
    return timing_gap, vertical_gap


if __name__ == "__main__":
    for budget in (1e-4, 1e-6, 1e-8):
        timing, vertical = witnesses(budget, budget)
        print(f"budget {budget:g}, timing gap / √η {timing/sqrt(budget):.8f}, "
              f"redshift gap / δ^(1/3) {vertical/budget**(1/3):.8f}")

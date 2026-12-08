"""Separated lens coefficients and radio/gamma interimage delay comparison."""
import json
from math import asinh, hypot, isclose, log, sqrt
from statistics import NormalDist

from experiments.ptb_clock import DATA


def point_delay(q):
    # Source offset one, in photon Einstein-angle units.
    return sqrt(1 + 4 * q) / 2 + 2 * q * asinh(1 / (2 * sqrt(q)))


def verify():
    for q in (0.5, 0.98, 1., 1.02, 2.):
        root = sqrt(1 + 4 * q)
        pos, neg = (1 + root) / 2, (1 - root) / 2
        assert isclose(-pos * neg, q)
        def fermat(x):
            return (x - 1)**2 / 2 - q * log(abs(x))
        assert isclose(fermat(neg) - fermat(pos), point_delay(q))
        a = point_delay(1) / point_delay(q)
        print("matched point delays, geometric and potential scales", a, a * q)

    # For a singular isothermal sphere the geometric contributions at its
    # two images are equal even when the two coefficients are independent.
    source, theta_e, b = 0.2, 1., 1.3
    for a in (0.6, 1., 2.):
        pos, neg = source + b * theta_e / a, source - b * theta_e / a
        def arrival(x):
            return a * (x - source)**2 / 2 - b * theta_e * abs(x)
        assert neg < 0 < pos
        assert isclose(arrival(neg) - arrival(pos), 2 * b * theta_e * source)

    record = json.loads((DATA / 'b0218-delays.json').read_text())
    x, y = (record[k]['estimate'] for k in ('radio', 'gamma'))
    sx, sy = (record[k]['sigma'] for k in ('radio', 'gamma'))
    z = NormalDist().inv_cdf(0.975)
    # Invert (y-r*x)^2 <= z^2*(sy^2+r^2*sx^2); x is well away from zero.
    a = x*x - (z*sx)**2
    c = y*y - (z*sy)**2
    assert a > 0
    roots = [(x*y + sign * sqrt((x*y)**2 - a*c)) / a for sign in (-1, 1)]
    print("difference days, independent standard errors", y-x, (y-x)/hypot(sx, sy))
    print("delay magnitude ratio, conditional 95% interval", y/x, roots)


if __name__ == "__main__":
    verify()

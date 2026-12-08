"""Exact multiplicative difference constraints for a common lensed source."""
import json
from datetime import date
from fractions import Fraction
from math import gcd, log, sqrt

from experiments.ptb_clock import DATA


def feasible(days, ratios, lag, rate_base):
    """Check a fixed centiday lag at L=log(rate_base)/4 with gain ratio 3.6."""
    unit = gcd(100, lag)
    power = 400 // unit
    now = [100 * t // unit for t in days]
    past = [t - lag // unit for t in now]
    return check_encoded_knots([rate_base ** k for k in now],
                               [rate_base ** k for k in past],
                               [(r / Fraction(18, 5)) ** power for r in ratios])


def check_encoded_knots(now, past, image_scales):
    """Knots encode exp(power*L*t); labels encode exp(power*f(t))."""
    knots = sorted(set(now + past))
    edges = []
    for u, v in zip(knots, knots[1:]):
        scale = v / u
        edges.extend([(u, v, scale), (v, u, scale)])
    for u, v, scale in zip(past, now, image_scales, strict=True):
        edges.extend([(u, v, scale), (v, u, 1/scale)])

    # A product below one around a cycle would contradict positivity. Start
    # from a super-source of weight one and relax multiplicative upper bounds.
    values = dict.fromkeys(knots, Fraction(1))
    for _ in knots:
        changed = False
        for u, v, scale in edges:
            candidate = values[u] * scale
            if candidate < values[v]:
                values[v] = candidate
                changed = True
        if not changed:
            return all(values[v] <= values[u] * scale for u, v, scale in edges)
    return False


def check():
    rows = json.loads((DATA / 'b0218-vlba.json').read_text())['rows']
    dates = [date.fromisoformat(row[0]) for row in rows]
    days = [(t - dates[0]).days for t in dates]
    ratios = [Fraction(a, b) for _, a, _, b, _ in rows]
    base = ratios[dates.index(date(2012, 11, 13))] / ratios[dates.index(date(2012, 11, 15))]
    for lag in (1130, 1146):
        assert feasible(days, ratios, lag, base)
    assert not feasible([0, 1], [Fraction(1), Fraction(2)], 20, Fraction(1))
    print("minimum log-source slope over both delays", log(base) / 4)
    print("constant ratio and max log-ratio error", sqrt(min(ratios)*max(ratios)),
          log(max(ratios)/min(ratios))/2)
    lower = max(Fraction(a-ea, b+eb) for _, a, ea, b, eb in rows)
    upper = min(Fraction(a+ea, b-eb) for _, a, ea, b, eb in rows)
    assert lower <= upper
    print("one quoted error per flux, feasible constant ratio", lower, upper)


if __name__ == "__main__":
    check()

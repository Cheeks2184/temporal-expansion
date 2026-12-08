"""Annual clock contrasts with bounded seasonal bias and Gaussian campaign noise."""
from itertools import accumulate
import json
from math import cos, hypot, isclose, pi, sin
from statistics import NormalDist

from experiments.annual_clocks import CALIBRATION, clock_rows
from experiments.clock_transfer import PTB_DELTA_K
from experiments.european_tide import dot, normalized, reject
from experiments.orbital_clock import ECCENTRICITY
from experiments.ptb_clock import DATA
from experiments.seasonal_slope import ACTIVE_ARCS, annual_certificate


def seasonal_gain(phases, weights, period):
    # A constant shift of all prefix sums has no effect on a cyclic
    # waveform. Minimizing over that shift gives its sharp slope multiplier.
    ordered = sorted(zip(phases, weights, strict=True))
    points, coefficients = zip(*ordered)
    arcs = [(b-a) % period for a, b in zip(points, points[1:] + points[:1])]
    flows = list(accumulate(coefficients))
    return min(sum(d * abs(f-m) for d, f in zip(arcs, flows)) for m in flows)


def half_width(sigma, bias):
    # Invert the exact least-covered endpoint of a fixed symmetric interval.
    cdf = NormalDist().cdf
    lo, hi = 0., bias + 2 * sigma
    for _ in range(60):
        mid = (lo + hi) / 2
        if cdf((mid-bias)/sigma) + cdf((mid+bias)/sigma) - 1 < .95:
            lo = mid
        else:
            hi = mid
    return hi


def compare():
    rows, _ = clock_rows()
    dates, values, errors, _ = zip(*rows)
    ephemeris = json.loads((DATA / 'ptb-solar-ranges.json').read_text())['rows']
    assert list(dates) == [t for t, _ in ephemeris]
    target = [(1/float(r)-1)/ECCENTRICITY for _, r in ephemeris]
    period = CALIBRATION['period_days']
    x = [(t-CALIBRATION['perihelion_mjd'])/period for t in dates]
    nuisance = [[1.] * len(x), x, [cos(2*pi*t) for t in x], [sin(2*pi*t) for t in x]]
    basis = []
    for column in nuisance:
        basis.append(normalized(reject([z/e for z,e in zip(column, errors)], basis)))
    response = reject([z/e for z,e in zip(target, errors)], basis)
    info = dot(response, response)
    gls = [z/(e*info) for z,e in zip(response, errors)]

    slope, _, multipliers = annual_certificate(list(zip(dates, target)), period)
    least_bias = [0.] * len(x)
    for (t, u, sign), weight in zip(ACTIVE_ARCS, multipliers, strict=True):
        increment = sign * weight / (((u-t) % period) * slope)
        least_bias[dates.index(t)] -= increment
        least_bias[dates.index(u)] += increment

    factor = 1e-18 / (PTB_DELTA_K * CALIBRATION['fractional_potential_semiamplitude'])
    for label, c in [('GLS', gls), ('minimum-bias', least_bias)]:
        assert all(abs(dot(c,v)) < 1e-10 for v in nuisance)
        assert isclose(dot(c,target), 1., abs_tol=1e-11)
        gain = seasonal_gain([t % period for t in dates], c, period)
        if label == 'minimum-bias':
            assert isclose(gain * slope, 1., abs_tol=1e-11)
        sigma = abs(factor)*hypot(*(w*e for w,e in zip(c,errors)))
        bias = gain * 0.01 * abs(factor)  # 1e-20 per day in the 1e-18 table units
        print(label, "k, standard error, gain (days), bias, 95% half-widths at zero and benchmark",
              dot(c, values)*factor, sigma, gain, bias, half_width(sigma,0), half_width(sigma,bias))


if __name__ == "__main__":
    compare()

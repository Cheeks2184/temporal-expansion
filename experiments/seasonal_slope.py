"""Sharp calibration requirements for a seasonal systematic on the PTB dates."""
import json
from itertools import combinations
from math import cos, dist, pi, sin

from experiments.annual_clocks import CALIBRATION
from experiments.european_tide import dot
from experiments.orbital_clock import ECCENTRICITY
from experiments.ptb_clock import DATA


ACTIVE_ARCS = ((58240, 57527, 1), (58036, 58865, 1),
               (58878, 58169, -1), (59052, 59081, -1))


def drift_limit(samples, period):
    # At a trial seasonal slope S every pair restricts the drift to
    # [rate - S*width, rate + S*width]. Test their joint intersection.
    pairs = []
    for (t, g), (u, h) in combinations(sorted(samples), 2):
        elapsed = u-t
        phase = elapsed % period
        pairs.append(((h-g)/elapsed, min(phase, period-phase)/elapsed, (t, u)))
    threshold = 0.
    for v, w, _ in pairs:
        for other, width, _ in pairs:
            if w+width == 0:
                if v != other:
                    return float("inf"), None
            else:
                threshold = max(threshold, (v-other)/(w+width))
    lo = max(v-threshold*w for v, w, _ in pairs)
    hi = min(v+threshold*w for v, w, _ in pairs)
    assert lo <= hi+1e-12
    return threshold, (lo+hi)/2


def solve(matrix, rhs):
    """Solve the small active-edge certificate by Gaussian elimination."""
    rows = [list(row)+[value] for row, value in zip(matrix, rhs, strict=True)]
    for i in range(len(rows)):
        pivot = max(range(i, len(rows)), key=lambda j: abs(rows[j][i]))
        rows[i], rows[pivot] = rows[pivot], rows[i]
        scale = rows[i][i]
        if abs(scale) < 1e-12:
            raise ValueError("singular edge certificate")
        rows[i] = [v/scale for v in rows[i]]
        for j, row in enumerate(rows):
            if j != i:
                rows[j] = [v-row[i]*u for v, u in zip(row, rows[i], strict=True)]
    return [row[-1] for row in rows]


def annual_certificate(samples, period):
    # The reviewed active edges identify a candidate. All eleven inequalities
    # and a nonnegative dual bound must pass before reporting the optimum.
    ordered = sorted(samples, key=lambda row: (row[0]-CALIBRATION["perihelion_mjd"]) % period)
    edges = {}
    for (t, g), (u, h) in zip(ordered, ordered[1:]+ordered[:1]):
        arc = (u-t) % period
        a, b = [2*pi*(epoch-CALIBRATION["perihelion_mjd"])/period for epoch in (t, u)]
        edges[t, u] = ([(u-t)/arc, (cos(b)-cos(a))/arc, (sin(b)-sin(a))/arc], (h-g)/arc)
    system, rhs = [], []
    for t, u, sign in ACTIVE_ARCS:
        columns, target = edges[t, u]
        system.append([sign*v for v in columns]+[1.])
        rhs.append(sign*target)
    *coeff, slope = solve(system, rhs)
    weights = solve(zip(*system), [0., 0., 0., 1.])
    assert min(weights)>0 and abs(sum(weights)-1)<1e-12
    assert dist([dot(weights, col) for col in zip(*system)], [0, 0, 0, 1])<1e-12
    assert abs(dot(weights, rhs)-slope)<1e-12
    assert max(abs(g-dot(col, coeff)) for col, g in edges.values()) <= slope+1e-12
    return slope, coeff, weights


if __name__ == "__main__":
    period = CALIBRATION["period_days"]
    ranges = json.loads((DATA/"ptb-solar-ranges.json").read_text())["rows"]
    samples = [(t, (1/float(r)-1)/ECCENTRICITY) for t, r in ranges]
    print("free drift: minimum slope per day and fitted drift", drift_limit(samples, period))
    print("free drift and annual sinusoid: slope, coefficients, dual weights",
          annual_certificate(samples, period))
    assert drift_limit([(0, 1), (2, 3), (4, 5)], 2) == (0., 1.)
    assert drift_limit([(0, 0), (2, 1), (4, 3)], 2)[0] == float("inf")

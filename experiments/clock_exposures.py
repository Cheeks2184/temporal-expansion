"""Annual quadrature design on the PTB Yb+ E3/Sr exposure summaries."""
import csv
from datetime import date, timedelta
from cmath import exp
import gzip
from hashlib import sha256
from math import asin, cos, hypot, pi, sin, sqrt

from experiments.ptb_clock import DATA

W = 2*pi/365.25
ROUND = .05
RATIO = 1.4959916185449


def load():
    raw = gzip.decompress((DATA/'ptb-e3-sr.tsv.gz').read_bytes())
    assert sha256(raw).hexdigest() == '7de56b6e309620a0c69f60af7e7d3586caf09e99b02ed8ae2694b4c6437a5350'
    table = list(csv.reader(raw.decode('utf-8-sig').splitlines(), delimiter='\t'))[1:]
    rows = []
    missing, reversed_windows = 0, []
    for i, (center, start, end, _, _, sigma) in enumerate(table, 1):
        if not start or not end:
            missing += 1
            continue
        c, a, b = map(float, (center, start, end))
        if a > b:
            reversed_windows.append(i)
            continue
        assert a <= c <= b
        rows.append((c, a, b, float(sigma)/RATIO))
    assert len(rows) == 94 and missing == 12 and reversed_windows == [104]
    return rows


def envelope(c, a, b):
    # Padded support and possible first moment, conditional on nearest rounding.
    lo, hi = a-ROUND, b+ROUND
    mu = min(c+ROUND, max(c-ROUND, (lo+hi)/2))
    variance = (mu-lo)*(hi-mu)
    upper = 2*sin(W*ROUND/2) + W*W*variance/2
    # A feasible two-point distribution on the printed, unpadded endpoints.
    if a == b:
        return upper, 0.
    mix = ((b-c)*exp(1j*W*(a-c))+(c-a)*exp(1j*W*(b-c)))/(b-a)
    return upper, abs(mix-1)


def sharp_rounded_longest(c, a, b):
    # A candidate larger than this endpoint witness points near the negative
    # real axis. Its projection of exp(iWt) is convex across this short arc.
    lo, hi = a-c-ROUND, b-c+ROUND
    def endpoint_mean(mu, left, right):
        return ((hi-mu)*left + (mu-lo)*right)/(hi-lo)
    means = (-ROUND, ROUND)
    witness = max(abs(endpoint_mean(mu, exp(1j*W*lo), exp(1j*W*hi))-1)
                  for mu in means)
    third_moment = max(endpoint_mean(mu, abs(lo)**3, abs(hi)**3) for mu in means)
    imag_bound = W*ROUND + W**3*third_moment/6
    assert imag_bound < witness
    assert W*max(abs(lo), abs(hi)) + asin(imag_bound/witness) < pi/2
    return witness


def design(rows, grouping, break_at=None):
    weights = [s**-2 for _, _, _, s in rows]
    weight_sum = sum(weights)
    weights = [w/weight_sum for w in weights]
    times = [c for c, _, _, _ in rows]
    years = [(date(1858, 11, 17)+timedelta(days=int(t))).year for t in times]
    if grouping == 'year':
        groups = years
    elif grouping == 'era':
        groups = [year < 2018 for year in years]
    else:
        groups = [0]*len(times)
    if break_at is not None:
        groups = [(g, i >= break_at) for i,g in enumerate(groups)]

    def dot(x, y):
        return sum(w*a*b for w,a,b in zip(weights, x, y, strict=True))

    def remove_offsets(x):
        means = {}
        for g in set(groups):
            keep = [i for i,k in enumerate(groups) if k == g]
            means[g] = sum(weights[i]*x[i] for i in keep)/sum(weights[i] for i in keep)
        return [v-means[g] for v,g in zip(x,groups)]

    t = remove_offsets([c-times[0] for c in times])
    ss = dot(t,t)
    cols = []
    for harmonic in (cos, sin):
        x = remove_offsets([harmonic(W*(c-times[0])) for c in times])
        slope = dot(x,t)/ss
        cols.append([v-slope*u for v,u in zip(x,t)])
    x, y = cols
    xx, xy, yy = dot(x,x), dot(x,y), dot(y,y)
    singular = sqrt((xx+yy-hypot(xx-yy,2*xy))/2)
    budgets = [envelope(c,a,b)[0] for c,a,b,_ in rows]
    change = sqrt(dot(budgets,budgets)) + ROUND/sqrt(ss)
    assert singular > change
    # Weights before normalization use fractional ratio units of 1e-18.
    return singular, change, 1/(sqrt(weight_sum)*singular)


def verify():
    rows = load()
    errors = [envelope(c,a,b) for c,a,b,_ in rows]
    assert all(u >= lower for u,lower in errors)
    largest = max(range(len(rows)), key=lambda i: errors[i][0])
    c,a,b,_ = rows[largest]
    print('94 coherent windows; largest at', c, 'width (days)', b-a)
    print('uniform rounded upper and attainable nominal two-endpoint loss', errors[largest])
    sharp = sharp_rounded_longest(c,a,b)
    assert sharp > max(u for i,(u,_) in enumerate(errors) if i != largest)
    print('sharp rounded worst annual response error', sharp)
    for grouped in ('common', 'era', 'year'):
        print('offset grouping', grouped, 'weak singular value, perturbation, weak-axis sigma (1e-18)',
              design(rows, grouped))

    # Row-order changepoint sensitivity; no ratio residual enters the selection.
    candidates = []
    for i in range(1, len(rows)):
        if rows[i-1][0] < rows[i][0]:
            singular, change, _ = design(rows, 'year', i)
            candidates.append((singular-change, rows[i][0], singular, change))
    print('worst lower singular bound with one additional row split', min(candidates))


if __name__ == '__main__':
    verify()

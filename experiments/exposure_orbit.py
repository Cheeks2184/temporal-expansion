"""Solar-template information with common exposure kernels for all design columns."""
from datetime import date, timedelta
import gzip
import json
from math import cos, hypot, sin, sqrt

from experiments.clock_exposures import load, envelope, W, ROUND, DATA
from experiments.seasonal_slope import solve

E = .0167
DT = 69.184/86400
START = -3248
YEAR = 365.25


def read_blocks():
    raw = json.loads(gzip.decompress((DATA/'e3-sr-range-blocks.json.gz').read_bytes()))
    return {int(k): [x*1e-30 for x in v] for k,v in raw.items()}


def key(t):
    return START+4*int((t-START)//4)


def value(coeff, x):
    return sum(v*x**j for j,v in enumerate(coeff))


def potential(blocks, t, start=None):
    start = key(t+DT) if start is None else start
    q = value(blocks[start], (t+DT-start-2)/2)
    return (q**-.5-1)/E


def row_error(blocks, c, a, b, drift, hc, hs):
    # Subtract the fitted fundamental BEFORE bounding the variation of the
    # solar column. An individual exposure averages all four terms together.
    low, high = a-ROUND, b+ROUND
    max_slope = 0.
    jumps = 0.
    last = None
    for start in range(key(low+DT), key(high+DT)+1, 4):
        coeff = blocks[start]
        mid = start+2-DT
        qmin = coeff[0]-sum(map(abs,coeff[1:]))-1e-13
        assert qmin > .95
        q1 = sum(i*abs(v)/2 for i,v in enumerate(coeff)) + 1e-13
        q2 = sum(i*(i-1)*abs(v)/4 for i,v in enumerate(coeff)) + 1e-13
        assert .5*q1*qmin**-1.5/E < .1  # normalized potential per day
        curve = (.75*q1*q1*qmin**-2.5 + .5*q2*qmin**-1.5)/E
        slope = -coeff[1]/(4*E*coeff[0]**1.5)
        phase = W*(mid-58000)
        predicted = drift/YEAR+W*(-hc*sin(phase)+hs*cos(phase))
        max_slope = max(max_slope, abs(slope-predicted)+2*(curve+W*W*hypot(hc,hs)))
        if last is not None:
            jumps += abs(potential(blocks,start-DT,last)-potential(blocks,start-DT,start))
        last = start
    # The 1e-8 margin covers the small TDB-TT offset at either boundary,
    # including any tiny adjacent-record discontinuity (checked in verify).
    return max_slope*max(c-low,high-c)+jumps+1e-8


def analysis(rows, blocks, grouped):
    n = len(rows)
    weights = [s**-2 for _,_,_,s in rows]
    weight_sum = sum(weights)
    weights = [w/weight_sum for w in weights]
    def dot(x,y):
        return sum(w*v*u for w,v,u in zip(weights,x,y,strict=True))
    times = [r[0] for r in rows]
    years = [(date(1858,11,17)+timedelta(days=int(t))).year for t in times]
    categories = years if grouped else [0]*n
    cols = [[float(y==k) for y in categories] for k in sorted(set(categories))]
    cols.extend([[(t-58000)/YEAR for t in times],
                 [cos(W*(t-58000)) for t in times], [sin(W*(t-58000)) for t in times]])
    gram = [[dot(u,v) for v in cols] for u in cols]
    g = [potential(blocks,t) for t in times]
    beta = solve(gram,[dot(v,g) for v in cols])
    residual = [v-sum(b*x for b,x in zip(beta,row)) for v,row in zip(g,zip(*cols))]
    nominal = sqrt(dot(residual,residual))
    errors = [row_error(blocks,c,a,b,*beta[-3:]) for c,a,b,_ in rows]
    dr = sqrt(dot(errors,errors))
    # 1/sqrt(trace(G^-1)) is a lower bound for the first singular value
    # from the bottom. Common exposure variation rotates its column space.
    size = len(cols)
    trace = sum(solve(gram,[float(k==j) for k in range(size)])[j] for j in range(size))
    harmonic = [envelope(c,a,b)[0] for c,a,b,_ in rows]
    angle = sqrt(trace*(dot(harmonic,harmonic)+(ROUND/YEAR)**2))
    lo,hi = nominal*(1-angle)-dr, nominal+dr
    assert angle < 1 and lo > 0
    calibration = 1e-18/(sqrt(weight_sum)*6.01*1.65e-10)
    return nominal, dr, angle, lo, hi, calibration/hi, calibration/lo


def verify():
    rows = load()
    blocks = read_blocks()
    measured = json.loads((DATA/'e3-sr-solar-ranges.json').read_text())['rows_mjd_range_au']
    assert {c for c,_,_,_ in rows} == {c for c,_ in measured}
    difference = max(abs(potential(blocks,c)-(1/float(r)-1)/E) for c,r in measured)
    # Every padded boundary is farther than the possible TDB-TT correction
    # from a segment transition; internal joins have tiny one-sided jumps.
    for c,a,b,_ in rows:
        for t in (a-ROUND,b+ROUND,c):
            assert min((t+DT-START)%4,4-(t+DT-START)%4) > .003/86400
    for start in blocks:
        if start-4 in blocks:
            assert abs(potential(blocks,start-DT,start)-potential(blocks,start-DT,start-4)) < 1e-9
    print('DE440 vs DE441 at centers, maximum normalized potential difference',difference)
    assert difference < 1e-7
    for grouped in (False,True):
        print('year offsets',grouped,'norm, error, angle bound, bracket, sigma bracket',
              analysis(rows, blocks, grouped))


if __name__ == '__main__':
    verify()

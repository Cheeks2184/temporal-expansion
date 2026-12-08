"""Compare two published B0218+357 radio reductions with target-scan epochs."""
import csv
from datetime import date
from fractions import Fraction as F
from hashlib import sha256
import json
from math import log

from experiments.lensed_flux import check_encoded_knots
from experiments.ptb_clock import DATA


def load():
    meta = json.loads((DATA / 'bc214-products.json').read_text())
    raw = (DATA / 'bc214-target-windows.csv').read_bytes()
    assert sha256(raw).hexdigest() == meta['tap_response_sha256']
    scans = {}
    for row in csv.DictReader(raw.decode().splitlines()):
        segment = row['obs_publisher_did'].split('_')[1]
        lo, hi = F(row['first_mjd']), F(row['last_mjd'])
        assert F(row['min_hz']) == 23772490000 and F(row['max_hz']) == 23820490000
        old = scans.get(segment, (lo, hi))
        scans[segment] = min(lo, old[0]), max(hi, old[1])
    table = json.loads((DATA / 'b0218-vlba.json').read_text())['rows']
    dates = [(date.fromisoformat(row[0])-date(1858, 11, 17)).days for row in table]
    ratios = [F(a, b) for _, a, _, b, _ in table]
    (x0, mjd0), (x1, mjd1) = meta['plot_axes']['x_mjd']
    (y0, r0), (y1, r1) = meta['plot_axes']['y_ratio']
    plot_dates, plot_ratios, caps = [], [], []
    for x, y, up, down in meta['plot_points']:
        plot_dates.append(round(mjd0 + F((x-x0)*(mjd1-mjd0), x1-x0)))
        ratio = r0 + F((y-y0)*(r1-r0), y1-y0)
        plot_ratios.append(ratio)
        caps.extend(F(size*(r1-r0), y1-y0)/ratio for size in (up, down))
    assert sorted(scans) == ['BC214'+chr(65+i) for i in range(16)]
    return dates, ratios, plot_dates, plot_ratios, caps, [scans[k] for k in sorted(scans)]


def sharp_printed(days, ratios, i, j):
    # Integer times and decimal trial delays permit exact rational edge tests.
    q = max(ratios[i], ratios[j]) / min(ratios[i], ratios[j])
    span = 2*(days[j]-days[i])
    for lag, units in ((113, 10), (573, 50)):
        now = [q**((t-days[0])*units) for t in days]
        assert check_encoded_knots(now, [v/q**lag for v in now],
                                   [(r/F(18, 5))**(span*units) for r in ratios])
    return log(q)/span


def averaged_figure_ceiling(windows, ratios, chart_units):
    # Fixed positive source levels for the delayed hulls, in arbitrary flux
    # units. The direct levels differ by R_i/m to reproduce a ratio R_i.
    m = F(3451168, 10**6)
    v = [785443, 772300, 818432, 789607, 802919, 857285, 804431, 835487,
         847481, 890041, 835448, 831787, 894875, 892901, 922708, 1000000]
    plateaus = []
    for i, r in enumerate(ratios):
        down, up = chart_units[i]
        plateaus.extend([(i, True, v[i], v[i]),
                         (i, False, v[i]*(r-F(3*down, 2006))/m, v[i]*(r+F(3*up, 2006))/m)])
    worst = F(0)
    for k, (i, past, low, high) in enumerate(plateaus):
        for j, other_past, low_j, high_j in plateaus[:k]:
            # The same delay shifts every delayed hull, including for i == j.
            offsets = [(int(past)-int(other_past))*d for d in (F('11.30'), F('11.46'))]
            lo = windows[j][0]-windows[i][1]+min(offsets)
            hi = windows[j][1]-windows[i][0]+max(offsets)
            gap = max(lo, -hi)
            assert gap > 0
            # log(large/small) <= large/small - 1 gives a rational certificate.
            worst = max(worst, (max(high/low_j, high_j/low)-1)/gap)
    return worst


def verify():
    dates, table, fig_dates, figure, caps, windows = load()
    assert [d-t for d, t in zip(fig_dates, dates)] == [13]*16
    assert [i for i, (d,w) in enumerate(zip(dates, windows)) if d != int(w[0])] == [4]
    assert int(windows[4][0])-dates[4] == 3
    diffs = [float(f-r) for f,r in zip(figure,table)]
    assert [i+1 for i,d in enumerate(diffs) if abs(d)>.01] == [2, 13, 14, 15, 16]
    print('figure minus table', [round(x,5) for x in diffs])
    print('plotted fractional half-errors, percent', float(min(caps)*100), float(max(caps)*100))
    for series, i, j in ((table,12,13), (figure,5,6)):
        print('printed point-date sharp rate', sharp_printed(dates, series, i, j))
        contrast = abs(log(series[i]/series[j]))
        far = windows[j][1]-windows[i][0]
        near = windows[j][0]-windows[i][1]
        print('scan-window two-date floors, far to near', contrast/(2*float(far)),
              contrast/(2*float(near)))
    for units, ceiling in ((1, F('0.024')), (2, F('0.026'))):
        cost = averaged_figure_ceiling(windows, figure, [(units, units)]*16)
        assert cost < ceiling
        print('whole-hull figure witness, chart units and cost', units, float(cost))
    points = json.loads((DATA / 'bc214-products.json').read_text())['plot_points']
    caps_by_point = [(down, up) for _, _, up, down in points]
    cap_cost = averaged_figure_ceiling(windows, figure, caps_by_point)
    assert cap_cost < F('0.03038')
    print('whole-hull ceiling over all plotted caps', float(cap_cost))
    # Only integer reporting resolution is varied here, independently of the
    # observational flux uncertainties. Use the least possible table contrast.
    for delta in (F(0), F(1,2), F(1)):
        q = (652-delta)*(171-delta)/((160+delta)*(611+delta))
        table_floor = log(q) / (2*float(windows[13][1]-windows[12][0]))
        assert table_floor > 0.0287
        print('table rounding (mJy), all-kernel floor', float(delta), table_floor)


if __name__ == '__main__':
    verify()

"""The complete delay set for the nominal 22 GHz fluxes at their common slope floor."""
from datetime import date
from fractions import Fraction
import json
from math import log

from experiments.lensed_flux import check_encoded_knots
from experiments.ptb_clock import DATA


def feasible_regions():
    rows = json.loads((DATA / 'b0218-vlba.json').read_text())['rows']
    dates = [date.fromisoformat(row[0]) for row in rows]
    days = [(t-dates[0]).days for t in dates]
    ratios = [Fraction(a, b) for _, a, _, b, _ in rows]
    q = ratios[12] / ratios[13]
    first_four = ratios[12] * ratios[14] / (ratios[13] * ratios[15])
    second_four = ratios[6] * ratios[14] / (ratios[7] * ratios[15])

    # Store W=Q^delay. The sharp boundaries are all rational in this
    # coordinate even when the corresponding delays are irrational.
    regions = [((max(ratios)/min(ratios))**2, q**12/first_four**2),
               (q**6 * first_four**2, q**41/second_four**2),
               (q**33 * second_four**2, q**max(days))]
    assert q**7 < regions[0][1] < q**8 and q**10 < regions[1][0] < q**11
    assert q**36 < regions[1][1] < q**37 < regions[2][0] < q**38
    # A change of order occurs only if a delayed date crosses a direct date.
    order_changes = {q**abs(t-u) for t in days for u in days}
    present = [q**t for t in days]
    checks = 0
    for low, high in regions:
        for w in sorted({low, high} | {x for x in order_changes if low <= x <= high}):
            mag4 = Fraction(18, 5)**4
            if w == regions[0][0]:
                mag4 = (max(ratios) * min(ratios))**2
            elif w == q**7:
                mag4 = Fraction(7, 2)**4
            assert check_encoded_knots(present, [v/w for v in present],
                                       [r**4/mag4 for r in ratios])
            checks += 1
    return checks, [(log(lo)/log(q), log(hi)/log(q) if i < 2 else float('inf'))
                    for i, (lo, hi) in enumerate(regions)]


if __name__ == "__main__":
    checks, ranges = feasible_regions()
    print("exactly checked endpoints", checks, "positive-delay components (days)", ranges)

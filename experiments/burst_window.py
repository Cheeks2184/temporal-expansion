"""Project finite emission-window and rectangular event uncertainties onto dispersion."""
import json
from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations
from pathlib import Path

DATA = Path(__file__).resolve().parents[1]/"data"


@dataclass(frozen=True)
class Event:
    label: int
    earliest: Fraction
    latest: Fraction
    min_inverse_square: Fraction
    max_inverse_square: Fraction


def candidates(sigma=0, recoil=True):
    raw = json.loads((DATA/"sn1987a-kamiokande.json").read_text(), parse_float=Fraction)
    selected = []
    for label, time, hits, lepton, lepton_err, neutrino, neutrino_err in raw["events"]:
        if hits < 20:
            continue
        energy, err = (neutrino, neutrino_err) if recoil else (lepton+Fraction("1.3"), lepton_err)
        lo, hi = energy-sigma*err, energy+sigma*err
        if lo <= 0:
            raise ValueError("The energy interval must be strictly positive")
        selected.append(Event(label, time, time, Fraction(1, hi**2), Fraction(1, lo**2)))
    return selected


def feasible(events, width):
    """Exact half-line intersection. None as upper endpoint means unbounded."""
    if not events or width < 0:
        raise ValueError("Require events and a nonnegative width")
    return intersect_half_lines((j.min_inverse_square-i.max_inverse_square,
                                 width+j.latest-i.earliest)
                                for i in events for j in events)


def intersect_half_lines(constraints):
    """Intersect k≥0 with signed slope*k≤bound inequalities."""
    lower, upper = Fraction(0), None
    for slope, bound in constraints:
        if slope > 0:
            cap = bound/slope
            upper = cap if upper is None else min(upper, cap)
        elif slope < 0:
            lower = max(lower, bound/slope)
        elif bound < 0:
            return None
    if upper is not None and lower > upper:
        return None
    return lower, upper


def allowed_union(events, width, omissions=0):
    """Return disjoint closed intervals. Deleting exactly b covers ≤b deletions."""
    if not 0 <= omissions < len(events):
        raise ValueError("Retain at least one event")
    intervals = []
    for kept in combinations(events, len(events)-omissions):
        region = feasible(kept, width)
        if region is not None:
            intervals.append(region)
    merged = []
    for lo, hi in sorted(intervals, key=lambda pair: pair[0]):
        if not merged or (merged[-1][1] is not None and lo > merged[-1][1]):
            merged.append((lo, hi))
        elif merged[-1][1] is not None:
            merged[-1] = (merged[-1][0], None if hi is None else max(hi, merged[-1][1]))
    return merged


if __name__ == "__main__":
    for name, ids, width in (("full", range(1, 13), 13), ("prompt", range(1, 10), 4)):
        for sigma in (0, 1, 2, 3):
            rows = [r for r in candidates(sigma) if r.label in ids]
            for omissions in (0, 1):
                result = allowed_union(rows, width, omissions)
                print(name, width, sigma, omissions,
                      [(float(lo), None if hi is None else float(hi)) for lo, hi in result])

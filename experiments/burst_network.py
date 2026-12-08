"""Two detector clocks sharing one emission interval and one dispersion coefficient."""
import json
from fractions import Fraction

from experiments.burst_window import DATA, Event, candidates, intersect_half_lines


def imb(version, sigma, gain=Fraction(1)):
    raw = json.loads((DATA/"sn1987a-imb.json").read_text(), parse_float=Fraction)
    rows = raw[version]
    reference = rows[0][1]
    result = []
    for label, utc, energy, err in rows:
        lo, hi = gain*(energy-sigma*err), gain*(energy+sigma*err)
        if lo <= 0:
            raise ValueError("Energy box must be strictly positive")
        result.append(Event(label, utc-reference, utc-reference, 1/hi**2, 1/lo**2))
    return result, reference-35


def network_region(kam, ohio, width, relative):
    # r shifts all Ohio arrival times together. Profiling a single r
    # adds only the two cross-detector inequalities between epoch intervals.
    groups = (kam, ohio)
    constraints = []
    for i, left in enumerate(groups):
        for j, right in enumerate(groups):
            if i == j:
                adjustment = 0
            elif relative is None:
                continue
            else:
                adjustment = relative[1] if i == 0 else -relative[0]
            for x in left:
                for y in right:
                    constraints.append((y.min_inverse_square-x.max_inverse_square,
                                        width+y.latest-x.earliest+adjustment))
    return intersect_half_lines(constraints)


def relative_offsets(kam, ohio, width, k):
    def epochs(group):
        return (max(row.earliest-k*row.max_inverse_square for row in group)-width,
                min(row.latest-k*row.min_inverse_square for row in group))
    kl, ku = epochs(kam)
    il, iu = epochs(ohio)
    if kl > ku or il > iu:
        return None
    return kl-iu, ku-il


def ceiling(kam, ohio, relative, one_omission):
    # All deletions in this W=13 example admit k=0. Thus a union has no gaps.
    labels = [e.label for e in kam+ohio] if one_omission else [None]
    best = Fraction(-1)
    for omit in labels:
        a = [e for e in kam if e.label != omit]
        b = [e for e in ohio if e.label != omit]
        region = network_region(a, b, 13, relative)
        assert region is not None and region[0] == 0
        upper = region[1]
        if upper is None:
            return None, omit, None
        if upper > best:
            best, winner, offsets = upper, omit, relative_offsets(a, b, 13, upper)
    return best, winner, offsets


if __name__ == "__main__":
    halfwidth = Fraction("60.05")
    for version in ("early", "revised"):
        for sigma in (0, 1, 3):
            kam = candidates(sigma)
            ohio, center = imb(version, sigma)
            for omit in (False, True):
                for name, relative in (("free", None), ("reported", (center-halfwidth, center+halfwidth)),
                                       ("exact UTC control", (center, center))):
                    k, label, _ = ceiling(kam, ohio, relative, omit)
                    print(version, sigma, omit, name, None if k is None else float(k), label)
    for sigma in (0, 1):
        kam = candidates(sigma)
        ohio, center = imb("early", sigma)
        for omit in (False, True):
            _, _, (lo, hi) = ceiling(kam, ohio, None, omit)
            print("critical clock halfwidth", sigma, omit, float(max(0, lo-center, center-hi)))
    for gain in (Fraction("0.9"), Fraction("1.1")):
        ohio, center = imb("revised", 3, gain)
        for omit in (False, True):
            upper, label, _ = ceiling(candidates(3), ohio, (center-halfwidth, center+halfwidth), omit)
            print("three-error common incident-energy gain", float(gain), omit, float(upper), label)

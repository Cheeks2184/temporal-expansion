"""Pairwise feasibility, joint lower certificate and matching three-path profile."""
from fractions import Fraction
from math import log

from experiments.unequal_epochs import infimum

PATHS = [(Fraction("0.25"), Fraction("3.03")), (Fraction("0.5"), Fraction("2.55")),
         (Fraction(1), Fraction(2))]


def joint_example():
    targets = [(o*o-e*e)/2 for e, o in PATHS]
    delta = (targets[1]+targets[2]-targets[0])/sum(targets)
    optimal = [targets[0]*(1+delta), targets[1]*(1-delta), targets[2]*(1-delta)]
    endpoints = sorted({x for path in PATHS for x in path})
    widths = [log(y/x) for x, y in zip(endpoints, endpoints[1:])]
    common = float(optimal[2])/widths[2]
    middle_right = float(optimal[1]-2*optimal[2])/widths[3]
    profile = [common, common, common, middle_right, 0]
    assert 0 < middle_right < common
    for i, (e1, o1) in enumerate(PATHS):
        for e2, o2 in PATHS[i+1:]:
            assert infimum(e1, o1, e2, o2, 2) == 0
        path = sum(length*value for start, length, value in zip(endpoints, widths, profile)
                   if e1 <= start < o1)
        assert abs(path-float(optimal[i])) < 1e-14
    return targets, delta, profile


if __name__ == "__main__":
    targets, delta, profile = joint_example()
    print("tensor paths", [float(t) for t in targets])
    print("joint fractional error infimum", delta, float(delta))
    print("limiting bin averages", profile)

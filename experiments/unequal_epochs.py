"""Fractional travel-distance tests conditional on the tensor path windows."""
from math import exp, expm1, log, sqrt


def tensor_distance(start, end, q):
    length = log(end/start)
    return length if q == 0 else start**q*expm1(q*length)/q


def infimum(e1, o1, e2, o2, q):
    if not (0 < e1 < e2 < o2 and o1 > e1):
        raise ValueError("Require ordered emissions and positive paths")
    lower = log(min(o1, o2)/e1)/log(o2/e2)
    tensor_ratio = tensor_distance(e1, o1, q)/tensor_distance(e2, o2, q)
    return max(lower-tensor_ratio, 0)/(lower+tensor_ratio)


if __name__ == "__main__":
    e1, e2, o2 = 0.8, 0.9, 1.0
    critical = sqrt(e1**2+(o2**2-e2**2)*log(o2/e1)/log(o2/e2))
    print("later reception threshold, stiff tensor expansion", critical)
    for o1 in (0.99, 1, 1.01, critical, 1.03):
        print("o1", o1, "stiff-background infimum", infimum(e1, o1, e2, o2, 2))
    assert infimum(e1, 1, e2, o2, 2) > 0.0556
    assert infimum(e1, 1.03, e2, o2, 2) == 0
    # Reflection maps the growing and decaying integrands onto one another
    # on *both* symmetric windows, despite sustained opposite accelerations.
    for halfspan in (0.05, 0.12):
        start, end = exp(-halfspan), exp(halfspan)
        assert abs(tensor_distance(start, end, 2)-tensor_distance(start, end, -2)) < 1e-14

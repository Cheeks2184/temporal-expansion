"""Synthetic two-path returns on a staggered schedule in log proper time."""
from bisect import bisect_left, insort
from math import cos, expm1, floor, log1p, pi, sin

from experiments.winding_precision import ALPHA, BETA


def distance(nodes, point):
    i = bisect_left(nodes, point)
    return min(abs(node - point) for node in nodes[max(0, i-1):i+1])


def staggered_edges(lengths, h):
    # At the sum threshold the four fixed nodes also supply both last returns.
    nodes = sorted([0., *lengths, sum(lengths)])
    edges = []
    for length in lengths:
        end = sum(lengths) - length
        cells = floor(end / h)
        for j in range(cells):
            # Choose the most isolated candidate in the middle half of this cell.
            candidates = [(j + 0.25 + k / 64) * end / cells for k in range(33)]
            e = max(candidates, key=lambda x: min(distance(nodes, x),
                                                   distance(nodes, x + length)))
            edges.append((e, length))
            insort(nodes, e)
            insort(nodes, e + length)
    return edges, min(v-u for u, v in zip(nodes, nodes[1:]))


def jet(y, center, width, value, slope):
    # Compact C4 cardinal value/slope functions. Their support and zero jets
    # at its boundary let an individual reception be corrected independently.
    u = (y - center) / width
    if abs(u) >= 1:
        return 0., 0.
    base = (1 - u*u)**5
    coefficient = value + slope * (y - center)
    return coefficient * base, slope*base - coefficient*10*u*(1-u*u)**4/width


def replay(n, frequency_only):
    a, b = 2*pi, 2*pi*ALPHA
    anchors = (0., a, b, a+b)
    h = n**(-4/3 if frequency_only else -5/4)
    edges, clearance = staggered_edges((a, b), h)
    width = clearance / 4

    def ripple(y):
        u = n*y
        return (BETA/n**4 * (sin(2*u)/2 - sin(u)),
                BETA/n**3 * (cos(2*u) - cos(u)))

    jets = [(z, *ripple(z)) for z in anchors]

    def base(y):
        p, dp = ripple(y)
        for z, value, slope in jets:
            v, s = jet(y, z, 1/n, -value, -slope)
            p += v
            dp += s
        return p, dp

    # Holding the physical reception fixed requires a zero value correction
    # there. Its independent slope then removes the measured frequency shift.
    worst_time = worst_redshift = max_value_cost = max_slope_cost = 0.
    for e, length in edges:
        pe, de = base(e)
        nominal = e + length
        d = 0.
        if frequency_only:
            for _ in range(8):
                d = pe - base(nominal + d)[0]
        center = nominal + d
        pr, dr = base(center)
        value = 0. if frequency_only else pe - pr
        slope = expm1(d)*(1+de) + de - dr
        max_value_cost = max(max_value_cost, abs(value)/width**4)
        max_slope_cost = max(max_slope_cost, abs(slope)/width**3)
        assert abs(d) < width/4

        # Resolve the implicit return after adding the independent jet.
        actual = 0.
        for _ in range(10):
            y = nominal + actual
            actual = pe - base(y)[0] - jet(y, center, width, value, slope)[0]
        y = nominal + actual
        slope_at_y = base(y)[1] + jet(y, center, width, value, slope)[1]
        worst_time = max(worst_time, abs(actual))
        worst_redshift = max(worst_redshift, abs(actual + log1p(de) - log1p(slope_at_y)))
    assert all(max(map(abs, base(z))) < 1e-18 for z in anchors)
    assert worst_redshift < 2e-15 and (frequency_only or worst_time < 2e-15)
    return len(edges), clearance/h, max_value_cost, max_slope_cost, worst_time, worst_redshift


if __name__ == "__main__":
    for frequency_only in (False, True):
        for n in (5, 13, 34):
            print("frequency only" if frequency_only else "joint", n,
                  "acceleration", 3*BETA/n, "edges, clearance/h, jet costs, log errors",
                  replay(n, frequency_only))

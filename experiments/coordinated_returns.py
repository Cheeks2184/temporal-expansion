"""Synthetic finite winding-clock design and indistinguishable smooth history."""
from bisect import bisect_left
from math import sqrt

A = 1.0
B = (1 + sqrt(5)) / 2
PERIOD = A + B


def phase(index):
    return (index * A) % PERIOD


def orbit_schedule(steps):
    """Record the forward light pulse for each oriented edge, plus last returns."""
    edges = []
    for i in range(steps):
        x, y = phase(i), phase(i + 1)
        edges.append((x, A) if x < y else (y, B))
    return edges + [(B, A), (A, B)]


def distinct_phases(values):
    # Merge numerical copies of an identical theoretical phase on the circle.
    points = sorted(x % PERIOD for x in values)
    unique = []
    for x in points:
        if not unique or x - unique[-1] > 1e-11:
            unique.append(x)
    if len(unique) > 1 and PERIOD + unique[0] - unique[-1] < 1e-11:
        unique.pop()
    return unique


def gaps(points):
    return [y - x for x, y in zip(points, points[1:] + [points[0] + PERIOD])]


def hidden_history(edges):
    """Cut the two-sided orbit inside an unqueried interval on the circle."""
    endpoints = distinct_phases([0.] + [p for x, length in edges for p in (x, x + length)])
    width, start = max(zip(gaps(endpoints), endpoints))
    def first_cut(sign):
        i = sign
        while not width / 4 < (phase(i) - start) % PERIOD < 3 * width / 4:
            i += sign
        return i
    left, right = first_cut(-1), first_cut(1)
    all_points = sorted(phase(i) for i in range(left, right + 1))
    radius = min(width, min(gaps(all_points))) / 8
    centers = sorted(phase(i) for i in range(left + 1, right))
    def jets(x):
        # At most one compact C4 cubic germ contributes at any argument.
        x %= PERIOD
        i = bisect_left(centers, x)
        d = min(((x - c + PERIOD / 2) % PERIOD - PERIOD / 2
                 for c in (centers[i % len(centers)], centers[i - 1])), key=abs)
        u = d / radius
        if abs(u) >= 1:
            return 0., 0.
        v = 1 - u*u
        return (radius**4 * u**3 * v**5,
                radius**3 * (3*u*u*v**5 - 10*u**4*v**4))
    return radius, jets


def main():
    steps = 144
    edges = orbit_schedule(steps)
    launches = distinct_phases([x for x, _ in edges])
    radius, jets = hidden_history(edges)
    errors = [abs(jets(x)[k] - jets(x + length)[k])
              for x, length in edges for k in range(2)]
    # A second, staggered schedule tests the gap construction away from orbit nodes.
    irregular = [(length_limit * (i + offset) / count, length)
                 for length_limit, length, count, offset in
                 [(B, A, 72, .31), (A, B, 72, .67)] for i in range(count)]
    irregular += [(B, A), (A, B)]
    other_radius, other_jets = hidden_history(irregular)
    relative_residual = [max(abs(other_jets(x)[k] - other_jets(x + length)[k])
                             / other_radius**(4-k) for x, length in irregular)
                         for k in range(2)]
    print(f'{len(edges)} labeled pulses, {len(launches)} distinct launches, '
          f'minimum distinct launch gap {min(gaps(launches)):.9g}')
    print(f'net displacement {phase(steps):.9g}, exact-data coefficient '
          f'{phase(steps)/4:.9g} times M')
    print(f'coordinated hidden radius {radius:.9g}, acceleration gap {6*radius:.9g}, '
          f'maximum value/slope mismatch {max(errors):.3g}')
    print(f'staggered hidden radius {other_radius:.9g}, normalized value/slope '
          f'mismatches {relative_residual[0]:.3g}, {relative_residual[1]:.3g}')
    assert phase(steps) < .02 and max(errors) < 1e-14
    assert max(relative_residual) < 1e-9


if __name__ == '__main__':
    main()

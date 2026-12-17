#!/usr/bin/env python3
"""R2: independent combinatorial check of the forest integration order used for the partition
function upper bound Z_Q(b) <= (C b^{-g/2})^h  (wilson-moments.md (2)), which covariant-tail.md
section 3 imports for (i) mean action <= C(l^3 + l^4/X) and (ii) the conditional partition
function bound in the favourable-box estimate.

Cube with vertices {0..m}^4, tangential boundary links prescribed (both endpoints on the boundary).
Checks, for m = 2..6:
  * number of free links = 4 m (m-1)^3,
  * forest = first-direction links based at x_1 = 0..m-2 on interior transverse lines: (m-1)^4 links,
    each strictly interior vertex is the head of exactly one forest link,
  * h = 4m(m-1)^3 - (m-1)^4 remaining links, each assigned a retained plaquette (the paper's rule),
    assignments are injective,
  * in the stated integration order, when a link is integrated it occurs in exactly ONE retained
    plaquette that has not yet been removed (its own), exactly once, and no forest/boundary link
    is ever integrated.
"""
import itertools
import numpy as np


def run(m):
    V = range(m + 1)

    def on_bdry(x):
        return any(c in (0, m) for c in x)

    def link(x, k):
        y = list(x); y[k] += 1
        return (tuple(x), k) if y[k] <= m else None

    links = [(x, k) for x in itertools.product(V, repeat=4) for k in range(4) if x[k] < m]

    def head(l):
        x, k = l; y = list(x); y[k] += 1
        return tuple(y)

    free = [l for l in links if not (on_bdry(l[0]) and on_bdry(head(l)))]
    assert len(free) == 4 * m * (m - 1) ** 3, (len(free), 4 * m * (m - 1) ** 3)
    interior_transverse = lambda x: all(0 < c < m for c in x[1:])
    forest = [l for l in free if l[1] == 0 and l[0][0] <= m - 2 and interior_transverse(l[0])]
    assert len(forest) == (m - 1) ** 4
    heads = sorted(head(l) for l in forest)
    interior = sorted(x for x in itertools.product(V, repeat=4) if not on_bdry(x))
    assert heads == interior
    fs = set(forest)
    rest = [l for l in free if l not in fs]
    h = 4 * m * (m - 1) ** 3 - (m - 1) ** 4
    assert len(rest) == h

    def plaq_links(base, mu, nu):
        b = tuple(base)
        bm = list(b); bm[mu] += 1
        bn = list(b); bn[nu] += 1
        return [(b, mu), (tuple(bm), nu), (tuple(bn), mu), (b, nu)]

    owner = {}
    for (x, k) in rest:
        if k != 0:
            assert 1 <= x[0] <= m - 1
            base = list(x); base[0] -= 1
            P = ('p', tuple(base), 0, k)
        else:
            assert x[0] == m - 1
            base = list(x); base[1] -= 1
            P = ('p', tuple(base), 0, 1)
        owner[(x, k)] = P
    assert len(set(owner.values())) == h, "retained faces not distinct"
    # integration order: residual first-direction links, x_2 from m-1 down to 1; then the others, x_1 downward
    resid = sorted([l for l in rest if l[1] == 0], key=lambda l: -l[0][1])
    others = sorted([l for l in rest if l[1] != 0], key=lambda l: -l[0][0])
    order = resid + others
    alive = set(owner.values())
    contains = {}
    for P in alive:
        for l in plaq_links(P[1], P[2], P[3]):
            contains.setdefault(l, []).append(P)
    bad = 0
    for l in order:
        act = [P for P in contains.get(l, []) if P in alive]
        mult = plaq_links(owner[l][1], owner[l][2], owner[l][3]).count(l)
        if not (len(act) == 1 and act[0] == owner[l] and mult == 1):
            bad += 1
        alive.discard(owner[l])
    assert not alive
    # negative control: reverse the order of the second family (integrate upward in x_1)
    alive = set(owner.values()); bad_neg = 0
    for l in resid + others[::-1]:
        act = [P for P in contains.get(l, []) if P in alive]
        if not (len(act) == 1 and act[0] == owner[l]):
            bad_neg += 1
        alive.discard(owner[l])
    print(f"m={m}: free={len(free)} forest={len(forest)} h={h} retained faces distinct; "
          f"violations in stated order = {bad}; negative control (reversed order) violations = {bad_neg}")
    return bad


if __name__ == "__main__":
    tot = 0
    for m in range(2, 7):
        tot += run(m)
    print("ALL OK" if tot == 0 else "FAILURES")

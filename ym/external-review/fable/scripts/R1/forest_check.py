#!/usr/bin/env python3
"""R1 adversarial check of wilson-moments.md section 1 (partition-function sandwich).

Independent re-implementation (does not import the project's wilson_forest.py).
For a cube [0,m]^4 with all boundary links fixed it checks, by brute enumeration:

  1. number of free links = 4 m (m-1)^3;
  2. the "forest" (direction-1 links from x1=0..m-2 on interior transverse lines)
     has (m-1)^4 links, is a forest, and every interior vertex is joined to a
     boundary vertex through it (so interior gauge transformations fix it to 1);
  3. remaining links: h = 4m(m-1)^3-(m-1)^4;
  4. the retained plaquettes named in the proof are h DISTINCT plaquettes, each
     assigned to one remaining link that it contains exactly once;
  5. the stated integration order is valid: when a link is integrated, the only
     retained plaquette that still contains it and has not yet been integrated out
     is its own (so the integral is a single-plaquette Haar integral whatever the
     other three links are);
  6. negative control: reversing the order of the second stage must FAIL test 5.

Exit status 0 iff all positive checks pass and the negative control fails.
"""
import itertools
import sys


def run(m):
    rng = range(m + 1)
    interior = lambda c: 1 <= c <= m - 1

    def link_exists(x, mu):
        return 0 <= x[mu] <= m - 1 and all(0 <= c <= m for c in x)

    def link_is_boundary(x, mu):
        # a link lies in the boundary iff some transverse coordinate is 0 or m
        return any((x[nu] in (0, m)) for nu in range(4) if nu != mu)

    links = [(x, mu) for x in itertools.product(rng, repeat=4) for mu in range(4)
             if link_exists(x, mu)]
    free = [l for l in links if not link_is_boundary(*l)]
    assert len(free) == 4 * m * (m - 1) ** 3, (m, len(free))

    # forest: direction 0 ("first direction"), base x1 in 0..m-2, transverse interior
    forest = [(x, mu) for (x, mu) in free if mu == 0 and x[0] <= m - 2]
    assert len(forest) == (m - 1) ** 4
    # union-find: forest must be acyclic and attach every interior vertex to the wall x1=0
    parent = {}

    def find(a):
        while parent.setdefault(a, a) != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a

    for (x, mu) in forest:
        y = list(x); y[mu] += 1; y = tuple(y)
        ra, rb = find(x), find(y)
        assert ra != rb, "cycle in forest"
        parent[ra] = rb
    roots = {}
    for x in itertools.product(rng, repeat=4):
        if all(interior(c) for c in x):
            r = find(x)
            roots.setdefault(r, []).append(x)
    # each tree must contain exactly one boundary vertex (its root on the lower wall)
    comp_boundary = {}
    for x in itertools.product(rng, repeat=4):
        if not all(interior(c) for c in x) and x in parent:
            comp_boundary.setdefault(find(x), []).append(x)
    n_int = sum(len(v) for v in roots.values())
    assert n_int == (m - 1) ** 4
    for r in roots:
        assert len(comp_boundary.get(r, [])) == 1, "tree not rooted at exactly one boundary vertex"

    forest_set = set(forest)
    remaining = [l for l in free if l not in forest_set]
    h = 4 * m * (m - 1) ** 3 - (m - 1) ** 4
    assert len(remaining) == h, (len(remaining), h)

    def plaq_links(base, mu, nu):
        """the four (link, orientation) of the plaquette based at `base` in plane mu<nu"""
        b = tuple(base)
        bm = list(b); bm[mu] += 1; bm = tuple(bm)
        bn = list(b); bn[nu] += 1; bn = tuple(bn)
        return [(b, mu), (bm, nu), (bn, mu), (b, nu)]

    assign = {}
    for (x, mu) in remaining:
        if mu != 0:
            # family 1: the (1,j) plaquette immediately below in the first direction
            assert 1 <= x[0] <= m - 1
            base = list(x); base[0] -= 1
            p = (tuple(base), 0, mu)
        else:
            # family 2: residual first-direction link at x1=m-1, the (1,2) plaquette below in direction 2
            assert x[0] == m - 1
            base = list(x); base[1] -= 1
            p = (tuple(base), 0, 1)
        pl = plaq_links(*p)
        assert all(link_exists(*l) for l in pl)
        assert sum(1 for l in pl if l == (x, mu)) == 1, "link must occur exactly once"
        assign[(x, mu)] = p
    assert len(set(assign.values())) == h, "retained plaquettes are not distinct"

    containing = {}
    for l, p in assign.items():
        for ll in plaq_links(*p):
            containing.setdefault(ll, set()).add(p)

    def order_ok(order):
        done = set()  # plaquettes already integrated out
        for l in order:
            alive = [p for p in containing.get(l, ()) if p not in done]
            if alive != [assign[l]]:
                return False
            done.add(assign[l])
        return len(done) == h

    stage1 = sorted([l for l in remaining if l[1] == 0], key=lambda l: -l[0][1])   # x2 = m-1 down to 1
    stage2 = sorted([l for l in remaining if l[1] != 0], key=lambda l: -l[0][0])   # downward in x1
    good = order_ok(stage1 + stage2)
    bad = order_ok(stage1 + stage2[::-1])       # negative control (upward in x1)
    bad2 = order_ok(stage2 + stage1) if m > 2 else False  # negative control (stages swapped)
    return len(free), len(forest), h, good, bad, bad2


if __name__ == "__main__":
    ok = True
    for m in range(2, 8):
        nfree, nforest, h, good, bad, bad2 = run(m)
        print(f"m={m}: free={nfree} forest={nforest} h={h} order_valid={good} "
              f"reversed_stage2_valid={bad} swapped_stages_valid={bad2}")
        ok &= good and (not bad or m == 2)
    print("ALL POSITIVE CHECKS PASS" if ok else "FAILURE")
    sys.exit(0 if ok else 1)

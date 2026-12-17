#!/usr/bin/env python3
"""Independent combinatorial check of the upper bound in wilson-moments.md (2).

For the cube [0,m]^4 with all tangential boundary links fixed:
  * free links: direction i, x_i in 0..m-1, other coordinates in 1..m-1;
  * forest: direction-1 links starting at x_1 = 0..m-2 on interior transverse lines;
  * retained plaquettes:
      (i)  for each free link of direction j != 1 based at x (1 <= x_1 <= m-1): the 1j
           plaquette based at x - e_1;
      (ii) for each residual direction-1 link at x_1 = m-1: the 12 plaquette based at x - e_2.
The script verifies, written independently of ym/experiments/wilson_forest.py, that
  (a) the number of remaining links is h = 4m(m-1)^3 - (m-1)^4,
  (b) the retained plaquettes are pairwise distinct,
  (c) in the stated integration order (family (ii) by decreasing x_2, then family (i) by
      decreasing x_1) the link being integrated occurs exactly once in its own plaquette and
      in no retained plaquette that has not yet been integrated out.
(c) is what makes each successive Haar integral equal to  int exp(-b s(Y)) dY.
"""
import itertools
import sys


def links_of_plaquette(base, a, b):
    """the four (base, direction) links of the positive a-b plaquette at base (0-based dirs)."""
    def sh(x, d):
        y = list(x); y[d] += 1
        return tuple(y)
    return [(base, a), (sh(base, a), b), (sh(base, b), a), (base, b)]


def check(m):
    rng = range(m + 1)
    free = set()
    for d in range(4):
        for x in itertools.product(rng, repeat=4):
            if x[d] <= m - 1 and all(1 <= x[k] <= m - 1 for k in range(4) if k != d):
                free.add((x, d))
    forest = {(x, 0) for (x, d) in free if d == 0 and x[0] <= m - 2}
    remaining = free - forest
    h = 4 * m * (m - 1) ** 3 - (m - 1) ** 4
    assert len(free) == 4 * m * (m - 1) ** 3
    assert len(remaining) == h, (len(remaining), h)

    order = []  # (link, plaquette-as-list-of-links)
    # family (ii): residual direction-0 links at x_0 = m-1, decreasing x_1
    fam2 = sorted([l for l in remaining if l[1] == 0], key=lambda l: -l[0][1])
    for (x, d) in fam2:
        assert x[0] == m - 1
        base = (x[0], x[1] - 1, x[2], x[3])
        order.append(((x, d), ('p', base, 0, 1)))
    # family (i): direction j != 0, decreasing x_0
    fam1 = sorted([l for l in remaining if l[1] != 0], key=lambda l: -l[0][0])
    for (x, d) in fam1:
        assert 1 <= x[0] <= m - 1
        base = (x[0] - 1, x[1], x[2], x[3])
        order.append(((x, d), ('p', base, 0, d)))
    plaqs = [p for _, p in order]
    assert len(set(plaqs)) == len(plaqs) == h, "retained plaquettes not distinct"
    content = {p: links_of_plaquette(p[1], p[2], p[3]) for p in plaqs}
    # every non-remaining link of a retained plaquette must be a forest link or a fixed boundary link
    for p, ls in content.items():
        for l in ls:
            assert l in remaining or l in forest or l not in free
    alive = set(plaqs)
    for link, p in order:
        occ_own = content[p].count(link)
        assert occ_own == 1, (m, link, p, occ_own)
        others = [q for q in alive if q != p and link in content[q]]
        assert not others, (m, link, p, others[:2])
        alive.remove(p)
    return h


if __name__ == "__main__":
    top = int(sys.argv[1]) if len(sys.argv) > 1 else 6
    for m in range(2, top + 1):
        print(f"m={m}: h={check(m)} remaining links; retained plaquettes distinct; triangular integration order verified")

#!/usr/bin/env python3
"""R1 mechanical test of the loop-filling claim used in plaquette-healing.md section 3
and wilson-filling.md sections 1-2 ("a bounded loop on the boundary fills there by a
bounded number of unit squares; contract coordinates in succession to the touched
facet").  Both first-wave referees and I had checked this only by reasoning.

Complexes tested (unit cubical complexes inside a box, given by "defining facets"):
  * bd3 : boundary of [0,m]^3               (healing/filling, 3-cells)
  * bd4 : boundary of [0,m]^4               (healing/filling, 4-cells)
  * C5  : (bd[0,m]^4 x [0,m-1]) u ([0,m]^4 x {m-1})  in Z^5   (filling section 2)
          = all facets of the 5-box except the bottom {t=0}.
A vertex/edge/unit square belongs to the complex iff it lies in a defining facet.

For many random short closed edge loops near ridges, corners and the cap rim the
script runs the contraction exactly as described in the proofs and checks at every
unit move that (a) every moved vertex is still in the complex, (b) every
non-degenerate loop edge is an edge of the complex, (c) every swept unit square is
a square of the complex, and (d) the loop ends as a single point.  It records the
largest number of swept squares relative to (length x diameter x dimension).
"""
import random
import sys
from collections import deque

random.seed(20261217)


class Complex:
    def __init__(self, name, m):
        self.name = name
        self.m = m
        if name == "bd3":
            self.dim = 3
            self.size = [m] * 3
            self.fac = {c: (0, m) for c in range(3)}
        elif name == "bd4":
            self.dim = 4
            self.size = [m] * 4
            self.fac = {c: (0, m) for c in range(4)}
        elif name == "C5":
            self.dim = 5
            self.size = [m] * 4 + [m - 1]
            self.fac = {c: (0, m) for c in range(4)}
            self.fac[4] = (m - 1,)          # only the top is a defining facet
        else:
            raise ValueError(name)

    def in_box(self, p):
        return all(0 <= p[c] <= self.size[c] for c in range(self.dim))

    def facets(self, p):
        return {(c, p[c]) for c in range(self.dim) if p[c] in self.fac[c]}

    def has_vertex(self, p):
        return self.in_box(p) and bool(self.facets(p))

    def has_edge(self, u, v):
        d = [c for c in range(self.dim) if u[c] != v[c]]
        if len(d) != 1 or abs(u[d[0]] - v[d[0]]) != 1:
            return False
        return self.in_box(u) and self.in_box(v) and any(c != d[0] for c, _ in self.facets(u) & self.facets(v))

    def has_square(self, corners, e, f):
        common = set.intersection(*[self.facets(p) for p in corners])
        return all(self.in_box(p) for p in corners) and any(c not in (e, f) for c, _ in common)

    def neighbours(self, u):
        for c in range(self.dim):
            for s in (-1, 1):
                v = list(u); v[c] += s; v = tuple(v)
                if self.in_box(v) and self.has_edge(u, v):
                    yield v

    def path(self, a, b, limit=5):
        prev = {a: None}
        dq = deque([a])
        while dq:
            u = dq.popleft()
            if u == b:
                out = []
                while u is not None:
                    out.append(u); u = prev[u]
                return out[::-1]
            if max(abs(u[c] - a[c]) for c in range(self.dim)) > limit:
                continue
            for v in self.neighbours(u):
                if v not in prev:
                    prev[v] = u
                    dq.append(v)
        return None

    def random_vertex(self):
        while True:
            p = []
            for c in range(self.dim):
                top = self.size[c]
                r = random.random()
                if r < 0.55:
                    p.append(random.choice([0, 1, top - 1, top]))
                else:
                    p.append(random.randint(0, top))
            p = tuple(p)
            if self.has_vertex(p):
                return p

    def random_loop(self, npts=4, spread=2):
        base = self.random_vertex()
        pts = [base]
        tries = 0
        while len(pts) < npts and tries < 200:
            tries += 1
            q = tuple(base[c] + random.randint(-spread, spread) for c in range(self.dim))
            if self.has_vertex(q):
                pts.append(q)
        loop = []
        for i in range(len(pts)):
            seg = self.path(pts[i], pts[(i + 1) % len(pts)])
            if seg is None:
                return None
            loop += seg[:-1]
        return loop


def contract(cx, loop):
    """returns (ok, number of swept squares, message)"""
    loop = list(loop)
    n = len(loop)
    swept = 0
    for c in range(cx.dim):
        vals = {p[c] for p in loop}
        touched = [v for v in cx.fac[c] if v in vals]
        if len(touched) > 1:
            return False, swept, "loop touches opposite facets"
        target = touched[0] if touched else min(vals)
        while True:
            dist = max(abs(p[c] - target) for p in loop)
            if dist == 0:
                break
            move = [abs(p[c] - target) == dist for p in loop]
            new = []
            for p, mv in zip(loop, move):
                if mv:
                    q = list(p); q[c] += 1 if target > p[c] else -1; q = tuple(q)
                    if not cx.has_vertex(q):
                        return False, swept, f"vertex left the complex: {p}->{q}"
                    new.append(q)
                else:
                    new.append(p)
            for i in range(n):
                j = (i + 1) % n
                u, v = loop[i], loop[j]
                if u == v:
                    continue
                e = [k for k in range(cx.dim) if u[k] != v[k]][0]
                if move[i] and move[j]:
                    if not cx.has_square([u, v, new[i], new[j]], e, c):
                        return False, swept, f"swept square not in complex: {u},{v} dir {e} moved along {c}"
                    swept += 1
                elif move[i] != move[j]:
                    if e != c:
                        return False, swept, "inconsistent move"
            loop = new
            for i in range(n):
                u, v = loop[i], loop[(i + 1) % n]
                if u != v and not cx.has_edge(u, v):
                    return False, swept, f"edge not in complex after move: {u},{v}"
    return len(set(loop)) == 1, swept, "ok"


ok = True
RUNS = [("bd3", 9, 4000), ("bd4", 9, 4000), ("C5", 9, 1500), ("C5", 16, 500)]
if len(sys.argv) == 4:          # e.g.  python3 contraction_check.py C5 9 1500
    RUNS = [(sys.argv[1], int(sys.argv[2]), int(sys.argv[3]))]
for name, m, trials in RUNS:
    cx = Complex(name, m)
    done = 0
    worst = 0.0
    maxlen = 0
    nontrivial = 0
    fails = 0
    while done < trials:
        loop = cx.random_loop(npts=random.choice([3, 4, 5]), spread=random.choice([1, 2, 3]))
        if loop is None or len(loop) < 2:
            continue
        for i in range(len(loop)):
            assert cx.has_edge(loop[i], loop[(i + 1) % len(loop)])
        done += 1
        good, swept, msg = contract(cx, loop)
        if not good:
            fails += 1
            if fails <= 3:
                print(f"   FAILURE in {name}: {msg}; loop={loop}")
            continue
        diam = max(max(p[c] for p in loop) - min(p[c] for p in loop) for c in range(cx.dim)) + 1
        worst = max(worst, swept / (len(loop) * diam * cx.dim))
        maxlen = max(maxlen, len(loop))
        nontrivial += swept > 0
    print(f"{name} m={m}: {trials} random loops (max length {maxlen}, {nontrivial} with swept squares): "
          f"failures={fails}; max swept/(length*diameter*dim) = {worst:.3f}")
    ok &= fails == 0
print("CONTRACTION ARGUMENT CONFIRMED ON ALL SAMPLES" if ok else "FAILURES FOUND")
sys.exit(0 if ok else 1)

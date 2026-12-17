#!/usr/bin/env python3
"""M9 independent exact test of signed-locality.md (ledger SL) on a 1D toy forced gas.

Written from the statement of the theorem, not from ym/experiments/defect_replica.py.

Model.  Sites 0..n-1 on a path.  Each defect i sits on one site pos[i]; when retained it
plants a flag there and a data value val[i]; when filled the site carries value 0 and no flag.
Forced atoms are intervals of length <= LMAX (exclusion support = footprint = hull = interval).
An interval may be used only if it contains at least one flag, and then it covers exactly the
flags inside it (the "eligible" predicate); admissible families are pairwise disjoint intervals
covering every flag exactly once ("compulsory coverage": no empty term when flags exist).
Every coefficient is a fixed function of the data inside its own footprint, with either sign.
Source markers z1, z2 (z_i^2 = 0) sit on regular atoms near their anchors and on forced
intervals that contain an anchor.

Checks (exact rationals):
  A. single-marker coefficients of P = sum_S x^S H(V^S,z) H(V^S,-z) vanish;
     [x^S z1 z2] P = 2 W_S^2 k(V^S).
  B. identity (6):  2 k(V) W_D^2 = sum_A c_A W_{D\\A}^2,  c_A = [x^A z1 z2] log P.
  C. locality of the new logarithm: c_A = 0 EXACTLY whenever the atoms available with only A
     retained cannot form a connected union containing both anchors' carriers and every
     retained defect (this is the component-factorization claim of section 3).
  D. weighted bound (8) in a lower-bound form:
        sum_A |c_A| e^{-sigma b(A)} r^2 e^{theta * span(A)} <= theta
     after scaling the activities so that the smallness condition (3) holds.
  E. two-background single-source identity (7) and its exact cancellation for clusters
     that only see data common to the two backgrounds.
"""
import itertools
import math
import random
from fractions import Fraction as Fr

N_SITES = 16
LMAX = 3
O1, O2 = 1, 14


def coeff(tag, key, lo, hi):
    """Deterministic pseudo-random rational in [lo, hi] depending only on (tag, key)."""
    rnd = random.Random(repr((tag, key)))
    return lo + (hi - lo) * Fr(rnd.randint(0, 1000), 1000)


class Model:
    def __init__(self, amp, q, signed=True):
        self.amp, self.q, self.signed = Fr(amp), Fr(q), signed
        # regular marked atoms: (footprint lo, hi, marker mask)
        self.regular = [(0, 2, 1), (1, 3, 1), (12, 14, 2), (13, 15, 2)]

    def local(self, field, a, b):
        return tuple((x, field[x]) for x in range(a, b + 1) if x in field)

    def K(self, a, b, field, zmask):
        """Forced coefficient for interval [a,b], marker set zmask (0 = unmarked)."""
        loc = self.local(field, a, b)
        if not loc:
            return Fr(0)  # no flag inside: not eligible
        if zmask & 1 and not (a <= O1 <= b):
            return Fr(0)
        if zmask & 2 and not (a <= O2 <= b):
            return Fr(0)
        length = b - a + 1
        size = self.amp * self.q ** length
        if zmask == 0 and length == 1:
            return size * coeff("K1", (a, loc), Fr(1, 2), Fr(1))  # positive, dominant
        lo = Fr(-1) if self.signed else Fr(0)
        return size * coeff("K", (a, b, loc, zmask), lo, Fr(1))

    def F(self, idx, field):
        lo_, hi_, mask = self.regular[idx]
        return self.amp * coeff("F", (idx, self.local(field, lo_, hi_)), Fr(-1), Fr(1))

    def H(self, field):
        """H(V,z) as [1, z1, z2, z1z2] coefficients for the background 'field' (dict site->value)."""
        flags = sorted(field)

        def zmul(u, v):
            out = [Fr(0)] * 4
            for i in range(4):
                if u[i] == 0:
                    continue
                for j in range(4):
                    if i & j == 0 and v[j] != 0:
                        out[i | j] += u[i] * v[j]
            return out

        def gas(start, remaining):
            if not remaining:
                return [Fr(1), Fr(0), Fr(0), Fr(0)]
            f0 = remaining[0]
            tot = [Fr(0)] * 4
            for a in range(max(start, f0 - LMAX + 1), f0 + 1):
                for b in range(f0, min(N_SITES - 1, a + LMAX - 1) + 1):
                    w = [self.K(a, b, field, m) for m in range(4)]
                    if all(x == 0 for x in w):
                        continue
                    rest = gas(b + 1, tuple(f for f in remaining if f > b))
                    tot = [t + x for t, x in zip(tot, zmul(w, rest))]
            return tot

        h = gas(0, tuple(flags))
        for idx, (lo_, hi_, mask) in enumerate(self.regular):
            fac = [Fr(1), Fr(0), Fr(0), Fr(0)]
            fac[mask] = self.F(idx, field)
            h = zmul(h, fac)
        return h

    def norm3(self, theta, r):
        """Upper bound for the left side of the smallness condition (3), counting each
        (interval, inventory, marker) as its own label and using the worst case |coeff|."""
        worst = Fr(0)
        e = lambda h: math.exp(3 * theta * h)
        best = 0.0
        for x in range(N_SITES):
            tot = 0.0
            for length in range(1, LMAX + 1):
                for a in range(x - length + 1, x + 1):
                    b = a + length - 1
                    if a < 0 or b >= N_SITES:
                        continue
                    labels = 2 ** length - 1
                    size = float(self.amp * self.q ** length)
                    for zmask in range(4):
                        if zmask & 1 and not (a <= O1 <= b):
                            continue
                        if zmask & 2 and not (a <= O2 <= b):
                            continue
                        tot += labels * size * r ** bin(zmask).count("1") * e(length)
            for (lo_, hi_, mask) in self.regular:
                if lo_ <= x <= hi_:
                    tot += float(self.amp) * r * e(hi_ - lo_ + 1)
            best = max(best, tot)
        return best


def pmul(P, Q):
    out = {}
    for (s1, z1), c1 in P.items():
        for (s2, z2), c2 in Q.items():
            if s1 & s2 == 0 and z1 & z2 == 0:
                k = (s1 | s2, z1 | z2)
                out[k] = out.get(k, Fr(0)) + c1 * c2
    return {k: v for k, v in out.items() if v != 0}


def plog(P, maxdeg):
    assert P.get((0, 0)) == 1
    U = {k: v for k, v in P.items() if k != (0, 0)}
    out = {}
    term = {(0, 0): Fr(1)}
    for k in range(1, maxdeg + 1):
        term = pmul(term, U)
        if not term:
            break
        sgn = Fr(1 if k % 2 else -1, k)
        for key, v in term.items():
            out[key] = out.get(key, Fr(0)) + sgn * v
    return out


def field_of(pos, val, S):
    return {pos[i]: val[i] for i in range(len(pos)) if S >> i & 1}


def connected_possible(model, pos, A, need_z2=True):
    """Necessary condition for a connected cluster with only A retained: the intervals available
    (defect sites, forced intervals holding a retained flag, regular atoms) must have ONE
    connected component containing every retained defect, a z1 carrier and a z2 carrier."""
    flags = [pos[i] for i in range(len(pos)) if A >> i & 1]
    ivs = [(p, p, 0) for p in flags]
    for a in range(N_SITES):
        for b in range(a, min(N_SITES - 1, a + LMAX - 1) + 1):
            if any(a <= p <= b for p in flags):
                m = (1 if a <= O1 <= b else 0) | (2 if a <= O2 <= b else 0)
                ivs.append((a, b, m))
    ivs += list(model.regular)
    ivs.sort()
    comps = []
    for a, b, m in ivs:
        if comps and a <= comps[-1][1]:
            comps[-1][1] = max(comps[-1][1], b)
            comps[-1][2] |= m
        else:
            comps.append([a, b, m])
    want = 3 if need_z2 else 1
    for a, b, m in comps:
        if m & want == want and all(a <= p <= b for p in flags):
            return True
    return False


def run_two_marker(model, pos, val, theta=1 / 16, r=1.0, verbose=True):
    m = len(pos)
    full = (1 << m) - 1
    Hs = {S: model.H(field_of(pos, val, S)) for S in range(1 << m)}
    W = {S: Hs[S][0] for S in Hs}
    assert W[0] == 1
    positive = all(w > 0 for w in W.values())
    k = {S: Hs[S][3] / W[S] - Hs[S][1] * Hs[S][2] / W[S] ** 2 for S in Hs}
    P = {}
    for S, h in Hs.items():
        hm = [h[0], -h[1], -h[2], h[3]]
        for i in range(4):
            for j in range(4):
                if i & j == 0 and h[i] * hm[j] != 0:
                    P[(S, i | j)] = P.get((S, i | j), Fr(0)) + h[i] * hm[j]
    okA = all(P.get((S, 1), 0) == 0 and P.get((S, 2), 0) == 0 for S in Hs)
    okA2 = all(P.get((S, 3), Fr(0)) == 2 * W[S] ** 2 * k[S] for S in Hs)
    logP = plog(P, m + 2)
    c = {A: logP.get((A, 3), Fr(0)) for A in range(1 << m)}
    okB = all(2 * k[S] * W[S] ** 2 == sum(c[A] * W[S ^ A] ** 2 for A in range(1 << m) if A & S == A)
              for S in Hs)
    pred = {A: connected_possible(model, pos, A) for A in c}
    zero_ok = all(c[A] == 0 for A in c if not pred[A])
    n_pred_zero = sum(1 for A in c if not pred[A])
    n_nonzero = sum(1 for A in c if c[A] != 0)
    n_pred_nonzero = sum(1 for A in c if pred[A])
    # hypothesis (2): smallest admissible u
    u = 0.0
    if positive:
        for S in Hs:
            for A in range(1, 1 << m):
                if A & S == A:
                    u = max(u, math.log(W[S ^ A] / W[S]) / bin(A).count("1"))
    else:
        u = float("nan")  # hypothesis (2) fails; the algebraic identities are still tested
    # model-specific sharp rule (generic coefficients): c_A != 0 iff A has a defect within
    # LMAX-1 of each anchor and all consecutive retained defects are within 2(LMAX-1)
    def chain(A):
        ps = sorted(pos[i] for i in range(m) if A >> i & 1)
        return (bool(ps) and any(abs(p_ - O1) <= LMAX - 1 for p_ in ps)
                and any(abs(p_ - O2) <= LMAX - 1 for p_ in ps)
                and all(b_ - a_ <= 2 * (LMAX - 1) for a_, b_ in zip(ps, ps[1:])))
    sharp = all((c[A] != 0) == chain(A) for A in c)
    sigma = 3 * theta + math.log(16 / theta)
    lhs8 = 0.0
    for A in c:
        pts = [O1, O2] + [pos[i] for i in range(m) if A >> i & 1]
        span = max(pts) - min(pts) + 1
        lhs8 += abs(float(c[A])) * math.exp(-sigma * bin(A).count("1")) * r * r * math.exp(theta * span)
    n3 = model.norm3(theta, r)
    if verbose:
        print(f"   defects at {pos}, anchors {O1},{O2}, LMAX={LMAX}, amp={float(model.amp):.3g}, q={float(model.q):.3g}")
        print(f"   all W_S > 0: {positive};  smallest u in (2): {u:.3f}")
        print(f"   A. single-marker coefficients vanish: {okA};  [x^S z1z2]P = 2 W_S^2 k(V^S): {okA2}")
        print(f"   B. identity (6) on all {1 << m} retained sets: {okB}")
        print(f"   C. predicted-zero subsets: {n_pred_zero}, all exactly zero: {zero_ok}; "
              f"predicted-possibly-nonzero: {n_pred_nonzero}, actually nonzero: {n_nonzero}")
        print(f"      support of c_A equals the stepping-stone chains (gaps <= {2 * (LMAX - 1)}): {sharp}")
        print(f"   D. condition (3): left side {n3:.4e} vs theta/8 = {theta / 8:.4e} -> "
              f"{'holds' if n3 <= theta / 8 else 'NOT satisfied'};  "
              f"(8) lower-bound form: {lhs8:.3e} <= theta = {theta:.4f}: {lhs8 <= theta}")
        print(f"      k(V) at full retention = {float(k[full]):.4e};  "
              f"sum_A |c_A| W_(D\\A)^2/W_D^2 /2 = "
              f"{float(sum(abs(c[A]) * W[full ^ A] ** 2 for A in c) / W[full] ** 2) / 2:.4e}")
    return okA and okA2 and okB and zero_ok


def run_two_background(model, verbose=True):
    """Identity (7): V has defects at sites posV, V~ at posT; union list with common ones identified."""
    union = [3, 5, 9, 12]
    inV = [True, True, False, True]   # V  : 3, 5, 12
    inT = [True, True, True, False]   # V~ : 3, 5, 9
    val = [Fr(1), Fr(2), Fr(3), Fr(4)]
    m = len(union)
    full = (1 << m) - 1

    def fld(S, member):
        return {union[i]: val[i] for i in range(m) if S >> i & 1 and member[i]}

    HV = {S: model.H(fld(S, inV)) for S in range(1 << m)}
    HT = {S: model.H(fld(S, inT)) for S in range(1 << m)}
    P = {}
    for S in range(1 << m):
        a, b = HV[S], HT[S]
        P[(S, 0)] = a[0] * b[0]
        v = a[1] * b[0] - a[0] * b[1]
        if v != 0:
            P[(S, 1)] = v
    logP = plog({k_: v for k_, v in P.items() if v != 0}, m + 2)
    c = {A: logP.get((A, 1), Fr(0)) for A in range(1 << m)}
    f = lambda H: H[1] / H[0]
    lhs = f(HV[full]) - f(HT[full])
    rhs = sum(c[A] * HV[full ^ A][0] * HT[full ^ A][0] for A in c) / (HV[full][0] * HT[full][0])
    # clusters that only see common data (no unmatched defect, i.e. A subset of {3,5}) must cancel
    common = [A for A in c if not any(A >> i & 1 and inV[i] != inT[i] for i in range(m))]
    cancel = all(c[A] == 0 for A in common)
    # an unmatched defect that cannot be chained to the anchor O1 must also give zero
    far = [A for A in c if not connected_possible(model, union, A, need_z2=False)]
    far_zero = all(c[A] == 0 for A in far)
    nonzero = [A for A in c if c[A] != 0]
    if verbose:
        print(f"   E. identity (7): {lhs == rhs}  (f(V)-f(V~) = {float(lhs):.4e})")
        print(f"      c_A = 0 exactly for the {len(common)} subsets of common defects: {cancel}")
        print(f"      c_A = 0 exactly for the {len(far)} subsets not chainable to the anchor: {far_zero}")
        print(f"      subsets with c_A != 0: {[[union[i] for i in range(m) if A >> i & 1] for A in nonzero]}")
    return lhs == rhs and cancel and far_zero


if __name__ == "__main__":
    pos = [3, 5, 7, 9, 11, 12]
    val = [Fr(1), Fr(2), Fr(3), Fr(4), Fr(5), Fr(6)]
    ok = True
    print("Run 1: order-one signed activities (no smallness; identities and exact zeros only)")
    ok &= run_two_marker(Model(amp=1, q=Fr(1, 3)), pos, val)
    ok &= run_two_background(Model(amp=1, q=Fr(1, 3)))
    print("Run 2: activities scaled so that the smallness condition (3) holds with theta = 1/16, r = 1")
    ok &= run_two_marker(Model(amp=Fr(1, 4000), q=Fr(1, 2)), pos, val)
    ok &= run_two_background(Model(amp=Fr(1, 4000), q=Fr(1, 2)))
    print("Run 3: a second geometry (clustered defects) with signed order-one activities")
    ok &= run_two_marker(Model(amp=Fr(1, 2), q=Fr(2, 5)), [2, 4, 6, 8, 10, 13], val)
    print("ALL EXACT CHECKS PASSED" if ok else "SOME CHECK FAILED")
    raise SystemExit(0 if ok else 1)

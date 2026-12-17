#!/usr/bin/env python3
"""Track M1a, independent check of the hyperboloid geometry in the
"asymmetric hole lemma" of ym/proofs/stress.md (ledger D).

Setting (3 space dimensions, signature +---):
  G = { (t,k) : P0 - |k - Pv| < t < m },   0 <= P0 < m/2.
A hyperboloid with real centre c=(a,u) and mass M >= 0 is *admissible* when
  (t-a)^2 - |k-u|^2 < M^2   for every (t,k) in G           (Borchers' Gamma(G)).

Claims tested here (all derived by hand in the report, none taken from the
project):
  C1. admissible  <=>  a + |u-Pv| <= P0  and  a + M >= m.
  C2. admissible  =>  M - |a| >= m - 2 P0, and Re (z-c)^2 < M^2 for every
      complex z with |Re z0| + |Im zvec| < m - 2 P0   (the step the Lean file
      CausalStrip.lean formalises).
  C3. exact real trace of the union of admissible hyperboloids below t = m:
        { p : p in P* - V,  (p-P*)^2 >= (m-P0)^2 }.
      So the real completion is larger than the strip |t| < m-2P0.
  C4. replacing the null lower boundary of G by a strictly spacelike one
      (the hypothesis in the Bros-Messiah-Stora abstract) only shrinks the
      strip by an amount that tends to zero with the regularisation.

Run:  OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 jld_geometry.py
"""
import numpy as np

rng = np.random.default_rng(20261217)


def violates_enclosure(P0, Pv, m, a, u, M, n=4000):
    """Search for a point of G with (t-a)^2-|k-u|^2 >= M^2. Returns True if found."""
    # random k in a large box, plus targeted candidates
    ks = [u.copy(), Pv.copy()]
    d = u - Pv
    nd = np.linalg.norm(d)
    e = d / nd if nd > 1e-12 else np.array([1.0, 0.0, 0.0])
    for r in [1.0, 3.0, 10.0, 30.0, 100.0, 1e3, 1e4, 1e5, 1e6]:
        ks.append(u + r * e)
        ks.append(u - r * e)
    ks += list(u + rng.normal(size=(n, 3)) * rng.choice([0.3, 1.0, 5.0, 50.0], size=(n, 1)))
    ks = np.array(ks)
    lo = P0 - np.linalg.norm(ks - Pv, axis=1)
    hi = np.full(len(ks), m)
    d2 = np.sum((ks - u) ** 2, axis=1)
    # (t-a)^2 is convex in t, so its sup over the open interval is at an endpoint
    eps = 1e-9 * (1 + np.abs(lo))
    for t in (lo + eps, hi - 1e-9):
        if np.any((t - a) ** 2 - d2 >= M ** 2):
            return True
    return False


def test_C1_C2(trials=4000):
    bad_char = 0
    n_adm = 0
    worst_margin = np.inf      # min of (M-|a|) - (m-2P0) over admissible
    worst_re = -np.inf         # max of Re(z-c)^2 - M^2 over admissible and z in W
    for _ in range(trials):
        m = rng.uniform(0.5, 3.0)
        P0 = rng.uniform(0.0, 0.5 * m) * rng.choice([0.0, 0.5, 0.99, 1.0]) if rng.random() < 0.3 else rng.uniform(0, 0.4999 * m)
        P0 = min(P0, 0.4999 * m)
        Pv = rng.normal(size=3)
        a = rng.uniform(-4, 4)
        u = Pv + rng.normal(size=3) * rng.choice([0.0, 0.2, 2.0])
        M = abs(rng.normal()) * 4
        # half of the time, push the parameters onto / near the admissible set
        if rng.random() < 0.5:
            a = P0 - np.linalg.norm(u - Pv) - abs(rng.normal()) * rng.choice([0.0, 1e-3, 1.0])
            M = (m - a) + abs(rng.normal()) * rng.choice([0.0, 1e-3, 1.0])
        predicted = (a + np.linalg.norm(u - Pv) <= P0 + 1e-12) and (a + M >= m - 1e-12)
        found = violates_enclosure(P0, Pv, m, a, u, M)
        # near-boundary cases are numerically ambiguous; skip a thin shell
        margin = min(P0 - a - np.linalg.norm(u - Pv), a + M - m)
        if abs(margin) < 1e-6:
            continue
        if predicted == found:
            bad_char += 1
        if predicted:
            n_adm += 1
            worst_margin = min(worst_margin, (M - abs(a)) - (m - 2 * P0))
            # random complex points of W = {|Re z0| + |Im zvec| < m-2P0}
            w = m - 2 * P0
            for _ in range(50):
                lam = rng.uniform(0, 1)
                x0 = rng.choice([-1, 1]) * lam * w * rng.uniform(0, 1)
                yv = rng.normal(size=3)
                yv *= (w - abs(x0)) * rng.uniform(0, 1) / np.linalg.norm(yv)
                # worst case for the inequality is y0 = 0, xv = u; mix it with generic points
                tight = rng.random() < 0.5
                y0 = 0.0 if tight else rng.normal() * 10
                xv = u.copy() if tight else rng.normal(size=3) * 10
                if tight:      # push to the boundary of W as well
                    x0 = rng.choice([-1, 1]) * w * lam * (1 - 1e-9)
                    yv = yv / np.linalg.norm(yv) * (w - abs(x0)) * (1 - 1e-9)
                re = (x0 - a) ** 2 - y0 ** 2 - np.sum((xv - u) ** 2) + np.sum(yv ** 2)
                worst_re = max(worst_re, re - M ** 2)
    print("C1: characterisation of admissible hyperboloids")
    print(f"    mismatches between closed form and brute-force search: {bad_char}")
    print(f"    admissible samples: {n_adm}")
    print("C2: consequences for admissible hyperboloids")
    print(f"    min over samples of (M-|a|) - (m-2P0) = {worst_margin:.3e}  (claim: >= 0)")
    print(f"    max over samples of Re(z-c)^2 - M^2 on W = {worst_re:.3e}  (claim: < 0)")


def test_C3(trials=3000):
    """Exact real trace. Work in shifted coordinates q = p - P*, mp = m - P0."""
    wrong = 0
    checked_in = checked_out = 0
    for _ in range(trials):
        mp_ = rng.uniform(0.3, 2.0)
        q0 = rng.uniform(-4, mp_)
        qv = rng.normal(size=3) * rng.choice([0.1, 1.0, 3.0])
        r = np.linalg.norm(qv)
        claimed_on = (q0 <= -r) and (q0 ** 2 - r ** 2 >= mp_ ** 2)
        # numerical search: maximise g(a,u) = (a-q0)^2 - |q-u|^2 - (mp-a)^2 over
        # a <= -|u|, a > q0  (lower sheet through q, M^2 = (a-q0)^2-|q-u|^2 >= (mp-a)^2)
        best = -np.inf
        us = [np.zeros(3)]
        qhat = qv / r if r > 0 else np.array([1.0, 0, 0])
        for s in np.linspace(0, 6, 601):
            us.append(s * qhat)
        us += list(rng.normal(size=(400, 3)) * rng.choice([0.1, 1.0, 4.0], size=(400, 1)))
        for u in us:
            nu = np.linalg.norm(u)
            a = -nu               # g is increasing in a, so the largest allowed a is optimal
            if a <= q0:
                continue
            g = (a - q0) ** 2 - np.sum((qv - u) ** 2) - (mp_ - a) ** 2
            best = max(best, g)
        found_on = best >= 0
        margin = (q0 ** 2 - r ** 2 - mp_ ** 2) if q0 <= -r else -(r + q0)
        if abs(margin) < 1e-3:
            continue
        if found_on != claimed_on:
            wrong += 1
        if claimed_on:
            checked_in += 1
        else:
            checked_out += 1
    print("C3: real trace of admissible lower sheets = {q in -V, q^2 >= (m-P0)^2}")
    print(f"    points tested inside / outside the claimed set: {checked_in} / {checked_out}")
    print(f"    disagreements with numerical search: {wrong}")
    # the strip is in the complement: top of the claimed set is q0 = -(m-P0), i.e. t = 2P0 - m
    print("    top of the claimed set is t = P0-(m-P0) = 2P0-m, so 2P0-m < t < m is free of admissible sheets")


def test_C4():
    """Strictly spacelike regularisation of the lower boundary:
       sigma_eps(rho) = P0 + eps - (1-eps) sqrt(rho^2+eps^2), rho=|k-Pv|.
       Centre on the axis u = Pv (and a scan off axis).  Report the sup of the top
       a-M of admissible lower sheets; the completed strip is (sup, m)."""
    m, P0 = 1.0, 0.3
    print("C4: strictly spacelike lower boundary (slope 1-eps); m=1, P0=0.3, target 2P0-m = -0.4")
    rho = np.concatenate([np.linspace(0, 50, 200001), np.geomspace(50, 1e7, 4000)])
    for eps in [0.1, 0.03, 0.01, 0.003, 0.001, 0.0003]:
        sig = P0 + eps - (1 - eps) * np.sqrt(rho ** 2 + eps ** 2)
        best = -np.inf
        for M in np.concatenate([np.linspace(0.01, 5, 2000), np.geomspace(5, 1e4, 400)]):
            amax = np.min(sig + np.sqrt(M ** 2 + rho ** 2))   # (B_eps) for all rho
            if amax + M >= m:                                  # (A)
                best = max(best, amax - M)
        print(f"    eps={eps:<7g} sup top of admissible lower sheets (on-axis centres) = {best:+.5f}")


if __name__ == "__main__":
    test_C1_C2()
    test_C3()
    test_C4()

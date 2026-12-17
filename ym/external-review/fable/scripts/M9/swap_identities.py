#!/usr/bin/env python3
"""M9 independent checks of the general-probability steps used in coarse-shield / phase-area.

Nothing here uses the Yang-Mills construction.  Each block states the claim it tests.

 1. Two-copy identity (coarse-shield (4)):  for two conditionally independent draws
    (a,b), (a',b') given c,
        E[ log p(a,b,c)p(a',b',c) / (p(a',b,c)p(a,b',c)) ]  =  2 { I(A:B|C) + L(A:B|C) }
    with L the reverse ("lautum") divergence D(q_A q_B || q).  Exact enumeration.
 2. Elementary Gibbs bound: if log p = sum of potentials and eps = sum of sup norms of the
    potentials that read both A and B, then I(A:B|C) <= (1/2) E|D| <= 2 eps.  So for ANY
    absolutely summable potential the coarse-shield statement is immediate.
 3. Likelihood identity behind the Renyi step of phase-area:
        f(a|e)/f(a|e') = E_{a' ~ f(.|e)} exp(D(a,e;a',e')).
 4. Finite energy from a product last-noise kernel (coarse-shield (2)): if
    p(V) = sum_U P(U) prod_i n(V_i | pred_i(U)) and every one-site noise density has
    log-oscillation <= w, then |log p(V') - log p(V)| <= w * (number of changed sites),
    for an arbitrary (even long-range ordered) parent law P.
 5. Coefficient extraction (coarse-shield (7)): square-free polynomials P, Q = exp(L) P with
    [x^{D\\S}]P <= exp(wt(S)) [x^D]P imply [x^D]Q/[x^D]P <= exp(sum_S |[x^S]L| e^{wt(S)}).
"""
import itertools
import math
import numpy as np

rng = np.random.default_rng(20261217)


def kl(p, q):
    m = p > 0
    return float(np.sum(p[m] * (np.log(p[m]) - np.log(q[m]))))


def test_two_copy_identity(trials=200):
    worst = 0.0
    for _ in range(trials):
        na, nb, nc = rng.integers(2, 5, size=3)
        p = rng.random((na, nb, nc)) ** rng.uniform(0.5, 4.0)
        p /= p.sum()
        pc = p.sum(axis=(0, 1))
        lhs = 0.0
        I = 0.0
        L = 0.0
        for c in range(nc):
            q = p[:, :, c] / pc[c]
            qa = q.sum(1)
            qb = q.sum(0)
            prod = np.outer(qa, qb)
            I += pc[c] * kl(q, prod)
            L += pc[c] * kl(prod, q)
            lq = np.log(q)
            # E over (a,b)~q, (a',b')~q of lq[a,b]+lq[a',b']-lq[a',b]-lq[a,b']
            e_same = float(np.sum(q * lq))
            e_cross = float(np.sum(prod * lq))
            lhs += pc[c] * (2 * e_same - 2 * e_cross)
        worst = max(worst, abs(lhs - 2 * (I + L)))
    return worst


def test_gibbs_bound(trials=200):
    """sites 0..n-1, A = {0}, B = {n-1}, C = rest; random 2-body potentials on all pairs."""
    worst_ratio = 0.0
    for _ in range(trials):
        n = int(rng.integers(3, 7))
        k = 2
        pots = {}
        for i, j in itertools.combinations(range(n), 2):
            pots[(i, j)] = rng.normal(size=(k, k)) * rng.uniform(0.0, 1.5)
        logp = np.zeros((k,) * n)
        for (i, j), ph in pots.items():
            shape = [1] * n
            shape[i] = k
            shape[j] = k
            logp = logp + ph.reshape(shape)
        p = np.exp(logp)
        p /= p.sum()
        eps = float(np.abs(pots[(0, n - 1)]).max())
        # conditional mutual information of site 0 and site n-1 given the rest
        pm = np.moveaxis(p, n - 1, 1).reshape(k, k, -1)
        pc = pm.sum(axis=(0, 1))
        I = 0.0
        absD = 0.0
        for c in range(pm.shape[2]):
            q = pm[:, :, c] / pc[c]
            I += pc[c] * kl(q, np.outer(q.sum(1), q.sum(0)))
            lq = np.log(q)
            # explicit loop over the two copies (2x2x2x2 terms)
            s = 0.0
            for a in range(k):
                for b in range(k):
                    for a2 in range(k):
                        for b2 in range(k):
                            d = lq[a, b] + lq[a2, b2] - lq[a2, b] - lq[a, b2]
                            s += q[a, b] * q[a2, b2] * abs(d)
            absD += pc[c] * s
        assert I <= 0.5 * absD + 1e-12
        assert absD <= 4 * eps + 1e-12, (absD, eps)
        if eps > 0:
            worst_ratio = max(worst_ratio, I / (2 * eps))
    return worst_ratio


def test_likelihood_identity(trials=200):
    worst = 0.0
    for _ in range(trials):
        na, ne = rng.integers(2, 6, size=2)
        p = rng.random((ne, na)) ** 3
        p /= p.sum()
        f = p / p.sum(1, keepdims=True)  # f(a|e)
        for e in range(ne):
            for e2 in range(ne):
                for a in range(na):
                    lhs = f[e, a] / f[e2, a]
                    D = np.log(f[e, a]) + np.log(f[e2, :]) - np.log(f[e, :]) - np.log(f[e2, a])
                    rhs = float(np.sum(f[e, :] * np.exp(D)))
                    worst = max(worst, abs(lhs - rhs) / lhs)
    return worst


def test_finite_energy(trials=100):
    """Parent law arbitrary (here: a 2-point mixture of frozen configurations, i.e. maximal
    long-range order, or a random law); retained law = product noise around a prediction."""
    worst = 0.0
    for t in range(trials):
        n = int(rng.integers(3, 8))
        nU = int(rng.integers(2, 6))
        PU = rng.random(nU) ** 3
        PU /= PU.sum()
        pred = rng.integers(0, 2, size=(nU, n))
        eps = rng.uniform(0.02, 0.45)
        w = math.log((1 - eps) / eps)  # log-oscillation of the one-site noise density
        p = np.zeros((2,) * n)
        for u in range(nU):
            fac = np.ones((2,) * n)
            for i in range(n):
                shape = [1] * n
                shape[i] = 2
                v = np.array([1 - eps, eps]) if pred[u, i] == 0 else np.array([eps, 1 - eps])
                fac = fac * v.reshape(shape)
            p += PU[u] * fac
        lp = np.log(p)
        configs = list(itertools.product(range(2), repeat=n))
        for _ in range(50):
            v1 = configs[rng.integers(len(configs))]
            v2 = configs[rng.integers(len(configs))]
            h = sum(x != y for x, y in zip(v1, v2))
            if h:
                worst = max(worst, abs(lp[v1] - lp[v2]) / (w * h))
    return worst


def test_coefficient_extraction(trials=300):
    worst = -1e9
    for _ in range(trials):
        m = int(rng.integers(1, 6))
        N = 1 << m
        b = rng.integers(1, 4, size=m)
        bw = np.array([sum(b[i] for i in range(m) if s >> i & 1) for s in range(N)])
        # positive P with constant term 1
        P = np.exp(rng.normal(size=N) * 2.0)
        P[0] = 1.0
        full = N - 1
        # smallest u with [x^{D\S}]P <= exp(u b(S)) [x^D]P for all S
        u = max(0.0, max((math.log(P[full ^ s] / P[full]) / bw[s]) for s in range(1, N)))
        Lc = rng.normal(size=N) * rng.uniform(0.01, 0.8)
        Lc[0] = 0.0

        def mul(x, y):
            z = np.zeros(N)
            for s in range(N):
                if x[s] == 0:
                    continue
                for t in range(N):
                    if s & t == 0 and y[t] != 0:
                        z[s | t] += x[s] * y[t]
            return z

        e = np.zeros(N)
        e[0] = 1.0
        term = e.copy()
        for k in range(1, m + 2):
            term = mul(term, Lc) / k
            e = e + term
        Q = mul(e, P)
        if Q[full] <= 0:
            continue
        calL = float(np.sum(np.abs(Lc[1:]) * np.exp(u * bw[1:])))
        worst = max(worst, math.log(Q[full] / P[full]) - calL)
    return worst


if __name__ == "__main__":
    print("1. two-copy identity  max |E[D] - 2(I+L)|            =", f"{test_two_copy_identity():.3e}")
    print("2. Gibbs bound        max I(A:B|C) / (2 eps)          =", f"{test_gibbs_bound():.4f}", "(must be <= 1)")
    print("3. likelihood identity max relative error             =", f"{test_likelihood_identity():.3e}")
    print("4. finite energy      max |dlog p| / (w * #changed)   =", f"{test_finite_energy():.4f}", "(must be <= 1)")
    print("5. coefficient extraction max (log ratio - cal L)     =", f"{test_coefficient_extraction():.3e}", "(must be <= 0)")

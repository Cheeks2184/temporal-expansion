#!/usr/bin/env python3
"""Track M2: randomized falsification tests of the finite-dimensional
inequalities used in the thermal / purity criteria.

Run:  OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 m2_inequalities.py

Each block draws random instances and reports the worst slack
(min of RHS - LHS, or max of LHS/RHS).  A negative slack beyond rounding
would be a counterexample.  Passing is evidence, not proof.

 A. log-period.md eq (3): Gram / Bessel interpolation of the thermal pair sum.
 B. log-period.md eq (4): |Tr D T^(n-d)|^k <= Z_n^(k-1) Tr (D D*)^(k/2) T^r.
 C. log-period.md / log-packing.md padded finite differences:
      || sum_m C(v,m)(-1)^m T^(l+m h) B T^(l'+(v-m) h) || <= ||B|| * sum_j C(v,j) (j/(e l))^j ((v-j)/(e l'))^(v-j) h^v
 D. thermal-fidelity.md eq (2): TV between two-slab joint laws, including
    random positive kernels with near-degenerate ("frozen") levels, and the
    two-level sharpness example.
 E. purity.md eq (4): binary extremality of sum p^s at fixed purity > 1/2,
    and D_r(p^[2]) <= (r-1) H(b(x^2)).
 F. purity.md eq (9): 1 - sum q^2 <= (e^F - 1)^2 / 2 and D_2(q) <= F^2 for F <= .01.
 G. purity.md eqs (12),(13) with a random slab kernel A.
"""
import math
import numpy as np

rng = np.random.default_rng(20261217)


def rand_psd_contraction(m, spread=3.0, zero_frac=0.0):
    """Random positive semidefinite T with ||T|| = 1 and a log-uniform spectrum."""
    q, _ = np.linalg.qr(rng.normal(size=(m, m)) + 1j * rng.normal(size=(m, m)))
    lam = np.exp(-spread * rng.random(m))
    lam[0] = 1.0
    nz = int(zero_frac * m)
    if nz:
        lam[-nz:] = 0.0
    return (q * lam) @ q.conj().T, lam, q


def mpow(lam, q, s):
    with np.errstate(divide="ignore"):
        d = np.where(lam > 0, lam ** s, 0.0 if s > 0 else 1.0)
    return (q * d) @ q.conj().T


# ---------------------------------------------------------------- A
def test_A(trials=400):
    worst = np.inf
    for _ in range(trials):
        m = int(rng.integers(3, 9))
        J = int(rng.integers(1, 7))
        T, lam, q = rand_psd_contraction(m, spread=rng.uniform(0.1, 6), zero_frac=rng.choice([0, 0, 0.3]))
        b = int(rng.integers(1, 6))
        W = int(rng.integers(2 * b + 1, 2 * b + 12))
        delta = 2 * b / W
        Bs = []
        base = rng.normal(size=(m, m)) + 1j * rng.normal(size=(m, m))
        for g in range(J):
            # mixture of nearly parallel and independent probes
            B = base + rng.uniform(0, 2) * (rng.normal(size=(m, m)) + 1j * rng.normal(size=(m, m)))
            Bs.append(B)
        M = max(np.linalg.norm(B, 2) for B in Bs)
        Zn = None  # the bound is homogeneous in 1/Z_n except for (M^2/Z_n)^delta; use any Z_n >= 1
        n = W + 2  # w = 1
        Zn = float(np.sum(lam ** n))
        Zb = float(np.sum(lam ** b))
        TW = mpow(lam, q, W)
        Tb = mpow(lam, q, b)
        TWb = mpow(lam, q, W - b)
        G = np.array([[np.trace(Bg.conj().T @ Be @ TW) / Zn for Be in Bs] for Bg in Bs])
        normG = np.linalg.norm(G, 2)
        lhs = sum(np.trace(B.conj().T @ Tb @ B @ TWb).real / Zn for B in Bs) / J
        rhs = J ** (-1 + delta) * normG ** (1 - delta) * (M * M / Zn) ** delta * Zb ** 2
        worst = min(worst, (rhs - lhs) / max(rhs, 1e-300))
    return worst


# ---------------------------------------------------------------- B
def test_B(trials=400):
    worst = np.inf
    for _ in range(trials):
        m = int(rng.integers(2, 8))
        T, lam, q = rand_psd_contraction(m, spread=rng.uniform(0.1, 5), zero_frac=rng.choice([0, 0, 0.3]))
        k = 2 * int(rng.integers(1, 5))
        d = int(rng.integers(1, 6))
        r = int(rng.integers(0, 4))
        n = k * d + r
        D = rng.normal(size=(m, m)) + 1j * rng.normal(size=(m, m))
        if rng.random() < 0.3:      # make D close to a positive operator sometimes (near-equality regime)
            D = mpow(lam, q, d) + 0.05 * D
        Zn = float(np.sum(lam ** n))
        lhs = abs(np.trace(D @ mpow(lam, q, n - d))) ** k
        DD = D @ D.conj().T
        w, v = np.linalg.eigh(DD)
        w = np.clip(w, 0, None)
        DDk = (v * w ** (k // 2)) @ v.conj().T
        Tr = mpow(lam, q, r) if r > 0 else np.eye(m)
        rhs = Zn ** (k - 1) * np.trace(DDk @ Tr).real
        worst = min(worst, (rhs - lhs) / max(rhs, 1e-300))
    return worst


# ---------------------------------------------------------------- C
def test_C(trials=300):
    worst_ratio = 0.0
    for _ in range(trials):
        m = int(rng.integers(2, 9))
        T, lam, q = rand_psd_contraction(m, spread=rng.uniform(0.01, 8))
        B = rng.normal(size=(m, m)) + 1j * rng.normal(size=(m, m))
        nB = np.linalg.norm(B, 2)
        v = int(rng.choice([1, 2, 6]))
        h = int(rng.integers(1, 5))
        l = int(rng.integers(1, 60))
        lp = int(rng.integers(1, 60))
        S = np.zeros((m, m), dtype=complex)
        for mm in range(v + 1):
            S += math.comb(v, mm) * (-1) ** mm * mpow(lam, q, l + mm * h) @ B @ mpow(lam, q, lp + (v - mm) * h)
        bound = 0.0
        for j in range(v + 1):
            a = (j * h / (math.e * l)) ** j if j else 1.0
            c = ((v - j) * h / (math.e * lp)) ** (v - j) if v - j else 1.0
            bound += math.comb(v, j) * a * c
        bound *= nB
        worst_ratio = max(worst_ratio, np.linalg.norm(S, 2) / bound)
    return worst_ratio


# ---------------------------------------------------------------- D
def slab_law(K, n, w1, w2, qgap):
    """Joint law of two complete slab strings on a circle of n steps."""
    m = K.shape[0]
    g = n - w1 - w2 - qgap
    Kq = np.linalg.matrix_power(K, qgap)
    Kg = np.linalg.matrix_power(K, g)

    def paths(w):
        if w == 0:
            return [(i,) for i in range(m)], np.ones(m)
        out, wt = [(i,) for i in range(m)], np.ones(m)
        for _ in range(w):
            new_out, new_wt = [], []
            for p, x in zip(out, wt):
                for j in range(m):
                    new_out.append(p + (j,))
                    new_wt.append(x * K[p[-1], j])
            out, wt = new_out, np.array(new_wt)
        return out, wt

    p1, w1v = paths(w1)
    p2, w2v = paths(w2)
    s1 = np.array([p[0] for p in p1]); e1 = np.array([p[-1] for p in p1])
    s2 = np.array([p[0] for p in p2]); e2 = np.array([p[-1] for p in p2])
    P = w1v[:, None] * w2v[None, :] * Kq[e1[:, None], s2[None, :]] * Kg[e2[None, :], s1[:, None]]
    Z = np.trace(np.linalg.matrix_power(K, n))
    return P / Z


def Y_of(lam, b, n):
    """Y = log(Z_b Z_{2n-b} / Z_n^2), evaluated without cancellation through
    Z_b Z_{2n-b} - Z_n^2 = sum_{i<j} (l_i l_j)^b (l_i^{n-b} - l_j^{n-b})^2.
    (A first version used the difference of logs and returned Y = 0.0 for
    nearly frozen spectra, which produced a spurious TV/bound = inf.)"""
    lam = np.clip(np.asarray(lam, dtype=float), 0.0, None)
    lam = lam / lam.max()
    m = len(lam)
    terms = []
    for i in range(m):
        for j in range(i + 1, m):
            hi, lo = max(lam[i], lam[j]), min(lam[i], lam[j])
            if hi == 0.0 or lo == 0.0:
                gap = hi ** (n - b)
            else:
                gap = -hi ** (n - b) * math.expm1((n - b) * (math.log(lo) - math.log(hi)))
            terms.append((hi * lo) ** b * gap * gap)
    zn = float(np.sum(lam ** n))
    return math.log1p(math.fsum(terms) / (zn * zn))


def tv_bound(Y):
    return min(1.0, math.exp(Y / 4) * math.sqrt(2 * math.expm1(Y / 2)))


def test_D(trials=300):
    worst_ratio = 0.0
    tight = (0.0, None)
    for t in range(trials):
        m = int(rng.integers(2, 5))
        # entrywise positive, symmetric, PSD kernel: X X^T with positive X, plus near-frozen structure
        X = rng.random((m, m)) ** rng.uniform(0.3, 6) + 1e-3
        K = X @ X.T
        if rng.random() < 0.5:
            K = K + rng.uniform(0, 50) * np.eye(m)       # near-degenerate ("frozen") levels
        lam = np.linalg.eigvalsh(K)
        n = int(rng.integers(8, 15))
        w1 = int(rng.integers(0, 3)); w2 = int(rng.integers(0, 3))
        b = int(rng.integers(2, 6))
        qs = [qq for qq in range(1, n - w1 - w2) if qq >= b / 2 and n - w1 - w2 - qq >= b / 2]
        if len(qs) < 2:
            continue
        Y = Y_of(lam, b, n)
        bd = tv_bound(Y)
        laws = {qq: slab_law(K, n, w1, w2, qq) for qq in qs}
        for i in range(len(qs)):
            for j in range(i + 1, len(qs)):
                tv = 0.5 * np.abs(laws[qs[i]] - laws[qs[j]]).sum()
                ratio = tv / bd if bd > 0 else (0.0 if tv < 1e-14 else np.inf)
                if ratio > worst_ratio:
                    worst_ratio = ratio
                    tight = (tv, (m, n, b, w1, w2, qs[i], qs[j], Y, bd))
    return worst_ratio, tight


def two_level_sharpness():
    """thermal-fidelity.md section 4, third bullet: D0 = 2, lambda = e^{-m a}."""
    rows = []
    for L in (8, 32, 128, 512):
        a = 1.0 / 8
        mass, c = 1.0, 2.0
        n = int(L / a)
        b = math.ceil(c * math.log(L) / a)
        lam = math.exp(-mass * a)
        K = np.array([[1 + lam, 1 - lam], [1 - lam, 1 + lam]]) / 2   # eigenvalues 1, lam; strictly positive
        ev = [1.0, lam]
        # stable evaluation of Y via eq (7): e^Y - 1 = lam^b (1-lam^(n-b))^2 / (1+lam^n)^2
        Y = math.log1p(lam ** b * (1 - lam ** (n - b)) ** 2 / (1 + lam ** n) ** 2)
        q0 = math.ceil(b / 2)
        # sign-sign pairing at gap q:  (lam^q + lam^(n-q)) / (1 + lam^n)
        pair = lambda qq: (lam ** qq + lam ** (n - qq)) / (1 + lam ** n)
        diff = pair(q0) - pair(n // 2)
        rows.append((L, n, b, Y, L ** (-mass * c), diff, math.sqrt(Y), tv_bound(Y)))
    return rows


# ---------------------------------------------------------------- E
def binary_x(C):
    y = math.sqrt(2 * C - 1)
    return (1 - y) / (1 + y)


def Hbin(x):
    if x <= 0:
        return 0.0
    return math.log1p(x) - x * math.log(x) / (1 + x)


def test_E(trials=200000):
    worst1 = np.inf   # min of D_r(p) - D_r(b(x))
    worst2 = np.inf   # min of (r-1)H(b(x^2)) - D_r(p^[2])
    worst3 = np.inf   # min over s>2 of sum p^s - binary value (relative)
    for _ in range(trials):
        m = int(rng.integers(2, 12))
        # dominant entry plus a random tail, so that purity > 1/2 often
        tail = rng.random(m - 1) ** rng.uniform(0.5, 8)
        tail = tail / tail.sum() * rng.uniform(0, 0.45)
        p = np.concatenate([[1 - tail.sum()], tail])
        C = float(np.sum(p * p))
        if C <= 0.5 + 1e-9:
            continue
        x = binary_x(C)
        bx = np.array([1.0, x]) / (1 + x)
        r = rng.uniform(1.0001, 2.0)
        Dr = lambda pp, rr: -math.log(float(np.sum(pp ** rr)))
        worst1 = min(worst1, Dr(p, r) - Dr(bx, r))
        p2 = p * p / C
        worst2 = min(worst2, (r - 1) * Hbin(x * x) - Dr(p2, r))
        s = 2 * r
        worst3 = min(worst3, float(np.sum(p ** s)) - float(np.sum(bx ** s)))
    return worst1, worst2, worst3


# ---------------------------------------------------------------- F
def test_F(trials=200000):
    worst_a = np.inf
    worst_b = np.inf
    for _ in range(trials):
        m = int(rng.integers(2, 10))
        tail = rng.random(m - 1) ** rng.uniform(0.5, 8)
        tail = tail / tail.sum() * rng.uniform(0, 0.006)
        p = np.concatenate([[1 - tail.sum()], tail])
        C = float(np.sum(p * p))
        F = -math.log(C)
        if F > 0.01 or F <= 0:
            continue
        qv = p * p / C
        defect = 1 - float(np.sum(qv * qv))
        worst_a = min(worst_a, (math.expm1(F)) ** 2 / 2 - defect)
        D2q = -math.log1p(-defect)
        worst_b = min(worst_b, F * F - D2q)
    return worst_a, worst_b


# ---------------------------------------------------------------- G
def test_G(trials=300):
    worst12 = np.inf
    worst13 = np.inf
    for _ in range(trials):
        m = int(rng.integers(2, 8))
        T, lam, q = rand_psd_contraction(m, spread=rng.uniform(0.2, 4))
        # make the top simple and compute d, delta_L as in (11)
        rho = np.sort(lam)[::-1]
        A = rng.normal(size=(m, m)) + 1j * rng.normal(size=(m, m))
        w = 1
        L = 4 * int(rng.integers(6, 14))
        k0 = int(rng.integers(1, 3)); k = k0 + int(rng.integers(0, 4)); u = int(rng.integers(1, 4))
        s = L // 2 - 2 * w - k
        if s <= 0 or k + u >= L - 2 * w:
            continue
        d = -math.log(rho[1]) if rho[1] > 0 else np.inf
        deltaL = float(np.sum(rho[1:] ** L))
        Zp = 1 + deltaL
        X = lambda kk: A @ mpow(lam, q, kk) @ A.conj().T
        C = lambda kk: np.trace(X(kk) @ mpow(lam, q, L - 2 * w - kk)).real / Zp
        Xk = X(k)
        Ts = mpow(lam, q, s)
        four = np.trace(Xk @ Ts @ Xk @ Ts).real
        lhs = C(k) - C(k + u)
        rhs = math.exp(-d * (k - k0)) * C(k0) + math.sqrt(deltaL * four) / Zp
        worst12 = min(worst12, (rhs - lhs) / max(abs(rhs), 1e-300))
        bb = int(rng.integers(1, s + 1))
        rhs13 = np.trace(Xk @ mpow(lam, q, bb) @ Xk @ mpow(lam, q, 2 * s - bb)).real
        worst13 = min(worst13, (rhs13 - four) / max(abs(rhs13), 1e-300))
    return worst12, worst13


if __name__ == "__main__":
    print("A  log-period (3): min relative slack (RHS-LHS)/RHS =", f"{test_A():.3e}")
    print("B  log-period (4): min relative slack (RHS-LHS)/RHS =", f"{test_B():.3e}")
    print("C  padded differences v in {1,2,6}: max ||.||/bound =", f"{test_C():.4f}", "(claim <= 1)")
    wr, tight = test_D()
    print("D  thermal-fidelity (2): max TV/bound =", f"{wr:.4f}", "(claim <= 1); tightest case (TV,(m,n,b,w1,w2,q,q',Y,bound)) =", tight)
    print("D' two-level sharpness, m=1, c=2, a=1/8:  L, n, b, Y, L^(-mc), pairing change q=b/2 -> n/2, sqrt(Y), bound")
    for row in two_level_sharpness():
        print("    L=%d n=%d b=%d Y=%.4e L^-mc=%.4e dPair=%.4e sqrtY=%.4e bound=%.4e" % row)
    w1, w2, w3 = test_E()
    print("E  purity (4): min[D_r(p)-D_r(b)] =", f"{w1:.3e}", " min[(r-1)H(b(x^2))-D_r(p^[2])] =", f"{w2:.3e}",
          " min[sum p^2r - binary] =", f"{w3:.3e}", "(claims: all >= 0)")
    wa, wb = test_F()
    print("F  purity (9): min[(e^F-1)^2/2 - (1-sum q^2)] =", f"{wa:.3e}", " min[F^2 - D_2(q)] =", f"{wb:.3e}", "(claims: >= 0)")
    w12, w13 = test_G()
    print("G  purity (12): min relative slack =", f"{w12:.3e}", "  (13): min relative slack =", f"{w13:.3e}", "(claims: >= 0)")

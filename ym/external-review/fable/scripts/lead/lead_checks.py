"""Lead reviewer's own independent sanity checks (numpy only).

Each block tests one elementary step that a headline result of the reviewed
project rests on.  These are numerical checks of arithmetic and geometry; they
are not proofs and they do not test the analytic estimates themselves.

Run from the repository root:
    OPENBLAS_NUM_THREADS=1 python3 -B ym/external-review/fable/scripts/lead/lead_checks.py
"""
import math
import numpy as np

rng = np.random.default_rng(20261217)


def check_jld_geometry(trials=200_000):
    """Ledger D (ym/proofs/stress.md, 'asymmetric hole lemma').

    Coincidence region G = {(t,k): P0 - |k - P| < t < m}.  A hyperboloid
    (p-(a,u))^2 = M^2 is admissible iff it does not meet G:
        lower sheet  a - sqrt(M^2+|k-u|^2) <= P0 - |k-P|   for all k,
        upper sheet  a + sqrt(M^2+|k-u|^2) >= m            for all k  (i.e. a+M >= m).
    Claim: every admissible hyperboloid has M - |a| >= m - 2 P0, so none meets
    the real strip |p0| < m - 2 P0.  We sample (a,u,M), test admissibility on a
    dense grid of k (one spatial dimension suffices by rotation about the axis
    through u and P), and record the minimum of M - |a| over admissible samples.
    """
    m, P0 = 1.0, 0.3
    P = 0.0
    ks = np.concatenate([np.linspace(-60, 60, 4001), np.array([-1e4, 1e4, -1e6, 1e6])])
    worst = math.inf
    n_adm = 0
    for _ in range(trials):
        a = rng.uniform(-3, 3)
        u = rng.uniform(-3, 3)
        M = rng.uniform(0, 4)
        root = np.sqrt(M * M + (ks - u) ** 2)
        lower_ok = np.all(a - root <= P0 - np.abs(ks - P) + 1e-12)
        upper_ok = a + M >= m
        if lower_ok and upper_ok:
            n_adm += 1
            worst = min(worst, M - abs(a))
    print(f"[D] admissible samples: {n_adm}; min(M-|a|) = {worst:.6f}; "
          f"claimed lower bound m-2P0 = {m - 2 * P0:.6f}")
    assert worst >= m - 2 * P0 - 1e-9


def check_dyadic_sum():
    """Ledger WF (ym/proofs/wilson-filling.md, eq. (5)).

    sum over dyadic h <= R of min{(h/R) H, (R/h)^3} <= C min{H, H^{3/4}}.
    We evaluate the ratio over a wide range of R and H.
    """
    worst = 0.0
    for logR in range(1, 40):
        R = 2.0 ** logR
        hs = 2.0 ** np.arange(0, logR + 1)
        for logH in np.linspace(-30, 4 * logR * math.log10(2) + 1, 400):
            H = 10.0 ** logH
            s = np.minimum(hs / R * H, (R / hs) ** 3).sum()
            worst = max(worst, s / min(H, H ** 0.75))
    print(f"[WF] sup of dyadic sum / min(H, H^(3/4)) over tested range = {worst:.4f}")
    assert worst < 4.0


def check_hole_filling_recursion():
    """Ledger WF (2) / WM (4): z_j <= C(1+j) + (3/4) z_{j+1}, z_J = O(1 + log R),
    J = floor(log2 R) + 1, must give z_0 bounded uniformly in R.
    """
    C = 5.0
    worst = 0.0
    for logR in range(1, 200):
        J = logR + 1
        z = C * (1 + logR * math.log(2) * 4)  # log(1 + C R^4)-type terminal value
        for j in range(J - 1, -1, -1):
            z = C * (1 + j) + 0.75 * z
        worst = max(worst, z)
    print(f"[WF] sup_R z_0 for C=5 over R = 2^1..2^199: {worst:.3f} (bounded: 16C + small)")
    assert worst < 20 * C


def check_star_constants():
    """Ledger BS/SB: single-link center 'star' for defining SU(n).

    s(zV) for z = exp(2 pi i/n): quadratic form coefficient is cos(2 pi/n), so a
    strict local minimum needs cos(2 pi/n) > 0 (n >= 5).  Star action
    A = 6 (1 - cos(2 pi/n)); along beta ~ b log D with b = 11 n^2/(12 pi^2) the
    Boltzmann factor is D^(-xi), xi = b A = 11 (sin(pi/n)/(pi/n))^2.
    """
    for n in range(2, 13):
        A = 6 * (1 - math.cos(2 * math.pi / n))
        b = 11 * n * n / (12 * math.pi ** 2)
        xi = b * A
        xi_closed = 11 * (math.sin(math.pi / n) / (math.pi / n)) ** 2
        assert abs(xi - xi_closed) < 1e-12
        print(f"[BS] n={n:2d} cos(2pi/n)={math.cos(2*math.pi/n):+.4f} "
              f"local min={'yes' if math.cos(2*math.pi/n) > 1e-12 else 'no '} "
              f"A={A:.4f} b={b:.4f} xi={xi:.4f}")
    assert 11 * (math.sin(math.pi / 5) / (math.pi / 5)) ** 2 > 9.6
    assert 11 * (math.sin(math.pi / 10) / (math.pi / 10)) ** 2 > 10.64


def check_star_local_minimum(n=5, trials=2000):
    """Direct check that V -> 1 - Re tr(z V)/n has a strict local minimum at
    V = 1 on SU(n) iff cos(2 pi/n) > 0: second-order expansion along random
    su(n) directions, by finite differences."""
    def expm_skew(X):
        w, U = np.linalg.eigh(1j * X)  # 1j*X is Hermitian for skew-Hermitian X
        return (U * np.exp(-1j * w)) @ U.conj().T

    z = np.exp(2j * math.pi / n)
    mins = []
    for _ in range(trials):
        X = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
        X = (X - X.conj().T) / 2
        X -= np.trace(X) / n * np.eye(n)
        X /= np.sqrt(np.trace(X.conj().T @ X).real)
        eps = 1e-3
        f = lambda t: 1 - (z * np.trace(expm_skew(t * X))).real / n
        second = (f(eps) - 2 * f(0) + f(-eps)) / eps ** 2
        mins.append(second)
    print(f"[BS] SU({n}): min second derivative at centre element over {trials} "
          f"directions = {min(mins):+.5f}; predicted cos(2pi/n)/n = {math.cos(2*math.pi/n)/n:+.5f}")
    return min(mins)


def check_af_sign():
    """Faizal-Shabir (10.55) versus (10.57): with mu dg/dmu = -beta0 g^3 and a
    blocking step mu -> mu/b (coarser lattice), g must INCREASE."""
    N, b = 3, 2.0
    beta0 = 11 * N / (48 * math.pi ** 2)
    for g in (0.05, 0.1, 0.2):
        g_coarse = (g ** -2 - 2 * beta0 * math.log(b)) ** -0.5   # mu -> mu / b
        g_fine = (g ** -2 + 2 * beta0 * math.log(b)) ** -0.5     # mu -> mu * b
        print(f"[FS] g={g}: coarse step (g'-g)/g^3 = {(g_coarse - g) / g ** 3:+.5f}; "
              f"fine step = {(g_fine - g) / g ** 3:+.5f}; beta0 log b = {beta0 * math.log(b):.5f}")
        assert g_coarse > g > g_fine


def check_sb_constant():
    """Ledger HT: Stefan-Boltzmann log Z = (pi^2/45) V T^3 per two-polarisation
    species, from the mode sum  -2 * int d^3k/(2pi)^3 log(1 - exp(-k/T))."""
    k = np.linspace(1e-6, 80, 2_000_001)
    integrand = -2 * k ** 2 * np.log1p(-np.exp(-k)) / (2 * math.pi ** 2)
    val = float(((integrand[1:] + integrand[:-1]) * 0.5 * np.diff(k)).sum())
    print(f"[HT] photon-gas log Z / (V T^3) = {val:.8f}; pi^2/45 = {math.pi ** 2 / 45:.8f}")
    assert abs(val - math.pi ** 2 / 45) < 1e-6


if __name__ == "__main__":
    check_jld_geometry()
    check_dyadic_sum()
    check_hole_filling_recursion()
    check_star_constants()
    m5 = check_star_local_minimum(5)
    m4 = check_star_local_minimum(4)
    m3 = check_star_local_minimum(3)
    assert m5 > 0 and abs(m4) < 1e-4 and m3 < 0
    check_af_sign()
    check_sb_constant()
    print("ALL LEAD CHECKS PASSED")

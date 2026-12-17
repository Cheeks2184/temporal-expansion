"""Track M1b: independent checks of the five-field pair of
ym/proofs/finite-stress.md (ledger N).  Nothing is imported from the project.

  (a) the closed profile f(z) = z^4 h^2 + 3 z^2 h a + (6 - z^2) a^2 against a
      direct Wick contraction with numerically differentiated propagators;
  (b) an independent Newton solve (mpmath, 70 digits) started from the
      8-digit masses quoted in the text, compared with the 57-digit centres
      hard-coded in ym/experiments/stress_pair.py;
  (c) what the pair does NOT match: off-panel times and other components;
  (d) size-1 illustration of the bounded-window claim: how many heavy copies
      are needed to hide one massless field as the time window grows.

Run:  ~/.cache/ym-research/ym-venv/bin/python n_check_pair.py
"""
import mpmath as mp

mp.mp.dps = 70
C4 = (4 * mp.pi ** 2) ** 2


def G(s, rho):
    """Euclidean scalar propagator in d=4."""
    if s == 0:
        return 1 / (4 * mp.pi ** 2 * rho ** 2)
    return s * mp.besselk(1, s * rho) / (4 * mp.pi ** 2 * rho)


def wick_T44(s, t):
    """<T44(0) T44(t e)> for T44 = (1/2):[(d_t phi)^2 - |grad phi|^2 - s^2 phi^2]:
    = (1/2) tr(A D A D^T), A = diag(1,-1,-1,-1,-1), D = <X(0) X(te)^T>,
    X = (d_0 phi, d_i phi, s phi).  Derivatives by mp.diff (independent of the
    closed forms in the proof)."""
    g = lambda r: G(s, r)
    g1 = mp.diff(g, t)
    g2 = mp.diff(g, t, 2)
    D = mp.zeros(5, 5)
    D[0, 0] = -g2
    for i in (1, 2, 3):
        D[i, i] = -g1 / t
    D[4, 4] = s ** 2 * g(t)
    D[0, 4] = -s * g1
    D[4, 0] = s * g1
    A = mp.diag([1, -1, -1, -1, -1])
    return (A * D * A * D.T)[0, 0] * 0 + sum((A * D * A * D.T)[i, i] for i in range(5)) / 2


def wick_T11(s, t):
    """Spatial diagonal component, same conventions (A = diag(-1,1,-1,-1,-1))."""
    g = lambda r: G(s, r)
    g1 = mp.diff(g, t)
    g2 = mp.diff(g, t, 2)
    D = mp.zeros(5, 5)
    D[0, 0] = -g2
    for i in (1, 2, 3):
        D[i, i] = -g1 / t
    D[4, 4] = s ** 2 * g(t)
    D[0, 4] = -s * g1
    D[4, 0] = s * g1
    A = mp.diag([-1, 1, -1, -1, -1])
    return sum((A * D * A * D.T)[i, i] for i in range(5)) / 2


def f(z):
    z = mp.mpf(z)
    if z == 0:
        return mp.mpf(24)
    h = z * mp.besselk(1, z)
    a = z ** 2 * mp.besselk(2, z)
    return z ** 4 * h ** 2 + 3 * z ** 2 * h * a + (6 - z ** 2) * a ** 2


TIMES = [mp.mpf(1) / 8, mp.mpf(1) / 4, mp.mpf(1) / 2, mp.mpf(1)]
MASSIVE = [mp.mpf(x) for x in ("1", "1.02", "3.06", "9.18", "27.54")]
START = [mp.mpf(x) for x in ("1.93131625", "2.58629381", "9.41917675", "26.55025073")]
CENTERS = [mp.mpf(x) for x in (
    "1.93131624553317796424290023757023927284368580719015851380",
    "2.58629381039330865041326550768755782540622187924622957153",
    "9.41917674762518447028390931373131574942066889737165550981",
    "26.5502507342656522714486960050565159976897154999043639855")]


def total(masses, t):
    return sum(f(m * t) for m in masses)


def F(*x):
    return [24 + total(x, t) - total(MASSIVE, t) for t in TIMES]


if __name__ == "__main__":
    print("(a) closed profile vs direct Wick contraction, (4 pi^2)^2 t^8 C_s(t) - f(st):")
    worst = 0
    for s in ("0.3", "1", "1.02", "2.58629381", "9.18", "27.54"):
        for t in ("0.125", "0.5", "1", "3"):
            s_, t_ = mp.mpf(s), mp.mpf(t)
            d = abs(C4 * t_ ** 8 * wick_T44(s_, t_) - f(s_ * t_)) / f(s_ * t_)
            worst = max(worst, d)
    print("    worst relative difference over 24 (s,t) pairs:", mp.nstr(worst, 5))
    print("    massless: (4 pi^2)^2 t^8 C_0(t) =",
          mp.nstr(C4 * mp.mpf(2) ** 8 * wick_T44(0, mp.mpf(2)), 20), "(claimed f(0)=24)")

    print("\n(b) independent Newton solve from the 8-digit masses in the text")
    root = mp.findroot(F, START, tol=mp.mpf(10) ** -60, maxsteps=50)
    root = [root[i] for i in range(4)]
    for r, c in zip(root, CENTERS):
        print("    root", mp.nstr(r, 45), "  |root - centre| =", mp.nstr(abs(r - c), 5))
    res = F(*root)
    print("    residuals at the four panel times:", [mp.nstr(abs(v), 5) for v in res])
    J = mp.matrix(4, 4)
    for i, t in enumerate(TIMES):
        for j, m in enumerate(root):
            J[i, j] = t * mp.diff(f, m * t)
    print("    Jacobian determinant:", mp.nstr(mp.det(J), 10),
          "  cond_inf:", mp.nstr(mp.norm(J, mp.inf) * mp.norm(J ** -1, mp.inf), 6))
    gapless = [mp.mpf(0)] + root
    print("    gapless masses > g=1 apart from the massless one:", all(m > 1 for m in root))

    print("\n(c) scope: normalized T44 pair value, gapped vs gapless theory")
    print(f"    {'t':>7} {'gapped':>22} {'gapless':>22} {'difference':>14}")
    for t in ("0.125", "0.25", "0.5", "1", "0.1", "0.33", "0.75", "2", "5", "10"):
        t_ = mp.mpf(t)
        a_, b_ = total(MASSIVE, t_), total(gapless, t_)
        print(f"    {t:>7} {mp.nstr(a_, 15):>22} {mp.nstr(b_, 15):>22} {mp.nstr(a_ - b_, 5):>14}")
    print("    other component <T11 T11> at the panel times (not part of the panel):")
    for t in TIMES:
        a_ = sum(wick_T11(m, t) for m in MASSIVE) * C4 * t ** 8
        b_ = sum(wick_T11(m, t) for m in gapless) * C4 * t ** 8
        print(f"    t={mp.nstr(t, 4):>6}  gapped {mp.nstr(a_, 15):>20}  gapless {mp.nstr(b_, 15):>20}"
              f"  diff {mp.nstr(a_ - b_, 5)}")

    print("\n(d) size-1 window score for the energy density (g=1, target m=1.5, tau=1):")
    print("    score(s) = q C(s) - (1+q) C(s+tau) + C(s+2 tau), s = 2 t0 + 2 h")
    q, tau = mp.exp(-mp.mpf("1.5")), mp.mpf(1)

    def score(mass, s):
        c = lambda u: f(mass * u) / u ** 8
        return q * c(s) - (1 + q) * c(s + tau) + c(s + 2 * tau)

    print(f"    {'s':>5} {'massless score':>16} {'one heavy (1.02)':>18} {'copies needed':>15}")
    for s in ("0.5", "1", "2", "3", "4", "6", "8", "10"):
        s_ = mp.mpf(s)
        a_, b_ = score(0, s_), score(mp.mpf("1.02"), s_)
        need = "0" if a_ >= 0 else mp.nstr(-a_ / b_, 4)
        print(f"    {s:>5} {mp.nstr(a_, 6):>16} {mp.nstr(b_, 6):>18} {need:>15}")

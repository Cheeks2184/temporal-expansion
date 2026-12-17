#!/usr/bin/env python3
"""Track M2: attainability of the thermal / purity hypotheses in exactly
solvable Gaussian lattice models in 3+1 dimensions.

Run:  OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 m2_free_scalar.py

Model: free lattice scalar, action sum_x [ 1/2 sum_mu (dphi)^2 + 1/2 M^2 phi^2 ],
periodic box.  The time-transfer matrix on a spatial N1 x N2 x N3 torus is a
product of oscillators with one-step frequencies
    cosh(w_k) = 1 + (M^2 + sum_i 4 sin^2(pi k_i / N_i)) / 2 ,
and  Z(t; N) = prod_k [2 sinh(t w_k / 2)]^(-1) = det(-Lap + M^2)^(-1/2)
(permutation symmetric in the four sides; checked in block 0).

Quantities (T normalised by its top eigenvalue):
    X_t = log Tr T^t          = - sum_k log(1 - exp(-t w_k))
    purity Tr rho_t^2         = prod_k tanh(t w_k / 2)
    Y(b, n) = X_b + X_{2n-b} - 2 X_n
"Massless" controls drop the k = 0 mode (with it the trace diverges, i.e.
every hypothesis fails trivially).  Free Maxwell in Coulomb gauge is two such
massless towers; compact torons only add further low states, so the massless
numbers are optimistic (upper bounds on purity, lower bounds on X_b).
"""
import math
import numpy as np


def omegas(shape, M):
    """Sorted-agnostic flat array of one-step frequencies on a spatial torus."""
    s = [4 * np.sin(np.pi * np.arange(N) / N) ** 2 for N in shape]
    p2 = s[0][:, None, None] + s[1][None, :, None] + s[2][None, None, :]
    return np.arccosh(1 + (M * M + p2) / 2).ravel()


def logZ(t, shape, M):
    w = omegas(shape, M)
    x = t * w
    # log(2 sinh(x/2)) = x/2 + log(1 - e^{-x})
    return -float(np.sum(x / 2 + np.log1p(-np.exp(-x))))


def X_of(t, w):
    return -float(np.sum(np.log1p(-np.exp(-t * w))))


def purity(t, w):
    return float(np.exp(np.sum(np.log(np.tanh(t * w / 2)))))


def F_of(t, w):
    return -float(np.sum(np.log(np.tanh(t * w / 2))))


# ---------------------------------------------------------------- 0
def block0():
    print("== 0. Permutation symmetry of Z (needed by purity.md section 1)")
    M = 0.37
    a = logZ(3, (4, 5, 6), M)
    b = logZ(4, (3, 5, 6), M)
    c = logZ(6, (4, 5, 3), M)
    d = logZ(5, (6, 3, 4), M)
    print("   log Z for the four choices of time axis on a 3x4x5x6 torus:", a, b, c, d)
    assert max(abs(a - b), abs(a - c), abs(a - d)) < 1e-9


# ---------------------------------------------------------------- 1
def block1():
    print("== 1. Purity P(n) = Z(2n,2n,2n,2n)/Z(n,2n,2n,2n)^2 = prod_k tanh(n w_k/2), spatial (2n)^3, time n")
    print("   rows: m*l (physical mass x time extent); columns: n (lattice sites in the short direction, a = l/n)")
    ns = (4, 8, 16, 32)
    print("   m*l    " + "  ".join(f"n={n:<10d}" for n in ns) + "  CE_exact_vacuum(n=32)")
    for ml in (0.5, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0, 9.0, 10.0):
        row = []
        for n in ns:
            w = omegas((2 * n,) * 3, ml / n)
            row.append(purity(n, w))
        # EV: with the exact Gaussian vacuum as trial, C*E = thermal mean of (H-E0)/gap
        w = omegas((64,) * 3, ml / 32)
        xk = np.exp(-32 * w)
        ce = float(np.sum((w / w.min()) * xk / (1 - xk)))
        print(f"   {ml:5.1f}  " + "  ".join(f"{p:<12.6f}" for p in row) + f"  {ce:.5f}")

    def root(target, n):
        lo, hi = 1.0, 20.0
        for _ in range(60):
            mid = (lo + hi) / 2
            if purity(n, omegas((2 * n,) * 3, mid / n)) < target:
                lo = mid
            else:
                hi = mid
        return hi
    for target, name in ((0.94230552358628, "S_*"), (0.943, ".943"), (0.99, ".99"), (0.999, ".999")):
        vals = [root(target, n) for n in (8, 16, 32)]
        print(f"   smallest m*l with P >= {name}: n=8: {vals[0]:.4f}  n=16: {vals[1]:.4f}  n=32: {vals[2]:.4f}")
    # EV threshold
    lo, hi = 1.0, 20.0
    for _ in range(60):
        mid = (lo + hi) / 2
        w = omegas((64,) * 3, mid / 32)
        xk = np.exp(-32 * w)
        ce = float(np.sum((w / w.min()) * xk / (1 - xk)))
        lo, hi = (mid, hi) if ce > 0.028 else (lo, mid)
    print(f"   smallest m*l with C*E <= .028 for the exact vacuum trial (n=32): {hi:.4f}")
    print("   massless controls (k=0 dropped; with it P = 0):")
    for n in (4, 8, 16, 32):
        w = omegas((2 * n,) * 3, 0.0)
        w = w[w > 1e-12]
        p = purity(n, w)
        print(f"     n={n:3d}: one massless scalar P' = {p:.6f};  free Maxwell (2 polarisations, no torons) <= {p * p:.6f}")


# ---------------------------------------------------------------- 2
def block2():
    print("== 2. Bootstrap inequality purity.md (7) on the free massive scalar at fixed lattice mass (fixed 'coupling')")
    print("   F(n) = -log P(n);  drift n*(F(n+1)-F(n)) must be <= Psi(F(n)) + O(1/n) while eta <= F <= F_*")
    M = 0.25

    def Psi(F):
        C = math.exp(-F)
        y = math.sqrt(2 * C - 1)
        x = (1 - y) / (1 + y)
        return 6 * math.log1p(x) + 2 * math.log(x) * (x / (1 + x) - 4 * x * x / (1 + x * x))
    Fs = {}
    for n in range(14, 44):
        Fs[n] = F_of(n, omegas((2 * n,) * 3, M))
    print("   n   M*n    F(n)        n*(F(n+1)-F(n))   Psi(F(n))    ok")
    for n in range(14, 43):
        F = Fs[n]
        if F < math.log(2) - 1e-3:
            drift = n * (Fs[n + 1] - F)
            ps = Psi(F)
            flag = "yes" if drift <= ps else "NO"
            if n % 2 == 0:
                print(f"   {n:2d}  {M * n:5.2f}  {F:.6e}  {drift:+.6e}   {ps:+.6e}   {flag}")
    print("   doubling step (10): 81 F(2n) <= (81 F(n))^2 once F(n) <= 1/1000")
    for n in (36, 40, 44, 48):
        Fn = F_of(n, omegas((2 * n,) * 3, M))
        F2 = F_of(2 * n, omegas((4 * n,) * 3, M))
        print(f"   n={n}: F(n)={Fn:.4e}  F(2n)={F2:.4e}  81F(n)^2={81 * Fn * Fn:.4e}  precondition F(n)<=1e-3: {Fn <= 1e-3}  inequality holds: {F2 <= 81 * Fn * Fn}")
    print("   intermediate rectangles, purity.md (5) at r = 2:  F_{j+1} <= 2 F_j + D_2(q_j)")
    n, M2 = 4, 1.2
    for j in range(3):
        Aj = (4 * n,) * j + (2 * n,) * (3 - j)
        Aj1 = (4 * n,) * (j + 1) + (2 * n,) * (2 - j)
        Fj = 2 * logZ(n, Aj, M2) - logZ(2 * n, Aj, M2)
        Fj1 = 2 * logZ(n, Aj1, M2) - logZ(2 * n, Aj1, M2)
        D2q = 2 * logZ(2 * n, Aj, M2) - logZ(4 * n, Aj, M2)
        print(f"   j={j}: F_j={Fj:.6e}  F_(j+1)={Fj1:.6e}  2F_j + D_2(q_j)={2 * Fj + D2q:.6e}  ok={Fj1 <= 2 * Fj + D2q + 1e-12}")


# ---------------------------------------------------------------- 3
def block3():
    print("== 3. Log-period (LP) and thermal-fidelity (TF) hypotheses, physical mass m = 1 (units of 1/l_0)")
    print("   b = ceil(c log L / a) steps, n = L/a sites per side, X_b = log Tr T^b, Y = X_b + X_(2n-b) - 2 X_n")
    print("   gas estimate X ~ L^3 (m/(2 pi beta))^(3/2) e^(-m beta), beta = b a;  predicted exponent 3 - c m (up to logs)")
    for a in (0.5, 0.25):
        for c in (1.0, 2.5, 3.0, 4.0):
            prev = None
            print(f"   a={a}  c={c}:   L     n     b    X_b          gas est.     X_b/est  Y(b,n)       alpha_eff(X)  -gamma_eff(Y)")
            Ls = (8, 16, 32, 64) if a == 0.25 else (8, 16, 32, 64, 128)
            for L in Ls:
                n = int(round(L / a))
                b = math.ceil(c * math.log(L) / a)
                w = omegas((n,) * 3, a * 1.0)
                Xb = X_of(b, w)
                Xn = X_of(n, w)
                X2 = X_of(2 * n - b, w)
                Y = Xb + X2 - 2 * Xn
                beta = b * a
                est = L ** 3 * (1.0 / (2 * math.pi * beta)) ** 1.5 * math.exp(-beta)
                if prev:
                    al = math.log(Xb / prev[1]) / math.log(L / prev[0])
                    ga = math.log(Y / prev[2]) / math.log(L / prev[0])
                    tail = f"{al:+.3f}        {ga:+.3f}"
                else:
                    tail = ""
                print(f"                  {L:4d} {n:5d} {b:5d}  {Xb:.5e}  {est:.5e}  {Xb / est:6.3f}   {Y:.5e}  {tail}")
                prev = (L, Xb, Y)
    print("   massless control (k=0 dropped), a = 0.5, c = 3:  X_b versus the black-body value (pi^2/90) L^3 / beta^3")
    prev = None
    for L in (8, 16, 32, 64, 128):
        a, c = 0.5, 3.0
        n = int(round(L / a))
        b = math.ceil(c * math.log(L) / a)
        w = omegas((n,) * 3, 0.0)
        w = w[w > 1e-12]
        Xb = X_of(b, w)
        Y = Xb + X_of(2 * n - b, w) - 2 * X_of(n, w)
        bb = math.pi ** 2 / 90 * L ** 3 / (b * a) ** 3
        tail = f"alpha_eff={math.log(Xb / prev[1]) / math.log(L / prev[0]):+.3f}" if prev else ""
        print(f"     L={L:4d} b={b:4d}  X_b={Xb:.5e}  black-body={bb:.5e}  Y={Y:.5e}  {tail}")
        prev = (L, Xb)
    print("   implied gap bounds for the massive scalar (true gap m = 1):")
    for c in (2.2, 2.5, 3.0, 4.0, 6.0, 12.0):
        alpha = max(0.0, 3 - c)
        lp = 3 * (1 - alpha) / c if alpha < 1 else float('nan')
        gamma = c - 3
        tf = gamma / c if gamma > 0 else float('nan')
        print(f"     c={c:5.1f}: alpha=3-cm={alpha:.2f}  LP bound 3(1-alpha)/c={lp:.3f}   TF gamma=cm-3={gamma:+.1f}  TF bound gamma/c={tf:.3f}")


if __name__ == "__main__":
    block0()
    block1()
    block2()
    block3()

#!/usr/bin/env python3
"""Track M2: the thermal / purity hypotheses in the exactly solved 2D Ising
model (an interacting spin model with a genuine transfer matrix), in its
disordered (gapped, unique vacuum), critical (gapless) and ordered (gapped,
two vacua) regimes.

Run:  OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 m2_ising2d.py

Exact input: Kaufman's finite-torus formula.  For the symmetric row transfer
matrix V on a ring of N spins (isotropic coupling K, tanh K* = exp(-2K)),
    Tr V^M = (1/2) (2 sinh 2K)^(MN/2) *
       [ prod_NS 2cosh(M g/2) + prod_NS 2sinh(M g/2)
       + prod_R  2cosh(M g/2) + prod_R  2sinh(M g/2) ],
    cosh g_k = cosh 2K coth 2K - cos k,
    NS: k = (2j+1) pi / N,   R: k = 2 j pi / N,   g_0 := 2K - 2K* (signed).
Block 0 checks this against brute-force 2^N x 2^N transfer matrices.

All quantities below are normalised by the top eigenvalue
    Lambda_0 = (2 sinh 2K)^(N/2) exp( (1/2) sum_NS g ).

The 1+1 dimensional forms of the criteria that are tested:
  LP (log-period.md section 3, one axis): X_b = O(L^alpha), alpha < 1, at
      b = ceil(c log L)   =>  gap >= (1 - alpha)/c.
  TF: Y(b, n) = log(Z_b Z_{2n-b} / Z_n^2) <= L^(-gamma)  =>  gap >= gamma/c.
  P (2D analogue, same proof with d = 2; my extension, flagged as such):
      P_2(n) = Z(2n,2n)/Z(n,2n)^2 > S_*^(2) = 0.75085 for large n  =>  gap,
      with drift Psi_2(E(x)) = 2 E(x) - 2 H(b(x)) + 2 H(b(x^2)).
"""
import math
import numpy as np

KC = 0.5 * math.log(1 + math.sqrt(2))


def gammas(N, K):
    Ks = math.atanh(math.exp(-2 * K))
    ch = math.cosh(2 * K) / math.tanh(2 * K)
    kNS = (2 * np.arange(N) + 1) * math.pi / N
    kR = 2 * np.arange(N) * math.pi / N
    gNS = np.arccosh(np.maximum(ch - np.cos(kNS), 1.0))
    gR = np.arccosh(np.maximum(ch - np.cos(kR), 1.0))
    g0 = 2 * K - 2 * Ks                      # signed; negative in the disordered phase
    if abs(g0) < 1e-12:                      # critical point: the k = 0 mode is exactly massless
        g0 = 0.0
    gR[0] = abs(g0)
    return gNS, gR, (0 if g0 == 0 else (1 if g0 > 0 else -1))


def log_ratio(M, N, K, cache={}):
    """log( Tr V^M / Lambda_0^M ) for a ring of N spins, M >= 1 real or integer."""
    key = (N, K)
    if key not in cache:
        gNS, gR, sg = gammas(N, K)
        delta = 0.5 * (math.fsum(gR) - math.fsum(gNS))   # log of (top R level / NS vacuum) per step
        cache[key] = (gNS, gR, sg, delta)
    gNS, gR, sg, delta = cache[key]
    a = float(np.sum(np.log1p(np.exp(-M * gNS))))
    with np.errstate(divide="ignore"):
        b = float(np.sum(np.log1p(-np.exp(-M * gNS))))
        c = float(np.sum(np.log1p(np.exp(-M * gR))))
        d = float(np.sum(np.log1p(-np.exp(-M * gR)))) if sg != 0 else -math.inf
    tot = 0.5 * (math.exp(a) + math.exp(b) + math.exp(M * delta) * (math.exp(c) + sg * math.exp(d)))
    return math.log(tot)


def brute_trace(M, N, K):
    """Tr V^M by explicit 2^N x 2^N symmetric transfer matrix."""
    dim = 1 << N
    spins = np.array([[1 if (s >> j) & 1 else -1 for j in range(N)] for s in range(dim)])
    e_row = np.sum(spins * np.roll(spins, -1, axis=1), axis=1)       # sum_j s_j s_{j+1}
    inter = spins @ spins.T                                            # sum_j s_j s'_j
    V = np.exp(0.5 * K * e_row)[:, None] * np.exp(K * inter) * np.exp(0.5 * K * e_row)[None, :]
    ev = np.linalg.eigvalsh(V)
    return float(np.sum((ev / ev.max()) ** M)), ev


def block0():
    print("== 0. Kaufman formula versus brute-force transfer matrices")
    worst = 0.0
    for K in (0.25, KC, 0.6):
        for N in (2, 3, 4, 6, 8):
            for M in (1, 2, 3, 5, 8):
                bt, ev = brute_trace(M, N, K)
                worst = max(worst, abs(math.log(bt) - log_ratio(M, N, K)))
    print(f"   max |log Tr(V/L0)^M brute - Kaufman| over K in (0.25, Kc, 0.6), N<=8, M<=8: {worst:.3e}")
    assert worst < 1e-9


def Hb(x):
    return 0.0 if x <= 0 else math.log1p(x) - x * math.log(x) / (1 + x)


def Psi2(F):
    C = math.exp(-F)
    if C <= 0.5:
        return float("nan")
    y = math.sqrt(2 * C - 1)
    x = (1 - y) / (1 + y)
    E = 2 * math.log1p(x) - math.log1p(x * x)
    return 2 * E - 2 * Hb(x) + 2 * Hb(x * x)


def F2(n, K):
    """-log P_2(n),  P_2(n) = Z(2n,2n)/Z(n,2n)^2 on a ring of 2n spins."""
    return 2 * log_ratio(n, 2 * n, K) - log_ratio(2 * n, 2 * n, K)


def block1():
    print("== 1. LP and TF hypotheses, spatial ring of L spins (a = 1), b = ceil(c log L), n = L")
    for name, K in (("disordered K=0.30", 0.30), ("critical K=Kc", KC), ("ordered K=0.60", 0.60)):
        gNS, gR, sg = gammas(64, K)
        mass = abs(2 * K - 2 * math.atanh(math.exp(-2 * K)))
        if mass < 1e-12:
            mass = 0.0
        # In the ordered phase the lightest excitation above either vacuum is a kink pair, energy 2*mass.
        print(f"   {name}:  |g_0| = {mass:.5f}   (correlation length 1/|g_0| = {1 / mass if mass > 0 else float('inf'):.3f})")
        for cm in (0.5, 1.0, 1.5, 3.0):
            if mass == 0:
                c = {0.5: 0.5, 1.0: 1.0, 1.5: 2.0, 3.0: 4.0}[cm]
                label = f"c={c}"
            else:
                c = cm / mass
                label = f"c*|g_0|={cm}"
            prev = None
            out = []
            for L in (64, 256, 1024, 4096):
                b = math.ceil(c * math.log(L))
                Xb = log_ratio(b, L, K)
                Y = Xb + log_ratio(2 * L - b, L, K) - 2 * log_ratio(L, L, K)
                al = math.log(Xb / prev[1]) / math.log(L / prev[0]) if prev and Xb > 1e-13 and prev[1] > 1e-13 else float("nan")
                ga = math.log(Y / prev[2]) / math.log(L / prev[0]) if prev and Y > 1e-13 and prev[2] > 1e-13 else float("nan")
                out.append(f"L={L}: b={b} X_b={Xb:.4e} Y={Y:.4e} a_eff={al:+.2f} -g_eff={ga:+.2f}")
                prev = (L, Xb, Y)
            print(f"     {label}: " + " | ".join(out))


def block2():
    print("== 2. Two-dimensional purity P_2(n) = Z(2n,2n)/Z(n,2n)^2  (2D threshold S_*^(2) = 0.750850, F_* = 0.286549)")
    print("   critical point: CFT prediction Z(i)/Z(2i)^2 = 0.4561 (Ising, c = 1/2)")
    for n in (8, 32, 128, 512, 2048):
        print(f"     K=Kc n={n:5d}: P_2 = {math.exp(-F2(n, KC)):.6f}")
    Fstar = -math.log(0.750849825686)
    for K in (0.30, 0.40, 0.43, 0.435, 0.445, 0.45, 0.60):
        mass = abs(2 * K - 2 * math.atanh(math.exp(-2 * K)))
        row = [f"{math.exp(-F2(n, K)):.5f}" for n in (4, 8, 16, 32, 64, 128, 256, 512, 1024)]
        print(f"   K={K:.3f} ({'disordered' if K < KC else 'ordered'}, xi={1 / mass:8.2f}):  P_2(n), n=4..1024: " + " ".join(row))
    print("   2D bootstrap drift test: n (F(n+1) - F(n)) <= Psi_2(F(n)) + O(1/n) whenever eta <= F(n) <= F_*^(2)")
    for K in (0.30, 0.40, 0.43, 0.435, 0.438):
        mass = abs(2 * K - 2 * math.atanh(math.exp(-2 * K)))
        worst = -math.inf
        worst_n = None
        first = None
        count = 0
        for n in range(8, 6000):
            F = F2(n, K)
            if 1e-3 <= F <= Fstar:
                if first is None:
                    first = n
                drift = n * (F2(n + 1, K) - F)
                ex = drift - Psi2(F)
                count += 1
                if ex > worst:
                    worst, worst_n = ex, n
            elif F < 1e-3 and first is not None:
                break
        print(f"     K={K:.3f} xi={1 / mass:7.2f}: first n with P_2 >= S_*: {first} (n/xi = {first * mass:.2f});"
              f" {count} steps checked; max[drift - Psi_2] = {worst:+.4e} at n={worst_n}  ->  {'consistent' if worst <= 0 else 'CHECK'}")
    print("   ordered phase and critical point: does P_2 ever exceed S_*^(2)?")
    for K in (KC, 0.445, 0.45, 0.5, 0.6, 0.8):
        mx = max(math.exp(-F2(n, K)) for n in range(2, 1500))
        print(f"     K={K:.4f}: max_(2<=n<1500) P_2(n) = {mx:.6f}  (< 0.75085: {mx < 0.750849825686})")
    print("   minimal box for the 2D seed in the disordered phase, in units of the correlation length:")
    for K in (0.20, 0.30, 0.40, 0.43):
        mass = abs(2 * K - 2 * math.atanh(math.exp(-2 * K)))
        n = 2
        while math.exp(-F2(n, K)) < 0.750849825686:
            n += 1
        print(f"     K={K:.2f}: xi={1 / mass:6.2f}  first n={n}  n/xi={n * mass:.2f}")


if __name__ == "__main__":
    block0()
    block1()
    block2()

#!/usr/bin/env python3
"""M9 toy: a 1D Ising chain observed through site noise ("retention" with last-step noise).

Hidden chain sigma_i in {+1,-1}, stationary, flip probability f = (1 - tanh J)/2, so the
spin-spin correlation is rho^r with rho = tanh J and correlation length xi = -1/log(rho).
Retained field V_i = sigma_i * eta_i with independent eta_i = -1 with probability eps.
Everything is computed exactly (all 2^n visible configurations, binary64).

Questions tested (general-probability content of coarse-shield / phase-area / coarse-line):
 (a) coarse-shield type quantity I(V_A : V_B | V_C) with C a separating block of h sites:
     how does its decay rate in h depend on the correlation length xi?  (If it is insensitive,
     the statement carries no infrared information.)
 (b) coarse-line direction/factor: unconditional I(V_A : V_B) at separation s decays like
     rho^(2s), i.e. at TWICE the correlation rate.
 (c) finite energy from the last noise: max one-site log-ratio <= log((1-eps)/eps) for all J.
 (d) phase-area type exchange cost D_A for A = left half: bounded as the chain grows when
     xi is finite, but volume-order for a mixture of two product measures (xi = infinity).
     The conditional information of (a) nevertheless still decays for that mixture.
"""
import math
import numpy as np


def visible_law(n, rho, eps):
    """Exact pmf of V on n sites as an array of shape (2,)*n (index 0 <-> +1)."""
    f = (1 - rho) / 2
    P = np.array([[1 - f, f], [f, 1 - f]])
    emit = np.array([[1 - eps, eps], [eps, 1 - eps]])  # emit[s, v]
    N = 1 << n
    idx = np.arange(N)
    alpha = np.empty((N, 2))
    v0 = (idx >> (n - 1)) & 1
    alpha[:, 0] = 0.5 * emit[0, v0]
    alpha[:, 1] = 0.5 * emit[1, v0]
    for i in range(1, n):
        v = (idx >> (n - 1 - i)) & 1
        new0 = (alpha[:, 0] * P[0, 0] + alpha[:, 1] * P[1, 0]) * emit[0, v]
        new1 = (alpha[:, 0] * P[0, 1] + alpha[:, 1] * P[1, 1]) * emit[1, v]
        alpha[:, 0], alpha[:, 1] = new0, new1
    return alpha.sum(1).reshape((2,) * n)


def H(p):
    q = p[p > 0]
    return float(-(q * np.log(q)).sum())


def cmi(p, a, h, b):
    """I(V_A:V_B|V_C) for A = first a sites, C = next h, B = last b (n = a+h+b)."""
    n = p.ndim
    A = tuple(range(a))
    C = tuple(range(a, a + h))
    B = tuple(range(a + h, n))
    pAC = p.sum(axis=B)
    pBC = p.sum(axis=A)
    pC = p.sum(axis=A + B)
    return H(pAC) + H(pBC) - H(p) - H(pC)


def mi_gap(p, a, s, b):
    """I(V_A:V_B) with the s middle sites unobserved."""
    n = p.ndim
    mid = tuple(range(a, a + s))
    q = p.sum(axis=mid) if s else p
    A = tuple(range(a))
    B = tuple(range(a, a + b))
    return H(q.sum(axis=B)) + H(q.sum(axis=A)) - H(q)


def exchange_stats(p, a, qexp):
    """A = first a sites.  Returns E|D_A| and log E exp(qexp |D_A|) under mu x mu."""
    n = p.ndim
    M = p.reshape(1 << a, 1 << (n - a))  # rows: interior value, cols: exterior value
    L = np.log(M)
    tot1 = 0.0
    tot2 = 0.0
    for e in range(M.shape[1]):
        # D(a,e;a',e') = L[a,e] + L[a',e'] - L[a',e] - L[a,e']
        D = (L[:, e][:, None, None] + L[None, :, :] - L[:, e][None, :, None] - L[:, None, :])
        w = M[:, e][:, None, None] * M[None, :, :]
        absD = np.abs(D)
        tot1 += float((w * absD).sum())
        tot2 += float((w * np.exp(qexp * absD)).sum())
    return tot1, math.log(tot2)


if __name__ == "__main__":
    np.set_printoptions(precision=4, suppress=True)

    print("(a) I(V_A:V_B|V_C), |A|=|B|=3, C = h middle sites; rate = -d log I / dh on the last two h with I > 1e-11")
    print("    eps    xi        " + "  ".join(f"h={h:<2d}      " for h in (1, 2, 4, 6, 8, 10)) + " rate    2/xi")
    for eps in (0.05, 0.2):
        for xi in (1.0, 3.0, 10.0, 100.0, 1e4, math.inf):
            rho = 1.0 if math.isinf(xi) else math.exp(-1 / xi)
            vals = {}
            for h in (1, 2, 4, 6, 8, 10):
                p = visible_law(6 + h, rho, eps)
                vals[h] = max(cmi(p, 3, h, 3), 0.0)
            # fit on the last two tabulated h whose values are safely above rounding error
            ok = [h for h in (1, 2, 4, 6, 8, 10) if vals[h] > 1e-11]
            h1, h2 = ok[-2], ok[-1]
            rate = (math.log(vals[h1]) - math.log(vals[h2])) / (h2 - h1)
            two_over_xi = 0.0 if math.isinf(xi) else 2 / xi
            print(f"    {eps:<5} {xi:<9} " + "  ".join(f"{vals[h]:.3e} " for h in (1, 2, 4, 6, 8, 10))
                  + f" {rate:.4f}  {two_over_xi:.4f}")
    print("    eps=0 (no noise, exact Markov): ", f"{cmi(visible_law(10, math.exp(-1/3), 0.0), 3, 4, 3):.2e}")

    print()
    print("(b) unconditional I(V_A:V_B), |A|=|B|=2, separation s (middle unobserved), eps=0.1")
    print("    xi     rate fitted over s=8..12   2/xi (correlation rate is 1/xi)")
    for xi in (1.0, 2.0, 5.0):
        rho = math.exp(-1 / xi)
        v8 = mi_gap(visible_law(12, rho, 0.1), 2, 8, 2)
        v12 = mi_gap(visible_law(16, rho, 0.1), 2, 12, 2)
        print(f"    {xi:<6} {(math.log(v8) - math.log(v12)) / 4:.5f}                    {2 / xi:.5f}")

    print()
    print("(c) finite energy: max over V and single-site flips of |log p(V') - log p(V)|, n=12")
    for eps in (0.05, 0.2):
        bound = math.log((1 - eps) / eps)
        row = []
        for xi in (1.0, 10.0, 1e4, math.inf):
            rho = 1.0 if math.isinf(xi) else math.exp(-1 / xi)
            lp = np.log(visible_law(12, rho, eps))
            m = max(float(np.abs(lp - np.flip(lp, axis=i)).max()) for i in range(12))
            row.append(f"xi={xi}: {m:.4f}")
        print(f"    eps={eps}: bound log((1-eps)/eps)={bound:.4f};  " + ";  ".join(row))

    print()
    print("(d) exchange of the left half A (|A| = n/2) between two independent samples, eps=0.2, q=0.25")
    print("    xi       n :  E|D_A|     log E exp(q|D_A|)    [1D boundary = one point]")
    for xi in (2.0, 20.0, math.inf):
        rho = 1.0 if math.isinf(xi) else math.exp(-1 / xi)
        for n in (4, 8, 12, 14):
            e1, e2 = exchange_stats(visible_law(n, rho, 0.2), n // 2, 0.25)
            print(f"    {xi:<8} {n:<2d}:  {e1:8.4f}   {e2:8.4f}")
    print("    (xi = inf is the mixture of two product measures: cost grows linearly, no area law;")
    print("     yet row xi=inf of table (a) shows its conditional information still decays.)")

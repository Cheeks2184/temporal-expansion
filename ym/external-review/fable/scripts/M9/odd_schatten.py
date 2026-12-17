#!/usr/bin/env python3
"""M9 independent checks of coarse-line section 2 (extensive lower bound on strip information).

 1. Schatten inequality used there:  S >= 0, A* = -A, p >= 2  ==>
        ||S + tA||_p^2 <= ||S||_p^2 + 4 t^2 ||A||_p^2.
    Random search for the largest value of (||S+tA||_p^2 - ||S||_p^2) / (t^2 ||A||_p^2);
    the note needs it <= 4, Bhatia-Zhan (as cited) would give <= 2^(1-2/p).
 2. Cyclic-trace form of (3): T symmetric PSD with non-negative entries, S = T^d,
    A_j = T^{g/2} A_j^0 T^{g/2} with A_j^0 antisymmetric and |A_j^0| <= T^w entrywise, d = g + w,
    L even:   Tr prod_j (cosh u_j S + sinh u_j A_j) <= Tr S^L * exp(C sum u_j^2), C = 5/2.
 3. A genuine lattice law WITHOUT spatial mixing: 2D Ising on an Lx x Lt torus at low
    temperature (finite-volume long-range order along direction 1), cells of width 2 along
    direction 1, odd single-cell probes F_j = (x_{2j+1} - x_{2j-1})/2 on row 0.
      (3):  log E exp(sum_j u_j F_j) <= C sum_j u_j^2
      (4):  sum_j E|E[F_j | Y]|^2 <= 4 C I(X:Y),  X = row 0, Y = row s.
    Also the control showing why oddness matters: the even probes G_j = x_{2j} violate any
    J-independent sub-Gaussian constant in the ordered phase.
"""
import math
import numpy as np

rng = np.random.default_rng(9)


def schatten(M, p):
    s = np.linalg.svd(M, compute_uv=False)
    if math.isinf(p):
        return float(s.max())
    return float((s ** p).sum() ** (1.0 / p))


def test_schatten(trials=4000):
    ps = [2.0, 2.5, 3.0, 4.0, 6.0, 10.0, math.inf]
    worst = {p: -1e9 for p in ps}
    for _ in range(trials):
        m = int(rng.integers(2, 8))
        cplx = rng.random() < 0.5
        k = int(rng.integers(1, m + 1))  # rank of S
        if cplx:
            B = rng.normal(size=(m, k)) + 1j * rng.normal(size=(m, k))
            R = rng.normal(size=(m, m)) + 1j * rng.normal(size=(m, m))
        else:
            B = rng.normal(size=(m, k))
            R = rng.normal(size=(m, m))
        S = B @ B.conj().T
        A = R - R.conj().T
        # sometimes make A nearly rank one / aligned with S's kernel to stress the bound
        if rng.random() < 0.3:
            x = B[:, :1]
            y = rng.normal(size=(m, 1))
            A = x @ y.conj().T - y @ x.conj().T
        t = float(np.exp(rng.normal() * 1.5))
        for p in ps:
            na = schatten(A, p)
            if na < 1e-12:
                continue
            val = (schatten(S + t * A, p) ** 2 - schatten(S, p) ** 2) / (t * t * na * na)
            worst[p] = max(worst[p], val)
    return worst


def psd_power(T, a):
    w, V = np.linalg.eigh(T)
    w = np.clip(w, 0.0, None)
    return (V * (w ** a)) @ V.T


def test_cyclic(trials=1500):
    worst = -1e9
    worst_gap = -1e9
    for _ in range(trials):
        m = int(rng.integers(2, 7))
        k = int(rng.integers(1, m + 1))
        B = rng.random((m, k)) ** rng.uniform(0.5, 3.0)
        T = B @ B.T  # PSD with non-negative entries
        T /= np.linalg.eigvalsh(T).max()
        w = 2
        g = int(rng.integers(0, 3))
        d = g + w
        L = int(rng.choice([2, 4, 6]))
        Tw = np.linalg.matrix_power(T, w)
        S = np.linalg.matrix_power(T, d)
        Tg2 = psd_power(T, g / 2.0) if g else np.eye(m)
        scale = float(np.exp(rng.normal() - 0.5))
        u = np.clip(rng.normal(size=L) * scale, -4.0, 4.0)
        M = np.eye(m)
        for j in range(L):
            R = rng.uniform(-1, 1, size=(m, m))
            A0 = np.triu(R, 1)
            A0 = (A0 - A0.T) * Tw  # antisymmetric, entrywise dominated by T^w
            Aj = Tg2 @ A0 @ Tg2
            M = M @ (math.cosh(u[j]) * S + math.sinh(u[j]) * Aj)
        lhs = np.trace(M) / np.trace(np.linalg.matrix_power(S, L))
        su2 = float((u ** 2).sum())
        # non-positive lhs satisfies the bound trivially; count how often that happens
        if lhs > 0:
            worst = max(worst, math.log(lhs) / su2)
        else:
            worst_gap = max(worst_gap, 0.0) + 1.0
    return worst, max(worst_gap, 0.0)


def ising_rows(Lx, beta, hfield):
    N = 1 << Lx
    idx = np.arange(N)
    spins = 1 - 2 * ((idx[:, None] >> np.arange(Lx)[None, :]) & 1)  # (N, Lx) in {+1,-1}
    within = (spins * np.roll(spins, -1, axis=1)).sum(1)
    mag = spins.sum(1)
    half = np.exp(0.5 * beta * within + 0.5 * hfield * mag)
    Tt = np.exp(beta * (spins @ spins.T)) * half[:, None] * half[None, :]
    return spins.astype(float), Tt


def ising_case(Lx, Lt, s, beta, hfield, C=2.5, nu=300):
    spins, Tt = ising_rows(Lx, beta, hfield)
    Tt = Tt / np.linalg.norm(Tt, 2)
    Ts = np.linalg.matrix_power(Tt, s)
    Tr = np.linalg.matrix_power(Tt, Lt - s)
    joint = Ts * Tr.T  # P(x,y) propto T^s(x,y) T^{Lt-s}(y,x)
    joint /= joint.sum()
    px = joint.sum(1)
    py = joint.sum(0)
    L = Lx // 2
    F = np.stack([(spins[:, (2 * j + 1) % Lx] - spins[:, (2 * j - 1) % Lx]) / 2 for j in range(L)], axis=1)
    G = np.stack([spins[:, (2 * j) % Lx] for j in range(L)], axis=1)
    # (3) for odd probes; same functional for the even control
    worst_odd = -1e9
    worst_even = -1e9
    for _ in range(nu):
        u = rng.normal(size=L) * float(np.exp(rng.normal()))
        su2 = float((u ** 2).sum())
        worst_odd = max(worst_odd, math.log(float(px @ np.exp(F @ u))) / su2)
        gm = G - (px @ G)[None, :]
        worst_even = max(worst_even, math.log(float(px @ np.exp(gm @ u))) / su2)
    # constant u is the worst case for the even control: record it explicitly at small amplitude
    u = np.full(L, 0.05)
    gm = G - (px @ G)[None, :]
    even_const = math.log(float(px @ np.exp(gm @ u))) / float((u ** 2).sum())
    # (4)
    mask = joint > 0
    I = float((joint[mask] * (np.log(joint[mask]) - np.log(np.outer(px, py)[mask]))).sum())
    cond = (joint.T @ F) / py[:, None]  # E[F_j | Y=y]
    budget = float((py[:, None] * cond ** 2).sum())
    # nearest-cell spin-spin correlation at maximal distance along direction 1 (no spatial mixing?)
    corr_far = float(px @ (spins[:, 0] * spins[:, Lx // 2])) - float(px @ spins[:, 0]) ** 2
    return worst_odd, worst_even, even_const, budget, I, corr_far


if __name__ == "__main__":
    print("1. Schatten: max over random trials of (||S+tA||_p^2 - ||S||_p^2)/(t^2 ||A||_p^2)")
    w = test_schatten()
    for p, v in w.items():
        bz = 2.0 ** (1 - 2 / p) if not math.isinf(p) else 2.0
        print(f"   p={p:<5}: max ratio {v:.5f}   (note needs <= 4; 2^(1-2/p) = {bz:.5f})")

    worst, gap = test_cyclic()
    print("2. cyclic trace: max log(lhs)/sum u^2 =", f"{worst:.4f}", "(must be <= 2.5);",
          "trials with lhs <= 0 (bound trivial):", int(gap))

    print("3. 2D Ising torus, odd one-cell probes on row 0 (X = row 0, Y = row s)")
    print("   Lx Lt s  beta  h     far-corr   sup log E e^{uF}/|u|^2 (odd)  even control (random u / const u)"
          "   sum_j E|E[F_j|Y]|^2   I(X:Y)      ratio/(4C), C=5/2")
    for (Lx, Lt, s, beta, hf) in [(8, 4, 1, 0.2, 0.0), (8, 4, 1, 0.44, 0.0), (8, 4, 1, 0.8, 0.0),
                                  (8, 4, 2, 0.8, 0.0), (8, 6, 2, 1.5, 0.0), (8, 4, 1, 0.8, 0.05),
                                  (8, 8, 3, 0.6, 0.0), (12, 4, 2, 0.6, 0.0)]:
        wo, we, ec, budget, I, cf = ising_case(Lx, Lt, s, beta, hf)
        ratio = budget / (4 * 2.5 * I) if I > 0 else float("nan")
        print(f"   {Lx:<2d} {Lt:<2d} {s}  {beta:<4} {hf:<5} {cf:9.5f}  {wo:10.5f}"
              f"                    {we:9.4f} / {ec:9.4f}          {budget:.4e}          {I:.4e}  {ratio:.4f}")
    print("   (3) requires column 'odd' <= 2.5; (4) requires the last column <= 1.")
    print("   The even control exceeds any fixed constant as order sets in: oddness is essential.")

#!/usr/bin/env python3
"""M11 items 8 and 9: numerical sanity checks for
ym/reviews/information-pressure.md (ledger MI) and ym/reviews/pressure-route.md (ledger K).

MI
 (a) inequality (1): I(U_0;U_q) <= X(2q) = log Tr A^{2q} on the vacuum cylinder,
     random symmetric entrywise-positive PSD transfers.
 (b) inequality (5) on the periodic law: I(B;D) <= X(2q)+X(2q')+X(2h)-2X(M) <= 3X(2q).
 (c) inequality (4) with singleton filtration: X(2q) >= (1/8) sum_i C_{r_i}(q)^2 on a product
     of N independent two-state chains (ordered reveal = independent cells).
 (d) the section 2 counterexample (majority kernel): eigenvalues {1, rho},
     X(2) = log(1+rho^2), P(tie) >= (N+1)/(4N), and the per-cell signal for the
     same-time exterior residual; sum_i C_{g_i}(1)^2 grows linearly in N while X(2) is fixed.
K
 (e) Gaussian three-step bridge: inner correlation 1/(2 cosh u).
 (f) path Green function: (1 - cB)^{-1} entrywise <= exp(-alpha|i-j|)/sqrt(1-4c^2).
 (g) zero-defect form of the bridge criterion on random finite reversible
     chains: if the conditional maximal correlation of the two inner states of
     every three-step bridge is <= c < 1/2, then lambda_1/lambda_0 <= exp(-arcosh(1/(2c))).
     (The note proves a correlation bound with this rate; for a finite chain
     with strictly positive kernel this forces the second eigenvalue ratio.)

Run: OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 info_pressure_bridge_check.py
"""
import itertools
import math

import numpy as np


def random_transfer(n, rng, strength):
    """symmetric, entrywise positive, PSD; normalised to top eigenvalue 1."""
    G = rng.standard_normal((n, n))
    S = np.exp(strength * rng.standard_normal((n, n)))
    S = S @ S.T  # PSD and entrywise positive
    ev, vec = np.linalg.eigh(S)
    psi = np.abs(vec[:, -1])
    return S / ev[-1], psi / np.linalg.norm(psi)


def mi(joint):
    joint = joint / joint.sum()
    px = joint.sum(axis=1, keepdims=True)
    py = joint.sum(axis=0, keepdims=True)
    mask = joint > 0
    return float((joint[mask] * np.log(joint[mask] / (px @ py)[mask])).sum())


def check_mi(rng):
    print("== MI (a),(b): information versus traces, random PSD positive transfers ==")
    worst1, worst5a, worst5b = np.inf, np.inf, np.inf
    for trial in range(400):
        n = int(rng.integers(2, 7))
        A, psi = random_transfer(n, rng, rng.choice([0.3, 1.0, 2.0]))
        X = lambda k: math.log(np.trace(np.linalg.matrix_power(A, k)))
        for q in (1, 2, 3):
            Aq = np.linalg.matrix_power(A, q)
            joint = psi[:, None] * Aq * psi[None, :]  # law of (U_0,U_q) on the cylinder
            worst1 = min(worst1, X(2 * q) - mi(joint))
        # periodic: slabs of h steps, gaps q and q'
        for (h, q, qp) in ((1, 1, 1), (2, 1, 2), (2, 2, 2), (3, 2, 3)):
            M = 2 * h + q + qp
            Kh = np.linalg.matrix_power(A, h)
            Kq = np.linalg.matrix_power(A, q)
            Kqp = np.linalg.matrix_power(A, qp)
            # J(x,x',y,y') = K_h(x,x') K_h(y,y') K_q(x,y) K_q'(x',y'); B=(x,x'), D=(y,y')
            J = np.einsum('ab,cd,ac,bd->abcd', Kh, Kh, Kq, Kqp).reshape(n * n, n * n)
            I = mi(J)
            bound = X(2 * q) + X(2 * qp) + X(2 * h) - 2 * X(M)
            worst5a = min(worst5a, bound - I)
            worst5b = min(worst5b, 3 * X(2 * q) - bound)
    print(f"  min over tests of X(2q) - I(U_0;U_q)                    = {worst1:+.3e}  (claim >= 0)")
    print(f"  min of [X(2q)+X(2q')+X(2h)-2X(M)] - I(B;D) (periodic)    = {worst5a:+.3e}  (claim >= 0)")
    print(f"  min of 3X(2q) - [X(2q)+X(2q')+X(2h)-2X(M)]               = {worst5b:+.3e}  (claim >= 0)")

    print("== MI (c): product of N two-state chains, ordered residuals ==")
    for lam in (0.9, 0.5, 0.1):
        for q in (1, 3):
            # one cell: stationary uniform, correlation lam per step; f = spin, predictor 0, C_r(q)=lam^q
            for N in (1, 10, 1000):
                Xv = N * math.log(1 + lam ** (2 * q))
                rhs = N * (lam ** q) ** 2 / 8
                print(f"  lam={lam} q={q} N={N}: X(2q) = {Xv:.4e} >= (1/8) sum C^2 = {rhs:.4e}: {Xv >= rhs}")

    print("== MI (d): majority-kernel counterexample of section 2 ==")
    rho = 0.5
    for N in (3, 5, 7, 9, 11):
        confs = np.array(list(itertools.product((1, -1), repeat=N)))
        S = confs.sum(axis=1)
        hsign = np.sign(S)
        on = (np.abs(S) == 1).astype(float)
        pi = 0.5 * on / on.sum() + 0.5 / len(confs)
        Pm = (1 + rho * hsign[:, None] * hsign[None, :]) * pi[None, :]
        assert np.allclose(Pm.sum(axis=1), 1) and np.allclose(pi @ Pm, pi)
        d = np.sqrt(pi)
        Sym = d[:, None] * Pm / d[None, :]
        ev = np.sort(np.linalg.eigvalsh(0.5 * (Sym + Sym.T)))[::-1]
        X2 = math.log((ev ** 2).sum())
        # same-time exterior residual for cell 0
        key = {}
        num = {}
        for k, c in enumerate(confs):
            e = tuple(c[1:])
            key[e] = key.get(e, 0.0) + pi[k]
            num[e] = num.get(e, 0.0) + pi[k] * c[0]
        g = np.array([c[0] - num[tuple(c[1:])] / key[tuple(c[1:])] for c in confs])
        Egh = float((pi * g * hsign).sum())
        Cg = float((pi * g) @ Pm @ g)
        ptie = float(pi[(confs[:, 1:].sum(axis=1) == 0)].sum())
        print(f"  N={N}: top eigenvalues {ev[0]:.4f}, {ev[1]:.4f}, next |.|<={abs(ev[2]):.1e}; X(2) = {X2:.5f} "
              f"(log(1+rho^2) = {math.log(1 + rho * rho):.5f}); P(tie) = {ptie:.4f} >= (N+1)/(4N) = {(N + 1) / (4 * N):.4f}; "
              f"E[g h] = {Egh:.4f}; C_g(1) = {Cg:.5f} = rho E[gh]^2 = {rho * Egh ** 2:.5f}; "
              f"N*C_g^2/8 = {N * Cg ** 2 / 8:.4e}")
    print("  (per-cell signal tends to rho/16; N C^2/8 exceeds X(2) = 0.223 once N > ~%d)" % int(8 * 0.2231 / (0.5 / 16) ** 2))


def max_corr(joint):
    """maximal correlation of a finite joint law = second singular value of p/sqrt(px py)."""
    joint = joint / joint.sum()
    px = joint.sum(axis=1)
    py = joint.sum(axis=0)
    Mx = joint / np.sqrt(px[:, None] * py[None, :])
    sv = np.linalg.svd(Mx, compute_uv=False)
    return sv[1] if len(sv) > 1 else 0.0


def check_k(rng):
    print("\n== K (e): Gaussian three-step bridge ==")
    for u in (0.1, 0.5, 1.0, 2.0):
        # precision of (z,z') given endpoints: [[2cosh u, -1],[-1, 2cosh u]] * w/sinh u
        Pm = np.array([[2 * math.cosh(u), -1.0], [-1.0, 2 * math.cosh(u)]])
        Cov = np.linalg.inv(Pm)
        rho = Cov[0, 1] / math.sqrt(Cov[0, 0] * Cov[1, 1])
        # direct: OU covariance exp(-u|i-j|) at times 0..3, condition inner on outer
        Sig = np.array([[math.exp(-u * abs(i - j)) for j in range(4)] for i in range(4)])
        inner, outer = [1, 2], [0, 3]
        Sc = Sig[np.ix_(inner, inner)] - Sig[np.ix_(inner, outer)] @ np.linalg.inv(Sig[np.ix_(outer, outer)]) @ Sig[np.ix_(outer, inner)]
        rho2 = Sc[0, 1] / math.sqrt(Sc[0, 0] * Sc[1, 1])
        print(f"  u={u}: bridge correlation = {rho2:.6f} (precision form {rho:.6f}); 1/(2cosh u) = {1 / (2 * math.cosh(u)):.6f}; "
              f"arcosh(1/(2 rho)) = {math.acosh(1 / (2 * rho2)):.6f}")

    print("== K (f): path Green function bound ==")
    for c in (0.1, 0.3, 0.45, 0.49):
        Mn = 60
        Bm = np.zeros((Mn, Mn))
        for i in range(Mn - 1):
            Bm[i, i + 1] = Bm[i + 1, i] = 1.0
        Gm = np.linalg.inv(np.eye(Mn) - c * Bm)
        alpha = math.acosh(1 / (2 * c))
        idx = np.arange(Mn)
        bound = np.exp(-alpha * np.abs(idx[:, None] - idx[None, :])) / math.sqrt(1 - 4 * c * c)
        print(f"  c={c}: max(G - bound) = {(Gm - bound).max():+.3e} (claim <= 0); max row sum = {Gm.sum(axis=1).max():.4f} <= 1/(1-2c) = {1 / (1 - 2 * c):.4f}")

    print("== K (g): zero-defect bridge criterion on random finite chains ==")
    tested = 0
    viol = 0
    tight = 0.0
    examples = []
    for trial in range(20000):
        n = int(rng.integers(2, 6))
        A, _ = random_transfer(n, rng, rng.choice([0.05, 0.15, 0.3, 0.6]))
        ev = np.sort(np.linalg.eigvalsh(A))[::-1]
        c = 0.0
        for x in range(n):
            for y in range(n):
                joint = A[x, :, None] * A * A[None, :, y]
                c = max(c, max_corr(joint))
        if c >= 0.5 or c <= 0:
            continue
        tested += 1
        bound = math.exp(-math.acosh(1 / (2 * c)))
        ratio = ev[1] / ev[0]
        if ratio > bound * (1 + 1e-9):
            viol += 1
        tight = max(tight, ratio / bound)
        if len(examples) < 4:
            examples.append((n, c, ratio, bound))
    for (n, c, ratio, bound) in examples:
        print(f"  example n={n}: sup bridge maximal correlation c = {c:.4f}, lambda_1/lambda_0 = {ratio:.4f} <= e^(-alpha) = {bound:.4f}")
    print(f"  chains with c < 1/2: {tested}; violations of lambda_1/lambda_0 <= exp(-arcosh(1/2c)): {viol}; "
          f"largest ratio/bound = {tight:.4f}")
    # second family: heat kernels exp(-t L) of random weighted graphs (symmetric, PSD, entrywise positive)
    tested2 = viol2 = 0
    tight2 = 0.0
    hist = [0, 0, 0, 0, 0]
    for trial in range(20000):
        n = int(rng.integers(2, 7))
        Wm = np.exp(rng.standard_normal((n, n)))
        Wm = np.triu(Wm, 1)
        Wm = Wm + Wm.T
        Lg = np.diag(Wm.sum(axis=1)) - Wm
        ev, vec = np.linalg.eigh(Lg)
        t = float(np.exp(rng.uniform(-3, 1)))
        A = (vec * np.exp(-t * ev)) @ vec.T
        A = 0.5 * (A + A.T)
        lam = np.sort(np.linalg.eigvalsh(A))[::-1]
        c = 0.0
        for x in range(n):
            for y in range(n):
                c = max(c, max_corr(A[x, :, None] * A * A[None, :, y]))
        if c >= 0.5 or c <= 1e-6:  # below 1e-6 the comparison is at SVD rounding level (two such cases were flagged at c~1e-11, 1e-9 with absolute excess ~1e-17)
            continue
        tested2 += 1
        hist[min(int(c * 10), 4)] += 1
        bound = math.exp(-math.acosh(1 / (2 * c)))
        ratio = lam[1] / lam[0]
        if ratio > bound * (1 + 1e-9):
            viol2 += 1
            print(f"    flagged: n={n}, c={c:.15f}, ratio={ratio:.15f}, bound={bound:.15f}, ratio/bound-1={ratio / bound - 1:.2e}, "
                  f"conditioning 1/sqrt(1-4c^2)={1 / math.sqrt(1 - 4 * c * c):.2e}")
        tight2 = max(tight2, ratio / bound)
    print(f"  heat-kernel family: chains with c < 1/2: {tested2} (c in [0,.1),[.1,.2),..,[.4,.5): {hist}); "
          f"violations: {viol2}; largest ratio/bound = {tight2:.4f}")
    # two-state symmetric chain in closed form
    for eps in (0.9, 0.5, 0.2):
        A = np.array([[1.0, eps], [eps, 1.0]])
        c = max(max_corr(A[x, :, None] * A * A[None, :, y]) for x in range(2) for y in range(2))
        lam = (1 - eps) / (1 + eps)
        if c < 0.5:
            print(f"  two-state eps={eps}: c = {c:.4f}, lambda_1/lambda_0 = {lam:.4f}, bound = {math.exp(-math.acosh(1 / (2 * c))):.4f}")
        else:
            print(f"  two-state eps={eps}: c = {c:.4f} >= 1/2 (criterion silent), lambda_1/lambda_0 = {lam:.4f}")


if __name__ == "__main__":
    rng = np.random.default_rng(20261217)
    check_mi(rng)
    check_k(rng)

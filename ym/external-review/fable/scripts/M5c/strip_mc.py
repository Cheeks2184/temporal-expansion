#!/usr/bin/env python3
"""M5c / ledger ST: four-dimensional checks of the thin-rectangle fourth moment.

Independent external-review script (not project code). NumPy only, one thread.

What it does
  1. Free-field (noncompact Maxwell) prediction on the same periodic torus:
       beta * Var(flux through a 1 x r rectangle) = G_r
            = (1/V) sum_{k != 0} |f_r(k)|^2 (|khat_0|^2+|khat_j|^2)/|khat|^2,
     which is <1_R, P_exact 1_R> for the lattice Maxwell measure.  For U(1) the
     leading-order prediction is E|1-e^{i Phi}|^4 = 6 - 8 e^{-s/2} + 2 e^{-2 s},
     s = G_r/beta.
  2. Heat-bath Monte Carlo of the actual Wilson measure, action
       beta * sum_f (1 - Re tr U_f / d),
     for G = U(1) (d=1, exact von Mises heat bath) and G = SU(2) (d=2, Creutz
     heat bath), measuring E||1-U_{1 x r}||^4 for r = 1..N along the long axis,
     with ||A||^2 = tr(A* A)/d, and printing the ratio to min(1,(r/beta)^2).

This is a floating-point Monte Carlo with naive binned errors.  It tests the
ORDER claimed in ledger row ST on small tori; it is not a proof, not an
enclosure, and says nothing about uniformity in volume beyond the sizes run.

Usage: strip_mc.py {gauss|u1|su2} N L beta [nmeas] [seed]
"""
import sys
import time
import numpy as np


def gauss_G(N, L):
    """G_r, r=1..N, for a 1 x r rectangle, long side along axis 0 of an N x L^3 torus."""
    shape = (N, L, L, L)
    ks = [2 * np.pi * np.fft.fftfreq(n, d=1.0) * 1.0 for n in shape]
    K = np.meshgrid(*ks, indexing="ij")
    khat2 = [4 * np.sin(k / 2) ** 2 for k in K]
    tot = sum(khat2)
    tot[0, 0, 0, 0] = 1.0  # k=0 excluded below
    w = (khat2[0] + khat2[1]) / tot
    w[0, 0, 0, 0] = 0.0
    V = N * L ** 3
    out = []
    k0 = K[0]
    for r in range(1, N + 1):
        with np.errstate(divide="ignore", invalid="ignore"):
            f2 = np.where(np.abs(np.sin(k0 / 2)) < 1e-12, float(r * r),
                          np.sin(r * k0 / 2) ** 2 / np.sin(k0 / 2) ** 2)
        out.append(float(np.sum(f2 * w) / V))
    return np.array(out)


def u1_fourth_from_var(s):
    return 6 - 8 * np.exp(-s / 2) + 2 * np.exp(-2 * s)


# ---------------------------------------------------------------- U(1)
def u1_staple(th, mu):
    S = np.zeros(th.shape[1:], dtype=np.complex128)
    for nu in range(4):
        if nu == mu:
            continue
        a = np.roll(th[nu], -1, axis=mu) - np.roll(th[mu], -1, axis=nu) - th[nu]
        S += np.exp(1j * a)
        thnu_dn = np.roll(th[nu], 1, axis=nu)
        b = -(np.roll(th[mu], 1, axis=nu) + np.roll(thnu_dn, -1, axis=mu) - thnu_dn)
        S += np.exp(1j * b)
    return S


def u1_sweep(th, beta, masks, rng):
    for mu in range(4):
        for m in masks:
            S = u1_staple(th, mu)
            # density of theta: exp(beta Re(e^{i theta} S)) = exp(beta|S| cos(theta+arg S))
            new = rng.vonmises(-np.angle(S), beta * np.abs(S) + 1e-300)
            th[mu][m] = new[m]


def u1_measure(th, N):
    """Return array over r=1..N of the lattice average of |1-e^{i Phi}|^2 and ^4."""
    m2 = np.zeros(N)
    m4 = np.zeros(N)
    pl = 0.0
    for j in (1, 2, 3):
        P = np.zeros(th.shape[1:])
        base = th[0].copy()
        for r in range(1, N + 1):
            P = P + np.roll(th[0], -(r - 1), axis=0)
            phi = th[j] + np.roll(P, -1, axis=j) - np.roll(th[j], -r, axis=0) - P
            x = 2 - 2 * np.cos(phi)
            m2[r - 1] += x.mean() / 3
            m4[r - 1] += (x * x).mean() / 3
            if r == 1:
                pl += (1 - np.cos(phi)).mean() / 3
    return m2, m4, pl


def u1_plaq_all(th):
    tot = 0.0
    for mu in range(4):
        for nu in range(mu + 1, 4):
            phi = th[mu] + np.roll(th[nu], -1, axis=mu) - np.roll(th[mu], -1, axis=nu) - th[nu]
            tot += (1 - np.cos(phi)).mean() / 6
    return tot


# ---------------------------------------------------------------- SU(2)
def qmul(a, b):
    a0, a1, a2, a3 = a[..., 0], a[..., 1], a[..., 2], a[..., 3]
    b0, b1, b2, b3 = b[..., 0], b[..., 1], b[..., 2], b[..., 3]
    out = np.empty(np.broadcast(a0, b0).shape + (4,))
    out[..., 0] = a0 * b0 - a1 * b1 - a2 * b2 - a3 * b3
    out[..., 1] = a0 * b1 + b0 * a1 - (a2 * b3 - a3 * b2)
    out[..., 2] = a0 * b2 + b0 * a2 - (a3 * b1 - a1 * b3)
    out[..., 3] = a0 * b3 + b0 * a3 - (a1 * b2 - a2 * b1)
    return out


def qconj(a):
    out = a.copy()
    out[..., 1:] *= -1
    return out


def su2_staple(U, mu):
    A = np.zeros(U.shape[1:])
    for nu in range(4):
        if nu == mu:
            continue
        # forward: U_nu(x+mu) U_mu(x+nu)^dag U_nu(x)^dag
        A += qmul(qmul(np.roll(U[nu], -1, axis=mu), qconj(np.roll(U[mu], -1, axis=nu))), qconj(U[nu]))
        # backward: U_nu(x+mu-nu)^dag U_mu(x-nu)^dag U_nu(x-nu)
        Unu_dn = np.roll(U[nu], 1, axis=nu)
        A += qmul(qmul(qconj(np.roll(Unu_dn, -1, axis=mu)), qconj(np.roll(U[mu], 1, axis=nu))), Unu_dn)
    return A


def su2_sweep(U, beta, masks, rng):
    for mu in range(4):
        for m in masks:
            A = su2_staple(U, mu)[m]
            k = np.sqrt((A * A).sum(axis=-1))
            Vb = A / k[..., None]
            n = k.shape[0]
            a0 = np.empty(n)
            todo = np.ones(n, dtype=bool)
            bk = beta * k
            while todo.any():
                idx = np.nonzero(todo)[0]
                xi = rng.random(idx.size)
                e = np.exp(-2 * bk[idx])
                trial = 1 + np.log(e + xi * (1 - e)) / bk[idx]
                acc = rng.random(idx.size) < np.sqrt(np.clip(1 - trial * trial, 0, 1))
                a0[idx[acc]] = trial[acc]
                todo[idx[acc]] = False
            ct = 2 * rng.random(n) - 1
            ph = 2 * np.pi * rng.random(n)
            rad = np.sqrt(np.clip(1 - a0 * a0, 0, 1))
            st = np.sqrt(1 - ct * ct)
            W = np.stack([a0, rad * st * np.cos(ph), rad * st * np.sin(ph), rad * ct], axis=-1)
            # density exp((beta/2) tr(U A)) = exp(beta k (U Vb)_0): U = W Vb^dag
            U[mu][m] = qmul(W, qconj(Vb))


def su2_measure(U, N):
    m2 = np.zeros(N)
    m4 = np.zeros(N)
    pl = 0.0
    ident = np.zeros(U.shape[1:])
    ident[..., 0] = 1.0
    for j in (1, 2, 3):
        P = ident.copy()
        for r in range(1, N + 1):
            P = qmul(P, np.roll(U[0], -(r - 1), axis=0))
            loop = qmul(qmul(qmul(U[j], np.roll(P, -1, axis=j)), qconj(np.roll(U[j], -r, axis=0))), qconj(P))
            x = 2 - 2 * loop[..., 0]        # ||1-U||^2 = 2 - tr U for d = 2
            m2[r - 1] += x.mean() / 3
            m4[r - 1] += (x * x).mean() / 3
            if r == 1:
                pl += (x / 2).mean() / 3    # 1 - tr U/2
    return m2, m4, pl


def su2_plaq_all(U):
    tot = 0.0
    for mu in range(4):
        for nu in range(mu + 1, 4):
            loop = qmul(qmul(qmul(U[mu], np.roll(U[nu], -1, axis=mu)), qconj(np.roll(U[mu], -1, axis=nu))), qconj(U[nu]))
            tot += (1 - loop[..., 0]).mean() / 6
    return tot


def binned(arr, nb=10):
    arr = np.asarray(arr)
    n = (arr.shape[0] // nb) * nb
    b = arr[:n].reshape(nb, n // nb, -1).mean(axis=1)
    return arr.mean(axis=0), b.std(axis=0, ddof=1) / np.sqrt(nb)


def main():
    mode = sys.argv[1]
    N, L = int(sys.argv[2]), int(sys.argv[3])
    if mode == "gauss":
        G = gauss_G(N, L)
        print(f"free-field G_r on {N}x{L}^3 (beta*Var flux of 1 x r):")
        for r in range(1, N + 1):
            print(f"  r={r:3d}  G_r={G[r-1]:.6f}  G_r/r={G[r-1]/r:.6f}")
        return
    beta = float(sys.argv[4])
    nmeas = int(sys.argv[5]) if len(sys.argv) > 5 else 400
    seed = int(sys.argv[6]) if len(sys.argv) > 6 else 1
    rng = np.random.default_rng(seed)
    shape = (N, L, L, L)
    par = np.indices(shape).sum(axis=0) % 2
    masks = [par == 0, par == 1]
    ntherm, nskip = 300, 4
    t0 = time.time()
    if mode == "u1":
        th = np.zeros((4,) + shape)
        sweep = lambda: u1_sweep(th, beta, masks, rng)
        meas = lambda: u1_measure(th, N)
        plaq_all = lambda: u1_plaq_all(th)
        hdim, d = 1, 1
    elif mode == "su2":
        U = np.zeros((4,) + shape + (4,))
        U[..., 0] = 1.0
        sweep = lambda: su2_sweep(U, beta, masks, rng)
        meas = lambda: su2_measure(U, N)
        plaq_all = lambda: su2_plaq_all(U)
        hdim, d = 3, 2
    else:
        raise SystemExit("mode must be gauss, u1 or su2")
    for _ in range(ntherm):
        sweep()
    M2, M4, PL = [], [], []
    for _ in range(nmeas):
        for _ in range(nskip):
            sweep()
        a, b, c = meas()
        M2.append(a)
        M4.append(b)
        PL.append([c, plaq_all()])
    m2, e2 = binned(M2)
    m4, e4 = binned(M4)
    pl, epl = binned(PL)
    G = gauss_G(N, L)
    print(f"mode={mode} lattice={N}x{L}^3 beta={beta} therm={ntherm} nmeas={nmeas} skip={nskip} seed={seed} time={time.time()-t0:.1f}s")
    print(f"  beta*<1-Re tr U_p/d>, (0,j)-plane plaquettes only = {beta*pl[0]:.4f} +- {beta*epl[0]:.4f}")
    print(f"  beta*<1-Re tr U_p/d>, all six orientations        = {beta*pl[1]:.4f} +- {beta*epl[1]:.4f}   -> e(u) = E[uS]/V = {6*beta*pl[1]:.4f} +- {6*beta*epl[1]:.4f}  (alpha = 3h/2 = {1.5*hdim:.1f})")
    print("    r   E||1-U||^2      E||1-U||^4        err     ratio=E4/min(1,(r/beta)^2)   free-field U(1) prediction")
    for r in range(1, N + 1):
        ref = min(1.0, (r / beta) ** 2)
        pred = u1_fourth_from_var(G[r - 1] / beta) if mode == "u1" else float("nan")
        print(f"  {r:3d}   {m2[r-1]:.6f}   {m4[r-1]:.6e}  {e4[r-1]:.1e}   {m4[r-1]/ref:10.4f}              {pred:.6e}")
    ratios = np.array([m4[r - 1] / min(1.0, (r / beta) ** 2) for r in range(1, N + 1)])
    print(f"  ratio range over r=1..{N}: min={ratios.min():.4f} max={ratios.max():.4f}")


if __name__ == "__main__":
    main()

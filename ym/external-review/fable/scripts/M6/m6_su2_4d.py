#!/usr/bin/env python3
"""M6 sanity check (evidence only): SU(2) Wilson field on a periodic N^4 lattice,
action beta * sum_p (1 - (1/2) tr U_p), Kennedy-Pendleton heat bath started from
a Gaussian (weak-coupling) configuration.

Covariant vertex Laplacian L = 8(I - P_U) in
  * the fundamental representation (C^2; kernel entries are real quaternions, so
    the operator norm of G_U(x,y) is the Euclidean norm of one column), and
  * the adjoint representation (R^3).
Measures lambda_1 in both, and E||G(0,r)||^p (p = 1, 2, 4) on the axes in the
fundamental representation, with a fitted free massive torus kernel.

Pure numpy, single thread.
Usage: python3 m6_su2_4d.py N nconf nsweep beta1,beta2,...
"""
import sys
import numpy as np

def qmul(a, b):
    a0, a1, a2, a3 = (a[..., i] for i in range(4))
    b0, b1, b2, b3 = (b[..., i] for i in range(4))
    # (a0 + i a.sigma)(b0 + i b.sigma) = a0 b0 - a.b + i(a0 b + b0 a - a x b).sigma
    return np.stack([a0 * b0 - a1 * b1 - a2 * b2 - a3 * b3,
                     a0 * b1 + b0 * a1 - (a2 * b3 - a3 * b2),
                     a0 * b2 + b0 * a2 - (a3 * b1 - a1 * b3),
                     a0 * b3 + b0 * a3 - (a1 * b2 - a2 * b1)], axis=-1)

def qconj(a):
    c = a.copy(); c[..., 1:] *= -1; return c

def momenta(N):
    k = 2 * np.pi * np.fft.fftfreq(N)
    return np.meshgrid(k, k, k, k, indexing="ij")

def sample_gauss(N, beta, rng):
    ks = momenta(N)
    d = [np.exp(1j * kk) - 1.0 for kk in ks]
    d2 = sum(np.abs(x) ** 2 for x in d); d2[0, 0, 0, 0] = 1.0
    xi = [np.fft.fftn(rng.standard_normal((N,) * 4)) for _ in range(4)]
    dot = sum(np.conj(d[m]) * xi[m] for m in range(4))
    th = []
    for m in range(4):
        t = (xi[m] - d[m] * dot / d2) / np.sqrt(beta * d2); t[0, 0, 0, 0] = 0.0
        th.append(np.real(np.fft.ifftn(t)))
    return np.array(th)

def start_config(N, beta, rng):
    # U = exp(i w.sigma/2), w^a Gaussian with action (beta/8) sum (dw)^2
    w = np.stack([sample_gauss(N, beta / 4.0, rng) for _ in range(3)], axis=-1)   # (4,N,N,N,N,3)
    nrm = np.linalg.norm(w, axis=-1)
    U = np.empty(w.shape[:-1] + (4,))
    U[..., 0] = np.cos(nrm / 2)
    s = np.where(nrm > 1e-14, np.sin(nrm / 2) / np.maximum(nrm, 1e-14), 0.5)
    U[..., 1:] = w * s[..., None]
    return U

def staple_sum(U, mu):
    A = np.zeros(U[mu].shape)
    for nu in range(4):
        if nu == mu:
            continue
        # forward: U_nu(x+mu) U_mu(x+nu)^-1 U_nu(x)^-1
        A += qmul(qmul(np.roll(U[nu], -1, axis=mu), qconj(np.roll(U[mu], -1, axis=nu))), qconj(U[nu]))
        # backward: U_nu(x+mu-nu)^-1 U_mu(x-nu)^-1 U_nu(x-nu)
        Un = np.roll(U[nu], 1, axis=nu)
        A += qmul(qmul(qconj(np.roll(Un, -1, axis=mu)), qconj(np.roll(U[mu], 1, axis=nu))), Un)
    return A

def kp_sample(alpha, rng):
    """y0 with density sqrt(1-y0^2) exp(alpha y0) (Kennedy-Pendleton), vectorised."""
    y0 = np.empty(alpha.shape)
    todo = np.ones(alpha.shape, dtype=bool)
    while np.any(todo):
        n = int(todo.sum())
        a = alpha[todo]
        r1 = 1.0 - rng.random(n); r2 = rng.random(n); r3 = 1.0 - rng.random(n); r4 = rng.random(n)
        lam2 = -(np.log(r1) + np.cos(2 * np.pi * r2) ** 2 * np.log(r3)) / (2 * a)
        acc = r4 ** 2 <= 1 - lam2
        idx = np.flatnonzero(todo)
        y0.flat[idx[acc]] = 1 - 2 * lam2[acc]
        todo.flat[idx[acc]] = False
    return y0

def heatbath_sweep(U, beta, rng, parity):
    for mu in range(4):
        for par in (0, 1):
            A = staple_sum(U, mu)
            k = np.linalg.norm(A, axis=-1)
            V = A / k[..., None]
            y0 = kp_sample(beta * k, rng)
            r = np.sqrt(np.maximum(0.0, 1 - y0 ** 2))
            ct = 2 * rng.random(k.shape) - 1
            st = np.sqrt(1 - ct ** 2)
            ph = 2 * np.pi * rng.random(k.shape)
            Y = np.stack([y0, r * st * np.cos(ph), r * st * np.sin(ph), r * ct], axis=-1)
            new = qmul(Y, qconj(V))            # U A = k Y  =>  U = Y V^-1
            mask = parity == par
            U[mu][mask] = new[mask]
    return U

def mean_plaq(U):
    e = 0.0
    for mu in range(4):
        for nu in range(mu + 1, 4):
            P = qmul(qmul(U[mu], np.roll(U[nu], -1, axis=mu)),
                     qmul(qconj(np.roll(U[mu], -1, axis=nu)), qconj(U[nu])))
            e += np.mean(1 - P[..., 0])
    return e / 6

def fund_matrices(U):
    a0, a1, a2, a3 = (U[..., i] for i in range(4))
    M = np.empty(U.shape[:-1] + (2, 2), dtype=complex)
    M[..., 0, 0] = a0 + 1j * a3; M[..., 0, 1] = a2 + 1j * a1
    M[..., 1, 0] = -a2 + 1j * a1; M[..., 1, 1] = a0 - 1j * a3
    return M

def adj_matrices(U):
    a0 = U[..., 0]; a = U[..., 1:]
    eye = np.eye(3)
    eps = np.zeros((3, 3, 3))
    eps[0, 1, 2] = eps[1, 2, 0] = eps[2, 0, 1] = 1; eps[0, 2, 1] = eps[2, 1, 0] = eps[1, 0, 2] = -1
    aa = np.sum(a * a, axis=-1)
    R = ((a0 ** 2 - aa)[..., None, None] * eye
         + 2 * a[..., :, None] * a[..., None, :]
         + 2 * a0[..., None, None] * np.einsum("ijk,...k->...ij", eps, a))
    return R

def apply_L(M, f):
    out = 8.0 * f
    for mu in range(4):
        out -= np.einsum("...ij,...j->...i", M[mu], np.roll(f, -1, axis=mu))
        out -= np.roll(np.einsum("...ji,...j->...i", np.conj(M[mu]), f), 1, axis=mu)
    return out

def lanczos_min(M, shape, cplx, rng, steps=120):
    v = rng.standard_normal(shape) + (1j * rng.standard_normal(shape) if cplx else 0)
    v /= np.linalg.norm(v)
    V = [v]; al = []; be = []
    w = apply_L(M, v); a = np.real(np.vdot(v, w)); al.append(a); w = w - a * v
    for j in range(1, steps):
        for u in V:
            w -= np.vdot(u, w) * u
        b = np.linalg.norm(w)
        if b < 1e-12:
            break
        be.append(b); v = w / b; V.append(v)
        w = apply_L(M, v); a = np.real(np.vdot(v, w)); al.append(a)
        w = w - a * v - b * V[-2]
    T = np.diag(al) + np.diag(be, 1) + np.diag(be, -1)
    return np.linalg.eigvalsh(T)[0]

def cg_solve(M, b, tol=1e-9, maxit=8000):
    x = np.zeros_like(b); r = b.copy(); p = r.copy()
    rs = np.real(np.vdot(r, r)); b2 = rs
    for it in range(maxit):
        Ap = apply_L(M, p)
        alpha = rs / np.real(np.vdot(p, Ap))
        x += alpha * p; r -= alpha * Ap
        rs_new = np.real(np.vdot(r, r))
        if rs_new < tol * tol * b2:
            break
        p = r + (rs_new / rs) * p; rs = rs_new
    return x

def free_axis(N, m2):
    ks = momenta(N)
    den = sum(2 - 2 * np.cos(kk) for kk in ks) + m2
    return np.real(np.fft.ifftn(1.0 / den))[: N // 2 + 1, 0, 0, 0]

def fit_mass(N, gax):
    r = np.arange(1, N // 2 + 1); best = None
    for m2 in np.exp(np.linspace(np.log(1e-3), np.log(6.0), 400)):
        g0 = free_axis(N, m2)
        dl = np.log(gax[r]) - np.log(g0[r])
        res = np.sum((dl - dl.mean()) ** 2)
        if best is None or res < best[0]:
            best = (res, m2)
    return best

def main():
    N = int(sys.argv[1]); nconf = int(sys.argv[2]); nsweep = int(sys.argv[3])
    betas = [float(b) for b in sys.argv[4].split(",")]
    rng = np.random.default_rng(1217)
    parity = np.indices((N,) * 4).sum(axis=0) % 2
    print(f"# SU(2) N={N} nconf={nconf} heat-bath sweeps after Gaussian start={nsweep}")
    print("# beta <1-tr/2> | lam1_fund beta*lam1 sqrt(beta)*lam1 | lam1_adj beta*lam1 sqrt(beta)*lam1 | fund: fitted m2 (p=1,2,4), xi_1/sqrt(beta), xi_1/beta^.25")
    for beta in betas:
        pl = []; lf = []; la = []
        acc = {p: np.zeros(N // 2 + 1) for p in (1, 2, 4)}; cnt = 0
        for c in range(nconf):
            U = start_config(N, beta, rng)
            for _ in range(nsweep):
                U = heatbath_sweep(U, beta, rng, parity)
            pl.append(mean_plaq(U))
            Mf = fund_matrices(U); Ma = adj_matrices(U)
            lf.append(lanczos_min(Mf, (N,) * 4 + (2,), True, rng))
            la.append(lanczos_min(Ma, (N,) * 4 + (3,), False, rng))
            for s in range(2):
                src = tuple(rng.integers(0, N, size=4))
                b = np.zeros((N,) * 4 + (2,), dtype=complex); b[src + (0,)] = 1.0
                g = cg_solve(Mf, b)
                nrm = np.linalg.norm(np.roll(g, tuple(-np.array(src)), axis=(0, 1, 2, 3)), axis=-1)
                for mu in range(4):
                    line = np.moveaxis(nrm, mu, 0)[:, 0, 0, 0]
                    fwd = line[: N // 2 + 1]
                    bwd = np.concatenate(([line[0]], line[::-1][: N // 2]))
                    for p in acc:
                        acc[p] += 0.5 * (fwd ** p + bwd ** p)
                    cnt += 1
        gp = {p: (acc[p] / cnt) ** (1.0 / p) for p in acc}
        fits = {p: fit_mass(N, gp[p]) for p in gp}
        lf = np.mean(lf); la = np.mean(la)
        xi1 = 1 / np.sqrt(fits[1][1])
        print(f"{beta:6.2f} {np.mean(pl):.5f} | {lf:.5f} {beta * lf:.4f} {np.sqrt(beta) * lf:.4f} | "
              f"{la:.5f} {beta * la:.4f} {np.sqrt(beta) * la:.4f} | "
              f"m2: {fits[1][1]:.5f} {fits[2][1]:.5f} {fits[4][1]:.5f}  "
              f"xi/sqrt(beta)={xi1 / np.sqrt(beta):.3f} xi/beta^.25={xi1 / beta ** 0.25:.3f}")
        print("   E||G|| p=1:", " ".join(f"{x:9.3e}" for x in gp[1]))
        print("   free fit  :", " ".join(f"{x:9.3e}" for x in free_axis(N, fits[1][1]) * np.exp(np.mean(np.log(gp[1][1:]) - np.log(free_axis(N, fits[1][1])[1:])))))
        sys.stdout.flush()

if __name__ == "__main__":
    main()

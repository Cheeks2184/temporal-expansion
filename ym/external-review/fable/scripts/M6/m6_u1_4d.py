#!/usr/bin/env python3
"""M6 sanity check (evidence only, not a proof).

Charge-1 covariant vertex Laplacian  L = 8(I - P_U)  on a periodic N^4 lattice
in a U(1) gauge field drawn from
  (a) the exact non-compact Gaussian (Maxwell) law  exp(-(beta/2) sum_p F_p^2)
      sampled by FFT in Landau gauge (zero mode dropped), or
  (b) the compact Wilson law exp(beta sum_p cos theta_p), by an exact
      von-Mises heat bath started from (a).

Measured, per configuration:
  lambda_1  : lowest eigenvalue of L (Lanczos, full reorthogonalisation)
  |G(0,r)|  : modulus of the zero-energy Green kernel on the axes (CG solve),
              averaged over directions and a few sources.
Question tested: does the screening length grow like sqrt(beta) (lambda_1 ~ c/beta,
as the theorem's rate X^{-1/2} would have it if sharp) or like beta^{1/4}
(lambda_1 ~ beta^{-1/2}, constant-field / Landau-level picture)?

Pure numpy, single thread.  Usage:
  python3 m6_u1_4d.py N nconf mode beta1,beta2,...     (mode = gauss | wilson)
"""
import sys
import numpy as np

def momenta(N):
    k = 2 * np.pi * np.fft.fftfreq(N)
    ks = np.meshgrid(k, k, k, k, indexing="ij")
    return ks

def sample_gauss(N, beta, rng):
    """Landau-gauge sample of the non-compact law; returns theta[mu] real."""
    ks = momenta(N)
    d = [np.exp(1j * kk) - 1.0 for kk in ks]          # forward difference symbol
    d2 = sum(np.abs(x) ** 2 for x in d)
    d2[0, 0, 0, 0] = 1.0
    xi = [np.fft.fftn(rng.standard_normal((N,) * 4)) for _ in range(4)]
    # longitudinal part: d_mu (conj(d).xi)/|d|^2
    dot = sum(np.conj(d[m]) * xi[m] for m in range(4))
    th = []
    for m in range(4):
        t = (xi[m] - d[m] * dot / d2) / np.sqrt(beta * d2)
        t[0, 0, 0, 0] = 0.0
        th.append(np.real(np.fft.ifftn(t)))
    return np.array(th)

def plaq_angle(th, mu, nu):
    return th[mu] + np.roll(th[nu], -1, axis=mu) - np.roll(th[mu], -1, axis=nu) - th[nu]

def mean_plaq_energy(th):
    e = 0.0
    for mu in range(4):
        for nu in range(mu + 1, 4):
            e += np.mean(1 - np.cos(plaq_angle(th, mu, nu)))
    return e / 6

def heatbath_sweep(th, beta, rng, parity):
    """One exact heat-bath sweep of the compact Wilson U(1) law."""
    for mu in range(4):
        for par in (0, 1):
            S = np.zeros(th[mu].shape, dtype=complex)
            for nu in range(4):
                if nu == mu:
                    continue
                # forward staple: theta_nu(x+mu) - theta_mu(x+nu) - theta_nu(x)
                S += np.exp(1j * (np.roll(th[nu], -1, axis=mu)
                                  - np.roll(th[mu], -1, axis=nu) - th[nu]))
                # backward staple: -theta_nu(x+mu-nu) - theta_mu(x-nu) + theta_nu(x-nu)
                tn = np.roll(th[nu], 1, axis=nu)
                S += np.exp(1j * (-np.roll(tn, -1, axis=mu)
                                  - np.roll(th[mu], 1, axis=nu) + tn))
            R = np.abs(S)
            phi = np.angle(S)
            new = -phi + rng.vonmises(0.0, np.maximum(beta * R, 1e-12))
            mask = parity == par
            th[mu][mask] = new[mask]
    return th

def apply_L(th_phase, f):
    """L f = 8 f - sum_mu [U_mu(x) f(x+mu) + conj(U_mu(x-mu)) f(x-mu)]."""
    out = 8.0 * f
    for mu in range(4):
        U = th_phase[mu]
        out -= U * np.roll(f, -1, axis=mu)
        out -= np.roll(np.conj(U) * f, 1, axis=mu)
    return out

def lanczos_min(th_phase, N, rng, steps=140):
    shape = (N,) * 4
    v = rng.standard_normal(shape) + 1j * rng.standard_normal(shape)
    v /= np.linalg.norm(v)
    V = [v]
    al, be = [], []
    w = apply_L(th_phase, v)
    a = np.real(np.vdot(v, w)); al.append(a)
    w = w - a * v
    for j in range(1, steps):
        for u in V:                       # full reorthogonalisation
            w -= np.vdot(u, w) * u
        b = np.linalg.norm(w)
        if b < 1e-12:
            break
        be.append(b)
        v = w / b
        V.append(v)
        w = apply_L(th_phase, v)
        a = np.real(np.vdot(v, w)); al.append(a)
        w = w - a * v - b * V[-2]
    T = np.diag(al) + np.diag(be, 1) + np.diag(be, -1)
    ev = np.linalg.eigvalsh(T)
    return ev[0], ev[1]

def cg_solve(th_phase, b, tol=1e-9, maxit=6000):
    x = np.zeros_like(b)
    r = b.copy()
    p = r.copy()
    rs = np.real(np.vdot(r, r))
    b2 = rs
    for it in range(maxit):
        Ap = apply_L(th_phase, p)
        alpha = rs / np.real(np.vdot(p, Ap))
        x += alpha * p
        r -= alpha * Ap
        rs_new = np.real(np.vdot(r, r))
        if rs_new < tol * tol * b2:
            return x, it + 1
        p = r + (rs_new / rs) * p
        rs = rs_new
    return x, maxit

def free_axis_propagator(N, m2):
    ks = momenta(N)
    den = sum(2 - 2 * np.cos(kk) for kk in ks) + m2
    g = np.real(np.fft.ifftn(1.0 / den))
    return g[: N // 2 + 1, 0, 0, 0]

def fit_mass(N, gax):
    """least squares in log space on r = 1..N/2 over a grid of m^2 (free massive torus kernel)."""
    r = np.arange(1, N // 2 + 1)
    best = None
    for m2 in np.exp(np.linspace(np.log(1e-3), np.log(4.0), 400)):
        g0 = free_axis_propagator(N, m2)
        # free overall normalisation
        dlog = np.log(gax[r]) - np.log(g0[r])
        res = np.sum((dlog - dlog.mean()) ** 2)
        if best is None or res < best[0]:
            best = (res, m2, np.exp(dlog.mean()))
    return best

def main():
    N = int(sys.argv[1]); nconf = int(sys.argv[2]); mode = sys.argv[3]
    betas = [float(b) for b in sys.argv[4].split(",")]
    rng = np.random.default_rng(20261217)
    idx = np.indices((N,) * 4).sum(axis=0) % 2
    print(f"# N={N} nconf={nconf} mode={mode}")
    print("# beta  <1-cos plaq>  lambda1(mean sd)  beta*lambda1  sqrt(beta)*lambda1 | fitted m^2 of E|G| on axis, xi=1/m, xi/sqrt(beta), xi/beta^0.25")
    for beta in betas:
        lam, pl = [], []
        gax = np.zeros(N // 2 + 1)
        gax2 = np.zeros(N // 2 + 1)
        nsrc = 0
        for c in range(nconf):
            th = sample_gauss(N, beta, rng)
            if mode == "wilson":
                for _ in range(40):
                    th = heatbath_sweep(th, beta, rng, idx)
            pl.append(mean_plaq_energy(th))
            ph = np.exp(1j * th)
            l1, l2 = lanczos_min(ph, N, rng)
            lam.append(l1)
            for s in range(2):
                src = tuple(rng.integers(0, N, size=4))
                b = np.zeros((N,) * 4, dtype=complex); b[src] = 1.0
                g, its = cg_solve(ph, b)
                g = np.roll(g, tuple(-np.array(src)), axis=(0, 1, 2, 3))
                a = np.abs(g)
                for mu in range(4):
                    line = np.moveaxis(a, mu, 0)[:, 0, 0, 0]
                    fwd = line[: N // 2 + 1]
                    bwd = np.concatenate(([line[0]], line[::-1][: N // 2]))
                    gax += 0.5 * (fwd + bwd)
                    gax2 += 0.5 * (fwd ** 2 + bwd ** 2)
                    nsrc += 1
        gax /= nsrc
        gax2 = np.sqrt(gax2 / nsrc)
        lam = np.array(lam)
        res, m2, amp = fit_mass(N, gax)
        xi = 1 / np.sqrt(m2)
        print(f"{beta:6.2f}  {np.mean(pl):.5f}  {lam.mean():.5f} {lam.std():.5f}  "
              f"{beta * lam.mean():.4f}  {np.sqrt(beta) * lam.mean():.4f} | "
              f"m2={m2:.5f} xi={xi:.3f} xi/sqrt(beta)={xi / np.sqrt(beta):.3f} "
              f"xi/beta^.25={xi / beta ** 0.25:.3f} amp={amp:.3f} rms_logres={np.sqrt(res / (N // 2)):.3f}")
        g0 = free_axis_propagator(N, 1e-9)
        g0m = free_axis_propagator(N, m2)
        print("   r        :", " ".join(f"{r:9d}" for r in range(N // 2 + 1)))
        print("   E|G|     :", " ".join(f"{x:9.3e}" for x in gax))
        print("   (E|G|^2)^.5:", " ".join(f"{x:9.3e}" for x in gax2))
        print("   free m2fit:", " ".join(f"{amp * x:9.3e}" for x in g0m))
        sys.stdout.flush()

if __name__ == "__main__":
    main()

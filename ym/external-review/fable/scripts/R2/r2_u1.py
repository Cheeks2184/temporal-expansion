#!/usr/bin/env python3
"""R2 adversarial referee: U(1) probes for covariant-green.md / covariant-tail.md.

numpy only, single thread.  4D periodic lattice, Wilson action
    S = -beta * sum_p cos(theta_p),
exact von Mises heat bath on a checkerboard.

Probes (all for the charge-q vertex Laplacian L_U = 8(I - P_U)):
  P1  lowest eigenvalue of the periodic L_U (Lanczos) versus beta.
  P2  Dirichlet-box Green function from the centre: deterministic domination
      |G_U(0,x)| <= G_0(0,x) and decay of moments relative to the free kernel.
  P3  small-ball statistics of the paper's B_z (J loops: stems along direction
      one, 23-plaquette at the end) : P(B_z <= t) as a function of beta*t.
  P4  the loop/telescoping inequality  sum_z B_z |u(z)|^2 <= C_J * <u,L u>
      with the explicit C_J = sum_{i<=J} 2 i (2 i + 4)  (my own count).
"""
import sys, time
import numpy as np

rng = np.random.default_rng(20261217)


def staple_sum(th, mu):
    """W(x) with conditional density of theta_mu(x) ~ exp(beta*Re(e^{i th} conj W))."""
    W = np.zeros(th.shape[1:], dtype=complex)
    for nu in range(4):
        if nu == mu:
            continue
        # forward plaquette: th_mu(x)+th_nu(x+mu)-th_mu(x+nu)-th_nu(x)
        fwd = -np.roll(th[nu], -1, axis=mu) + np.roll(th[mu], -1, axis=nu) + th[nu]
        # backward plaquette based at x-nu:
        # th_mu(x-nu)+th_nu(x-nu+mu)-th_mu(x)-th_nu(x-nu)
        tmn = np.roll(th[mu], 1, axis=nu)
        tnn = np.roll(th[nu], 1, axis=nu)
        bwd = tmn + np.roll(tnn, -1, axis=mu) - tnn
        W += np.exp(1j * fwd) + np.exp(1j * bwd)
    return W


def sweep(th, beta, parity_masks):
    for mu in range(4):
        for par in (0, 1):
            W = staple_sum(th, mu)
            m = parity_masks[par]
            kappa = beta * np.abs(W[m])
            mean = np.angle(W[m])
            th[mu][m] = rng.vonmises(mean, np.maximum(kappa, 1e-12))
    return th


def parity(Ls):
    idx = np.indices((Ls,) * 4).sum(axis=0) % 2
    return [idx == 0, idx == 1]


def plaq_angle(th, x_mu, x_nu):
    mu, nu = x_mu, x_nu
    return th[mu] + np.roll(th[nu], -1, axis=mu) - np.roll(th[mu], -1, axis=nu) - th[nu]


def mean_plaq(th):
    s = 0.0
    for mu in range(4):
        for nu in range(mu + 1, 4):
            s += np.cos(plaq_angle(th, mu, nu)).mean()
    return s / 6


def make_L(th, q=1, mask=None):
    ph = np.exp(1j * q * th)

    def L(f):
        if mask is not None:
            f = f * mask
        out = 8.0 * f
        for mu in range(4):
            out = out - ph[mu] * np.roll(f, -1, axis=mu)
            out = out - np.roll(np.conj(ph[mu]) * f, 1, axis=mu)
        if mask is not None:
            out = out * mask
        return out
    return L


def lanczos_lowest(L, shape, k=220, complex_=True):
    """Lowest eigenpair of Hermitian L by Lanczos with full reorthogonalisation."""
    n = int(np.prod(shape))
    v = rng.standard_normal(shape) + (1j * rng.standard_normal(shape) if complex_ else 0)
    v = v / np.linalg.norm(v)
    V = np.zeros((k, n), dtype=complex if complex_ else float)
    al = np.zeros(k); be = np.zeros(k)
    w_prev = None
    m = k
    for j in range(k):
        V[j] = v.ravel()
        w = L(v).ravel()
        al[j] = np.real(np.vdot(V[j], w))
        w = w - al[j] * V[j]
        if j > 0:
            w = w - be[j - 1] * V[j - 1]
        # full reorthogonalisation (twice)
        for _ in range(2):
            w = w - V[:j + 1].T @ (V[:j + 1].conj() @ w)
        be[j] = np.linalg.norm(w)
        if be[j] < 1e-12:
            m = j + 1
            break
        v = (w / be[j]).reshape(shape)
    T = np.diag(al[:m]) + np.diag(be[:m - 1], 1) + np.diag(be[:m - 1], -1)
    ev, evec = np.linalg.eigh(T)
    u = (V[:m].T @ evec[:, 0]).reshape(shape)
    u = u / np.linalg.norm(u)
    res = np.linalg.norm(L(u) - ev[0] * u)
    return ev[0], u, res


def cg(L, b, tol=1e-10, maxit=5000):
    x = np.zeros_like(b)
    r = b.copy(); p = r.copy()
    rs = np.vdot(r, r).real
    b2 = np.vdot(b, b).real
    for it in range(maxit):
        Ap = L(p)
        a = rs / np.vdot(p, Ap).real
        x = x + a * p
        r = r - a * Ap
        rs_new = np.vdot(r, r).real
        if rs_new < tol * tol * b2:
            break
        p = r + (rs_new / rs) * p
        rs = rs_new
    return x, it


def Bz_field(th, J, q=1):
    """B_z for every site: sum_i |e^{i q phi_i}-1|^2, phi_i the 23-plaquette at z+i e_1.
    (abelian: the stems cancel)."""
    p23 = plaq_angle(th, 2, 3)
    B = np.zeros(th.shape[1:])
    for i in range(1, J + 1):
        B += np.abs(np.exp(1j * q * np.roll(p23, -i, axis=1)) - 1.0) ** 2
    return B


def thermalise(Ls, beta, ntherm):
    th = np.zeros((4,) + (Ls,) * 4)
    pm = parity(Ls)
    for _ in range(ntherm):
        sweep(th, beta, pm)
    return th, pm


def probe_eig_smallball(Ls=8, betas=(2, 4, 8, 16, 32, 64), ncfg=12, J=5, q=1):
    print(f"\n== P1/P3/P4: periodic L={Ls}, charge q={q}, J={J} ==")
    CJ = sum(2 * i * (2 * i + 4) for i in range(1, J + 1))
    print(f"explicit telescoping constant C_J = {CJ}")
    ts_scaled = np.array([0.25, 0.5, 1.0, 2.0, 4.0, 8.0, 16.0])
    for beta in betas:
        t0 = time.time()
        th, pm = thermalise(Ls, beta, 300)
        lam = []; ratio = []; Bs = []; res_max = 0
        for c in range(ncfg):
            for _ in range(30):
                sweep(th, beta, pm)
            L = make_L(th, q)
            ev, u, res = lanczos_lowest(L, th.shape[1:], k=200)
            res_max = max(res_max, res)
            B = Bz_field(th, J, q)
            lam.append(ev)
            ratio.append((B * np.abs(u) ** 2).sum() / ev)
            Bs.append(B.ravel())
        Bs = np.concatenate(Bs)
        lam = np.array(lam)
        cdf = [(Bs <= t / beta).mean() for t in ts_scaled]
        print(f"beta={beta:5.1f} <cos plaq>={mean_plaq(th):.4f}  lam_min: mean={lam.mean():.4f} "
              f"min={lam.min():.4f} max={lam.max():.4f}  lam*sqrt(beta)={lam.mean()*np.sqrt(beta):.3f} "
              f"lam*beta={lam.mean()*beta:.3f}  resid<= {res_max:.1e}")
        print(f"     P4: max_cfg sum_z B_z|u|^2 / lam = {max(ratio):.3f}  (must be <= {CJ})")
        print("     P3: P(B_z <= t/beta) for t=" + ",".join(f"{t:g}" for t in ts_scaled) + " : "
              + " ".join(f"{c:.2e}" for c in cdf) + f"   [{time.time()-t0:.0f}s]")


def free_green_box(Ls, src, mask):
    th0 = np.zeros((4,) + (Ls,) * 4)
    L0 = make_L(th0, 1, mask)
    b = np.zeros((Ls,) * 4, dtype=complex); b[src] = 1.0
    g, it = cg(L0, b)
    return g.real


def probe_green(Ls=16, betas=(2, 4, 8, 16, 32, 64), ncfg=10, q=1, nsrc=4):
    print(f"\n== P2: Dirichlet box inside periodic L={Ls} (one killed layer per axis), q={q} ==")
    mask = np.ones((Ls,) * 4)
    for ax in range(4):
        sl = [slice(None)] * 4; sl[ax] = 0
        mask[tuple(sl)] = 0.0
    c = Ls // 2
    src = (c, c, c, c)
    g0 = free_green_box(Ls, src, mask)
    rmax = c - 2
    print("free box kernel G0(0, r e_1), r=0..%d: " % rmax + " ".join(f"{g0[c + r, c, c, c]:.5f}" for r in range(rmax + 1)))
    ps = (1, 2, 4, 8)
    for beta in betas:
        t0 = time.time()
        th, pm = thermalise(Ls, beta, 400)
        vals = []  # |G_U(0, r e_mu)| / G0, all 8 axis directions
        worst = -np.inf
        for cfg in range(ncfg):
            for _ in range(25):
                sweep(th, beta, pm)
            # random gauge-equivalent shift of origin: translate the configuration
            for s in range(nsrc):
                shift = tuple(int(v) for v in rng.integers(0, Ls, size=4))
                ths = np.roll(th, shift, axis=(1, 2, 3, 4))
                L = make_L(ths, q, mask)
                b = np.zeros((Ls,) * 4, dtype=complex); b[src] = 1.0
                g, it = cg(L, b)
                ag = np.abs(g)
                worst = max(worst, float((ag - g0)[mask > 0].max()))
                row = []
                for r in range(rmax + 1):
                    acc = []
                    for ax in range(4):
                        for sgn in (1, -1):
                            idx = list(src); idx[ax] += sgn * r
                            acc.append(ag[tuple(idx)] / g0[tuple(idx)])
                    row.append(acc)
                vals.append(row)
        vals = np.array(vals)  # (samples, r, 8)
        print(f"beta={beta:5.1f}  max over sites of |G_U|-G_0 = {worst:.2e} (must be <= ~1e-9)  [{time.time()-t0:.0f}s]")
        for p in ps:
            mom = (vals ** p).mean(axis=(0, 2)) ** (1.0 / p)
            # effective mass from r=2..rmax
            rr = np.arange(2, rmax + 1)
            slope = -np.polyfit(rr, np.log(mom[2:rmax + 1]), 1)[0]
            print(f"     p={p}: (E|G_U|^p)^(1/p)/G0 at r=0..{rmax}: " + " ".join(f"{m:.4f}" for m in mom)
                  + f"   m_eff={slope:.4f}  m*beta^.5={slope*np.sqrt(beta):.3f}  m*beta^.25={slope*beta**0.25:.3f}")


if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "all"
    if what in ("eig", "all"):
        probe_eig_smallball(Ls=8, q=1)
        probe_eig_smallball(Ls=8, q=2, betas=(2, 8, 32), ncfg=6)
    if what in ("green", "all"):
        probe_green(Ls=16)

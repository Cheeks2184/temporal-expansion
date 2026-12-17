#!/usr/bin/env python3
"""Minimal SU(2) Wilson lattice library for the M3 external review.

Purpose: deterministic experiments on a 4D box {0..N}^4 with fixed tangential
boundary links (the setting of ym/proofs/wilson-filling.md).  Nothing here is
imported from the reviewed project.

Conventions
-----------
* SU(2) element = unit quaternion q = (q0,q1,q2,q3) <-> q0 + i(q1 s1+q2 s2+q3 s3).
  Then (1/2) Tr U = q0, so the reviewed action s(U) = 1 - ReTr(U)/d = 1 - q0 and
  the normalised chord is r(U) = sqrt(2(1-q0)).
* U[mu] has shape (N+1,)*4 + (4,).  The link (x, x+e_mu) exists for x_mu <= N-1;
  the slab x_mu = N of U[mu] is padding and is never used.
* Plaquette U_{mu nu}(x) = U_mu(x) U_nu(x+mu) U_mu(x+nu)^-1 U_nu(x)^-1.
* A link is "tangential boundary" (held fixed) if it lies in a boundary facet,
  i.e. some transverse coordinate x_nu (nu != mu) equals 0 or N.  All other links
  are free; every free link has all six staples inside the box.
"""
import numpy as np

DIM = 4


def qmul(a, b):
    """Quaternion product with the convention (a0 + i a.s)(b0 + i b.s)."""
    a0, a1, a2, a3 = a[..., 0], a[..., 1], a[..., 2], a[..., 3]
    b0, b1, b2, b3 = b[..., 0], b[..., 1], b[..., 2], b[..., 3]
    out = np.empty(np.broadcast(a0, b0).shape + (4,), dtype=np.result_type(a, b))
    out[..., 0] = a0 * b0 - a1 * b1 - a2 * b2 - a3 * b3
    # vector part: a0 b + b0 a - a x b
    out[..., 1] = a0 * b1 + b0 * a1 - (a2 * b3 - a3 * b2)
    out[..., 2] = a0 * b2 + b0 * a2 - (a3 * b1 - a1 * b3)
    out[..., 3] = a0 * b3 + b0 * a3 - (a1 * b2 - a2 * b1)
    return out


def qconj(a):
    out = a.copy()
    out[..., 1:] *= -1
    return out


def qexp3(theta):
    """exp(i theta sigma_3) as a quaternion array."""
    theta = np.asarray(theta, dtype=float)
    out = np.zeros(theta.shape + (4,))
    out[..., 0] = np.cos(theta)
    out[..., 3] = np.sin(theta)
    return out


def qpow(q, lam):
    """Principal fractional power q^lam, lam real array broadcastable to q[...,0]."""
    v = q[..., 1:]
    vn = np.sqrt((v * v).sum(-1))
    phi = np.arctan2(vn, q[..., 0])          # angle in [0, pi]
    safe = np.where(vn > 1e-300, vn, 1.0)
    n = v / safe[..., None]
    out = np.empty_like(q)
    out[..., 0] = np.cos(lam * phi)
    out[..., 1:] = np.sin(lam * phi)[..., None] * n
    return out


def identity_field(N):
    U = np.zeros((DIM,) + (N + 1,) * DIM + (4,))
    U[..., 0] = 1.0
    return U


def _sl(N, mu, nu):
    """Slices selecting base sites x with x_mu<=N-1 and x_nu<=N-1."""
    s = [slice(None)] * DIM
    s[mu] = slice(0, N)
    s[nu] = slice(0, N)
    return tuple(s)


def _shift(sl, mu):
    s = list(sl)
    a = s[mu]
    start = 0 if a.start is None else a.start
    stop = a.stop
    s[mu] = slice(start + 1, None if stop is None else stop + 1)
    return tuple(s)


def plaquette(U, mu, nu):
    N = U.shape[1] - 1
    s = _sl(N, mu, nu)
    # for the transverse axes the slice is full; for mu,nu it is 0..N-1
    s_mu = list(s); s_mu[mu] = slice(1, N + 1); s_mu = tuple(s_mu)
    s_nu = list(s); s_nu[nu] = slice(1, N + 1); s_nu = tuple(s_nu)
    P = qmul(U[mu][s], U[nu][s_mu])
    P = qmul(P, qconj(U[mu][s_nu]))
    P = qmul(P, qconj(U[nu][s]))
    return P


def energy(U, split=False):
    """Total action sum_p (1 - q0) over all plaquettes of the closed box."""
    tot = 0.0
    parts = {}
    for mu in range(DIM):
        for nu in range(mu + 1, DIM):
            e = float((1.0 - plaquette(U, mu, nu)[..., 0]).sum())
            parts[(mu, nu)] = e
            tot += e
    return (tot, parts) if split else tot


def energy_density(U):
    """Array (N,)*4 : action of the six plaquettes based at x (only x with all
    coordinates <= N-1), for radial profiles."""
    N = U.shape[1] - 1
    dens = np.zeros((N,) * DIM)
    core = (slice(0, N),) * DIM
    for mu in range(DIM):
        for nu in range(mu + 1, DIM):
            P = plaquette(U, mu, nu)[..., 0]
            # P has shape N along mu,nu and N+1 along the others: restrict
            dens += 1.0 - P[core]
    return dens


def free_mask(N, mu):
    """Boolean (N+1,)*4 mask of free links in direction mu."""
    idx = np.indices((N + 1,) * DIM)
    m = idx[mu] <= N - 1
    for nu in range(DIM):
        if nu != mu:
            m &= (idx[nu] >= 1) & (idx[nu] <= N - 1)
    return m


def parity(N):
    idx = np.indices((N + 1,) * DIM)
    return idx.sum(0) % 2


def staple_sum(U, mu):
    """Sum A of the six staples for every link in direction mu, such that the
    local action is  const - Re q0(U_mu(x) * A(x)).  Only valid on free links."""
    N = U.shape[1] - 1
    A = np.zeros_like(U[mu])
    for nu in range(DIM):
        if nu == mu:
            continue
        # region of valid free links: x_mu in 0..N-1, x_nu in 1..N-1
        base = [slice(None)] * DIM
        base[mu] = slice(0, N)
        base[nu] = slice(1, N)
        base = tuple(base)
        xpm = list(base); xpm[mu] = slice(1, N + 1); xpm = tuple(xpm)      # x+mu
        xpn = list(base); xpn[nu] = slice(2, N + 1); xpn = tuple(xpn)      # x+nu
        xmn = list(base); xmn[nu] = slice(0, N - 1); xmn = tuple(xmn)      # x-nu
        xpmmn = list(xpm); xpmmn[nu] = slice(0, N - 1); xpmmn = tuple(xpmmn)  # x+mu-nu
        # forward staple: U_nu(x+mu) U_mu(x+nu)^-1 U_nu(x)^-1
        fwd = qmul(qmul(U[nu][xpm], qconj(U[mu][xpn])), qconj(U[nu][base]))
        # backward staple: U_nu(x+mu-nu)^-1 U_mu(x-nu)^-1 U_nu(x-nu)
        bwd = qmul(qmul(qconj(U[nu][xpmmn]), qconj(U[mu][xmn])), U[nu][xmn])
        A[base] += fwd + bwd
    return A


def cool_sweep(U, masks, omega=1.0):
    """One checkerboard cooling sweep over all free links.

    Each free link is replaced by the exact minimiser of its local action
    (omega=1) or by the over-relaxed rotation towards it (1<omega<2), which
    still never increases the action.  masks = list over (mu, parity) of
    boolean arrays."""
    for mu, m in masks:
        A = staple_sum(U, mu)
        Am = A[m]
        nrm = np.sqrt((Am * Am).sum(-1))
        ok = nrm > 1e-14
        Umin = qconj(Am[ok]) / nrm[ok][:, None]
        if omega != 1.0:
            old = U[mu][m][ok]
            rot = qmul(Umin, qconj(old))            # rotation old -> Umin
            Umin = qmul(qpow(rot, omega), old)
            Umin /= np.sqrt((Umin * Umin).sum(-1))[:, None]
        tmp = U[mu][m]
        tmp[ok] = Umin
        U[mu][m] = tmp


def make_masks(N):
    par = parity(N)
    masks = []
    for mu in range(DIM):
        fm = free_mask(N, mu)
        for p in (0, 1):
            masks.append((mu, fm & (par == p)))
    return masks


def random_su2(shape, rng):
    q = rng.normal(size=shape + (4,))
    q /= np.sqrt((q * q).sum(-1))[..., None]
    return q


def gauge_transform(U, g):
    """U_mu(x) -> g(x)^-1 U_mu(x) g(x+mu)."""
    N = U.shape[1] - 1
    V = U.copy()
    for mu in range(DIM):
        s = [slice(None)] * DIM; s[mu] = slice(0, N); s = tuple(s)
        sp = [slice(None)] * DIM; sp[mu] = slice(1, N + 1); sp = tuple(sp)
        V[mu][s] = qmul(qmul(qconj(g[s]), U[mu][s]), g[sp])
    return V


def max_link_chord(U):
    """max over existing links of r(U) = sqrt(2(1-q0))."""
    N = U.shape[1] - 1
    mx = 0.0
    for mu in range(DIM):
        s = [slice(None)] * DIM; s[mu] = slice(0, N); s = tuple(s)
        mx = max(mx, float(np.sqrt(np.maximum(0, 2 * (1 - U[mu][s][..., 0]))).max()))
    return mx

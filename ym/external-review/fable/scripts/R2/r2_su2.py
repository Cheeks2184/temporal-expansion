#!/usr/bin/env python3
"""R2 adversarial referee: SU(2) probes (adjoint probe representation, d=3 real).

numpy only, single thread.  Links are unit quaternions U = a0 + i a.sigma.
Wilson weight exp(beta * sum_p a0(U_p)) = exp((beta/2) sum_p tr U_p).

Probes
  S0  self tests: quaternion product, adjoint homomorphism, heat-bath plaquette.
  S1  lowest eigenvalue of the periodic adjoint vertex Laplacian versus beta.
  S2  small-ball statistics of the paper's B_z (J loops with stems along
      direction one and a 23 plaquette) as a function of beta*t.
  S3  the telescoping inequality sum_z B_z |u(z)|^2 <= C_J <u, L u>.
  S4  the return-step inequality (4) with explicit constant:
         8^{b0} ( P_0^{b0}(z,z) - || P_U^{b0}(z,z) || ) >= B_z      (b0 = 2J+8).
  S5  conditional law of the J private edges given an ADVERSARIAL frozen
      exterior (exact conditional chain, replica heat bath) at huge beta:
      is P(B_z <= b^2/beta | exterior) bounded uniformly in beta?
"""
import sys, time
import numpy as np

rng = np.random.default_rng(1217)


# ---------- quaternion algebra ----------
def qmul(p, q):
    p0, pv = p[..., :1], p[..., 1:]
    q0, qv = q[..., :1], q[..., 1:]
    r0 = p0 * q0 - (pv * qv).sum(-1, keepdims=True)
    rv = p0 * qv + q0 * pv - np.cross(pv, qv)
    return np.concatenate([r0, rv], axis=-1)


def qconj(p):
    out = p.copy()
    out[..., 1:] *= -1
    return out


def q_to_mat(p):
    s = [np.eye(2), np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.array([[1, 0], [0, -1]])]
    return p[0] * s[0] + 1j * (p[1] * s[1] + p[2] * s[2] + p[3] * s[3])


def adj(p):
    """3x3 rotation R with U (v.sigma) U^dagger = (R v).sigma."""
    a0 = p[..., 0]; a = p[..., 1:]
    I = np.eye(3)
    aa = a[..., :, None] * a[..., None, :]
    cr = np.zeros(p.shape[:-1] + (3, 3))
    cr[..., 0, 1] = -a[..., 2]; cr[..., 0, 2] = a[..., 1]
    cr[..., 1, 0] = a[..., 2]; cr[..., 1, 2] = -a[..., 0]
    cr[..., 2, 0] = -a[..., 1]; cr[..., 2, 1] = a[..., 0]
    n2 = (a * a).sum(-1)
    return (a0 ** 2 - n2)[..., None, None] * I + 2 * aa - 2 * a0[..., None, None] * cr


def rand_su2(shape):
    q = rng.standard_normal(shape + (4,))
    return q / np.linalg.norm(q, axis=-1, keepdims=True)


def self_test():
    s = [np.eye(2), np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.array([[1, 0], [0, -1]])]
    p, q = rand_su2(()), rand_su2(())
    e1 = np.abs(q_to_mat(qmul(p, q)) - q_to_mat(p) @ q_to_mat(q)).max()
    R = adj(p)
    Rm = np.array([[0.5 * np.trace(s[a + 1] @ q_to_mat(p) @ s[b + 1] @ q_to_mat(p).conj().T).real for b in range(3)] for a in range(3)])
    e2 = np.abs(R - Rm).max()
    e3 = np.abs(adj(qmul(p, q)) - adj(p) @ adj(q)).max()
    print(f"S0 self-test: quaternion product err {e1:.1e}, adjoint formula err {e2:.1e}, homomorphism err {e3:.1e}")
    assert max(e1, e2, e3) < 1e-12


# ---------- heat bath ----------
def kp_sample_x0(alpha):
    """x0 with density ~ sqrt(1-x0^2) exp(alpha x0) on [-1,1] (Kennedy-Pendleton)."""
    alpha = np.asarray(alpha, dtype=float)
    x0 = np.empty(alpha.shape)
    todo = np.ones(alpha.shape, dtype=bool)
    while todo.any():
        n = int(todo.sum())
        a = alpha[todo]
        r1 = 1.0 - rng.random(n); r2 = rng.random(n); r3 = 1.0 - rng.random(n); r4 = rng.random(n)
        delta = -(np.log(r1) + np.cos(2 * np.pi * r2) ** 2 * np.log(r3)) / a
        ok = (r4 ** 2 <= 1 - 0.5 * delta) & (delta <= 2.0)
        idx = np.flatnonzero(todo)
        x0[idx[ok]] = 1 - delta[ok]
        todo[idx[ok]] = False
    return x0


def heat_from_A(A, beta):
    """sample U ~ exp(beta*(U A)_0) dHaar for staple sums A (...,4)."""
    k = np.linalg.norm(A, axis=-1)
    k = np.maximum(k, 1e-12)
    V = A / k[..., None]
    x0 = kp_sample_x0(beta * k)
    r = np.sqrt(np.maximum(0.0, 1 - x0 ** 2))
    n = rng.standard_normal(A.shape[:-1] + (3,))
    n /= np.linalg.norm(n, axis=-1, keepdims=True)
    X = np.concatenate([x0[..., None], r[..., None] * n], axis=-1)
    return qmul(X, qconj(V))


def staple_sum(U, mu):
    A = np.zeros(U.shape[1:])
    for nu in range(4):
        if nu == mu:
            continue
        Unu_xpmu = np.roll(U[nu], -1, axis=mu)
        Umu_xpnu = np.roll(U[mu], -1, axis=nu)
        A += qmul(qmul(Unu_xpmu, qconj(Umu_xpnu)), qconj(U[nu]))
        Unu_m = np.roll(U[nu], 1, axis=nu)
        Umu_m = np.roll(U[mu], 1, axis=nu)
        Unu_m_pmu = np.roll(Unu_m, -1, axis=mu)
        A += qmul(qmul(qconj(Unu_m_pmu), qconj(Umu_m)), Unu_m)
    return A


def sweep(U, beta, pm):
    for mu in range(4):
        for par in (0, 1):
            A = staple_sum(U, mu)
            m = pm[par]
            U[mu][m] = heat_from_A(A[m], beta)
    return U


def plaquette(U, mu, nu):
    return qmul(qmul(U[mu], np.roll(U[nu], -1, axis=mu)), qmul(qconj(np.roll(U[mu], -1, axis=nu)), qconj(U[nu])))


def mean_plaq(U):
    return np.mean([plaquette(U, mu, nu)[..., 0].mean() for mu in range(4) for nu in range(mu + 1, 4)])


def parity(shape):
    idx = np.indices(shape).sum(axis=0) % 2
    return [idx == 0, idx == 1]


def cold(shape):
    U = np.zeros((4,) + shape + (4,))
    U[..., 0] = 1.0
    return U


# ---------- adjoint Laplacian ----------
def make_L(U):
    R = adj(U)  # (4, shape, 3, 3)

    def L(f):
        out = 8.0 * f
        for mu in range(4):
            out = out - np.einsum('...ab,...b->...a', R[mu], np.roll(f, -1, axis=mu))
            out = out - np.roll(np.einsum('...ba,...b->...a', R[mu], f), 1, axis=mu)
        return out

    def P(f):
        return f - L(f) / 8.0
    return L, P


def lanczos_lowest(L, shape, k=200):
    n = int(np.prod(shape))
    v = rng.standard_normal(shape); v /= np.linalg.norm(v)
    V = np.zeros((k, n)); al = np.zeros(k); be = np.zeros(k)
    m = k
    for j in range(k):
        V[j] = v.ravel()
        w = L(v).ravel()
        al[j] = V[j] @ w
        w = w - al[j] * V[j]
        if j > 0:
            w = w - be[j - 1] * V[j - 1]
        for _ in range(2):
            w = w - V[:j + 1].T @ (V[:j + 1] @ w)
        be[j] = np.linalg.norm(w)
        if be[j] < 1e-12:
            m = j + 1; break
        v = (w / be[j]).reshape(shape)
    T = np.diag(al[:m]) + np.diag(be[:m - 1], 1) + np.diag(be[:m - 1], -1)
    ev, evec = np.linalg.eigh(T)
    u = (V[:m].T @ evec[:, 0]).reshape(shape)
    u /= np.linalg.norm(u)
    return ev[0], u, np.linalg.norm(L(u) - ev[0] * u)


def loop_holonomies(U, J):
    """H_i(z) = S_i(z) P23(z+i e_1) S_i(z)^{-1}, S_i = U_1(z)...U_1(z+(i-1)e_1)   (direction 'one' = axis 0)."""
    P = plaquette(U, 1, 2)   # axes (1,2) play the role of the paper's 23-plane; stem axis is 0
    H = []
    S = None
    for i in range(1, J + 1):
        step = np.roll(U[0], -(i - 1), axis=0)
        S = step.copy() if S is None else qmul(S, step)
        H.append(qmul(qmul(S, np.roll(P, -i, axis=0)), qconj(S)))
    return H


def Bz_from_H(Hlist):
    M = 0
    for H in Hlist:
        D = adj(H) - np.eye(3)
        M = M + np.einsum('...ca,...cb->...ab', D, D)
    return np.linalg.eigvalsh(M)[..., 0]


def probe_lattice(shape=(12, 6, 6, 6), betas=(2.5, 4, 8, 16, 32), ncfg=8, Js=(3, 9)):
    print(f"\n== S1/S2/S3: periodic lattice {shape}, SU(2) adjoint probe ==")
    ts = np.array([0.5, 1, 2, 4, 8, 16, 32])
    pm = parity(shape)
    for beta in betas:
        t0 = time.time()
        U = cold(shape)
        for _ in range(150):
            sweep(U, beta, pm)
        lam = []; Bs = {J: [] for J in Js}; ratios = {J: [] for J in Js}
        for c in range(ncfg):
            for _ in range(15):
                sweep(U, beta, pm)
            L, _ = make_L(U)
            ev, u, res = lanczos_lowest(L, shape + (3,), k=160)
            lam.append(ev)
            for J in Js:
                B = Bz_from_H(loop_holonomies(U, J))
                Bs[J].append(B.ravel())
                ratios[J].append((B * (u ** 2).sum(-1)).sum() / ev)
        lam = np.array(lam)
        print(f"beta={beta:5.1f} <a0 plaq>={mean_plaq(U):.4f} lam_min mean={lam.mean():.4f} [{lam.min():.4f},{lam.max():.4f}] "
              f"lam*beta={lam.mean()*beta:.3f}   [{time.time()-t0:.0f}s]")
        for J in Js:
            CJ = sum(2 * i * (2 * i + 4) for i in range(1, J + 1))
            b = np.concatenate(Bs[J])
            print(f"     J={J}: S3 max ratio sum B|u|^2/lam = {max(ratios[J]):.3f} (<= {CJ});  "
                  f"S2 P(B_z<=t/beta), t={','.join(f'{t:g}' for t in ts)}: " + " ".join(f"{(b <= t/beta).mean():.2e}" for t in ts))


def probe_return_inequality(shape=(8, 8, 8, 8), beta=4.0, J=2, nsites=6):
    """S4: 8^{b0}(P0^{b0}(z,z) - ||P_U^{b0}(z,z)||) >= B_z with b0 = 2J+8."""
    b0 = 2 * J + 8
    print(f"\n== S4: return inequality (4), lattice {shape}, beta={beta}, J={J}, b0={b0} ==")
    pm = parity(shape)
    U = cold(shape)
    for _ in range(200):
        sweep(U, beta, pm)
    _, P = make_L(U)
    _, P0 = make_L(cold(shape))
    B = Bz_from_H(loop_holonomies(U, J))
    # free return probability on the same torus
    f0 = np.zeros(shape + (3,)); f0[0, 0, 0, 0, 0] = 1.0
    g = f0.copy()
    for _ in range(b0 // 2):
        g = P0(g)
    p0 = (g ** 2).sum()
    for s in range(nsites):
        z = tuple(int(v) for v in rng.integers(0, shape[0], size=4))
        K = []
        for a in range(3):
            f = np.zeros(shape + (3,)); f[z + (a,)] = 1.0
            for _ in range(b0 // 2):
                f = P(f)
            K.append(f.ravel())
        K = np.array(K)             # rows: P^{b0/2} delta_{z,a}
        M = K @ K.T                 # = P^{b0}(z,z)  (3x3, PSD)
        nrm = np.linalg.eigvalsh(M)[-1]
        lhs = 8.0 ** b0 * (p0 - nrm)
        print(f"   z={z}: P0^{b0}(z,z)={p0:.6e}  ||P_U^{b0}(z,z)||={nrm:.6e}  8^b0*deficit={lhs:.4e}  B_z={B[z]:.4e}  "
              f"ok={lhs >= B[z]}  implied c*B_z/deficit ratio={B[z]/lhs:.2e}")


# ---------- S5: conditional private-edge chain with adversarial exterior ----------
def chain_probe(J, betas, scenario, nrep=20000, nsweep=60, b2s=(0.5, 1, 2, 4, 8, 16)):
    """Exact conditional law of the J private edges e_i=(z+i e_1 -> z+i e_1+e_2) when every other link
    is frozen.  Scenario 'flat': all other links identity.  Scenario 'aligned': the 23-plaquette
    complement R_i is a fixed non-trivial element g^{-1} for every i (frustrated; mode of H_i is a
    common non-trivial rotation, so B_z = 0 at the conditional mode with H_i != 1)."""
    one = np.array([1.0, 0, 0, 0])
    if scenario == 'flat':
        g = one.copy()
    else:
        phi = 1.0
        g = np.array([np.cos(phi), 0, 0, np.sin(phi)])
    out = []
    for beta in betas:
        Uc = np.zeros((nrep, J, 4)); Uc[..., 0] = 1.0
        for sw in range(nsweep):
            for i in range(J):
                # external staples: 23 forward staple gives (U_i g^dagger)_0 -> A contribution g^dagger;
                # the other three 2k-plane staples (23 backward, 24 forward/backward) are identity.
                A = np.zeros((nrep, 4)); A += qconj(g) + 3 * one
                # 12-plane plaquettes shared with neighbouring private edges (other links identity)
                A += qconj(Uc[:, i - 1]) if i > 0 else one
                A += qconj(Uc[:, i + 1]) if i < J - 1 else one
                Uc[:, i] = heat_from_A(A, beta)
        # H_i = U_i R_i with R_i = g^dagger (stems are identity)
        Hs = [qmul(Uc[:, i], qconj(g)[None, :]) for i in range(J)]
        B = Bz_from_H(Hs)
        out.append((beta, [(B <= b2 / beta).mean() for b2 in b2s], np.median(B) * beta))
    print(f"   scenario={scenario:8s} J={J}: columns b^2 = {b2s}")
    for beta, probs, med in out:
        print(f"      beta={beta:8.1f}  P(B<=b^2/beta|ext) = " + " ".join(f"{p:.3e}" for p in probs) + f"   median(B)*beta={med:.3f}")


if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "all"
    self_test()
    if what in ("chain", "all"):
        print("\n== S5: conditional private-edge chain, adversarial frozen exterior ==")
        for J in (3, 9):
            for sc in ('flat', 'aligned'):
                chain_probe(J, (4, 16, 64, 256, 1024, 4096), sc)
    if what in ("ret", "all"):
        probe_return_inequality(J=1)
        probe_return_inequality(J=2)
    if what in ("lat", "all"):
        probe_lattice()

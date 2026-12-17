#!/usr/bin/env python3
"""Track M7: numerical evidence on the centre "star" of the 4D SU(n) Wilson action.

numpy only, single thread.  Usage:
    OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 m7_star_lattice.py N [L]

Periodic L^4 lattice (default L=3), S(U) = sum_p (1 - Re Tr U_p / n), one plaquette per site and
unordered plane.  Tangent vectors are fields of traceless anti-Hermitian matrices with the metric
<X,Y> = -Re Tr(XY)/n per link (the metric of lsi-claim.md section 1).

Checks (EVIDENCE ONLY, not proofs):
  1. star = all links I except one link = e^{2 pi i/n} I : action, gradient norm.
  2. lowest Hessian eigenvalues at the star (matrix-free Lanczos): >= 0 iff a local minimum to
     second order.
  3. gradient flow from random perturbations of the star: returns to the star action or escapes.
  4. single-link saddle  V = diag(e^{i b},...,e^{i b}, e^{i(pi-b)}), b = pi/(n-2):
     action 6(1-(n-2)cos(b)/n), gradient norm, number of negative Hessian eigenvalues.
  5. gradient flow from the saddle displaced along +/- its negative mode: end points.
  6. (optional, flag NEB=1) nudged elastic band star -> vacuum from a randomly perturbed initial
     path: estimate of the mountain-pass height.
"""
import math
import os
import sys
import numpy as np

n = int(sys.argv[1]) if len(sys.argv) > 1 else 5
L = int(sys.argv[2]) if len(sys.argv) > 2 else 3
DO_NEB = os.environ.get("NEB", "0") == "1"
rng = np.random.default_rng(1000 + n)
pi = math.pi
I = np.eye(n, dtype=complex)


def dag(M):
    return np.conj(np.swapaxes(M, -1, -2))


def shift(M, mu, s=1):
    """field value at x + s*mu, stored at x"""
    return np.roll(M, -s, axis=mu)


def identity_config():
    U = np.zeros((L, L, L, L, 4, n, n), dtype=complex)
    U[..., :, :, :] = I
    return U


def action(U):
    S = 0.0
    for mu in range(4):
        for nu in range(mu + 1, 4):
            P = U[..., mu, :, :] @ shift(U[..., nu, :, :], mu) @ dag(shift(U[..., mu, :, :], nu)) @ dag(U[..., nu, :, :])
            S += np.sum(1.0 - np.einsum('...ii->...', P).real / n)
    return float(S)


def staple_sum(U):
    A = np.zeros_like(U)
    for mu in range(4):
        acc = 0
        for nu in range(4):
            if nu == mu:
                continue
            Unu = U[..., nu, :, :]
            Umu = U[..., mu, :, :]
            up = shift(Unu, mu) @ dag(shift(Umu, nu)) @ dag(Unu)
            dn = dag(shift(shift(Unu, mu), nu, -1)) @ dag(shift(Umu, nu, -1)) @ shift(Unu, nu, -1)
            acc = acc + up + dn
        A[..., mu, :, :] = acc
    return A


def proj_su(M):
    X = 0.5 * (M - dag(M))
    tr = np.einsum('...ii->...', X) / n
    return X - tr[..., None, None] * I


def grad(U):
    """Riemannian gradient in left trivialisation: d/de S(exp(eX)U) = <X, grad>."""
    return proj_su(U @ staple_sum(U))


def inner(X, Y):
    return float(np.sum(np.conj(X) * Y).real / n)


def expm_ah(X):
    """exp of anti-Hermitian matrices via eigh of -iX."""
    w, V = np.linalg.eigh(-1j * X)
    return (V * np.exp(1j * w)[..., None, :]) @ dag(V)


def retract(U, X):
    return expm_ah(X) @ U


def random_tangent(scale=1.0):
    M = rng.normal(size=(L, L, L, L, 4, n, n)) + 1j * rng.normal(size=(L, L, L, L, 4, n, n))
    return scale * proj_su(M)


def hess_vec(U, X, eps=1e-3):
    return (grad(retract(U, eps * X)) - grad(retract(U, -eps * X))) / (2 * eps)


def lanczos_lowest(U, k=80, seed_vec=None, deflate=None):
    """Lanczos with full reorthogonalisation; returns Ritz values (ascending) and lowest Ritz vector.
    If deflate is a unit tangent vector, the operator is restricted to its orthogonal complement.
    The Hessian is a central finite difference of the gradient with eps=1e-3, so Ritz values are
    only meaningful to about 1e-5 (truncation error); see m7_diag.py."""
    v = random_tangent() if seed_vec is None else seed_vec
    if deflate is not None:
        v = v - inner(deflate, v) * deflate
    v = v / math.sqrt(inner(v, v))
    Vs = [v]
    alphas, betas = [], []
    for j in range(k):
        w = hess_vec(U, Vs[-1])
        if deflate is not None:
            w = w - inner(deflate, w) * deflate
        a = inner(Vs[-1], w)
        alphas.append(a)
        w = w - a * Vs[-1]
        if j > 0:
            w = w - betas[-1] * Vs[-2]
        for q in Vs:                      # full reorthogonalisation
            w = w - inner(q, w) * q
        b = math.sqrt(max(inner(w, w), 0.0))
        if b < 1e-10:
            break
        betas.append(b)
        Vs.append(w / b)
    m = len(alphas)
    T = np.diag(alphas) + np.diag(betas[:m - 1], 1) + np.diag(betas[:m - 1], -1)
    ev, evec = np.linalg.eigh(T)
    low = sum(evec[i, 0] * Vs[i] for i in range(m))
    return ev, low


def flow(U, steps=4000, dt=0.05, tol=1e-10, verbose=False):
    """plain gradient descent with fixed step (Hessian norm is O(1) in this metric)."""
    S = action(U)
    for it in range(steps):
        G = grad(U)
        g2 = inner(G, G)
        if g2 < tol:
            break
        U = retract(U, -dt * G)
        if verbose and it % 500 == 0:
            print("    it", it, "S", action(U), "|grad|^2", g2)
    return U, action(U), g2


def star_config():
    U = identity_config()
    U[0, 0, 0, 0, 0] = np.exp(2j * pi / n) * I
    return U


def saddle_config():
    b = pi / (n - 2)
    ang = np.array([b] * (n - 1) + [pi - b])
    U = identity_config()
    U[0, 0, 0, 0, 0] = np.diag(np.exp(1j * ang))
    return U


def main():
    print(f"=== SU({n}) on periodic {L}^4, {4 * L ** 4} links, {4 * L ** 4 * (n * n - 1)} real dof ===")
    a = 2 * pi / n
    A_exact = 6 * (1 - math.cos(a))
    U = star_config()
    S0 = action(U)
    G = grad(U)
    print(f"[1] star action {S0:.12f}   exact 6(1-cos(2pi/n)) = {A_exact:.12f}   |grad|^2 = {inner(G, G):.3e}")
    ev, low = lanczos_lowest(U, k=100)
    print(f"[2] lowest Ritz values of Hessian at star: {np.array2string(ev[:4], precision=8)}"
          f"   (cos(2pi/n) = {math.cos(a):+.6f}; PSD expected iff > 0)")
    if n >= 3:
        # one-plaquette quadratic stiffness predicted: cos(2pi/n) on the six star faces
        X = np.zeros_like(U)
        H = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
        X[0, 0, 0, 0, 0] = proj_su(H)
        X = X / math.sqrt(inner(X, X))
        q = inner(X, hess_vec(U, X))
        print(f"    single-link Rayleigh quotient at star: {q:.6f}   predicted 6*cos(2pi/n) = {6 * math.cos(a):.6f}")
    # 3. perturb and flow
    for scale in (0.02, 0.05, 0.1, 0.2, 0.4):
        Up = retract(U, random_tangent(scale))
        Sp = action(Up)
        Uf, Sf, g2 = flow(Up, steps=6000)
        tag = "RETURNS to star" if abs(Sf - A_exact) < 1e-4 else ("-> vacuum" if Sf < 1e-4 else "other")
        print(f"[3] perturbation scale {scale:4.2f}: S_start = {Sp:9.5f} (excess {Sp - A_exact:+.5f}),"
              f" after flow S = {Sf:.9f}  |grad|^2 = {g2:.1e}  {tag}")
    if n < 5:
        return
    # 4. saddle
    b = pi / (n - 2)
    S_sad_exact = 6 * (1 - (n - 2) * math.cos(b) / n)
    m_n = n * math.cos(a) - (n - 2) * math.cos(b)
    Us = saddle_config()
    Ss = action(Us)
    Gs = grad(Us)
    print(f"[4] saddle action {Ss:.12f}   exact {S_sad_exact:.12f}   barrier above star {Ss - A_exact:.9f}"
          f"   6 m_n/n = {6 * m_n / n:.9f}   |grad|^2 = {inner(Gs, Gs):.3e}")
    ev, low = lanczos_lowest(Us, k=120)
    nneg = int(np.sum(ev < -1e-4))
    print(f"    lowest Ritz values of Hessian at saddle: {np.array2string(ev[:5], precision=6)}"
          f"   -> {nneg} negative eigenvalue(s) found")
    # second Lanczos run on the orthogonal complement of the negative mode (deflation), to look for
    # a second negative direction
    low = low / math.sqrt(inner(low, low))
    ev2, _ = lanczos_lowest(Us, k=120, deflate=low)
    print(f"    deflated run (operator restricted to the complement of the negative mode): lowest Ritz"
          f" values {np.array2string(ev2[:4], precision=8)}  -> second negative direction: "
          f"{'YES' if ev2[0] < -1e-4 else 'none found (threshold 1e-4)'}")
    w_e0 = inner(low[0, 0, 0, 0, 0], low[0, 0, 0, 0, 0])
    print(f"    weight of the negative mode on the star link itself: {w_e0:.4f}")
    # 5. flow from both sides of the saddle
    low = low / math.sqrt(inner(low, low))
    for sgn in (+1, -1):
        Ud = retract(Us, sgn * 0.05 * low)
        Uf, Sf, g2 = flow(Ud, steps=20000, dt=0.05)
        tag = "star" if abs(Sf - A_exact) < 1e-5 else ("vacuum" if Sf < 1e-5 else "other")
        print(f"[5] flow from saddle {sgn:+d}*0.05*negative mode: S_start = {action(Ud):.9f}, S_end = {Sf:.9f}"
              f"  |grad|^2 = {g2:.1e} -> {tag}")
    if not DO_NEB:
        return
    # 6. NEB between star and vacuum, initial path = single-link geodesic, randomly perturbed
    nim = 17
    ts = np.linspace(1.0, 0.0, nim)
    path = []
    for t in ts:
        ang = np.array([2 * pi * t / n] * (n - 1) + [-2 * pi * t * (n - 1) / n])
        Ui = identity_config()
        Ui[0, 0, 0, 0, 0] = np.diag(np.exp(1j * ang))
        path.append(Ui)
    S_init = [action(Ui) for Ui in path]
    print(f"[6] NEB: initial straight single-link path max action {max(S_init):.9f} (excess {max(S_init) - A_exact:.9f})")
    for i in range(1, nim - 1):
        path[i] = retract(path[i], random_tangent(0.03))
    S_pert = [action(Ui) for Ui in path]
    print(f"    after random perturbation of interior images: max action {max(S_pert):.6f}")

    def log_diff(Ua, Ub):
        """approximate tangent at Ua pointing to Ub: proj_su(Ub Ua^dagger)"""
        return proj_su(Ub @ dag(Ua))

    kspring, dt = 1.0, 0.05
    for it in range(3000):
        Sv = [action(Ui) for Ui in path]
        new = [path[0]]
        for i in range(1, nim - 1):
            tp = log_diff(path[i], path[i + 1])
            tm = -log_diff(path[i], path[i - 1])
            # energy-weighted upwind tangent
            if Sv[i + 1] > Sv[i] > Sv[i - 1]:
                tau = tp
            elif Sv[i + 1] < Sv[i] < Sv[i - 1]:
                tau = tm
            else:
                tau = tp + tm
            nt = math.sqrt(inner(tau, tau)) + 1e-300
            tau = tau / nt
            G = grad(path[i])
            Gperp = G - inner(G, tau) * tau
            fs = kspring * (math.sqrt(inner(tp, tp)) - math.sqrt(inner(tm, tm))) * tau
            imax = int(np.argmax(Sv[1:-1])) + 1
            if it > 500 and i == imax:        # climbing image
                step = -(G - 2 * inner(G, tau) * tau)
            else:
                step = -Gperp + fs
            new.append(retract(path[i], dt * step))
        new.append(path[-1])
        path = new
        if it % 500 == 0 or it == 2999:
            Sv = [action(Ui) for Ui in path]
            print(f"    NEB it {it:5d}: max action {max(Sv):.9f}  excess over star {max(Sv) - A_exact:.9f}"
                  f"   (6 m_n/n = {6 * m_n / n:.9f})")
    Sv = [action(Ui) for Ui in path]
    print("    final image actions:", np.array2string(np.array(Sv), precision=5))


if __name__ == "__main__":
    main()

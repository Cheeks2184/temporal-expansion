#!/usr/bin/env python3
"""Track M1a: free massive real scalar controls for ledger D, U, C (numpy only).

  A. vacuum -> two-particle amplitude of the canonical normal-ordered stress
     tensor:  A_ab(k1,k2) = -(k1_a k2_b + k2_a k1_b) + eta_ab (k1.k2 + M^2).
     Checks: conservation, A_00 = M^2 - w1 w2 - k1.k2, zero at opposite
     momenta, value -2|k|^2 at equal momenta (threshold 2M is reached),
     decomposition A = -(1/2) Pi(P) + (1/2) q q with q = k1-k2.
  B. tensor spectral decomposition (eq. (1) of ym/proofs/stress-power.md):
     the two-body phase-space average of A_ab A_cd at arbitrary total
     momentum equals
        Pi_ab Pi_cd a' + [ (Pi_ac Pi_bd + Pi_ad Pi_bc)/2 - Pi_ab Pi_cd /3 ] b'
     with  a' = (3-w)^2/36,  b' = w^2/30,  w = 1 - 4M^2/s   (my hand result).
     All 100 index combinations are compared at boosted P.
  C. hypothesis (8) of ym/proofs/stress.md in 1+1 dimensions on the
     one-particle component:
        <k'| [T00(f x c), phi(g)] |0>  =  w' <k'| phi(g) |0>
     including the pair-creation term <k'| phi(g) T00(f x c) |0>.
     Also a control with phi(g) placed outside the plateau of c (must fail).
  D. harmonic-measure constants used in ym/reviews/stress-flat.md section 3.

Run:  OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 free_scalar_numpy.py
"""
import numpy as np

rng = np.random.default_rng(1217)
eta = np.diag([1.0, -1.0, -1.0, -1.0])


def onshell(kv, M):
    return np.concatenate([[np.sqrt(M * M + kv @ kv)], kv])


def lower(p):
    return eta @ p


def mdot(p, q):
    return p @ eta @ q


def amp(k1, k2, M):
    """lower-index amplitude <k1 k2| T_ab(0) |0> for T = d_a phi d_b phi - eta_ab L (normal ordered)."""
    l1, l2 = lower(k1), lower(k2)
    return -(np.outer(l1, l2) + np.outer(l2, l1)) + eta * (mdot(k1, k2) + M * M)


def Pi(p):
    lp = lower(p)
    return np.outer(lp, lp) - mdot(p, p) * eta


def part_A():
    print("A. two-particle amplitude of the canonical stress tensor")
    M = 1.3
    worst_cons = worst_00 = worst_dec = 0.0
    for _ in range(2000):
        k1 = onshell(rng.normal(size=3) * 2, M)
        k2 = onshell(rng.normal(size=3) * 2, M)
        A = amp(k1, k2, M)
        P, q = k1 + k2, k1 - k2
        # conservation: P^a A_ab = 0 (upper P contracted with lower index)
        worst_cons = max(worst_cons, np.max(np.abs(P @ A)))
        worst_00 = max(worst_00, abs(A[0, 0] - (M * M - k1[0] * k2[0] - k1[1:] @ k2[1:])))
        dec = -0.5 * Pi(P) + 0.5 * np.outer(lower(q), lower(q))
        worst_dec = max(worst_dec, np.max(np.abs(A - dec)))
    print(f"   max |P^a A_ab|                      = {worst_cons:.2e}")
    print(f"   max |A_00 - (M^2 - w1 w2 - k1.k2)|  = {worst_00:.2e}")
    print(f"   max |A - (-Pi/2 + q q/2)|           = {worst_dec:.2e}")
    kv = np.array([0.37, -0.2, 0.5])
    k1, k2 = onshell(kv, M), onshell(-kv, M)
    print(f"   opposite momenta: A_00 = {amp(k1, k2, M)[0, 0]:+.3e}   (claim 0: total energy annihilates the vacuum)")
    for scale in [1.0, 0.1, 0.01]:
        kk = kv * scale
        k1 = onshell(kk, M)
        A00 = amp(k1, k1, M)[0, 0]
        s = mdot(2 * k1, 2 * k1)
        print(f"   equal momenta |k|={np.linalg.norm(kk):.4f}: A_00 = {A00:+.6e}, -2|k|^2 = {-2 * kk @ kk:+.6e}, pair mass^2 = {s:.6f} (4M^2 = {4 * M * M:.6f})")


def boost_z(rap):
    ch, sh = np.cosh(rap), np.sinh(rap)
    L = np.eye(4)
    L[0, 0] = L[3, 3] = ch
    L[0, 3] = L[3, 0] = sh
    return L


def part_B():
    print("B. spin-0 / spin-2 decomposition of the stress spectral matrix (free scalar pair states)")
    M = 0.7
    # Gauss-Legendre in cos(theta), uniform in phi
    xs, ws = np.polynomial.legendre.leggauss(24)
    phis = (np.arange(48) + 0.5) * 2 * np.pi / 48
    worst = 0.0
    for s, rap, rot in [(4 * M * M * 1.0001, 0.0, 0), (2.5, 0.0, 0), (2.5, 0.9, 1), (9.0, 1.7, 2), (40.0, 0.3, 3)]:
        w = 1 - 4 * M * M / s
        qmag = 0.5 * np.sqrt(s - 4 * M * M)
        L = boost_z(rap)
        # also rotate the boost direction so no index is special
        th = 0.4 * rot
        Rm = np.eye(4)
        Rm[1, 1] = Rm[3, 3] = np.cos(th)
        Rm[1, 3] = np.sin(th)
        Rm[3, 1] = -np.sin(th)
        L = Rm @ L
        avg = np.zeros((4, 4, 4, 4))
        for x, wx in zip(xs, ws):
            st = np.sqrt(1 - x * x)
            for ph in phis:
                n = np.array([st * np.cos(ph), st * np.sin(ph), x])
                k1 = L @ onshell(qmag * n, M)
                k2 = L @ onshell(-qmag * n, M)
                A = amp(k1, k2, M)
                avg += wx * np.einsum('ab,cd->abcd', A, A)
        avg /= 2.0 * len(phis)
        P = L @ np.array([np.sqrt(s), 0, 0, 0])
        Pp = Pi(P)
        ap, bp = (3 - w) ** 2 / 36.0, w * w / 30.0
        pred = ap * np.einsum('ab,cd->abcd', Pp, Pp) + bp * (
            0.5 * (np.einsum('ac,bd->abcd', Pp, Pp) + np.einsum('ad,bc->abcd', Pp, Pp))
            - np.einsum('ab,cd->abcd', Pp, Pp) / 3.0)
        err = np.max(np.abs(avg - pred)) / max(1e-300, np.max(np.abs(pred)))
        worst = max(worst, err)
        # the three combinations used by the project
        k = P[1:]
        k2n = k @ k
        m0000 = avg[0, 0, 0, 0]
        print(f"   s={s:8.4f} rapidity={rap:3.1f}: max rel. deviation over all 256 components = {err:.2e};"
              f"  M_0000/(|k|^4 (a'+2b'/3)) = {m0000 / (k2n ** 2 * (ap + 2 * bp / 3)) if k2n > 0 else float('nan'):.12f}")
        if rap == 0.0:
            print(f"        rest frame: M_1212/(s^2 b'/2) = {avg[1, 2, 1, 2] / (s * s * bp / 2):.12f}"
                  f"   (zero-momentum shear sees only the spin-two coefficient)")
        # curl of the time row: D_12 ~ k_1 T_02 - k_2 T_01 ; its norm must be (1/2) s |k|^2 (k1^2+k2^2) b'
        lp = lower(P)
        curl = (lp[1] * lp[1] * avg[0, 2, 0, 2] - lp[1] * lp[2] * avg[0, 2, 0, 1]
                - lp[2] * lp[1] * avg[0, 1, 0, 2] + lp[2] * lp[2] * avg[0, 1, 0, 1])
        predc = 0.5 * s * k2n * (lp[1] ** 2 + lp[2] ** 2) * bp
        if predc > 0:
            print(f"        curl of time row: <D_12 D_12>/(s|k|^2(k1^2+k2^2) b'/2) = {curl / predc:.12f}")
    print(f"   worst relative deviation: {worst:.2e}")
    print("   => alpha(ds) ~ sqrt(w)(3-w)^2/36 ds, beta(ds) ~ sqrt(w) w^2/30 ds, both with lower edge s = 4M^2")


def part_C():
    print("C. hypothesis (8) on the one-particle component, 1+1 dimensions, M=1")
    M = 1.0
    sg, sf = 0.35, 0.35       # widths of g (space-time Gaussian) and of f (time Gaussian, integral one)
    wid = 0.5                 # edge width of the plateau cutoff c
    k = np.linspace(-40, 40, 800001)
    dk = k[1] - k[0]
    om = np.sqrt(M * M + k * k)

    def run(L, x0, t0=0.0):
        Gp = 2 * np.pi * sg ** 2 * np.exp(-sg ** 2 * (om ** 2 + k ** 2) / 2) * np.exp(-1j * k * x0)
        Gm = np.conj(Gp)

        def F(nu):
            return np.exp(-sf ** 2 * nu ** 2 / 2) * np.exp(1j * nu * t0)

        def C(q):
            q = np.where(np.abs(q) < 1e-12, 1e-12, q)
            return 2 * np.sin(q * L) / q * np.exp(-q * q * wid * wid / 4)

        out = []
        for kp in [0.0, 0.6, -1.7]:
            op = np.sqrt(M * M + kp * kp)
            t1 = np.sum(Gp * (op * om + kp * k + M * M) * F(op - om) * C(kp - k) / (2 * np.pi * 2 * om)) * dk
            t2 = np.sum(Gm * (M * M - op * om - kp * k) * F(op + om) * C(kp + k) / (2 * np.pi * 2 * om)) * dk
            Gp_kp = 2 * np.pi * sg ** 2 * np.exp(-sg ** 2 * (op ** 2 + kp ** 2) / 2) * np.exp(-1j * kp * x0)
            target = op * Gp_kp
            out.append((kp, abs(t1 - t2 - target) / abs(target), abs(t1 - target) / abs(target), abs(t2) / abs(target)))
        return out

    print("   columns: k', |T1 - T2 - w'G|/|w'G|, |T1 - w'G|/|w'G|, |T2|/|w'G|   (T1 = <k'|T phi|0>, T2 = <k'|phi T|0>)")
    for L in [1.0, 2.0, 3.0, 5.0]:
        for row in run(L, 0.0):
            print(f"   plateau half-width L={L:3.1f}, g at x0=0   : k'={row[0]:+.1f}  {row[1]:.3e}  {row[2]:.3e}  {row[3]:.3e}")
    for row in run(5.0, 0.0, t0=1.5):
        print(f"   L=5.0, f shifted to t0=1.5      : k'={row[0]:+.1f}  {row[1]:.3e}  {row[2]:.3e}  {row[3]:.3e}")
    for row in run(3.0, 3.0):
        print(f"   control L=3.0, g at the edge x0=3: k'={row[0]:+.1f}  {row[1]:.3e}  {row[2]:.3e}  {row[3]:.3e}   (identity must fail)")
    for row in run(3.0, 7.0):
        print(f"   control L=3.0, g outside   x0=7 : k'={row[0]:+.1f}  {row[1]:.3e}  {row[2]:.3e}  {row[3]:.3e}   (commutator ~ 0, so ratio ~ 1)")


def part_D():
    print("D. harmonic measures of stress-flat.md section 3 (seen from i in the upper half-plane)")
    wI = (np.arctan(1) - np.arctan(-1)) / np.pi
    wJ = (np.arctan(10) - np.arctan(5)) / np.pi
    delta = min(wI ** 2, wJ ** 2)
    print(f"   omega([-1,1]) = {wI:.6f}, omega([5,10]) = {wJ:.6f}, delta = {delta:.3e}, sigma = delta/4 = {delta / 4:.3e}")


if __name__ == "__main__":
    part_A()
    part_B()
    part_C()
    part_D()

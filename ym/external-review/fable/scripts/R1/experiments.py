#!/usr/bin/env python3
"""R1 counterexample hunts for wilson-filling.md (2),(3) and wilson-moments.md (1).

SU(2), fundamental representation, box B_n with fixed tangential boundary links.
None of the reviewed inequalities carries an explicit constant, so these runs can
only (a) exhibit a scaling that contradicts the claimed one, or (b) agree (weak
evidence).  Sub-commands:

  minim  n seed          annealed + cooled (local) minimiser for i.i.d. Haar boundary:
                         E(B_r) profile, M(0), max of M over the inner half
  flux   n f seed        boundary of the constant abelian field with plaquette
                         angle f in the 12-plane; compare the constant field with
                         the annealed/cooled filling
  vortex n seed          thin centre-vortex loop on the boundary (a closed loop of
                         -1 plaquettes); cooled filling
  therm  n beta kind seed sweeps
                         heat bath at inverse coupling beta, boundary kind in
                         {id, haar}: moments ||M(0)||_p and the ratio to sqrt(p/beta)
"""
import sys
import time
import numpy as np
from su2 import qexp
from su2_box import Box


def profile(b):
    s = b.s_fields()
    n = b.n
    prof = [b.energy(r, s) for r in range(1, n + 1)]
    Mf = b.M_field(s)
    lo, hi = n - n // 2, n + n // 2
    inner = Mf[lo:hi + 1, lo:hi + 1, lo:hi + 1, lo:hi + 1]
    return prof, b.M(s=s), float(inner.max())


def anneal_and_cool(b, betas, sweeps_each, max_cool):
    for beta in betas:
        for _ in range(sweeps_each):
            b.heatbath_sweep(beta)
    return b.cool(max_sweeps=max_cool, tol=1e-10)


def cmd_minim(n, seed):
    rng = np.random.default_rng(1000 * n + seed)
    b = Box(n, rng)
    b.set_all_haar()
    e_start = b.energy()
    t0 = time.time()
    its, e = anneal_and_cool(b, [1, 2, 4, 8, 16, 32, 64, 128], 6, {2: 4000, 3: 4000, 4: 3000, 5: 2000, 6: 1500}.get(n, 1500))
    # residual decrease rate as a convergence diagnostic
    e1 = b.energy()
    for _ in range(10):
        b.cool_sweep()
    e2 = b.energy()
    prof, M0, Minner = profile(b)
    print(f"minim n={n} seed={seed}: E_haar_start={e_start:.1f} E_min={e2:.6f} cool_sweeps={its} "
          f"last10_drop={e1 - e2:.2e} time={time.time() - t0:.0f}s")
    print("   E(B_r), r=1..n: " + " ".join(f"{x:.5f}" for x in prof))
    print(f"   M(0)={M0:.5f}  n^2*M(0)={n * n * M0:.4f}  max M over B_(n//2)={Minner:.5f}  "
          f"E(B_(n//2))={prof[max(n // 2, 1) - 1]:.5f}")


def constant_flux(b, f):
    """U_2(x) = exp(i f x_1 sigma_3), other links identity: U_12 = exp(i f sigma_3), s = 1-cos f."""
    N = b.N
    b.U[...] = 0.0
    b.U[..., 0] = 1.0
    x1 = b.idx[0].astype(float)
    ang = np.zeros((N,) * 4 + (3,))
    ang[..., 2] = f * x1
    b.U[1] = qexp(ang)
    b._clean()


def cmd_flux(n, f, seed):
    rng = np.random.default_rng(7000 + 100 * n + seed)
    b = Box(n, rng)
    constant_flux(b, f)
    e_const = b.energy()
    prof_c, M0_c, _ = profile(b)
    # (i) cool from the constant field with a small random kick on the free links
    kick = 0.05 * rng.normal(size=b.U.shape[:-1] + (3,))
    from su2 import qmul
    Ukick = qmul(qexp(kick), b.U)
    b.U[b.free] = Ukick[b.free]
    its1, e1 = b.cool(max_sweeps=(2000 if n <= 4 else 1200), tol=1e-10)
    prof1, M01, Min1 = profile(b)
    # (ii) anneal from a hot start with the same boundary
    b.set_free_haar()
    its2, e2 = anneal_and_cool(b, [1, 2, 4, 8, 16, 32, 64, 128], 6, (2000 if n <= 4 else 1200))
    prof2, M02, Min2 = profile(b)
    side = 2 * n
    print(f"flux n={n} f={f:.4f} (total 12-flux f*side^2={f * side * side:.2f} rad, in units of 2pi: "
          f"{f * side * side / (2 * np.pi):.2f}) seed={seed}")
    print(f"   constant field : E={e_const:.5f} E(B_(n//2))={prof_c[max(n // 2, 1) - 1]:.5f} M(0)={M0_c:.5f}")
    print(f"   kicked + cooled: E={e1:.5f} ({its1} sweeps) E(B_(n//2))={prof1[max(n // 2, 1) - 1]:.5f} "
          f"M(0)={M01:.5f} maxM_inner={Min1:.5f}")
    print(f"   annealed+cooled: E={e2:.5f} ({its2} sweeps) E(B_(n//2))={prof2[max(n // 2, 1) - 1]:.5f} "
          f"M(0)={M02:.5f} maxM_inner={Min2:.5f}")
    print("   E(B_r) annealed: " + " ".join(f"{x:.4f}" for x in prof2))


def cmd_vortex(n, seed):
    rng = np.random.default_rng(9000 + 100 * n + seed)
    b = Box(n, rng)
    N = b.N
    c = n
    # flip the direction-0 links at x_0 = c, x_1 >= c : a thin vortex sheet at (x_0,x_1)=(c,c-1)
    flip = (b.idx[0] == c) & (b.idx[1] >= c)
    b.U[0][flip] *= -1.0
    b._clean()
    s = b.s_fields()
    nb = sum(int(np.sum((v > 1.5) & b.pl_exists[k])) for k, v in s.items())
    e_thin = b.energy(s=s)
    # the boundary now carries a closed loop of -1 plaquettes; relax the interior
    kick = 0.05 * rng.normal(size=b.U.shape[:-1] + (3,))
    from su2 import qmul
    Ukick = qmul(qexp(kick), b.U)
    b.U[b.free] = Ukick[b.free]
    its, e = b.cool(max_sweeps=(3000 if n <= 4 else 1500), tol=1e-10)
    prof, M0, Minner = profile(b)
    s = b.s_fields()
    # count the -1 plaquettes that remain (all should be on the boundary)
    bd = 0
    for (mu, nu), v in s.items():
        on_bd = np.zeros((N,) * 4, dtype=bool)
        for a in range(4):
            if a not in (mu, nu):
                on_bd |= (b.idx[a] == 0) | (b.idx[a] == N - 1)
        bd += int(np.sum((v > 1.5) & on_bd & b.pl_exists[(mu, nu)]))
    print(f"vortex n={n} seed={seed}: thin sheet has {nb} plaquettes = -1, E_thin={e_thin:.1f}; "
          f"after cooling ({its} sweeps) E={e:.4f}, boundary -1 plaquettes={bd}")
    print("   E(B_r), r=1..n: " + " ".join(f"{x:.5f}" for x in prof))
    print(f"   M(0)={M0:.5f}  n^2*M(0)={n * n * M0:.4f}  max M over B_(n//2)={Minner:.5f}")


def cmd_therm(n, beta, kind, seed, sweeps):
    rng = np.random.default_rng(31000 + 100 * n + seed)
    b = Box(n, rng)
    if kind == "haar":
        b.set_all_haar()
        # start from an annealed state so that thermalisation at large beta is not from a hot start
        for bb in [1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024]:
            if bb >= beta:
                break
            for _ in range(6):
                b.heatbath_sweep(bb)
    therm = max(200, sweeps // 5)
    for _ in range(therm):
        b.heatbath_sweep(beta)
    Ms, Es = [], []
    for _ in range(sweeps):
        b.heatbath_sweep(beta)
        s = b.s_fields()
        Ms.append(b.M(s=s))
        Es.append(b.energy(s=s))
    Ms = np.array(Ms)
    Es = np.array(Es)
    out = f"therm n={n} beta={beta:g} boundary={kind} seed={seed} sweeps={sweeps}: <E>={Es.mean():.3f} "
    out += f"<M(0)>={Ms.mean():.4f} | p: ||M||_p , ||M||_p/sqrt(p/beta):"
    for p in (2, 4, 8, 16, 32):
        norm = (np.mean(Ms ** p)) ** (1.0 / p)
        out += f"  p={p}: {norm:.4f}, {norm / np.sqrt(p / beta):.3f};"
    print(out)


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "minim":
        cmd_minim(int(sys.argv[2]), int(sys.argv[3]))
    elif cmd == "flux":
        cmd_flux(int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]))
    elif cmd == "vortex":
        cmd_vortex(int(sys.argv[2]), int(sys.argv[3]))
    elif cmd == "therm":
        cmd_therm(int(sys.argv[2]), float(sys.argv[3]), sys.argv[4], int(sys.argv[5]), int(sys.argv[6]))
    else:
        raise SystemExit(__doc__)

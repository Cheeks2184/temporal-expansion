#!/usr/bin/env python3
"""M8 control: a non-Gaussian exactly solvable model in which the retained law is
gapped while the full ("physical") theory is nearly gapless.

Fine model: Ising ladder with two legs, time along the ladder.
  slice state (s1, s2) in {+1,-1}^2, weights exp(J (s1 s1' + s2 s2')) between
  consecutive slices and exp(Jp s1 s2) on a slice (Jp < 0: antiferromagnetic rung).
  Symmetric positive transfer matrix T = e^{V/2} K e^{V/2} on C^4.
Retained field: psi_T = sum over the two legs and the B = 3 slices of block T of
  the spins, plus independent noise.  Every bounded function of the retained
  field is a function of leg-exchange-even block sums.

Claims checked exactly:
  (i)   the retained OS space is the leg-exchange-even subspace (dimension 3);
  (ii)  on it the transfer has gap  m = log(lam0/lam_second_even)  ~ 2|Jp|;
  (iii) the exchange-odd vector lies in the complement and has energy
        E_odd = log(lam0/lam_odd) ~ 2 exp(-4J), far below m;
  (iv)  for the odd probe F = s1 - s2 the conditional mean given the whole retained
        field vanishes, so the conditional covariance IS the full correlation and
        decays exactly at E_odd: the analogue of estimate (3) of retained-band.md
        holds with rate g = E_odd and no better.
So "retained gap m" alone does not give a gap; the conclusion min{m, g} of ledger
SG/RB is right and sharp here, with g the conditional-mixing rate.

Run:  OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 ladder_control.py
"""
import itertools
import numpy as np

states = [(1, 1), (1, -1), (-1, 1), (-1, -1)]


def transfer(J, Jp):
    K = np.array([[np.exp(J * (a[0] * b[0] + a[1] * b[1])) for b in states] for a in states])
    V = np.array([Jp * a[0] * a[1] for a in states])
    return np.exp(V / 2)[:, None] * K * np.exp(V / 2)[None, :]


def run(J, Jp, B=3):
    T = transfer(J, Jp)
    lam, U = np.linalg.eigh(T)
    order = np.argsort(-lam)
    lam, U = lam[order], U[:, order]
    T = T / lam[0]
    Om = U[:, 0] * np.sign(U[0, 0])
    swap = np.array([[1, 0, 0, 0], [0, 0, 1, 0], [0, 1, 0, 0], [0, 0, 0, 1]], float)   # leg exchange
    odd = np.array([0, 1, -1, 0]) / np.sqrt(2)
    # eigen-decomposition by exchange parity
    par = [float(U[:, i] @ swap @ U[:, i]) for i in range(4)]
    E = -np.log(lam / lam[0])
    print(f"J={J} Jp={Jp}: transfer eigenvalues/lam0 = {np.round(lam / lam[0], 6)}")
    print(f"   energies            = {np.round(E, 6)}")
    print(f"   exchange parity     = {np.round(par, 3)}")
    assert np.all(lam > 0)

    # retained vectors: products over coarse layers of functions of the block sum.
    # exp(c * blocksum) = product over the B slices of the multiplication operator D_c,
    # so its OS vector at coarse layer 1 (fine times 2,3,4) is  T^2 D_c T D_c T D_c Omega.
    def D(c):
        return np.diag([np.exp(c * (a[0] + a[1])) for a in states])

    def layer(c):          # operator of one coarse layer, time-ordered, followed by nothing
        return D(c) @ T @ D(c) @ T @ D(c)

    cs = [0.0, 0.3, -0.3, 0.8, -0.8, 1.3]
    vecs = []
    for c1 in cs:                                   # one layer
        vecs.append(np.linalg.matrix_power(T, 2) @ layer(c1) @ Om)
    for c1, c2 in itertools.product(cs, cs):        # two consecutive layers
        vecs.append(np.linalg.matrix_power(T, 2) @ layer(c1) @ T @ layer(c2) @ Om)
    for c1, c2, c3 in itertools.product(cs[:4], repeat=3):
        vecs.append(np.linalg.matrix_power(T, 2) @ layer(c1) @ T @ layer(c2) @ T @ layer(c3) @ Om)
    W = np.array(vecs)
    sv = np.linalg.svd(W, compute_uv=False)
    rank = int(np.sum(sv > 1e-10 * sv[0]))
    print(f"   retained vectors generated: {len(vecs)}, rank = {rank}, "
          f"max |<odd, retained>| = {np.max(np.abs(W @ odd)):.2e}")
    even_E = sorted(E[i] for i in range(4) if par[i] > 0)
    odd_E = [E[i] for i in range(4) if par[i] < 0]
    m = even_E[1]
    print(f"   retained transfer gap above the invariant vector  m = {m:.6f}")
    print(f"   energy of the complement (exchange-odd) vector    E_odd = {odd_E[0]:.6f}")
    # odd probe F = s1 - s2 at fine time t >= 1: reflected pairing <F, T^n F>
    F = np.diag([a[0] - a[1] for a in states]).astype(float)
    v = T @ F @ Om
    print("   n    <v,T^n v> (odd probe; equals E Cov(Theta F, tau_n F | retained field))   rate")
    prev = None
    for n in [1, 2, 4, 8, 16, 32]:
        val = float(v @ np.linalg.matrix_power(T, n) @ v)
        rate = '' if prev is None else f"{-np.log(val / prev[1]) / (n - prev[0]):.6f}"
        print(f"   {n:3d}  {val:.6e}   {rate}")
        prev = (n, val)
    print(f"   => min(m, E_odd) = {min(m, odd_E[0]):.6f};  true gap of the full transfer = {E[1]:.6f};  "
          f"m / (true gap) = {m / E[1]:.1f}")
    print()


if __name__ == "__main__":
    run(1.5, -0.5)
    run(2.0, -0.25)
    run(1.0, 0.5)      # ferromagnetic rung: the odd vector is heavier than the retained gap

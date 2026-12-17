#!/usr/bin/env python3
"""M6: order of magnitude of the constants delivered by the proof of
covariant-green.md (matrix-return argument), compared with the measured rate.

Exact integers.  M(n) = number of closed n-step nearest-neighbour walks on Z^4,
    M(2k) = C(2k,k) * sum_j C(k,j)^2 C(2j,j) C(2k-2j,k-j).
Proof choices: J > 2 dim_C(rho) + 2 loops, b0 = 2J + 8, one padded path per loop
(weight 8^-b0 each), gain constant c = 1/(8 J M) in (4) (value used by the
internal audit), a self-return of the sampled walk has probability M/8^b0.

Optimistic upper bound on what the argument certifies, ignoring every further
loss (packing, distinct sites, renewal constants):
   loss per sampled step <= (M/8^b0) * c * B_z,   B_z <= J * kappa / X,
   certified m^2 <= 8 * loss per lattice step = 8^(1-b0) * kappa / (8 b0 X).
kappa = X * E|rho(H)-1|^2 for one plaquette-sized loop; taken = 1 here.
Also prints the lattice tadpole 3 * int d^4k/(2 pi)^4 1/khat^2 that predicts
beta*lambda_1 for a charge-1 U(1) probe (compare m6_u1_4d.py output).
"""
from math import comb
import numpy as np

def M(n):
    k = n // 2
    return comb(2 * k, k) * sum(comb(k, j) ** 2 * comb(2 * j, j) * comb(2 * k - 2 * j, k - j)
                                 for j in range(k + 1))

print("rep (dim_C)            J   b0   M(b0)        P0^b0(0,0)  8^-b0      c=1/(8JM)   certified m^2*X <=   length >= (units sqrt X)")
for name, d in (("U(1) charge 1 (1)", 1), ("SU(2) fund (2)", 2), ("SU(2) adjoint (3)", 3),
                ("SU(3) fund (3)", 3), ("SU(3) adjoint (8)", 8)):
    J = 2 * d + 3
    b0 = 2 * J + 8
    m = M(b0)
    p0 = m / 8 ** b0
    c = 1.0 / (8 * J * m)
    m2 = 8.0 * (p0 * c * J) / b0          # times kappa/X
    print(f"{name:22s} {J:3d} {b0:4d}  {float(m):.3e}  {p0:.3e}  {8.0 ** -b0:.3e}  {c:.3e}  {m2:.3e}           {m2 ** -0.5:.2e}")

# lattice tadpole on a large torus
for N in (32, 48, 64):
    k = 2 * np.pi * np.fft.fftfreq(N)
    s = 4 * np.sin(k / 2) ** 2
    acc = 0.0
    for a in range(N):                       # avoid an N^4 array
        den = s[a] + s[:, None, None] + s[None, :, None] + s[None, None, :]
        if a == 0:
            den[0, 0, 0] = np.inf
        acc += np.sum(1.0 / den)
    I = acc / N ** 4
    print(f"N={N}: int 1/khat^2 = {I:.5f},  3*I = {3 * I:.5f}  (Landau-gauge <A^2> * beta, predicts beta*lambda_1)")

#!/usr/bin/env python3
"""Entries of the lattice Maxwell curvature covariance P = d delta Delta^{-1} (projection onto
exact 2-forms on Z^4), by midpoint quadrature of the Fourier symbol.  Used to predict what
experiment F should see.  For the (12) component the symbol is (|q1|^2+|q2|^2)/|q|^2 with
|q_j|^2 = 2 - 2 cos k_j.
  P[(12,0),(12,0)]      = 1/2
  P[(12,0),(12,e_3)]    stacked neighbour (shift transverse to the plaquette plane)
  P[(12,0),(12,e_1)]    in-plane neighbour
"""
import numpy as np
for N in (24, 32, 48):
    k = (np.arange(N) + 0.5) * 2 * np.pi / N
    q2 = 2 - 2 * np.cos(k)
    Q = q2[:, None, None, None] + q2[None, :, None, None] + q2[None, None, :, None] + q2[None, None, None, :]
    num = q2[:, None, None, None] + q2[None, :, None, None]
    S = num / Q
    diag = S.mean()
    stacked = (S * np.cos(k)[None, None, :, None]).mean()
    inplane = (S * np.cos(k)[:, None, None, None]).mean()
    print(f"N={N}: P_pp={diag:.6f}  stacked={stacked:.6f}  in-plane={inplane:.6f}")

# P[(12,0),(13,0)]: symbol q_2 conj(q_3)/|q|^2 with q_j = exp(i k_j) - 1; its integral is
# int (1-cos k_2)(1-cos k_3)/|q|^2 (two plaquettes at the same base sharing their direction-1 link).
for N in (32, 48):
    k = (np.arange(N) + 0.5) * 2 * np.pi / N
    q2 = 2 - 2 * np.cos(k)
    Q = q2[:, None, None, None] + q2[None, :, None, None] + q2[None, None, :, None] + q2[None, None, None, :]
    c = 1 - np.cos(k)
    val = (c[None, :, None, None] * c[None, None, :, None] / Q).mean()
    print(f"N={N}: P[(12,0),(13,0)]={val:.6f}   times g=3: {3*val:.4f}")

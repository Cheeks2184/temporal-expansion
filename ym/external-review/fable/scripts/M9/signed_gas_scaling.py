#!/usr/bin/env python3
"""M9: in the toy forced gas of signed_gas_toy.py the normalized mixed coefficient k(V) along a
chain of defects does not shrink when ALL activities are scaled down by a common factor.

Geometry: defects at 3, 6, 9, 12 (spacing 3 > LMAX-1, so every forced interval covers exactly
one flag and every admissible family has exactly four intervals); anchors 1 and 14.
Then numerator and denominator of k(V) are homogeneous of the same degree in the activities.
This is why signed-locality needs the stability ratios (2) and the sparsity condition (10):
a small activity norm alone gives no decay along a chain of defects.  Exact rationals."""
from fractions import Fraction as Fr
import signed_gas_toy as T

pos = [3, 6, 9, 12]
val = [Fr(i + 1) for i in range(4)]
full = 0b1111
gap = 0b1001  # only the defects at 3 and 12 retained: no stepping stones between them
print("amp        norm (3)      W_D          k(V), chain 3-6-9-12 retained   k(V), only {3,12} retained")
ks = []
for amp in (Fr(1), Fr(1, 1000), Fr(1, 10 ** 6), Fr(1, 10 ** 12)):
    m = T.Model(amp=amp, q=Fr(1, 2))
    out = []
    for S in (full, gap):
        h = m.H(T.field_of(pos, val, S))
        out.append((h[3] / h[0] - h[1] * h[2] / h[0] ** 2, h[0]))
    ks.append(out[0][0])
    print(f"{float(amp):<10.0e} {m.norm3(1 / 16, 1.0):.3e}     {float(out[0][1]):.3e}    "
          f"{float(out[0][0]): .9e}                {float(out[1][0]): .3e}")
print("chain value exactly independent of amp:", all(k == ks[0] for k in ks))
print("anchors at distance 13; with theta = 1/16 the theorem's sparse bound would be",
      f"theta/2 * exp(-theta*13/2) = {(1 / 32) * 2.718281828 ** (-13 / 32):.4f}")

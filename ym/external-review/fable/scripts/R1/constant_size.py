#!/usr/bin/env python3
"""How large must K (hence C_G >= 2 K^2) be in wilson-moments.md section 2/4 as written?

The hole-filling step gives E(B_u) <= delta + q^k E(B_S) with q = C/(1+C), where C is the
(unknown) constant of wilson-filling (1) (already doubled), 4^k ~ K/16, and E(B_S) <= C0.
The proof needs q^k C0 <= eta/2 and then bounds the quotient by 2K^2 when n < K.
This prints the resulting lower bound on log10 K for a range of hypothetical C, C0, eta.
It is an order-of-magnitude illustration, not a statement about the best constant.
"""
import math
for C in (1, 10, 100, 1000):
    q = C / (1 + C)
    sigma = -math.log(q) / math.log(4)
    for eta in (1e-1, 1e-2, 1e-4):
        for C0 in (1.0, 100.0):
            k = math.log(2 * C0 / eta) / (-math.log(q))
            log10K = math.log10(16) + k * math.log10(4)
            print(f"C={C:5d} sigma={sigma:.5f} eta={eta:g} C0={C0:g}: need log10 K >= {log10K:9.1f}"
                  f"  => C_G >= 2K^2 ~ 10^{2 * log10K + 0.3:.0f}")

#!/usr/bin/env python3
"""Validation of the SU(2) box code used by the R1 experiments, and an independent
numerical test of the exponent h in wilson-moments.md (2).

If Z_Q(b) ~ const * b^{-g h/2} around a non-degenerate gauge-fixed minimum of
action 0 (identity boundary), then  <beta E> = -beta d/dbeta log Z -> g h / 2
as beta -> infinity, with g = 3 and h = 4m(m-1)^3-(m-1)^4, m = 2n.
A wrong count of the gauge directions (e.g. h = number of free links) would be
off by a factor that this test resolves easily.
"""
import sys
import numpy as np
from su2_box import Box, gauge_invariance_selftest

rng = np.random.default_rng(1217)
print("gauge invariance of E under interior gauge transformations: |dE| =",
      f"{gauge_invariance_selftest(rng):.2e}")

# cooling is monotone
b = Box(2, rng)
b.set_all_haar()
es = [b.energy()]
for _ in range(20):
    b.cool_sweep()
    es.append(b.energy())
print("cooling monotone:", all(es[i + 1] <= es[i] + 1e-12 for i in range(len(es) - 1)),
      f"E: {es[0]:.3f} -> {es[-1]:.3f}")

ok = True
for n, beta, therm, meas in [(1, 400.0, 400, 6000), (2, 400.0, 400, 1500), (3, 800.0, 300, 300)]:
    m = 2 * n
    h = 4 * m * (m - 1) ** 3 - (m - 1) ** 4
    nfree = 4 * m * (m - 1) ** 3
    b = Box(n, rng)                       # identity boundary, identity start
    for _ in range(therm):
        b.heatbath_sweep(beta)
    vals = []
    for _ in range(meas):
        b.heatbath_sweep(beta)
        vals.append(beta * b.energy())
    vals = np.array(vals)
    # crude error bar from 10 blocks
    blocks = vals[: (len(vals) // 10) * 10].reshape(10, -1).mean(axis=1)
    mean, err = blocks.mean(), blocks.std(ddof=1) / np.sqrt(10)
    print(f"n={n} (m={m}) beta={beta:g}: <beta E> = {mean:.2f} +- {err:.2f};  "
          f"3h/2 = {1.5 * h:.1f};  3*(free links)/2 = {1.5 * nfree:.1f}")
    ok &= abs(mean - 1.5 * h) < max(5 * err, 0.02 * 1.5 * h)
print("heat bath reproduces the equipartition value g h/2:", ok)
sys.exit(0 if ok else 1)

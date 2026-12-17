#!/usr/bin/env python3
"""R2: convert the measured ratios E|G_U(0,r e)|/G_0(0,r e) (output of `r2_u1.py green`,
Dirichlet box of side 15 inside a periodic 16^4 lattice, U(1), q=1, p=1) into an effective
mass^2 by matching to the free MASSIVE kernel (L_0 + m^2)^{-1} in the same Dirichlet box.
In this box m*r is not large, so the slope of the log-ratio is NOT the mass; matching the
massive free kernel removes that artefact.  Expectation if the covariant kernel has mass
~ c*beta^{-1/2}: m^2*beta roughly constant.
"""
import numpy as np

Ls = 16
mask = np.ones((Ls,) * 4)
for ax in range(4):
    sl = [slice(None)] * 4; sl[ax] = 0
    mask[tuple(sl)] = 0.0
c = Ls // 2
src = (c, c, c, c)


def L0(f, m2):
    f = f * mask
    out = (8.0 + m2) * f
    for mu in range(4):
        out = out - np.roll(f, -1, axis=mu) - np.roll(f, 1, axis=mu)
    return out * mask


def green(m2):
    b = np.zeros((Ls,) * 4); b[src] = 1.0
    x = np.zeros_like(b); r = b.copy(); p = r.copy(); rs = (r * r).sum()
    for it in range(4000):
        Ap = L0(p, m2)
        a = rs / (p * Ap).sum()
        x += a * p; r -= a * Ap
        rn = (r * r).sum()
        if rn < 1e-24:
            break
        p = r + (rn / rs) * p; rs = rn
    return np.array([x[c + k, c, c, c] for k in range(7)])


measured = {  # beta: ratio at r = 0..6, p = 1 (copied from the r2_u1.py green output)
    2.0: [0.9813, 0.9037, 0.7405, 0.5438, 0.3833, 0.2762, 0.2105],
    4.0: [0.9893, 0.9447, 0.8427, 0.7088, 0.5864, 0.4944, 0.4308],
    8.0: [0.9940, 0.9690, 0.9096, 0.8268, 0.7469, 0.6828, 0.6363],
    16.0: [0.9967, 0.9831, 0.9505, 0.9039, 0.8575, 0.8191, 0.7905],
    32.0: [0.9983, 0.9911, 0.9738, 0.9488, 0.9238, 0.9025, 0.8863],
    64.0: [0.9991, 0.9955, 0.9865, 0.9737, 0.9605, 0.9492, 0.9408],
}

g0 = green(0.0)
print("free box kernel r=0..6:", " ".join(f"{v:.5f}" for v in g0))
print("beta   m^2 matched at r=3   r=6    m^2*beta(r=6)   m(r=6)   m*sqrt(beta)   max|model-meas| over r=1..6 at the r=6 match")
for beta, rat in measured.items():
    res = []
    for rr in (3, 6):
        lo, hi = 0.0, 2.0
        for _ in range(40):
            mid = 0.5 * (lo + hi)
            if green(mid)[rr] / g0[rr] > rat[rr]:
                lo = mid
            else:
                hi = mid
        res.append(0.5 * (lo + hi))
    model = green(res[1]) / g0
    err = np.abs(model[1:] - np.array(rat[1:])).max()
    print(f"{beta:5.1f}   {res[0]:.5f}            {res[1]:.5f}  {res[1]*beta:.3f}           {np.sqrt(res[1]):.4f}   {np.sqrt(res[1]*beta):.3f}          {err:.4f}")

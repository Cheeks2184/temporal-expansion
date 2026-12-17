#!/usr/bin/env python3
"""Cross-check su2fast.FastBox against the transparent su2box.Box, then run the
equipartition test T4 (beta*<E> -> 3h/2 with identity boundary) with the fast code."""
import time
import numpy as np
from su2box import Box, dof_count
from su2fast import FastBox


def main():
    rng = np.random.default_rng(7)
    for n in (1, 2, 3):
        fb = FastBox(n, rng)
        fb.set_haar_boundary(rng)
        fb.set_haar_free()
        ref = Box(n, rng)
        ref.U[...] = fb.U
        worst = 0.0
        for mu in range(4):
            full = ref.staple(mu)
            for p in range(2):
                S, act = fb.staple_active(mu, p)
                worst = max(worst, np.abs(S - full[ref.masks[mu][p]]).max())
        dE = abs(fb.action() - ref.action())
        dc = np.abs(fb.central_r2() - ref.central_r2()).max()
        print(f"n={n}: max staple mismatch {worst:.2e}, action mismatch {dE:.2e}, central r^2 mismatch {dc:.2e}")
        assert worst < 1e-12 and dE < 1e-9 and dc < 1e-12
    for n in (1, 2, 3, 4, 5):
        fb = FastBox(n, np.random.default_rng(0))
        fb.set_identity()
        t = time.time()
        for _ in range(10):
            fb.sweep(50.0, n_or=1)
        print(f"timing n={n}: {(time.time()-t)/10*1e3:.1f} ms per sweep (1 HB + 1 OR)")
    # T4 equipartition
    for n, betas, nsw in ((1, (50.0, 400.0, 3200.0), 20000), (2, (200.0, 3200.0), 8000), (3, (3200.0,), 4000)):
        m = 2 * n
        h = dof_count(m)
        for beta in betas:
            fb = FastBox(n, np.random.default_rng(100 + n))
            fb.set_identity()
            vals = []
            for sw in range(nsw):
                fb.sweep(beta, n_or=1)
                if sw >= nsw // 5:
                    vals.append(beta * fb.action())
            vals = np.array(vals)
            blocks = vals[: len(vals) // 20 * 20].reshape(20, -1).mean(axis=1)
            print(f"T4 n={n} beta={beta:8.1f}: beta<E> = {vals.mean():9.4f} +- {blocks.std(ddof=1)/np.sqrt(20):.4f}"
                  f"   3h/2 = {1.5*h:.1f}", flush=True)


if __name__ == "__main__":
    main()

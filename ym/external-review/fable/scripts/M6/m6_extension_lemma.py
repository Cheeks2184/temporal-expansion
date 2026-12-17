#!/usr/bin/env python3
"""M6 check of the deterministic extension estimate (5) of covariant-tail.md, sect. 2.

Claim: for ANY configuration U on Q_{2m} = [-2m,2m]^4 there is W with the same
tangential boundary links, W = identity on the core Q_m, and
     E(W; Q_{2m}) <= C E(U; Q_{2m})        (C geometric),
obtained by pulling U back along  x -> round(z + theta(x)(x - z)),
theta(x) = max(0, |x|_inf/m - 1), for a suitable centre z in Q_{m/2}.

Numerical evidence only, for G = U(1) (link angles add along paths) and
plaquette energy 1 - cos(theta_p).  Reports E(W_z)/E(U) over centres z.

Usage: python3 m6_extension_lemma.py m [nz]
"""
import sys
import itertools
import numpy as np

D = 4

def energy(th, n):
    """sum over all plaquettes with four corners in the cube of side n vertices."""
    e = 0.0
    for mu in range(D):
        for nu in range(mu + 1, D):
            sl = [slice(None)] * D
            a = th[mu]; b = th[nu]
            def sh(arr, ax):           # arr(x + e_ax), dropping the last layer
                s = [slice(None)] * D; s[ax] = slice(1, None); return arr[tuple(s)]
            def cut(arr, ax):
                s = [slice(None)] * D; s[ax] = slice(0, -1); return arr[tuple(s)]
            # theta_mu(x) + theta_nu(x+mu) - theta_mu(x+nu) - theta_nu(x); valid for x_mu,x_nu < n-1
            t = (cut(cut(a, mu), nu) + cut(sh(b, mu), nu)
                 - cut(sh(a, nu), mu) - cut(cut(b, mu), nu))
            # links theta_mu(x) only meaningful for x_mu < n-1 (already cut)
            e += np.sum(1 - np.cos(t))
    return e

def pullback(th, m, z):
    n = 4 * m + 1
    off = 2 * m
    coords = np.indices((n,) * D) - off                    # x
    r = np.max(np.abs(coords), axis=0)
    theta = np.maximum(0.0, r / m - 1.0)
    zz = np.array(z).reshape((D,) + (1,) * D)
    F = zz + theta * (coords - zz)
    Phi = np.floor(F + 0.5).astype(np.int64) + off          # array index of the image
    W = np.zeros_like(th)
    maxlen = 0
    for mu in range(D):
        a = Phi.copy()
        b = np.roll(Phi, -1, axis=mu + 1)                   # Phi(x + e_mu) (wrap is garbage, masked below)
        valid = np.ones((n,) * D, dtype=bool)
        s = [slice(None)] * D; s[mu] = n - 1
        valid[tuple(s)] = False
        acc = np.zeros((n,) * D)
        cur = [a[i].copy() for i in range(D)]
        plen = np.zeros((n,) * D, dtype=np.int64)
        for ax in range(D):
            diff = np.where(valid, b[ax] - cur[ax], 0)
            while np.any(diff != 0):
                pos = diff > 0
                neg = diff < 0
                idx = tuple(np.clip(c, 0, n - 1) for c in cur)
                acc += np.where(pos, th[ax][idx], 0.0)
                cur[ax] = cur[ax] + pos
                diff = diff - pos
                cur[ax] = cur[ax] - neg
                idx = tuple(np.clip(c, 0, n - 1) for c in cur)
                acc -= np.where(neg, th[ax][idx], 0.0)
                diff = diff + neg
                plen += pos.astype(np.int64) + neg.astype(np.int64)
        W[mu] = np.where(valid, acc, 0.0)
        maxlen = max(maxlen, int(plen.max()))
    return W, maxlen

def checks(th, W, m):
    n = 4 * m + 1; off = 2 * m
    coords = np.indices((n,) * D) - off
    ok_core = True; ok_bdry = True
    for mu in range(D):
        nxt = coords.copy(); nxt[mu] += 1
        inside = np.max(np.abs(nxt), axis=0) <= 2 * m
        core = (np.max(np.abs(coords), axis=0) <= m) & (np.max(np.abs(nxt), axis=0) <= m)
        ok_core &= bool(np.all(W[mu][core] == 0.0))
        # tangential boundary link: both ends on the boundary, i.e. some transverse coordinate = +-2m
        trans = np.zeros((n,) * D, dtype=bool)
        for nu in range(D):
            if nu != mu:
                trans |= np.abs(coords[nu]) == 2 * m
        tb = trans & inside
        ok_bdry &= bool(np.allclose(W[mu][tb], th[mu][tb]))
    return ok_core, ok_bdry

def make_configs(m, rng):
    n = 4 * m + 1; off = 2 * m
    coords = np.indices((n,) * D) - off
    cfg = {}
    for f in (0.02, 0.5):
        th = np.zeros((D,) + (n,) * D); th[1] = f * coords[0]
        cfg[f"constant F01={f}"] = th
    cfg["iid N(0,0.3^2) links"] = 0.3 * rng.standard_normal((D,) + (n,) * D)
    th = np.zeros((D,) + (n,) * D)                       # one hot plaquette at the origin
    th[0][(off,) * D] = 1.0
    cfg["single hot link at origin"] = th
    # smooth random: sum of a few low Fourier modes
    th = np.zeros((D,) + (n,) * D)
    for mu in range(D):
        for _ in range(6):
            k = rng.integers(-2, 3, size=D) * (2 * np.pi / n)
            ph = rng.uniform(0, 2 * np.pi)
            th[mu] += 0.2 * np.cos(sum(k[i] * coords[i] for i in range(D)) + ph)
    cfg["smooth random"] = th
    return cfg

def main():
    m = int(sys.argv[1]); nz = int(sys.argv[2]) if len(sys.argv) > 2 else 40
    rng = np.random.default_rng(7)
    n = 4 * m + 1
    half = m // 2
    allz = list(itertools.product(range(-half, half + 1), repeat=D))
    sel = [allz[i] for i in rng.choice(len(allz), size=min(nz, len(allz)), replace=False)]
    only_hot = len(sys.argv) > 3 and sys.argv[3] == "hot"
    if only_hot:
        # worst case for a single centre: all the energy sits at the collapse point.
        # Use an unbiased sample (or all centres when nz >= total) to estimate the MEAN over z.
        if nz >= len(allz):
            sel = allz
    elif (0,) * D not in sel:
        sel.append((0,) * D)
    print(f"# m={m}  cube side {n} vertices, {len(sel)} centres z sampled from Q_{half} ({len(allz)} total)"
          + ("  [hot-link config only, unbiased centres]" if only_hot else "  [origin forced into the sample]"))
    for name, th in make_configs(m, rng).items():
        if only_hot and not name.startswith("single hot"):
            continue
        e0 = energy(th, n)
        ratios = []
        okc = okb = True; ml = 0
        for z in sel:
            W, mlz = pullback(th, m, z)
            c1, c2 = checks(th, W, m)
            okc &= c1; okb &= c2; ml = max(ml, mlz)
            ratios.append(energy(W, n) / e0)
        ratios = np.array(ratios)
        print(f"{name:28s} E(U)={e0:11.4f}  E(W_z)/E(U): mean={ratios.mean():.3f} "
              f"min={ratios.min():.3f} max={ratios.max():.3f}  core flat={okc} boundary kept={okb} max path len={ml}")
        sys.stdout.flush()

if __name__ == "__main__":
    main()

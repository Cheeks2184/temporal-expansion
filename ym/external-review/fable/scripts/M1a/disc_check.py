#!/usr/bin/env python3
"""Track M1a: check of the polynomial analytic discs in ym/reviews/causal-completion.md
(one of the project's two BMS-free proofs of the asymmetric hole lemma).

The review takes polynomials U, W with U(0)=W(0)=0 and boundary data on zeta = e^{i theta}
    Im U = 2 s^(2n+1) c,   Im W = g(s) Im U,   s = sin(theta), c = cos(theta), g = (3s - s^3)/2
and claims
    U(+-1) = D = 2<s^(2n) c^2>,  W(+-1) = 0,
    U(+-i) = -A = -2<s^(2n+2)>,  W(+-i) = -+B,  B = 2<s^(2n+1) g(s)>,
    rho_n = (B-A)/D = (2n+1)/(2(2n+4)) -> 1/2,
    |Im W| < |Im U| away from the four real crossings.
It then moves the disc  Z_r = (e_r, k) + (d_r/D)(U, W v)  from a point of G to a disc whose
centre is the target real point.  Here we
  1. build U, W from their boundary data by FFT and verify the four evaluations and rho_n;
  2. for random admissible parameters (flat upper boundary b = m, as needed for ledger D)
     verify that every boundary point of every disc of the family is either in a tube
     (imaginary part strictly timelike) or a real point of the coincidence region
        G = { P0 - |k - Pv| < E < m },
     and that the centre at r = 1 is the target.

Run:  OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 disc_check.py
"""
import numpy as np

rng = np.random.default_rng(7)
NTH = 4096
theta = 2 * np.pi * np.arange(NTH) / NTH
s, c = np.sin(theta), np.cos(theta)
g = (3 * s - s ** 3) / 2


def poly_from_imag(im):
    """Return coefficients a_j (j>=1) of H(zeta)=sum a_j zeta^j with Im H = im on the circle (zero mean)."""
    F = np.fft.fft(im) / NTH          # im = sum_j F_j e^{i j theta}
    assert abs(F[0]) < 1e-13
    # Im(a zeta^j) = (a e^{ij th} - conj(a) e^{-ij th})/(2i)  =>  F_j = a_j/(2i)
    J = NTH // 2
    return 2j * F[1:J]


def ev(a, z):
    j = np.arange(1, len(a) + 1)
    return np.sum(a * z ** j)


def avg(x):
    return np.mean(x)


def part1():
    print("1. the four real evaluations and rho_n")
    out = {}
    for n in range(0, 7):
        aU = poly_from_imag(2 * s ** (2 * n + 1) * c)
        aW = poly_from_imag(g * 2 * s ** (2 * n + 1) * c)
        aU[np.abs(aU) < 1e-13] = 0
        aW[np.abs(aW) < 1e-13] = 0
        D = 2 * avg(s ** (2 * n) * c ** 2)
        A = 2 * avg(s ** (2 * n + 2))
        B = 2 * avg(s ** (2 * n + 1) * g)
        errs = [abs(ev(aU, 1) - D), abs(ev(aU, -1) - D), abs(ev(aW, 1)), abs(ev(aW, -1)),
                abs(ev(aU, 1j) + A), abs(ev(aU, -1j) + A), abs(ev(aW, 1j) + B), abs(ev(aW, -1j) - B)]
        rho = (B - A) / D
        deg = max(np.max(np.nonzero(aU)[0]) + 1, np.max(np.nonzero(aW)[0]) + 1)
        print(f"   n={n}: degree {deg}, max deviation of the 8 evaluations {max(errs):.1e},"
              f" rho_n = {rho:.12f}, (2n+1)/(2(2n+4)) = {(2 * n + 1) / (2 * (2 * n + 4)):.12f}")
        aU, aW = aU[:deg], aW[:deg]                      # exact polynomials: drop the zero tail
        zsub = np.exp(1j * theta[::16])                  # 256 boundary points, including 1, i, -1, -i
        Uz = np.array([ev(aU, z) for z in zsub])
        Wz = np.array([ev(aW, z) for z in zsub])
        out[n] = (aU, aW, D, A, B, rho, Uz, Wz)
    interior = (np.abs(np.abs(s) - 1) > 1e-9) & (np.abs(s) > 1e-9) & (np.abs(c) > 1e-9)
    print(f"   max |g(s)| on |s|<1 sampled: {np.max(np.abs(g[interior])):.9f}  (must be < 1)")
    return out


def part2(polys, trials=3000):
    print("2. boundary of the moving discs stays in tubes or in G (flat upper boundary b = m)")
    bad = 0
    used = 0
    min_margin = np.inf
    zeta = np.exp(1j * theta)
    for _ in range(trials):
        m = rng.uniform(0.5, 3.0)
        P0 = rng.uniform(0.0, 0.499 * m)
        Pv = rng.normal(size=3)
        k = rng.normal(size=3) * 2
        # target energy e in the claimed strip 2 P0 - m < e < m, restricted to the backward cone part
        e = rng.uniform(2 * P0 - m, m)
        gap = (e + m) / 2 - P0                       # > 0 by (2)
        if gap < 1e-3 * m or m - e < 1e-3 * m:
            continue
        # choose d with d < m - e and e + d/2 > P0
        lo = max(0.0, 2 * (P0 - e))
        d = lo + (m - e - lo) * rng.uniform(0.3, 0.9)
        # choose n with e + rho_n d > P0
        n = None
        for nn in sorted(polys):
            if e + polys[nn][5] * d > P0 + 1e-9:
                n = nn
                break
        if n is None:
            continue                                  # would need larger n than tabulated; skip
        aU, aW, D, A, B, rho, Uz, Wz = polys[n]
        # v perpendicular to k and Pv
        v = np.cross(k, Pv)
        v /= np.linalg.norm(v)
        estar = rng.uniform(P0 + 1e-3 * (m - P0), m - 1e-3 * (m - P0))
        used += 1
        ok = True
        for r in np.linspace(0.0, 1.0, 21):
            er = (1 - r) * estar + r * e
            dr = r * d
            E = er + dr / D * Uz
            kv = k[None, :] + (dr / D) * Wz[:, None] * v[None, :]
            imE = E.imag
            imk = np.linalg.norm(kv.imag, axis=1)
            timelike = np.abs(imE) > imk * (1 + 1e-12) + 1e-13
            realpt = (np.abs(imE) < 1e-11) & (imk < 1e-11)
            if not np.all(timelike | realpt):
                ok = False
                break
            for idx in np.nonzero(realpt)[0]:
                Er = E[idx].real
                kr = kv[idx].real
                lower = P0 - np.linalg.norm(kr - Pv)
                if not (lower < Er < m):
                    ok = False
                min_margin = min(min_margin, Er - lower, m - Er) if r > 0 else min_margin
            if not ok:
                break
        # centre at r=1 is the target (U(0)=W(0)=0 by construction)
        if not ok:
            bad += 1
    print(f"   parameter sets tested: {used}, failures: {bad}, smallest margin of a real crossing inside G: {min_margin:.3e}")


if __name__ == "__main__":
    polys = part1()
    part2(polys)

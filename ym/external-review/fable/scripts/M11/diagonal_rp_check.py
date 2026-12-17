#!/usr/bin/env python3
"""M11 item 3: independent checks for ym/reviews/retained-spatial.md section 3.

(a) Index bookkeeping of equation (4): on the n x n (n=2m) periodic (t,x) torus with
    R(t,x)=(x,t), z=(m-1,0), z'=z+(m,m), F=A_z-A_z', verify that the four
    displacement classes are (m-1,m-1),(1,1),(1,1),(m-1,m-1) up to the lattice
    symmetries, and that z,z' lie on q=m-1 strictly inside 0<q<m.
(b) Exact covariance of the transverse field strength in the free (non-compact,
    Gaussian) Maxwell model on the periodic n^4 lattice,
       c_n(t,x) = n^-4 sum_{p != 0} cos(t p_t) cos(x p_1) (ph_2^2+ph_3^2)/sum ph^2,
    and the resulting covariance of A = exp(-F_23^2/2) per colour,
       C = [(1+v0)^2 - c^2]^(-h/2) - (1+v0)^(-h),   v0 = c(0,0).
    Reports E[(Theta_R F) F] = 2 (C(m-1,m-1) - C(1,1)); the note claims < 0.
(c) The same symbol on a large lattice as a proxy for the infinite-volume
    integral: c(0,0)=1/2, c(1,1)>0, c(R,0)->0.
(d) The 4x4 'another failed shortcut' matrix arithmetic, in exact integers.
(e) A generic sanity model: nearest-neighbour Ising chain-product (exact
    2D Ising on a tiny torus by enumeration) showing the same seam effect with
    sigma_z - sigma_z', i.e. the violation is a property of the glide seam, not
    of gauge theory.

Run: OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 diagonal_rp_check.py
"""
import itertools

import numpy as np


def displacement_classes(m):
    n = 2 * m
    R = lambda p: (p[1] % n, p[0] % n)
    z = ((m - 1) % n, 0)
    zp = ((z[0] + m) % n, (z[1] + m) % n)
    q = lambda p: (p[0] - p[1]) % n

    def cls(a, b):
        d = ((a[0] - b[0]) % n, (a[1] - b[1]) % n)
        d = tuple(min(c, n - c) for c in d)  # use t->-t, x->-x symmetries
        return tuple(sorted(d))  # axis interchange is not needed here but harmless for (k,k)

    terms = [(+1, cls(R(z), z)), (-1, cls(R(z), zp)), (-1, cls(R(zp), z)), (+1, cls(R(zp), zp))]
    return q(z), q(zp), terms


def c_table(n, pairs):
    p = 2 * np.pi * np.arange(n) / n
    ph2 = 2 - 2 * np.cos(p)
    den = ph2[:, None, None, None] + ph2[None, :, None, None] + ph2[None, None, :, None] + ph2[None, None, None, :]
    num = ph2[None, None, :, None] + ph2[None, None, None, :]
    den[0, 0, 0, 0] = 1.0
    w = num / den
    w[0, 0, 0, 0] = 0.0  # zero mode removed
    w2 = w.sum(axis=(2, 3))  # function of (p_t, p_1)
    out = {}
    for (t, x) in pairs:
        out[(t, x)] = float((np.cos(t * p)[:, None] * np.cos(x * p)[None, :] * w2).sum() / n ** 4)
    return out


def cov_A(c, v0, h):
    return ((1 + v0) ** 2 - c ** 2) ** (-h / 2.0) - (1 + v0) ** (-float(h))


def main():
    print("== (a) displacement bookkeeping for (4) ==")
    for m in (2, 3, 4, 7):
        qz, qzp, terms = displacement_classes(m)
        print(f"  m={m}: q(z)={qz}, q(z')={qzp} (m-1={m-1});  terms: " + ", ".join(f"{s:+d}*C{d}" for s, d in terms))

    print("\n== (b) free Maxwell on periodic n^4: E[(Theta_R F)F] = 2(C(m-1,m-1)-C(1,1)) ==")
    for n in (4, 6, 8, 12, 16, 24, 32):
        m = n // 2
        tab = c_table(n, [(0, 0), (1, 1), (m - 1, m - 1), (m - 1, 0), (1, 0)])
        v0 = tab[(0, 0)]
        line = f"  n={n:2d}: c(0,0)={v0:.6f} c(1,1)={tab[(1,1)]:+.6f} c(m-1,m-1)={tab[(m-1,m-1)]:+.3e} c(m-1,0)={tab[(m-1,0)]:+.3e}"
        for h in (1, 3, 8):
            val = 2 * (cov_A(tab[(m - 1, m - 1)], v0, h) - cov_A(tab[(1, 1)], v0, h))
            line += f" | h={h}: {val:+.3e}"
        print(line)

    print("\n== (c) large-lattice proxy for the infinite-volume symbol (n=48) ==")
    n = 48
    tab = c_table(n, [(0, 0), (1, 1), (2, 2), (3, 3), (1, 0), (2, 0), (4, 0), (8, 0), (16, 0)])
    for k, v in tab.items():
        print(f"  c{k} = {v:+.8f}")
    v0 = tab[(0, 0)]
    for h in (3, 8):
        print(f"  h={h}: C_inf(1,1) ~ {cov_A(tab[(1,1)], v0, h):.6e}  (limit claimed for -(1/2)E[(Theta F)F])")

    print("\n== (d) 4x4 gluing example, exact integers ==")
    X = np.array([[2, 1, 1, 1], [1, 2, 2, 1], [1, 2, 2, 1], [1, 1, 1, 5]], dtype=object)

    def realign(Xm):
        Rm = np.zeros((4, 4), dtype=object)
        for B, T, L, Rr in itertools.product((0, 1), repeat=4):
            Rm[2 * B + Rr, 2 * L + T] = Xm[2 * B + T, 2 * L + Rr]
        return Rm

    def det(Mx):
        Mx = [[int(v) for v in row] for row in Mx]
        k = len(Mx)
        if k == 1:
            return Mx[0][0]
        return sum((-1) ** j * Mx[0][j] * det([row[:j] + row[j + 1:] for row in Mx[1:]]) for j in range(k))

    RX = realign(X)
    print("  R(X) =", RX.tolist(), " symmetric:", (RX == RX.T).all())
    print("  leading principal minors of R(X):", [det(RX[:k, :k].tolist()) for k in range(1, 5)])
    X3 = X.dot(X.T).dot(X)
    print("  X X^t X == X^3:", (X3 == X.dot(X).dot(X)).all())
    RX3 = realign(X3)
    print("  R(X^3) =", RX3.tolist())
    mid = RX3[1:3, 1:3]
    print("  middle 2x2 block:", mid.tolist(), " det =", det(mid.tolist()))
    print("  eigenvalues of R(X^3):", np.linalg.eigvalsh(np.array(RX3, dtype=float)))
    # symmetry claims
    flipBT = np.array([[X[2 * T + B, c] for c in range(4)] for B, T in itertools.product((0, 1), repeat=2)], dtype=object)
    print("  X invariant under B<->T:", (flipBT == X).all(), "; symmetric (axis interchange):", (X == X.T).all())

    print("\n== (e) generic seam effect: 2D Ising on n x n tori (transfer matrix, exact) ==")
    for n in (6, 8):
        m = n // 2
        confs = ((np.arange(2 ** n)[:, None] >> np.arange(n)[None, :]) & 1) * 2 - 1  # row configurations
        intra = (confs * np.roll(confs, -1, axis=1)).sum(axis=1)
        inter = confs @ confs.T
        z = (m - 1, 0)
        zp = ((z[0] + m) % n, (z[1] + m) % n)
        Rz, Rzp = (z[1], z[0]), (zp[1], zp[0])
        for beta in (0.2, 0.44, 0.8):
            Tm = np.exp(0.5 * beta * intra)[:, None] * np.exp(beta * inter) * np.exp(0.5 * beta * intra)[None, :]
            Z = np.trace(np.linalg.matrix_power(Tm, n))

            def corr(a, b):
                (t1, x1), (t2, x2) = a, b
                if t1 > t2:
                    (t1, x1), (t2, x2) = (t2, x2), (t1, x1)
                d = t2 - t1
                Mx = np.linalg.matrix_power(Tm, d) * confs[:, x2][None, :]
                Mx = Mx @ np.linalg.matrix_power(Tm, n - d)
                return float((np.diag(Mx) * confs[:, x1]).sum() / Z)

            val = corr(Rz, z) - corr(Rz, zp) - corr(Rzp, z) + corr(Rzp, zp)
            print(f"  n={n} beta={beta}: E[(Theta_R F) F] = {val:+.6f}  with F = s_z - s_z', z={z}, z'={zp}, q=m-1")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Independent finite Wilson-strip transfer and transported-source controls.

Run with Python 3 and NumPy (tested on 1.26.4) with one numerical thread.
Original finite replay by Luna, integrated with numerical regression gates.
See reviews/wilson-strip-moments.md §4 and reviews/wilson-strip-audit.md §2.
These are floating-point consistency checks on reduced finite groups only.
"""
import itertools
import math
import os
import numpy as np

BETA = 1.7
OMEGA = np.exp(2j * np.pi / 3)
STATES = [(a, b) for a in range(3) for b in range(3)]
SIDX = {x: i for i, x in enumerate(STATES)}
MODES = np.arange(-4, 5)
MIDX = {int(n): i for i, n in enumerate(MODES)}
NANG = 96
THETA_GRID = 2 * np.pi * np.arange(NANG) / NANG


def step_weight(x, y, s, beta=BETA):
    a, b = x
    ap, bp = y
    bad1 = ((a - s - ap) % 3) != 0
    bad2 = ((b + s - bp) % 3) != 0
    sx = ((a + b) % 3) != 0
    sy = ((ap + bp) % 3) != 0
    # V(x)=0.36(1-Re(omega**(a+b))); each end contributes beta*V/2.
    return math.exp(-1.5 * beta * (bad1 + bad2 + 0.18 * (sx + sy)))


W = np.empty((9, 9, 3), dtype=np.float64)
for ix, x in enumerate(STATES):
    for iy, y in enumerate(STATES):
        for s in range(3):
            W[ix, iy, s] = step_weight(x, y, s)
T = W.sum(axis=2) / 27.0
Z3 = float(np.trace(np.linalg.matrix_power(T, 3)))


def decode_configurations(n):
    """All 27**n site/gauge label arrays, vectorized in base 27."""
    codes = np.arange(27 ** n, dtype=np.int64)
    a = np.empty((len(codes), n), dtype=np.int8)
    b = np.empty_like(a)
    s = np.empty_like(a)
    for k in range(n):
        digit = (codes // (27 ** (n - 1 - k))) % 27
        a[:, k] = digit // 9
        b[:, k] = (digit // 3) % 3
        s[:, k] = digit % 3
    return a, b, s


def enumerate_strip_moment(n, r, weights):
    a, b, s = decode_configurations(n)
    bad = ((a - s - np.roll(a, -1, axis=1)) % 3 != 0).astype(float)
    bad += ((b + s - np.roll(b, -1, axis=1)) % 3 != 0).astype(float)
    bad += 0.36 * (((a + b) % 3) != 0)
    mass = np.exp(-1.5 * BETA * bad.sum(axis=1))
    w = list(weights)
    assert len(w) == r
    coeffs = [w[0]]
    coeffs.extend(w[k] - w[k - 1] for k in range(1, r))
    coeffs.append(-w[-1])
    y = np.zeros(len(mass), dtype=np.complex128)
    for k, ck in enumerate(coeffs):
        if ck == 0:
            continue
        if k == 0:
            prefix = np.zeros(len(mass), dtype=np.int64)
        else:
            prefix = s[:, :k].sum(axis=1, dtype=np.int64)
        ak = (a[:, k % n].astype(np.int64) + prefix) % 3
        y += ck * np.power(OMEGA, ak)
    y *= math.sqrt(BETA)
    y4 = (y.real * y.real + y.imag * y.imag) ** 2
    den = np.sum(mass, dtype=np.longdouble)
    num = np.sum(mass.astype(np.longdouble) * y4.astype(np.longdouble), dtype=np.longdouble)
    return float((3.0 / 8.0) * num / den)


def enumeration_partition(n):
    a, b, s = decode_configurations(n)
    bad = ((a - s - np.roll(a, -1, axis=1)) % 3 != 0).astype(float)
    bad += ((b + s - np.roll(b, -1, axis=1)) % 3 != 0).astype(float)
    bad += 0.36 * (((a + b) % 3) != 0)
    mass = np.exp(-1.5 * BETA * bad.sum(axis=1))
    return float(np.sum(mass, dtype=np.longdouble) / np.longdouble(27 ** n))


def source_coefficients(max_order=4, reverse_transport=False):
    dim = 9 * len(MODES)
    coeff = [np.zeros((dim, dim), dtype=np.complex128) for _ in range(max_order + 1)]
    for ix, (a, b) in enumerate(STATES):
        for iy, (ap, bp) in enumerate(STATES):
            for si in range(3):
                g = OMEGA ** si
                d0 = math.sqrt(BETA) * (OMEGA ** a - g * OMEGA ** ap) / 2.0
                wt = W[ix, iy, si] / 27.0
                for n in MODES:
                    nin = int(n)
                    phase = g ** (nin if reverse_transport else -nin)
                    for u in range(max_order + 1):
                        for v in range(max_order + 1 - u):
                            order = u + v
                            shift = v - u
                            nout = nin + shift
                            if order > max_order or nout not in MIDX:
                                continue
                            value = wt * phase * (d0 ** u) * (d0.conjugate() ** v) / (math.factorial(u) * math.factorial(v))
                            row = ix * len(MODES) + MIDX[nout]
                            col = iy * len(MODES) + MIDX[nin]
                            coeff[order][row, col] += value
    return coeff


def scalar_coefficient(coeff, weights, total_order=4, n_period=None, reset=True):
    r = len(weights)
    if n_period is None:
        n_period = r
    size = coeff[0].shape[0]
    poly = [np.zeros((size, size), dtype=np.complex128) for _ in range(total_order + 1)]
    poly[0] = np.eye(size, dtype=np.complex128)
    for wk in weights:
        nxt = [np.zeros_like(poly[0]) for _ in range(total_order + 1)]
        for total in range(total_order + 1):
            for j in range(total + 1):
                nxt[total] += poly[total - j] @ (coeff[j] * (wk ** j))
        poly = nxt
    k = np.linalg.matrix_power(T, n_period - r)
    if reset:
        h = np.empty((9, 9), dtype=np.complex128)
        for x in range(9):
            for y in range(9):
                h[x, y] = poly[total_order][x * len(MODES) + MIDX[0], y * len(MODES) + MIDX[0]]
        numerator = np.trace(h @ k)
    else:
        kext = np.kron(k, np.eye(len(MODES)))
        # Reorder this extension to the (slice, mode) indexing used above.
        perm = [x * len(MODES) + m for x in range(9) for m in range(len(MODES))]
        kext2 = np.zeros_like(kext)
        for x in range(9):
            for y in range(9):
                for mi in range(len(MODES)):
                    kext2[x * len(MODES) + mi, y * len(MODES) + mi] = k[x, y]
        numerator = np.trace(poly[total_order] @ kext2)
    z = float(np.trace(np.linalg.matrix_power(T, n_period)))
    return float((math.factorial(total_order) * numerator / z).real)


def transfer_derivative(weights, n_period=3, reverse=False, reset=True):
    coeff = source_coefficients(4, reverse_transport=reverse)
    return scalar_coefficient(coeff, weights, 4, n_period, reset)


def fourier_coefficients_by_series(z, x, y, s, order=44):
    a, _ = x
    ap, _ = y
    g = OMEGA ** s
    d0 = math.sqrt(BETA) * (OMEGA ** a - g * OMEGA ** ap) / 2.0
    result = {}
    for q in range(-8, 9):
        total = 0j
        # q=v-u, each term contributes z**(u+v) d0**u conj(d0)**v/(u!v!).
        for u in range(order + 1):
            v = u + q
            if v < 0 or u + v > order:
                continue
            total += (z ** (u + v)) * (d0 ** u) * (d0.conjugate() ** v) / (math.factorial(u) * math.factorial(v))
        result[q] = total
    return result


def kernel_fourier(z, method="series"):
    dim = 9 * len(MODES)
    mat = np.zeros((dim, dim), dtype=np.complex128)
    for ix, x in enumerate(STATES):
        for iy, y in enumerate(STATES):
            for si in range(3):
                g = OMEGA ** si
                if method == "series":
                    fc = fourier_coefficients_by_series(z, x, y, si)
                else:
                    aa, _ = x
                    ap, _ = y
                    d0 = math.sqrt(BETA) * (OMEGA ** aa - g * OMEGA ** ap) / 2.0
                    h = 2.0 * np.real(np.exp(-1j * THETA_GRID) * d0)
                    vals = np.exp(z * h)
                    fft = np.fft.fft(vals) / NANG
                    fc = {q: fft[q % NANG] for q in range(-8, 9)}
                wt = W[ix, iy, si] / 27.0
                for nin in MODES:
                    for nout in MODES:
                        q = int(nout - nin)
                        row = ix * len(MODES) + MIDX[int(nout)]
                        col = iy * len(MODES) + MIDX[int(nin)]
                        mat[row, col] += wt * (g ** (-int(nin))) * fc[q]
    return mat


def schatten3(mat):
    sv = np.linalg.svd(mat, compute_uv=False)
    return float(np.sum(sv ** 3, dtype=np.float64) ** (1.0 / 3.0)), sv


def cube_root_checks():
    vectors = [(1.0, 1.0, 1.0), (1.0, -0.75, 0.3), (1.0, -1.0)]
    print("cube-root finite transfer, N=3:")
    for weights, expected in zip(vectors, (0.75091886, 1.12487348, 1.78970746)):
        direct = enumerate_strip_moment(3, len(weights), weights)
        derived = transfer_derivative(weights, 3)
        assert abs(direct - derived) < 5e-12 and abs(direct - expected) < 5.1e-9
        print(f"  weights={weights}: enumeration={direct:.14f} transfer={derived:.14f} absdiff={abs(direct-derived):.3e}")
    for n in (2, 4):
        direct = enumerate_strip_moment(n, n, (1.0,) * n)
        assert abs(direct - {2: 0.41246657175473, 4: 1.06109407561013}[n]) < 5e-12
        print(f"  full-period N=r={n}: enumeration={direct:.14f}")
    for n in (2, 3, 4):
        direct_z = enumeration_partition(n)
        transfer_z = float(np.trace(np.linalg.matrix_power(T, n)))
        assert math.isclose(direct_z, transfer_z, rel_tol=1e-12)
        print(f"  partition N={n}: enumeration={direct_z:.16g} transfer={transfer_z:.16g} absdiff={abs(direct_z-transfer_z):.2e}")
    wrong = transfer_derivative((1.0, 1.0, 1.0), 3, reverse=True)
    noreset = transfer_derivative((1.0, 1.0, 1.0), 3, reset=False)
    assert abs(wrong - 2.14919925) < 5.1e-9 and abs(noreset - 0.48601212) < 5.1e-9
    print(f"  reversed g-phase control={wrong:.8f} (reported 2.14919925)")
    print(f"  omitted angular reset={noreset:.8f} (reported 0.48601212)")


def cube_root_norm_checks():
    z1 = 0.43 + 0.71j
    z0 = 0.71j
    kz1 = kernel_fourier(z1, "series")
    kz0 = kernel_fourier(z0, "series")
    kz1q = kernel_fourier(z1, "quadrature")
    kz0q = kernel_fourier(z0, "quadrature")
    entry_diff = max(np.max(np.abs(kz1 - kz1q)), np.max(np.abs(kz0 - kz0q)))
    norm1, sv1 = schatten3(kz1)
    norm0, sv0 = schatten3(kz0)
    ratio1 = norm1 / (math.exp(0.43 ** 2 / 2.0) * norm0)
    ratio2 = norm0 / ((9.0 * Z3) ** (1.0 / 3.0))
    trratio = float((np.trace(kz0 @ kz0 @ kz0) / (9.0 * Z3)).real)
    herm = np.linalg.norm(kz0 - kz0.conj().T)
    eigmin = float(np.linalg.eigvalsh((kz0 + kz0.conj().T) / 2).min())
    adjoint_err = np.linalg.norm(kz1.conj().T - kernel_fourier(-z1.conjugate(), "series"))
    assert max(entry_diff, herm, adjoint_err, -eigmin) < 5e-12
    assert abs(ratio1 - 0.9171690687) < 5.1e-11
    assert abs(ratio2 - 0.9730742953) < 5.1e-11
    assert abs(trratio - ratio2**3) < 5e-12
    print("cube-root compressed Fourier controls, modes [-4,4], N=3:")
    print(f"  44-term series vs 96-angle DFT max entry diff={entry_diff:.3e}")
    print(f"  complex-source ratio={ratio1:.10f} (reported 0.9171690687)")
    print(f"  imaginary-source ratio={ratio2:.10f} (reported 0.9730742953)")
    print(f"  trace K_ib^3/(9Z)={trratio:.10f} (reported 0.9213783457)")
    print(f"  K_ib Hermitian residual={herm:.3e}, min eigenvalue={eigmin:.3e}")
    print(f"  K_z^*=K_(-conj z) residual={adjoint_err:.3e}")
    print(f"  trace ratio minus norm ratio cubed={trratio-ratio2**3:.3e}")


def noncommuting_setup():
    mats = []
    for k in range(3):
        t = 2 * np.pi * k / 3
        rot = np.array([[np.cos(t), -np.sin(t)], [np.sin(t), np.cos(t)]])
        for sign in (1.0, -1.0):
            mats.append(rot @ np.diag([1.0, sign]))
    v = np.array([1.0, 0.0, 0.0, 1.0]) / math.sqrt(2.0)
    trans = []
    bvec = []
    weights = []
    for u in mats:
        for vp in mats:
            act = np.kron(u, vp)
            trans.append(act)
            bv = math.sqrt(BETA) * (v - act @ v)
            bvec.append(bv)
            weights.append(math.exp(-float(np.dot(bv, bv)) / 2.0))
    return np.asarray(trans), np.asarray(bvec), np.asarray(weights)


def noncommuting_direct():
    acts, bs, weights = noncommuting_setup()
    p = weights / weights.sum()
    total = 0.0
    wrong = 0.0
    for ia, A in enumerate(acts):
        for ib, B in enumerate(acts):
            for ic in range(36):
                y = bs[ia] + A @ (-0.75 * bs[ib] + 0.3 * (B @ bs[ic]))
                yr = bs[ia] + A.T @ (-0.75 * bs[ib] + 0.3 * (B.T @ bs[ic]))
                total += p[ia] * p[ib] * p[ic] * float(np.dot(y, y) ** 2) / 8.0
                wrong += p[ia] * p[ib] * p[ic] * float(np.dot(yr, yr) ** 2) / 8.0
    return total, wrong


def poly_values(points, exponents):
    return np.stack([np.prod(points ** np.asarray(e)[None, :], axis=1) for e in exponents], axis=1)


def s3_quadrature_and_basis():
    gx, gw = np.polynomial.legendre.leggauss(5)
    tnodes = (gx + 1.0) / 2.0
    tweights = gw / 2.0
    angles = 2 * np.pi * np.arange(10) / 10
    points = []
    qweights = []
    for t, wt in zip(tnodes, tweights):
        for al in angles:
            for ga in angles:
                points.append([math.sqrt(t) * math.cos(al), math.sqrt(t) * math.sin(al),
                               math.sqrt(1.0 - t) * math.cos(ga), math.sqrt(1.0 - t) * math.sin(ga)])
                qweights.append(wt / 100.0)
    points = np.asarray(points)
    qweights = np.asarray(qweights)
    exps = [(0, 0, 0, 0)]
    exps += [tuple(1 if j == k else 0 for j in range(4)) for k in range(4)]
    for i in range(4):
        for j in range(i, 4):
            if (i, j) == (3, 3):
                continue
            e = [0, 0, 0, 0]
            e[i] += 1
            e[j] += 1
            exps.append(tuple(e))
    assert len(exps) == 14
    raw = poly_values(points, exps)
    basis = np.zeros_like(raw)
    basis_coeff = np.zeros((len(exps), len(exps)))
    for j in range(len(exps)):
        vec = raw[:, j].copy()
        coeff = np.eye(len(exps))[j].copy()
        for k in range(j):
            projection = np.sum(qweights * basis[:, k] * vec)
            vec -= projection * basis[:, k]
            coeff -= projection * basis_coeff[:, k]
        norm = math.sqrt(float(np.sum(qweights * vec * vec)))
        basis[:, j] = vec / norm
        basis_coeff[:, j] = coeff / norm
    # The first basis element is the normalized constant and should be exactly 1.
    assert np.max(np.abs(basis[:, 0] - 1.0)) < 1e-14
    return points, qweights, exps, basis, basis_coeff


def compressed_noncommuting_derivative(reverse=False):
    acts, bs, wA = noncommuting_setup()
    pA = wA / wA.sum()
    points, qw, exps, basis, basis_coeff = s3_quadrature_and_basis()
    # Basis values after A^{-1} theta. For orthogonal A, inverse is A^T.
    dim = basis.shape[1]
    # Evaluate the same orthonormal polynomials at transformed nodes.
    eval_cache = []
    for A in acts:
        # Row points encode column vectors: A^{-1} theta is row theta^T A.
        trans_points = points @ (A.T if reverse else A)
        eval_cache.append(poly_values(trans_points, exps) @ basis_coeff)
    coeff = [np.zeros((dim, dim), dtype=np.float64) for _ in range(5)]
    for ia, A in enumerate(acts):
        h = points @ bs[ia]
        # Rows are output basis indices, columns input basis indices.
        for j in range(5):
            multiplier = (h ** j) / math.factorial(j)
            coeff[j] += pA[ia] * ((basis * (qw * multiplier)[:, None]).T @ eval_cache[ia])
    product = [np.zeros((dim, dim), dtype=np.float64) for _ in range(5)]
    product[0] = np.eye(dim)
    for wk in (1.0, -0.75, 0.3):
        nxt = [np.zeros_like(product[0]) for _ in range(5)]
        for n in range(5):
            for j in range(n + 1):
                nxt[n] += product[n - j] @ (coeff[j] * wk ** j)
        product = nxt
    return 24.0 * float(product[4][0, 0])


def noncommuting_checks():
    direct, wrong_direct = noncommuting_direct()
    compressed = compressed_noncommuting_derivative(False)
    compressed_wrong = compressed_noncommuting_derivative(True)
    assert abs(direct - compressed) < 5e-12
    assert abs(wrong_direct - compressed_wrong) < 5e-12
    assert abs(direct - 2.749166392088245) < 5e-12
    assert abs(wrong_direct - 1.818710115642815) < 5e-12
    print("noncommuting reduced check, S3 polynomial modes degree <=2:")
    print(f"  direct transported sum={direct:.15f} (reported 2.749166392088245)")
    print(f"  compressed fourth derivative={compressed:.15f} (reported 2.749166392088250)")
    print(f"  abs direct/compressed diff={abs(direct-compressed):.3e}")
    print(f"  reversed transport direct={wrong_direct:.15f}")
    print(f"  reversed transport compressed={compressed_wrong:.15f} (reported 1.818710115642815)")


def main():
    print(f"numpy={np.__version__} OPENBLAS_NUM_THREADS={os.environ.get('OPENBLAS_NUM_THREADS')} OMP_NUM_THREADS={os.environ.get('OMP_NUM_THREADS')}")
    print(f"partition Z_3={Z3:.16g}; independent enumeration Z_3={enumeration_partition(3):.16g}")
    cube_root_checks()
    cube_root_norm_checks()
    noncommuting_checks()


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions in this regression")
    main()

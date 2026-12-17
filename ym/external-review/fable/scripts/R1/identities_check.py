#!/usr/bin/env python3
"""R1 adversarial check of the algebraic identities in wilson-curvature.md sections 1-3.

SU(2), fundamental representation, periodic L^4 lattice (identities are local).

  A. plaquette after the left variation U_i(x) -> exp(a_i(x)) U_i(x) equals
       e^{a_i} e^{T_i a_j} U_ij e^{-T_j a_i} e^{-a_j}                (exact)
  B. first variation of E equals <F, d_U a>                          (finite difference)
  C. remainder bound (2): |s_new - s_old - <F,d_U a>_p| <= C(|d_U a|^2 + |U-1| b^2 + b^4)
     -> report the largest observed ratio over random data of all sizes
  D. cube identity  P_ij (T_j P_ik) P_jk = (T_i P_jk) P_ik (T_k P_ij)  (exact)
     and |d_U F| <= C K^2 (report ratio)
  E. d_U delta_U + delta_U d_U = L + B on 0-,1-,2-,3-,4-forms with
       B = sum_{i != j} eps_i iota_j [T_i, T_j^{-1}],  and |Bv(x)| <= C K(x) sum |v|
     adjointness <d a, b> = <a, delta b>;  B = 0 on a pure gauge
  F. diamagnetic bound: every 3x3 block of the Dirichlet inverse of L on a small box
     has operator norm <= the scalar Dirichlet Green function entry
  G. Kato inequality | |a(x+i)| - |a(x)| | <= |D_i a(x)| and the 4D lattice
     Sobolev quotient ||a||_4 / ||Da||_2 on random compactly supported data
"""
import itertools
import sys
import numpy as np
from su2 import qmul, qconj, qexp, haar, ad, shift, plaquette

rng = np.random.default_rng(20261217)
L = 6
shape = (L,) * 4


def T(U, i, v):
    return ad(U[i], shift(v, i))


def Tinv(U, i, v):
    # (T_i^{-1} v)(x) = Ad_{U_i(x-i)}^{-1} v(x-i)
    return shift(ad(qconj(U[i]), v), i, -1)


def D(U, i, v):
    return T(U, i, v) - v


def Dstar(U, i, v):
    return Tinv(U, i, v) - v


def d_U(U, form, p):
    """exterior covariant difference of a p-form (dict sorted tuple -> array)."""
    out = {}
    for J in itertools.combinations(range(4), p + 1):
        acc = np.zeros(shape + (3,))
        for pos, i in enumerate(J):
            I = J[:pos] + J[pos + 1:]
            acc += (-1) ** pos * D(U, i, form[I])
        out[J] = acc
    return out


def delta_U(U, form, p):
    """adjoint of d_U on p-forms -> (p-1)-forms."""
    out = {}
    for I in itertools.combinations(range(4), p - 1):
        acc = np.zeros(shape + (3,))
        for i in range(4):
            if i in I:
                continue
            J = tuple(sorted(I + (i,)))
            pos = J.index(i)
            acc += (-1) ** pos * Dstar(U, i, form[J])
        out[I] = acc
    return out


def Lap(U, form):
    return {I: sum(Dstar(U, i, D(U, i, v)) for i in range(4)) for I, v in form.items()}


def inner(a, b):
    return sum(np.sum(a[I] * b[I]) for I in a)


def rand_form(p, scale=1.0):
    return {I: scale * rng.normal(size=shape + (3,)) for I in itertools.combinations(range(4), p)}


def vary(U, a):
    return np.stack([qmul(qexp(a[(i,)]), U[i]) for i in range(4)])


def energy(U):
    return sum(np.sum(1.0 - plaquette(U, i, j)[..., 0]) for i in range(4) for j in range(i + 1, 4))


def K_field(U):
    """sum of chords of faces based within max-distance 2 of x."""
    tot = np.zeros(shape)
    for i in range(4):
        for j in range(i + 1, 4):
            r = np.sqrt(np.maximum(2.0 - 2.0 * plaquette(U, i, j)[..., 0], 0.0))
            tot += r
    out = np.zeros(shape)
    for off in itertools.product(range(-2, 3), repeat=4):
        out += np.roll(tot, off, axis=(0, 1, 2, 3))
    return out


def nbr_sum(v_abs):
    out = np.zeros(shape)
    for off in itertools.product(range(-2, 3), repeat=4):
        out += np.roll(v_abs, off, axis=(0, 1, 2, 3))
    return out


def smooth_config(eps):
    """links exp(eps * random algebra element): curvature O(eps)."""
    return np.stack([qexp(eps * rng.normal(size=shape + (3,))) for _ in range(4)])


ok = True
print("== A/B/C: variation formula, first variation, remainder (2)")
worstC = 0.0
for eps_U, eps_a in [(3.0, 1e-4), (0.3, 0.3), (0.05, 0.05), (3.0, 3.0), (0.01, 1.0), (3.0, 0.3), (0.3, 0.01)]:
    U = smooth_config(eps_U) if eps_U < 2.5 else haar(rng, (4,) + shape)
    a = rand_form(1, eps_a)
    V = vary(U, a)
    lin_tot = 0.0
    for i in range(4):
        for j in range(i + 1, 4):
            P = plaquette(U, i, j)
            Pn = plaquette(V, i, j)
            ai, aj = a[(i,)], a[(j,)]
            # A: exact formula
            pred = qmul(qmul(qexp(ai), qexp(T(U, i, aj))), qmul(P, qmul(qexp(-T(U, j, ai)), qexp(-aj))))
            errA = np.max(np.abs(pred - Pn))
            ok &= errA < 1e-12
            da = T(U, i, aj) - aj - T(U, j, ai) + ai         # (d_U a)_{ij}
            F = P[..., 1:]
            lin = np.sum(F * da, axis=-1)
            lin_tot += np.sum(lin)
            rem = np.abs((1 - Pn[..., 0]) - (1 - P[..., 0]) - lin)
            b = (np.linalg.norm(ai, axis=-1) + np.linalg.norm(aj, axis=-1)
                 + np.linalg.norm(shift(ai, j), axis=-1) + np.linalg.norm(shift(aj, i), axis=-1))
            chord = np.sqrt(2.0) * np.sqrt(np.maximum(2 - 2 * P[..., 0], 0))  # |U-1|_HS
            bound = np.sum(da * da, axis=-1) + chord * b ** 2 + b ** 4
            worstC = max(worstC, float(np.max(rem / np.maximum(bound, 1e-300))))
    dE = energy(V) - energy(U)
    print(f"  eps_U={eps_U:5.2f} eps_a={eps_a:7.1e}: max err formula A={errA:.1e}; "
          f"dE={dE:+.6e} <F,d_U a>={lin_tot:+.6e}")
    if eps_a <= 1e-3:
        ok &= abs(dE - lin_tot) < 1e-3 * abs(lin_tot) + 1e-6
print(f"  largest observed remainder/(|d_U a|^2+|U-1| b^2+b^4) = {worstC:.3f}  (claim: bounded by a constant)")

print("== D: cube identity and |d_U F| <= C K^2")
worst_bianchi = 0.0
for eps_U in [3.0, 0.5, 0.1, 0.02]:
    U = smooth_config(eps_U) if eps_U < 2.5 else haar(rng, (4,) + shape)
    Tm = lambda i, P: qmul(qmul(U[i], shift(P, i)), qconj(U[i]))
    errD = 0.0
    for (i, j, k) in itertools.combinations(range(4), 3):
        Pij, Pik, Pjk = plaquette(U, i, j), plaquette(U, i, k), plaquette(U, j, k)
        lhs = qmul(qmul(Pij, Tm(j, Pik)), Pjk)
        rhs = qmul(qmul(Tm(i, Pjk), Pik), Tm(k, Pij))
        errD = max(errD, float(np.max(np.abs(lhs - rhs))))
    F = {(i, j): plaquette(U, i, j)[..., 1:] for i in range(4) for j in range(i + 1, 4)}
    dF = d_U(U, F, 2)
    Kf = K_field(U)
    ratio = max(float(np.max(np.linalg.norm(dF[J], axis=-1) / Kf ** 2)) for J in dF)
    worst_bianchi = max(worst_bianchi, ratio)
    print(f"  eps_U={eps_U:5.2f}: cube identity max err={errD:.1e}; max |d_U F|/K^2={ratio:.2e}")
    ok &= errD < 1e-12

print("== E: d delta + delta d = L + B, adjointness, bound on B")
for eps_U in [3.0, 0.5, 0.1, 0.0]:
    if eps_U == 0.0:   # pure gauge
        g = haar(rng, shape)
        U = np.stack([qmul(g, qconj(shift(g, i))) for i in range(4)])
    else:
        U = smooth_config(eps_U) if eps_U < 2.5 else haar(rng, (4,) + shape)
    Kf = K_field(U)
    line = f"  eps_U={eps_U:4.2f}:"
    for p in range(0, 5):
        v = rand_form(p)
        tot = {I: np.zeros(shape + (3,)) for I in v}
        if p >= 1:
            dd = d_U(U, delta_U(U, v, p), p - 1)
            for I in tot:
                tot[I] += dd[I]
            # adjointness
            w = rand_form(p - 1)
            adj = abs(inner(d_U(U, w, p - 1), v) - inner(w, delta_U(U, v, p)))
            ok &= adj < 1e-8 * (1 + abs(inner(w, delta_U(U, v, p))))
        if p <= 3:
            dd = delta_U(U, d_U(U, v, p), p + 1)
            for I in tot:
                tot[I] += dd[I]
        Lv = Lap(U, v)
        Bv = {I: tot[I] - Lv[I] for I in v}
        # explicit commutator formula B = sum_{i != j} eps_i iota_j [T_i, T_j^{-1}]
        Bf = {I: np.zeros(shape + (3,)) for I in v}
        for I in v:
            for j in I:
                Irem = tuple(c for c in I if c != j)
                sj = (-1) ** I.index(j)
                for i in range(4):
                    if i == j or i in Irem:
                        continue
                    J = tuple(sorted(Irem + (i,)))
                    si = (-1) ** J.index(i)
                    comm = T(U, i, Tinv(U, j, v[I])) - Tinv(U, j, T(U, i, v[I]))
                    Bf[J] += si * sj * comm
        errB = max(float(np.max(np.abs(Bv[I] - Bf[I]))) for I in v) if v else 0.0
        vabs = np.sqrt(sum(np.sum(v[I] ** 2, axis=-1) for I in v))
        Babs = np.sqrt(sum(np.sum(Bv[I] ** 2, axis=-1) for I in v))
        ratio = float(np.max(Babs / np.maximum(Kf * nbr_sum(vabs), 1e-300)))
        line += f" p={p}: |B-formula|={errB:.0e}, |Bv|/(K sum|v|)={ratio:.1e};"
        ok &= errB < 1e-9
        if eps_U == 0.0:
            ok &= float(np.max(Babs)) < 1e-9
    print(line)

print("== F: diamagnetic bound for the Dirichlet inverse of L")
for eps_U in [3.0, 0.3]:
    n = 5                                   # interior sites 1..n in each direction of a (n+2)^4 block
    Ub = haar(rng, (4, n + 2, n + 2, n + 2, n + 2)) if eps_U > 2.5 else \
        np.stack([qexp(eps_U * rng.normal(size=(n + 2,) * 4 + (3,))) for _ in range(4)])
    sites = list(itertools.product(range(1, n + 1), repeat=4))
    idx = {x: k for k, x in enumerate(sites)}
    N = len(sites)
    A = np.zeros((3 * N, 3 * N))
    S = np.zeros((N, N))
    basis = np.eye(3)
    for x in sites:
        k = idx[x]
        A[3 * k:3 * k + 3, 3 * k:3 * k + 3] = 8 * np.eye(3)
        S[k, k] = 8
        for i in range(4):
            y = list(x); y[i] += 1; y = tuple(y)
            if y in idx:
                Rm = np.stack([ad(Ub[i][x], basis[c]) for c in range(3)], axis=1)   # v(y) -> Ad_{U_i(x)} v(y)
                l = idx[y]
                A[3 * k:3 * k + 3, 3 * l:3 * l + 3] -= Rm
                A[3 * l:3 * l + 3, 3 * k:3 * k + 3] -= Rm.T
                S[k, l] -= 1; S[l, k] -= 1
    Ainv = np.linalg.inv(A)
    Sinv = np.linalg.inv(S)
    blocks = Ainv.reshape(N, 3, N, 3).transpose(0, 2, 1, 3)
    opn = np.linalg.norm(blocks, ord=2, axis=(2, 3))
    viol = float(np.max(opn - Sinv))
    print(f"  eps_U={eps_U:4.2f}: N={N} sites; max(|L^-1(x,y)|_op - G_scalar(x,y)) = {viol:.2e} "
          f"(<= 0 expected up to rounding); symmetric={np.allclose(A, A.T)}")
    ok &= viol < 1e-10

print("== G: Kato inequality and lattice Sobolev quotient")
worstS = 0.0
for trial in range(30):
    Lb = 16
    Ubig = haar(rng, (4,) + (Lb,) * 4) if trial % 2 else \
        np.stack([qexp(0.2 * rng.normal(size=(Lb,) * 4 + (3,))) for _ in range(4)])
    a = np.zeros((Lb,) * 4 + (3,))
    w = int(rng.integers(1, 6))
    sl = (slice(4, 4 + w),) * 4
    a[sl] = rng.normal(size=(w,) * 4 + (3,)) * (1.0 if trial % 3 else rng.random(size=(w,) * 4 + (1,)) ** 4)
    Da2 = 0.0
    for i in range(4):
        Di = ad(Ubig[i], np.roll(a, -1, axis=i)) - a
        kato = np.abs(np.linalg.norm(np.roll(a, -1, axis=i), axis=-1) - np.linalg.norm(a, axis=-1)) \
            - np.linalg.norm(Di, axis=-1)
        ok &= float(np.max(kato)) < 1e-12
        Da2 += np.sum(Di ** 2)
    q = (np.sum(np.sum(a * a, axis=-1) ** 2)) ** 0.25 / np.sqrt(Da2)
    worstS = max(worstS, float(q))
print(f"  Kato inequality holds on all samples; largest observed ||a||_4/||Da||_2 = {worstS:.3f}")

print("ALL EXACT IDENTITIES VERIFIED" if ok else "SOME CHECK FAILED")
sys.exit(0 if ok else 1)

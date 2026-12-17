#!/usr/bin/env python3
"""M5c: exact Wilson transfer matrix on the smallest open spatial box
(one plaquette: 4 vertices, 4 edges, 1 chord) times a periodic time circle.
Independent external-review script.  NumPy only, one thread.

The gauge-invariant slice space is the space of class functions of the
plaquette holonomy, so T is an explicit infinite matrix in the character basis:
    T = M(beta/2) D(beta) M(beta/2),
    D = diag(khat_n^4),  khat_n = int e^{-beta v} chi_n / dim_n  (one per spatial link),
    M = multiplication by e^{-(beta/2) v(W)} (half spatial weight).
U(1): chi_n = e^{in theta}, khat_n = e^{-beta} I_n(beta), M_nm = e^{-beta/2} I_{n-m}(beta/2).
SU(2): chi_n = sin((n+1)phi)/sin(phi), khat_n = e^{-beta}(I_n - I_{n+2})(beta)/(n+1),
       M_nm = e^{-beta/2}(I_{n-m} - I_{n+m+2})(beta/2).
Scaled Bessel coefficients come from an FFT of e^{-z(1-cos theta)}.

Part HT: compare f(q) = log Tr T^q with the Gaussian formula q A + Phi(q) of
  purity-uv-audit.md (5),(7):  A = e_B log c_beta - (h/2) w,  Phi = -h log(1-e^{-q w}),
  w = arcosh(1 + lambda/2), lambda = 4 (the single transverse eigenvalue),
  c_beta = j(0) (2 pi/beta)^{h/2}.  For U(1) the holonomy decouples and the
  difference must tend to 0.  For SU(2) integrating the twisted determinant
  over the root holonomy predicts the limit log[(1-x)^2/(1+x)], x = e^{-q w}
  (colour-singlet projection), i.e. X(q) -> -log(1-x^2), NOT Phi(q).
Part WD: check the inequalities (2),(3) of thermal-dynamics.md section 1 on the
  actual (toy) Wilson transfer matrix, and equipartition/variance in the
  Gaussian limit.
These are floating-point computations on a truncated character basis.
"""
import math
import sys
import numpy as np

NG = 1 << 14


def scaled_bessel(z, nmax, weight=None):
    """c_n = e^{-z} I_n(z), n=0..nmax; with weight(theta) inserted if given."""
    th = 2 * np.pi * np.arange(NG) / NG
    g = np.exp(-z * (1 - np.cos(th)))
    if weight is not None:
        g = g * weight(th)
    c = np.fft.rfft(g).real / NG
    return c[: nmax + 1]


def build(group, beta, nmax):
    """Return T, dT/dbeta in the truncated character basis."""
    one_minus_cos = lambda th: (1 - np.cos(th))
    ext = 2 * nmax + 4
    c_full = scaled_bessel(beta, ext)
    dc_full = scaled_bessel(beta, ext, lambda th: -one_minus_cos(th))
    c_half = scaled_bessel(beta / 2, ext)
    dc_half = scaled_bessel(beta / 2, ext, lambda th: -0.5 * one_minus_cos(th))
    if group == "u1":
        ns = np.arange(-nmax, nmax + 1)
        kh = c_full[np.abs(ns)]
        dkh = dc_full[np.abs(ns)]
        diff = np.abs(ns[:, None] - ns[None, :])
        M = c_half[diff]
        dM = dc_half[diff]
    else:
        ns = np.arange(0, nmax + 1)
        kh = (c_full[ns] - c_full[ns + 2]) / (ns + 1)
        dkh = (dc_full[ns] - dc_full[ns + 2]) / (ns + 1)
        diff = np.abs(ns[:, None] - ns[None, :])
        summ = ns[:, None] + ns[None, :] + 2
        M = c_half[diff] - c_half[summ]
        dM = dc_half[diff] - dc_half[summ]
    D = kh ** 4
    dD = 4 * kh ** 3 * dkh
    T = M @ (D[:, None] * M)
    dT = dM @ (D[:, None] * M) + M @ (dD[:, None] * M) + M @ (D[:, None] * dM)
    return (T + T.T) / 2, (dT + dT.T) / 2


def constants(group, beta):
    w = math.acosh(3.0)
    if group == "u1":
        h, j0 = 1, 1 / (2 * math.pi)
    else:
        h, j0 = 3, 1 / (2 * math.pi ** 2)
    cb = j0 * (2 * math.pi / beta) ** (h / 2)
    A = 4 * math.log(cb) - h * w / 2
    return h, w, A


def part_ht():
    print("HT toy: f(q) - q A - Phi(q), log lambda_0 - A, X(q) - Phi(q) on one-plaquette box x Z_q")
    for group in ("u1", "su2"):
        print(f" group {group}")
        for beta in (10.0, 30.0, 100.0, 300.0, 1000.0, 3000.0):
            nmax = int(9 * math.sqrt(beta) + 30)
            T, _ = build(group, beta, nmax)
            ev = np.linalg.eigvalsh(T)
            ev = ev[ev > 0]
            lam0 = ev.max()
            h, w, A = constants(group, beta)
            out = []
            for q in (2, 3, 5, 8):
                f = math.log(np.sum(ev ** q))
                x = math.exp(-q * w)
                Phi = -h * math.log(1 - x)
                X = f - q * math.log(lam0)
                pred = 0.0 if group == "u1" else math.log((1 - x) ** 2 / (1 + x))
                predX = -math.log(1 - x) if group == "u1" else -math.log(1 - x * x)
                out.append(f"q={q}: f-qA-Phi={f-q*A-Phi:+.5f} (pred {pred:+.5f}) X={X:.6f} Phi={Phi:.6f} predX={predX:.6f}")
            print(f"  beta={beta:7.1f} nmax={nmax:4d} log lam0 - A = {math.log(lam0)-A:+.6f}")
            for o in out:
                print("     " + o)
        # monotonicity and lambda_0 bracket used in section 6
        beta = 100.0
        T, _ = build(group, beta, int(9 * math.sqrt(beta) + 30))
        ev = np.linalg.eigvalsh(T)
        ev = ev[ev > 0]
        f = lambda q: math.log(np.sum(ev ** q))
        l = 6
        lo, hi = (f(2 * l) - f(l)) / l, f(l) / l
        print(f"  bracket at beta=100, l=6: (f(2l)-f(l))/l={lo:.10f} <= log lam0={math.log(ev.max()):.10f} <= f(l)/l={hi:.10f}")
        Xs = [f(q) - q * math.log(ev.max()) for q in range(2, 10)]
        print("  X(q), q=2..9 (should decrease): " + " ".join(f"{x:.3e}" for x in Xs))


def part_wd():
    print("WD toy: section-1 inequalities (2),(3) of thermal-dynamics.md on the one-plaquette transfer")
    for group in ("u1", "su2"):
        print(f" group {group}")
        for beta in (0.5, 2.0, 8.0, 32.0, 128.0):
            nmax = int(9 * math.sqrt(beta) + 30)
            T, dT = build(group, beta, nmax)
            lam, vec = np.linalg.eigh(T)
            keep = lam > lam.max() * 1e-13
            lam, vec = lam[keep][::-1], vec[:, keep][:, ::-1]
            B = -(vec.T @ dT @ vec)
            h, w, A = constants(group, beta)
            for t in (4, 5, 8):
                Z = np.sum(lam ** t)
                p = lam ** t / Z
                a = np.diag(B) / lam
                abar = np.sum(p * a)
                Bc = B - abar * np.diag(lam)
                Bc2 = Bc * Bc
                Ck = []
                for k in range(1, t):
                    Ck.append(float(lam ** (t - k - 1) @ Bc2 @ lam ** (k - 1)) / Z)
                m = t // 2
                K = Ck[m - 1]
                diagvar = float(np.sum(p * (a - abar) ** 2))
                X = math.log(Z) - t * math.log(lam[0])
                Xp = t * (a[0] - abar)
                # independent finite-difference derivative of X_t
                d = 1e-4 * max(beta, 1.0)
                Xfd = []
                for bb in (beta - d, beta + d):
                    Tb, _ = build(group, bb, nmax)
                    evb = np.linalg.eigvalsh(Tb)
                    evb = evb[evb > 0]
                    Xfd.append(math.log(np.sum(evb ** t)) - t * math.log(evb.max()))
                Xp_fd = (Xfd[1] - Xfd[0]) / (2 * d)
                bound = t * math.sqrt(max(math.expm1(X), 0.0) * K)
                # F_t
                Z2 = np.sum(lam ** (2 * t))
                F = 2 * math.log(Z) - math.log(Z2)
                Fp = 2 * t * (np.sum(lam ** (2 * t) / Z2 * a) - abar)
                boundF = 2 * t * math.sqrt(max(math.expm1(F / 2), 0.0) * K)
                # energy and variance (u^2 f'' by finite differences of f')
                EH = beta * t * abar
                ok3 = min(Ck) >= K * (1 - 1e-9) and K >= diagvar * (1 - 1e-9)
                print(f"  beta={beta:6.1f} t={t}: X={X:.3e} X'={Xp:+.3e} (fd {Xp_fd:+.3e}) bound={bound:.3e} ok={abs(Xp)<=bound*(1+1e-9)} | "
                      f"F'={Fp:+.3e} boundF={boundF:.3e} ok={abs(Fp)<=boundF*(1+1e-9)} | minC={min(Ck):.3e} K={K:.3e} diagVar={diagvar:.3e} (3) ok={ok3} | "
                      f"E[uS]={EH:.4f} (Gaussian dof/2 = {4*t*h/2:.1f}) u^2 t^2 K={beta*beta*t*t*K:.3e}")


def part_entropy():
    """thermal-dynamics-audit.md section 5, inequality (A), single period I={b}, j=1, w=1:
       4 H tanh(X_b(beta)/(4H)) <= ( int_0^beta b sqrt((b+1) K_b(u)) du )^2,  H = b+1."""
    print("audit-5 (A) toy: 4H tanh(X_b/4H) vs A^2 with I={b}, j=1 (trapezoid in u, 400 points)")
    for group in ("u1", "su2"):
        for b in (4, 6):
            for beta in (1.0, 3.0, 8.0):
                us = np.linspace(0.0, beta, 401)
                vals = []
                Xb = 0.0
                for u in us:
                    if u == 0.0:
                        vals.append(None)
                        continue
                    nmax = int(9 * math.sqrt(u) + 30)
                    T, dT = build(group, u, nmax)
                    lam, vec = np.linalg.eigh(T)
                    keep = lam > lam.max() * 1e-13
                    lam, vec = lam[keep][::-1], vec[:, keep][:, ::-1]
                    B = -(vec.T @ dT @ vec)
                    Z = np.sum(lam ** b)
                    p = lam ** b / Z
                    abar = np.sum(p * np.diag(B) / lam)
                    Bc = B - abar * np.diag(lam)
                    m = b // 2
                    K = float(lam ** (b - m - 1) @ (Bc * Bc) @ lam ** (m - 1)) / Z
                    vals.append(b * math.sqrt((b + 1) * K))
                    Xb = math.log(Z) - b * math.log(lam[0])
                vals[0] = vals[1]          # integrand is continuous at u=0; crude endpoint
                vals = np.array(vals)
                A = float(np.sum((vals[1:] + vals[:-1]) / 2 * np.diff(us)))
                H = b + 1
                lhs = 4 * H * math.tanh(Xb / (4 * H))
                print(f"  {group} b={b} beta={beta}: X_b={Xb:.4e} lhs={lhs:.4e} A^2={A*A:.4e} ok={lhs <= A*A}")


if __name__ == "__main__":
    which = sys.argv[1:] or ["ht", "wd"]
    if "ent" in which:
        part_entropy()
    if "ht" in which:
        part_ht()
    if "wd" in which:
        part_wd()

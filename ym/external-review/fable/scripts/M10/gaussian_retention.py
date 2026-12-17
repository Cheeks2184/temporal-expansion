#!/usr/bin/env python3
"""M10 control model: Gaussian lattice field with block-average + noise retention.

Purpose (external review, track M10).  The project's criteria LD/LO/ED ask for a
log-Sobolev inequality for a *retained* (blocked, noised) lattice law at a fixed
physical block scale, uniformly in the parent cutoff and in the volume.  A
Gaussian field is the one model where every quantity is computable:

  * parent field: periodic lattice of side n_f = L*B, covariance (-Lap + m_f^2)^-1
  * retained field on the lattice of side L (block factor B plays D_N/D_k):
        phi_ret(X) = B^{(d-2)/2} * mean_{x in block X} phi(x) + sigma * xi_X
  * for a Gaussian law N(0, S) and the Euclidean gradient form the optimal
    log-Sobolev constant in  Ent(f^2) <= 2 C E(f)  is C = lambda_max(S)
    (Bakry-Emery, sharp on exponentials of linear functions).

Reported, for massive and massless parents:
  C_LS        = top eigenvalue of the retained covariance
  rate_cov    = exponential decay rate per retained site of the retained
                covariance (zero transverse momentum), from an effective mass
  rate_prec   = exponential decay rate per retained site of the retained
                PRECISION matrix (the "interaction" of the retained law)
  capped-tilt = lower bound on the normalised defect sup_u D_{eta,C}(u) of
                entropy-volume.md (2) over tilts with |grad log u| <= Bcap,
                per retained site, from one Fourier mode.

Nothing here is a Yang-Mills computation.  numpy only, single thread.
"""
import sys
import numpy as np


def retained_spectrum(d, L, B, m_f, sigma):
    """Fourier symbol of the retained covariance on the L^d retained torus."""
    n = L * B
    k = 2 * np.pi * np.fft.fftfreq(n)
    lap1 = 2 - 2 * np.cos(k)
    if d == 1:
        lap = lap1
    elif d == 2:
        lap = lap1[:, None] + lap1[None, :]
    else:
        raise ValueError("d must be 1 or 2")
    with np.errstate(divide="ignore"):
        chat = 1.0 / (lap + m_f * m_f)
    if m_f == 0.0:
        chat.flat[0] = 0.0  # massless: drop the non-normalisable zero mode
    # block average = convolution with a box, then decimation by B
    box1 = np.zeros(n)
    box1[:B] = 1.0 / B
    b1 = np.fft.fft(box1)
    if d == 1:
        qhat2 = np.abs(b1) ** 2
    else:
        qhat2 = (np.abs(b1) ** 2)[:, None] * (np.abs(b1) ** 2)[None, :]
    smooth = np.real(np.fft.ifftn(chat * qhat2))  # box*box*C in real space
    if d == 1:
        dec = smooth[::B]
    else:
        dec = smooth[::B, ::B]
    scale = float(B) ** (d - 2)
    shat = np.real(np.fft.fftn(dec)) * scale + sigma * sigma
    return shat  # eigenvalues of the retained covariance, indexed by momentum


def effective_rate(corr, lo, hi):
    """cosh effective mass of a periodic even correlator between lo and hi."""
    rates = []
    for x in range(lo, hi):
        num = corr[x - 1] + corr[x + 1]
        den = 2 * corr[x]
        if den != 0 and num / den > 1:
            rates.append(np.arccosh(num / den))
    return (min(rates), max(rates)) if rates else (float("nan"), float("nan"))


def report(d, L, B, m_f, sigma, Ccap=None, Bcap=1.0):
    shat = retained_spectrum(d, L, B, m_f, sigma)
    lam_max = shat.max()
    # retained covariance and precision projected to zero transverse momentum
    if d == 1:
        cov_line = np.real(np.fft.ifft(shat - sigma * sigma))
        prec_hat = 1.0 / shat
        if m_f == 0.0:
            prec_hat.flat[0] = 0.0
        prec_line = np.real(np.fft.ifft(prec_hat))
    else:
        cov_line = np.real(np.fft.ifft(shat[:, 0] - sigma * sigma))
        prec_hat = 1.0 / shat
        if m_f == 0.0:
            prec_hat.flat[0] = 0.0
        # precision matrix entry A(X,0) along the first axis (not projected)
        prec_line = np.real(np.fft.ifftn(prec_hat))[:, 0]
    lo, hi = max(2, L // 8), L // 2 - 1
    rc = effective_rate(cov_line, lo, hi)
    # decay of |precision| : slope of log|A(X)| over a short window near the origin
    xs = np.arange(2, min(9, L // 2))
    ys = np.log(np.abs(prec_line[xs]) + 1e-300)
    rp = -np.polyfit(xs, ys, 1)[0]
    # first nonzero mode (Poincare constant on a massless torus)
    flat = np.sort(shat.ravel())[::-1]
    lam1 = flat[0]
    out = dict(d=d, L=L, B=B, m_f=m_f, C_LS=lam_max, rate_cov=rc, rate_prec=rp)
    if Ccap is not None:
        # tilt u^2 = exp(a.x), a = 2*Bcap*cos(K.X): |grad log u| <= Bcap,
        # (Ent - 2C E)/E[u^2] = (1/2) a^T (S - C) a = Bcap^2 (lam_K - C) L^d
        # (for the uniform mode cos = 1 the value is 2 Bcap^2 (lam_0 - C) L^d).
        out["defect_per_site"] = Bcap * Bcap * max(lam1 - Ccap, 0.0)
    return out


def main():
    np.set_printoptions(precision=5, suppress=True)
    sigma = 1.0
    print("== A. units: fixed physical mass, fixed retained lattice, parent refined ==")
    print("   retained sites per unit length D_k = 4, physical mass M = 2 (rate per")
    print("   retained site should be M/D_k = 0.5); parent refinement B = D_N/D_k")
    print("   d  L   B    m_f        C_LS      rate_cov(min,max)    rate*D_k   rate_prec")
    for d in (1, 2):
        for B in (1, 2, 4, 8, 16):
            L = 64 if d == 1 else 32
            Dk, M = 4.0, 2.0
            m_f = M / (Dk * B)
            r = report(d, L, B, m_f, sigma)
            print(f"   {d} {L:3d} {B:3d} {m_f:8.5f} {r['C_LS']:10.4f}   "
                  f"({r['rate_cov'][0]:.4f},{r['rate_cov'][1]:.4f})   "
                  f"{r['rate_cov'][0]*Dk:8.4f}   {r['rate_prec']:8.4f}")
    print()
    print("== B. volume dependence at fixed block factor B = 4 ==")
    print("   massive (m_f = 0.125, i.e. 0.5 per retained site) versus massless parent")
    print("   d   L    C_LS(massive)  rate_prec(massive)   C_LS(massless)  C/L^2    rate_prec(massless)")
    for d in (1, 2):
        for L in (8, 16, 32, 64, 128):
            if d == 2 and L > 64:
                continue
            rm = report(d, L, 4, 0.125, sigma)
            r0 = report(d, L, 4, 0.0, sigma)
            print(f"   {d} {L:4d}   {rm['C_LS']:10.4f}     {rm['rate_prec']:8.4f}          "
                  f"{r0['C_LS']:12.4f}  {r0['C_LS']/L**2:7.4f}     {r0['rate_prec']:8.4f}")
    print()
    print("== C. entropy-volume.md (2): capped-tilt defect per retained site ==")
    print("   C fixed at 6.0 (above the massive constant 5.0), cap |grad log u| <= 1")
    print("   d   L    defect/L^d (massive)   defect/L^d (massless)")
    for d in (1, 2):
        for L in (8, 16, 32, 64, 128):
            if d == 2 and L > 64:
                continue
            rm = report(d, L, 4, 0.125, sigma, Ccap=6.0)
            r0 = report(d, L, 4, 0.0, sigma, Ccap=6.0)
            print(f"   {d} {L:4d}        {rm['defect_per_site']:10.4f}            "
                  f"{r0['defect_per_site']:12.4f}")
    print()
    print("== D. fraction of retained modes with eigenvalue above C (massless, B=4, d=2) ==")
    for L in (16, 32, 64):
        shat = retained_spectrum(2, L, 4, 0.0, sigma)
        for C in (6.0, 20.0, 100.0):
            frac = np.mean(shat > C)
            print(f"   L={L:3d}  C={C:6.1f}  fraction of modes with lambda > C = {frac:.5f}"
                  f"   sum (lambda-C)_+ / L^2 = {np.sum(np.clip(shat-C,0,None))/L**2:.4f}")


if __name__ == "__main__":
    sys.exit(main())

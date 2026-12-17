#!/usr/bin/env python3
"""Independent numerical check of the planar-curl computation in
ym/reviews/mesoscopic-markov.md, sections 1-2.

Objects (one Lie colour, scaled units in which the 4D lattice Maxwell
curvature is the standard Gaussian on exact two-forms):

  s(p)   = sum_{i=1..3} |e^{i p_i} - 1|^2      (3D lattice Laplacian symbol)
  f(s)   = sqrt(s (s+4))                       (equal-time precision symbol)
  K      = f(S),  C = 1/f(S)                   (precision / covariance on
                                               spatial cycle currents)
  psi(x) = prod_i b(x_i / L),  b a smooth bump supported in (0,1)
  u      = (D_2^* psi, -D_1^* psi, 0)          ("planar curl", vanishes on all
                                               direction-3 links)
  v      = u translated by 4L in direction 3

Checks:
  (a) the one-dimensional integral int dq/(2 pi) 1/(s+2-2cos q) = 1/f(s);
  (b) the Stieltjes formula f(s) = s + 2 - (1/pi) int_0^4 sqrt(t(4-t))/(s+t) dt;
  (c) scalings (4): |u|^2 <= C L, <u,Su> <= C/L, <u,Cu> <= C L^2, <u,Ku> = O(1);
  (d) the claim <u,Kv> <= -c0 < 0 uniformly in L, and the scale-free
      correlation  rho = <u,Kv>/<u,Ku>;
  (e) dependence of the cross term on the separation, to see the power law;
  (f) the same cross term for the *local* (Markov) precision S+2: exactly 0.

The torus used for the FFT has side N >= 12 L so that periodic images are
negligible (the cross kernel decays like distance^-6 for these dipole-free
currents); N is printed.
"""
import numpy as np


def bump(t):
    out = np.zeros_like(t, dtype=float)
    m = (t > 0) & (t < 1)
    out[m] = np.exp(-1.0 / (t[m] * (1.0 - t[m])))
    return out / np.exp(-4.0)  # normalise b(1/2) = 1


def check_identities():
    print("(a),(b) one-dimensional identities")
    q = (np.arange(400000) + 0.5) * 2 * np.pi / 400000
    th = (np.arange(400000) + 0.5) * np.pi / 400000
    t = 2 - 2 * np.cos(th)  # dt = sqrt(t(4-t)) dtheta
    for s in [0.01, 0.3, 1.0, 5.0, 12.0]:
        lhs = np.mean(1.0 / (s + 2 - 2 * np.cos(q)))
        f = np.sqrt(s * (s + 4))
        # (1/pi) int_0^4 sqrt(t(4-t))/(s+t) dt = (1/pi) int_0^pi t(4-t)/(s+t) dtheta
        st = np.mean(t * (4 - t) / (s + t))
        print(f"  s={s:6.2f}: int dq/2pi 1/(s+2-2cos q) = {lhs:.10f}, 1/f = {1/f:.10f};"
              f"  s+2-Stieltjes = {s + 2 - st:.10f}, f = {f:.10f}")


def fields(L, N, shift):
    idx = np.arange(N)
    b1 = bump(idx / L)
    psi = b1[:, None, None] * b1[None, :, None] * b1[None, None, :]
    # forward difference (D_i g)(x) = g(x+e_i) - g(x); adjoint (D_i^* g)(x) = g(x-e_i) - g(x)
    def Dstar(g, ax):
        return np.roll(g, 1, axis=ax) - g
    u1 = Dstar(psi, 1)
    u2 = -Dstar(psi, 0)
    v1 = np.roll(u1, shift, axis=2)
    v2 = np.roll(u2, shift, axis=2)
    return psi, (u1, u2), (v1, v2)


def symbols(N):
    p = 2 * np.pi * np.fft.fftfreq(N)
    c = 2 - 2 * np.cos(p)
    s = c[:, None, None] + c[None, :, None] + c[None, None, :]
    return s


def forms(L, N, shift, s=None):
    if s is None:
        s = symbols(N)
    f = np.sqrt(s * (s + 4))
    psi, u, v = fields(L, N, shift)
    U = [np.fft.fftn(c) for c in u]
    Vv = [np.fft.fftn(c) for c in v]
    def form(A, B, mult):
        tot = 0.0
        for a, b_ in zip(A, B):
            tot += np.sum(np.conj(a) * mult * b_).real
        return tot / N ** 3
    one = np.ones_like(s)
    finv = np.zeros_like(f)
    finv[f > 0] = 1.0 / f[f > 0]  # zero mode dropped: hat u(0) = 0 for a curl
    # divergence check: sum_i D_i^* u_i = 0
    div = (np.roll(u[0], 1, axis=0) - u[0]) + (np.roll(u[1], 1, axis=1) - u[1])
    res = dict(
        L=L, N=N, shift=shift,
        norm2=form(U, U, one), uSu=form(U, U, s), uCu=form(U, U, finv),
        uKu=form(U, U, f), uKv=form(U, Vv, f), uLocv=form(U, Vv, s + 2),
        div=np.abs(div).max(), u0=abs(U[0][0, 0, 0]) + abs(U[1][0, 0, 0]),
    )
    return res


def main():
    check_identities()
    print("\n(c),(d) scalings and the cross term at separation 4L")
    print("   L    N   |u|^2/L   L<u,Su>  <u,Cu>/L^2    <u,Ku>     <u,Kv>   rho=<u,Kv>/<u,Ku>  <u,(S+2)v>  max|div u|")
    # N = 12 L up to L = 12, N = 10 L at L = 16 (keeps peak memory below ~1 GB;
    # an exploratory run with L = 20, N = 240 gave the same numbers but used 2.3 GB)
    for L in [4, 6, 8, 12, 16]:
        N = 12 * L if L <= 12 else 10 * L
        r = forms(L, N, 4 * L)
        print(f"  {L:3d} {N:4d}  {r['norm2']/L:8.5f}  {L*r['uSu']:8.5f}  {r['uCu']/L**2:9.6f}  "
              f"{r['uKu']:9.6f}  {r['uKv']:+.4e}   {r['uKv']/r['uKu']:+.4e}        "
              f"{r['uLocv']:+.1e}   {r['div']:.1e}")
    print("\n(e) separation dependence at L = 8 (torus N = 160): shift, <u,Kv>, <u,Kv>*(shift/L)^6")
    L, N = 8, 160
    s = symbols(N)
    for mult in [2, 3, 4, 6, 8]:
        r = forms(L, N, mult * L, s)
        print(f"  shift={mult}L  <u,Kv>={r['uKv']:+.6e}   times (shift/L)^6 = {r['uKv']*mult**6:+.4f}")
    print("\n   torus-size sensitivity at L=8, shift=4L:")
    for N in [64, 96, 128, 160]:
        r = forms(L, N, 4 * L)
        print(f"  N={N:4d}  <u,Kv>={r['uKv']:+.6e}  <u,Ku>={r['uKu']:.8f}")


if __name__ == "__main__":
    main()

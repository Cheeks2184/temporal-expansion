"""Referee checks of note 84 (B24), parameters a = L = 1, T = 0.4 (b = 1/2).

1. eta by three independent routes: elliptic integral (mpmath), direct quadrature of the
   Schwarz-Christoffel integral, and a walk-on-spheres Monte Carlo estimate of the harmonic measure.
2. Corner values of the rectangle map and the claim phase(-infinity) = pi on the outer edge.
3. Scalar oscillatory estimate  sup_xi | int kappa(t) exp(i n phi(t) - i xi t) dt | <= C n^(-1/2),
   dense scan in xi (the note's script samples only 8 frequencies).  Also without the zero P.
4. Lower-bound family: I_n = int_0^inf e^{ak} |Ghat_n(k)|^2 (1+k/N)^2 dk must stay O(1); then tabulate
   W_n / [eps_n^eta / log(1/eps_n)^((1-eta)/2)].
"""
import numpy as np
import mpmath as mp
from math import pi, exp, log, sqrt, cosh, asin
import random

a = 1.0; L = 1.0; T = 0.4; b = a / 2
u = exp(-pi * L / b)
K = float(mp.ellipk(u)); Kc = float(mp.ellipk(1 - u))
h = Kc / K; V = pi / h
print(f"u={u:.6e} K(u)={K:.8f} K(1-u)={Kc:.8f} h={h:.8f} V={V:.8f}")

# ---- 1. eta ----
eta_ell = float(mp.ellipf(mp.asin(mp.e ** (-mp.pi * T / (2 * b))), u) / mp.ellipk(u))
w = mp.e ** (mp.pi * T / b)
eta_sc = float(mp.quad(lambda s: 1 / (2 * mp.ellipk(u) * mp.sqrt(s * (s - u) * (s - 1))), [w, 10 * w, mp.inf]))
print(f"eta elliptic = {eta_ell:.8f}   eta SC quadrature = {eta_sc:.8f}   note: 0.18365, log power {(1-eta_ell)/2:.5f}")

# corner values of F
F1 = mp.quad(lambda s: 1 / (2 * mp.ellipk(u) * mp.sqrt(s * (s - u) * (s - 1))), [1, 2, 10, mp.inf])
Fslit = mp.quad(lambda s: 1 / (2 * mp.ellipk(u) * mp.sqrt(s * (s - u) * (1 - s))), [u, (u + 1) / 2, 1])
Fleft = mp.quad(lambda s: 1 / (2 * mp.ellipk(u) * mp.sqrt(s * (u - s) * (1 - s))), [0, u / 2, u])
print("corner checks: F(1) =", mp.nstr(F1, 10), " slit height =", mp.nstr(Fslit, 10), "(h=%.8f)" % h, " left gap length =", mp.nstr(Fleft, 10))

# walk on spheres: start at T on the centre line, domain = strip |Im z|<b minus slit [-L,0]
def wos(n_walks, tol=1e-4, seed=1):
    rng = random.Random(seed)
    hits = 0
    for _ in range(n_walks):
        x, y = T, 0.0
        while True:
            d_edge = b - abs(y)
            if x < -L: d_slit = sqrt((x + L) ** 2 + y * y)
            elif x > 0: d_slit = sqrt(x * x + y * y)
            else: d_slit = abs(y)
            d = min(d_edge, d_slit)
            if d < tol:
                hits += d_slit < d_edge
                break
            th = rng.random() * 2 * pi
            x += d * np.cos(th); y += d * np.sin(th)
    return hits / n_walks
nw = 200000
est = wos(nw)
print(f"eta walk-on-spheres ({nw} walks) = {est:.4f} +- {sqrt(est*(1-est)/nw):.4f}")

# ---- 3. oscillatory estimate on the outer edge ----
t = np.linspace(-14, 14, 560001)
dt = t[1] - t[0]
r = np.exp(pi * t / b)
coef = pi ** 2 / (2 * b * Kc)
speed = coef * np.sqrt(r / ((r + u) * (1 + r)))           # |phi'|
phi = np.concatenate([[0], np.cumsum((speed[1:] + speed[:-1]) / 2) * dt])
print("\nedge phase total = %.10f (pi = %.10f)" % (phi[-1], pi), "  stationary curvature at t = -L/2:",
      t[np.argmax(speed)])
z = t + 1j * b
x0 = -L / 2
chi = np.exp(-t * t / 2)
kappa_P = ((z - x0) ** 2 + b * b) * np.exp(-z * z) / ((z - T) * chi)
kappa_bare = np.exp(-z * z) / ((z - T) * chi)
peak = speed.max()
print("  n     sqrt(n)*sup_xi|I_P|   n^(1/3)*sup_xi|I_bare|   sqrt(n)*sup_xi|I_bare|")
for n in (8, 16, 32, 64, 128, 256, 512, 1024, 2048):
    xis = np.linspace(-0.3 * n * peak, 1.3 * n * peak, 1401)
    bestP = bestB = 0.0
    base = np.exp(1j * n * phi)
    for xi in xis:
        e = base * np.exp(-1j * xi * t)
        bestP = max(bestP, abs((kappa_P * e).sum() * dt))
        bestB = max(bestB, abs((kappa_bare * e).sum() * dt))
    print(f" {n:5d}   {sqrt(n)*bestP:10.5f}        {n**(1/3)*bestB:10.5f}            {sqrt(n)*bestB:10.5f}")

# ---- 4. lower-bound family ----
print("\nlower-bound family (M = 4):")
tt = np.linspace(-9, 9, 2 ** 16, endpoint=False); d = tt[1] - tt[0]
rr = np.exp(pi * tt / b)
sp = coef * np.sqrt(rr / ((rr + u) * (1 + rr)))
# Phi(t) = int_t^inf |phi'|  (0 at +inf, pi at -inf)
cum = np.concatenate([[0], np.cumsum((sp[1:] + sp[:-1]) / 2) * d])
Phi = (cum[-1] - cum) + coef * np.exp(-pi * tt[-1] / (2 * b)) * (2 * b / pi)   # tiny tail beyond grid
zz = tt + 1j * b
M = 4.0
rows = []
kgrid = 2 * pi * np.fft.fftfreq(len(tt), d)
for n in (1, 2, 4, 8, 16, 32, 64, 128, 256):
    N = n + 1
    # cosh(nV + i n Phi)/cosh(nV) computed stably
    Hn = (np.exp(1j * n * Phi) + np.exp(-2 * n * V) * np.exp(-1j * n * Phi)) / (1 + np.exp(-2 * n * V))
    Gedge = np.exp(-zz * zz) * Hn
    # e^{bk} Ghat(k) = (1/2pi) int G(t+ib) e^{ikt} dt  -> use ifft-like sum with +ikt
    ft = np.fft.ifft(Gedge) * len(tt) * d / (2 * pi) * np.exp(1j * kgrid * tt[0])
    pos = kgrid > 0
    order = np.argsort(kgrid[pos]); k = kgrid[pos][order]; amp2 = np.abs(ft[pos][order]) ** 2
    dk = k[1] - k[0]
    I_n = (amp2 * (1 + k / N) ** 2).sum() * dk
    edge_l2 = (np.abs(Gedge) ** 2).sum() * d / (2 * pi)      # Plancherel total (both signs of k)
    neg_mass = (np.abs(ft[kgrid < 0]) ** 2).sum() * dk
    c2 = (M - 1) / I_n
    c = sqrt(c2)
    v2 = c2 * (amp2 * np.exp(-2 * b * k) * (1 + k / N) ** 2).sum() * dk   # ||v_n||^2
    A = c / (sqrt(N) * (1 + v2))
    eps = A / cosh(n * V)                                       # exact sup on the slit, attained at t=0
    Wn = A * exp(-T * T) * np.cosh(n * V * (1 - eta_ell)) / np.cosh(n * V)
    pred = eps ** eta_ell / (1 + log(1 / eps)) ** ((1 - eta_ell) / 2)
    plain = eps ** eta_ell
    rows.append((n, I_n, eps, Wn, Wn / pred, Wn / plain))
    print(f" n={n:4d}  I_n={I_n:8.4f}  edge L2 mass={edge_l2:.4f} (k<0 part {neg_mass:.2e})  eps={eps:.3e}  W={Wn:.3e}  "
          f"W/[eps^eta/log^((1-eta)/2)]={Wn/pred:.4f}   W/eps^eta={Wn/plain:.4f}")

"""Note 74 (B19): moment growth for the tail exp(-a x/log(e+x)^gamma) and the Denjoy-Carleman sum."""
import numpy as np
from math import log, e, pi
x = np.exp(np.linspace(-12, 60, 2_000_001))            # log grid
lx = np.log(x); dl = lx[1]-lx[0]
for gamma in (0.0, 0.5, 1.0, 1.5):
    phi = x/np.log(e+x)**gamma
    logw = -phi + lx                                   # density exp(-phi) dx = exp(-phi) x dlog x
    Z = np.log(np.exp(logw - logw.max()).sum()*dl) + logw.max()
    out = []
    partial = 0.0
    for n in range(1, 2001):
        ex = 2*n*np.log1p(x) + logw
        m = ex.max()
        logM = 0.5*(np.log(np.exp(ex-m).sum()*dl) + m - Z)
        root = np.exp(logM/n)
        partial += 1/root
        if n in (10, 100, 1000, 2000):
            out.append((n, root/(n*log(e+n)**gamma), partial))
    print("gamma=%.1f" % gamma, "  ".join("n=%d: M_n^(1/n)/(n log^g n)=%.3f, sum_{k<=n} M_k^(-1/k)=%.3f" % o for o in out))
# Paley-Wiener / Ingham log-integral for the same weights: int^X phi(x)/x^2 dx
for gamma in (0.5, 1.0, 1.5, 2.0):
    vals = []
    for X in (1e3, 1e6, 1e12, 1e24):
        g = np.exp(np.linspace(0, log(X), 400001)); d = log(X)/400000
        vals.append(((1/np.log(e+g)**gamma).sum()*d))
    print("gamma=%.1f  int_1^X dx/(x log(e+x)^gamma) for X=1e3,1e6,1e12,1e24:" % gamma, ["%.3f" % v for v in vals])

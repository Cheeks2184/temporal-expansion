#!/usr/bin/env python3
"""Diagnostics for m7_star_lattice.py: gradient check, symmetry and step-size dependence of the
finite-difference Hessian at the single-link saddle, and a larger Lanczos run.
Usage: python3 m7_diag.py N"""
import sys, math, importlib, numpy as np
sys.argv = [sys.argv[0], sys.argv[1] if len(sys.argv) > 1 else "5", "3"]
m = importlib.import_module("m7_star_lattice")
n = m.n
U = m.saddle_config()
# gradient check at a generic point
W = m.retract(m.star_config(), m.random_tangent(0.1))
X = m.random_tangent(1.0)
for e in (1e-3, 1e-4, 1e-5):
    fd = (m.action(m.retract(W, e * X)) - m.action(m.retract(W, -e * X))) / (2 * e)
    print(f"gradient check eps={e:g}: FD dS = {fd:.10f}   <X,grad> = {m.inner(X, m.grad(W)):.10f}")
X = m.random_tangent(1.0); X /= math.sqrt(m.inner(X, X))
Y = m.random_tangent(1.0); Y /= math.sqrt(m.inner(Y, Y))
for e in (1e-2, 1e-3, 1e-4, 1e-5):
    a = m.inner(X, m.hess_vec(U, Y, eps=e)); b = m.inner(Y, m.hess_vec(U, X, eps=e))
    print(f"saddle Hessian symmetry eps={e:g}: <X,HY> = {a:.10f}  <Y,HX> = {b:.10f}  diff = {a-b:.2e}")
for e in (1e-3, 1e-5):
    def hv(Uc, Xc, eps=e, _h=m.hess_vec):
        return _h(Uc, Xc, eps=eps)
    old = m.hess_vec
    m.hess_vec = hv
    ev, low = m.lanczos_lowest(U, k=160)
    m.hess_vec = old
    print(f"Lanczos k=160, eps={e:g}: lowest Ritz values {np.array2string(ev[:6], precision=8)}")

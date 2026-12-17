"""Track M1b: convergence check of the |u.J| sphere quadrature used in
b_free_scalar.py (the integrand changes sign at small M t, so the absolute
moment is the only quantity whose quadrature error is not controlled by the
Ward identity).  Also locates the sign change for the massless field.
Run:  ~/.cache/ym-research/ym-venv/bin/python b_quadrature_check.py
"""
import math
import mpmath as mp
import b_free_scalar as B

for M, t in ((0.0, 1.0), (1.0, 0.5), (1.0, 4.0), (1.0, 32.0)):
    out = []
    for panels in (24, 48, 96, 384):
        _, a = B.sphere_moments(M, t, panels=panels)
        norm = float(B.C_scaled(M, t, True) * mp.sqrt(B.C_scaled(M, 2 * t, True)))
        out.append(a / norm)
    print(f"M={M} t={t}: L with 24/48/96/384 panels =", " ".join(f"{v:.8f}" for v in out))

# sign structure of u.J(theta) for the massless field at t=1
prev = None
for k in range(1, 2000):
    th = math.pi * k / 2000
    v, _ = B.uJ_scaled(0.0, 1.0, th)
    if prev is not None and (v > 0) != (prev > 0):
        print(f"massless u.J changes sign near theta = {th:.4f} rad ({math.degrees(th):.2f} deg)")
    prev = v

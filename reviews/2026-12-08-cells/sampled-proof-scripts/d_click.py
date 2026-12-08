"""Referee check of note 68 (B17): M >= exp[-2 pi Omega (T-a)(T-b)/(b-a)] for a certain later click.

Worst case for p=1 is the rank-one effect |psi_T><psi_T| (any effect with A psi_T = psi_T dominates it),
so P(t) = |mu_hat(T-t)|^2 with mu the energy distribution.  Minimise the early maximum over ALL
probability measures on an energy grid with prescribed mean Omega by linear programming and compare
with the claimed floor.  A value below the floor would be a counterexample."""
import numpy as np
from math import pi, exp, atan, log
from scipy.optimize import linprog

a, b, T = 0.0, 1.0, 2.0
coef = 2 * pi * (T - a) * (T - b) / (b - a)

# harmonic measure limit used in the note
for y in (1e-1, 1e-2, 1e-3, 1e-4):
    w = (atan((T - a) / y) - atan((T - b) / y)) / pi
    print(f"y={y:.0e}: y/omega(y) = {y/w:.8f}   limit pi(T-a)(T-b)/(b-a) = {pi*(T-a)*(T-b)/(b-a):.8f}")

E = np.linspace(0, 60, 1201)
s = np.linspace(T - b, T - a, 81)
angles = np.linspace(0, 2 * pi, 32, endpoint=False)
print("\n Omega   LP-min early max M   claimed floor   ratio M/floor   -ln M / Omega  (floor slope %.3f)" % coef)
for Om in (0.05, 0.1, 0.2, 0.4, 0.8, 1.2, 1.6, 2.0, pi):
    C = np.cos(np.outer(s, E))
    S = -np.sin(np.outer(s, E))
    rows = []
    for th in angles:
        rows.append(np.cos(th) * C + np.sin(th) * S)
    A_ub = np.vstack(rows)
    A_ub = np.hstack([A_ub, -np.ones((A_ub.shape[0], 1))])
    b_ub = np.zeros(A_ub.shape[0])
    A_eq = np.vstack([np.append(np.ones_like(E), 0), np.append(E, 0)])
    b_eq = np.array([1.0, Om])
    c = np.zeros(len(E) + 1); c[-1] = 1
    res = linprog(c, A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=b_eq,
                  bounds=[(0, None)] * len(E) + [(0, None)], method="highs")
    w = res.x[:-1]
    fine = np.linspace(T - b, T - a, 4001)
    M = (np.abs(np.exp(-1j * np.outer(fine, E)) @ w) ** 2).max()
    floor = exp(-coef * Om)
    print(f" {Om:5.3f}   {M:.6e}        {floor:.6e}    {M/floor:.3e}      {-log(M)/Om:.3f}")

# the note's product-state example
N = 4; nu = pi / (T - a); Om = N * nu / 2
print("\nnote example N=4: earlier max", np.cos(nu * (T - b) / 2) ** (2 * N), " floor", exp(-coef * Om))

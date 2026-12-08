"""Independent checks for note 36 (B9) and note 51 (B12)."""
from fractions import Fraction as Fr
from math import factorial, pi, exp
import numpy as np

# ---------------- B9: released chain by direct ODE integration, compared with J_{2d}(2x) -------------
def series(d, x, terms=40):
    return sum((-1) ** k * x ** (2 * d + 2 * k) / (factorial(k) * factorial(2 * d + k)) for k in range(terms))

# direct integration of u'' = u_{n+1}-2u_n+u_{n-1} on a ring big enough that nothing wraps (RK4)
N = 81
u = np.zeros(N); u[N // 2] = 1.0; v = np.zeros(N)
def acc(u):
    return np.roll(u, 1) - 2 * u + np.roll(u, -1)
dt = 1e-3
steps = 1000
minima = np.full(N, np.inf)
mono_ok = True
prev = u.copy()
for s in range(steps):
    k1u, k1v = v, acc(u)
    k2u, k2v = v + dt / 2 * k1v, acc(u + dt / 2 * k1u)
    k3u, k3v = v + dt / 2 * k2v, acc(u + dt / 2 * k2u)
    k4u, k4v = v + dt * k3v, acc(u + dt * k3u)
    u = u + dt / 6 * (k1u + 2 * k2u + 2 * k3u + k4u)
    v = v + dt / 6 * (k1v + 2 * k2v + 2 * k3v + k4v)
    # off-origin sites must increase
    off = np.arange(N) != N // 2
    if s > 5 and np.any((u - prev)[off][np.abs(np.arange(N)[off] - N // 2) <= 6] <= 0):
        mono_ok = False
    prev = u.copy()
print("B9: ODE vs Bessel series at x=1, sites 0..6")
for d in range(7):
    print(f"   d={d}: ODE {u[N//2+d]:.12e}  series {series(d,1.0):.12e}")
print("   off-origin monotone increase on 0<x<=1 for d<=6 (ODE):", mono_ok)
print("   u_0(1)=J_0(2)=%.6f > 2/9=%.6f" % (series(0, 1.0), 2 / 9))
thr = 1e-6
print("   sites above A/1e6 at x=1:", [d for d in range(12) if series(d, 1.0) > thr],
      " factorial bound at d=5:", (1 / factorial(10)) * exp(1 / 11))
lo, hi = 0.5, 1.0
for _ in range(60):
    mid = (lo + hi) / 2
    if series(4, mid) > thr: hi = mid
    else: lo = mid
print("   site-4 crossing x* = %.9f; note brackets [%.9f, %.9f]" % (lo, 11301971 / 16777216, 22603943 / 33554432))
# global bound check at a horizon beyond the early interval
def series2(d, x):
    term = 1.0
    for j in range(1, 2 * d + 1): term *= x / j
    tot = term
    for k in range(1, 120):
        term *= -x * x / (k * (2 * d + k)); tot += term
    return tot
X = 7.3
worst = max(abs(series2(d, x)) / (X ** (2 * d) / factorial(2 * d) * exp(X * X / (2 * d + 1)))
            for d in range(0, 30) for x in np.linspace(0.01, X, 300))
print("   max ratio |J_2d(2x)| / [X^2d/(2d)! exp(X^2/(2d+1))] for x<=X=7.3 :", worst)

# ---------------- B12 -------------------------------------------------------------------------------
# Laurent-polynomial matrices as dict {shift: n x n Fraction matrix}
def lmul(A, B):
    out = {}
    for sa, Ma in A.items():
        for sb, Mb in B.items():
            M = out.setdefault(sa + sb, [[Fr(0)] * len(Mb[0]) for _ in Ma])
            for i in range(len(Ma)):
                for j in range(len(Mb[0])):
                    M[i][j] += sum(Ma[i][k] * Mb[k][j] for k in range(len(Mb)))
    return {s: M for s, M in out.items() if any(any(r) for r in M)}

def support(A):
    return max((abs(s) for s in A), default=0)

def lscale(A, c): return {s: [[c * x for x in r] for r in M] for s, M in A.items()}
def ladd(A, B):
    out = {s: [r[:] for r in M] for s, M in A.items()}
    for s, M in B.items():
        if s in out:
            out[s] = [[a + b for a, b in zip(r1, r2)] for r1, r2 in zip(out[s], M)]
        else:
            out[s] = [r[:] for r in M]
    return {s: M for s, M in out.items() if any(any(r) for r in M)}

def rhombic(eta):
    # rows/cols: hub, upper, lower;  H/J = [[0,1+z,1-(1-eta)z],[1+1/z,0,0],[1-(1-eta)/z,0,0]]
    Z = lambda: [[Fr(0)] * 3 for _ in range(3)]
    H = {0: Z(), 1: Z(), -1: Z()}
    H[0][0][1] = Fr(1); H[1][0][1] = Fr(1); H[0][0][2] = Fr(1); H[1][0][2] = -(1 - eta)
    H[0][1][0] = Fr(1); H[-1][1][0] = Fr(1); H[0][2][0] = Fr(1); H[-1][2][0] = -(1 - eta)
    return H

H = rhombic(Fr(0))
H2 = lmul(H, H); H3 = lmul(H2, H)
print("\nB12: rhombic pi-flux chain: H^3 == 4H ?", H3 == lscale(H, Fr(4)), " range(H)=%d range(H^2)=%d" % (support(H), support(H2)))
eta = Fr(1, 20)
Hp = rhombic(eta); Hp2 = lmul(Hp, Hp)
P = {0: [[Fr(1), 0, 0], [0, Fr(1), 0], [0, 0, Fr(1)]]}
ok = True
for d in range(1, 7):
    P = lmul(P, Hp2)
    c = P.get(d, [[0]])[0][0]
    ok &= (c == eta ** d) and all(P.get(s, [[0]])[0][0] == 0 for s in P if abs(s) > d)
print("   perturbed: hub-hub coefficient of z^d in H^(2d) equals eta^d, zero beyond, d=1..6:", ok)

# Generic test of the converse:  A(z) = S(z) N S(z)^{-1} + c*I with unimodular S (det=1) has a constant
# characteristic polynomial; check that A^n lies in span{I..A^{n-1}} and powers never exceed (n-1)R.
import random
random.seed(7)
def unimodular(n, rng):
    # product of elementary Laurent matrices; inverse computed alongside
    I = lambda: {0: [[Fr(int(i == j)) for j in range(n)] for i in range(n)]}
    S, Sinv = I(), I()
    for _ in range(3):
        i, j = random.sample(range(n), 2)
        sh = random.choice([-1, 1]); c = Fr(random.randint(-2, 2) or 1)
        E = I(); E.setdefault(sh, [[Fr(0)] * n for _ in range(n)])[i][j] = c
        Einv = I(); Einv.setdefault(sh, [[Fr(0)] * n for _ in range(n)])[i][j] = -c
        S = lmul(S, E); Sinv = lmul(Einv, Sinv)
    return S, Sinv

for n in (2, 3, 4):
    S, Sinv = unimodular(n, random)
    # constant matrix with a Jordan block and distinct eigenvalue (non-diagonalisable allowed)
    C = [[Fr(0)] * n for _ in range(n)]
    for i in range(n): C[i][i] = Fr(1 if i < 2 else i)
    C[0][1] = Fr(1)
    A = lmul(lmul(S, {0: C}), Sinv)
    R = support(A)
    pw = [{0: [[Fr(int(i == j)) for j in range(n)] for i in range(n)]}]
    for k in range(1, 3 * n + 1): pw.append(lmul(pw[-1], A))
    sup = [support(p) for p in pw]
    print(f"   n={n}: range R={R}; supports of A^0..A^{3*n}: {sup};  max={max(sup)} <= (n-1)R={(n-1)*R}: {max(sup) <= (n-1)*R}")

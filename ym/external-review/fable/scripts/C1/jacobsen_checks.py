"""Track C1: independent arithmetic checks of the project's allegations against
arXiv:2506.00284v1 (D. C. Jacobsen), Sections 4, 5, Appendices A, F, G.

Exact rational arithmetic (fractions) plus floats for transcendental values.
Nothing is read from disk.
"""
from fractions import Fraction as F
from itertools import permutations, product
import math

# --- 1. SU(3) Haar moments of Re Tr U by my own Weyl-integration implementation.
# Weyl: int f dU = (1/3!) * CT[ |Vandermonde(z)|^2 f(z) ] on z1 z2 z3 = 1, where CT is the
# torus average.  A Laurent monomial z^e averages to 1 on {z1 z2 z3 = 1} iff e1 = e2 = e3.
# Represent Laurent polynomials as dict {(e1,e2,e3): coeff}.

def mul(p, q):
    r = {}
    for a, ca in p.items():
        for b, cb in q.items():
            k = (a[0] + b[0], a[1] + b[1], a[2] + b[2])
            r[k] = r.get(k, 0) + ca * cb
    return {k: v for k, v in r.items() if v != 0}

def sgn(perm):
    return (-1) ** sum(perm[i] > perm[j] for i in range(3) for j in range(i + 1, 3))

# Vandermonde = det(z_i^{j}) = sum_perm sgn * prod z_i^{perm(i)}
V = {}
for perm in permutations(range(3)):
    V[perm] = V.get(perm, 0) + sgn(perm)
Vbar = {tuple(-e for e in k): v for k, v in V.items()}
W = mul(V, Vbar)                                   # |Delta|^2
tr = {(1, 0, 0): 1, (0, 1, 0): 1, (0, 0, 1): 1}
trbar = {(-1, 0, 0): 1, (0, -1, 0): 1, (0, 0, -1): 1}
retr = {k: F(1, 2) for k in list(tr) + list(trbar)}  # Re Tr U = (chi + chibar)/2

def haar(p):
    tot = F(0)
    for k, v in mul(W, p).items():
        if k[0] == k[1] == k[2]:
            tot += v
    return tot / 6

one = {(0, 0, 0): F(1)}
mom = []
p = one
for k in range(5):
    mom.append(haar(p))
    p = mul(p, retr)
print("Haar moments of Re Tr U on SU(3), k=0..4:", [str(x) for x in mom])
print("  => int (Re Tr U)^3 dU =", mom[3], " paper (Lemma G.2.2) claims 11/(48 pi^2) =",
      11 / (48 * math.pi ** 2))
print("  => int X^2 dU with X = Re Tr U/3:", mom[2] / 9, " (project: 1/18)")
print("  => int |Tr U|^2 dU =", haar(mul(tr, trbar)), " int (Tr U)^3 dU =", haar(mul(tr, mul(tr, tr))),
      " int (Tr U)^2 conj(Tr U) dU =", haar(mul(tr, mul(tr, trbar))))

# --- 2. Section 4.2 / Appendix A.2-A.3 numbers.
beta = 640.0
g2 = 6 / beta
print("\nbeta = 640: g0^2 =", g2, " paper's surrogate 1.5 g0^2 =", 1.5 * g2)
print("  true sup|K_p| = 1 - exp(-1.5 beta) = 1 - exp(-960); exp(-960) =", math.exp(-960))
print("  paper's own bound 9/g0^2 + 40.5/g0^4 =", 9 / g2 + 40.5 / g2 ** 2)
A = 1.5
x = 12 * math.e ** 2 * A
print("  12 e^2 A =", x, " 1/(12 e^2 A) =", 1 / x, " (paper: 7.5e-3, then 'adopts' 9.5e-3)")
print("  sum_{n>=1} r^n < 1 iff r < 1/2, i.e. g0^2 <", 1 / (2 * x))
print("  at the adopted threshold g0^2 = 9.5e-3 the surrogate ratio is", x * 9.5e-3,
      "(> 1: the paper's own series diverges there)")
print("  link-sharing neighbours of a plaquette in d=4: 4 links * (2(d-1)-1) =", 4 * (2 * 3 - 1),
      " (paper uses 12)")

# --- 3. Lower bound on h = int |K| dU and staircase polymers.
# Chebyshev: P(X > 1/2) <= E X^2 / (1/4) = 2/9, and |K| >= 1 - exp(-beta/2) on {X <= 1/2}.
h_lb = (1 - 2 / 9) * (1 - math.exp(-beta / 2))
print("\nh >= (7/9)(1 - e^{-beta/2}) =", h_lb, " > 1/2:", h_lb > 0.5)
for n in (1, 5, 10, 20):
    print("  rooted staircase polymers of size", n, ": count 2^(n-1) =", 2 ** (n - 1),
          " absolute activity sum >=", 2 ** (n - 1) * h_lb ** n)

# brute-force the private-link property for all east/north staircases of length <= 8
def edges(sq):
    i, j = sq
    return {((i, j), 0), ((i, j + 1), 0), ((i, j), 1), ((i + 1, j), 1)}  # (base, direction)
ok = True
for n in range(1, 9):
    seen = set()
    for steps in product((0, 1), repeat=n - 1):
        sq = [(0, 0)]
        for s in steps:
            i, j = sq[-1]
            sq.append((i + 1, j) if s == 0 else (i, j + 1))
        seen.add(tuple(sq))
        for a in range(n):
            others = set().union(*[edges(sq[b]) for b in range(n) if b != a]) if n > 1 else set()
            if not (edges(sq[a]) - others):
                ok = False
    if len(seen) != 2 ** (n - 1):
        ok = False
print("  every square in every staircase (n<=8) has a private link, and the 2^(n-1) sets are distinct:", ok)

# --- 4. Section 5: beta_5 = 6a/g5^2 -> 0 as a -> 0 at fixed g5; e^{-c beta_5} -> 1.
for a in (1e-1, 1e-3, 1e-6):
    b5 = 6 * a / 1.0
    print("\na =", a, " beta_5 =", b5, " exp(-beta_5) =", math.exp(-b5),
          " sup|K_p| = 1-exp(-1.5 beta_5) =", 1 - math.exp(-1.5 * b5), end="")
print()
# factor two: (N_u+1) beta_5 with N_u a = pi R versus beta = 6 * 2 pi R / g5^2
R, g5sq, a = 1.0, 1.0, 1e-4
Nu = math.pi * R / a
print("(N_u+1) beta_5 =", (Nu + 1) * 6 * a / g5sq, "  beta = 12 pi R/g5^2 =", 12 * math.pi * R / g5sq)

# --- 5. Appendix F.3 counterexample: p=1, w=1/2, V=1 on [0, pi], Neumann-Dirichlet.
# -(1/w) psi'' + V psi = m^2 psi with psi = cos(y/2): m^2 = V + (1/w)(1/4)
print("\nF.3 example: lowest eigenvalue =", 1 + (1 / 0.5) * 0.25, " paper's claimed lower bound V_min/w_max =", 1 / 0.5)

# --- 6. Section 10.2: e^{a m n} T^n on H = diag(0, m).
m, a = 1.0, 0.1
for n in (1, 10, 100, 1000):
    print("n =", n, " e^{amn} T^n = diag(%.6g, %.6g)" % (math.exp(a * m * n) * 1.0, math.exp(a * m * n) * math.exp(-a * m * n)))

# --- 7. Section 8.1 / one-point function: <Phi_a> >= 6 e^{-9 beta} a^{-4} at fixed beta
print("\n6 e^{-9 beta} a^{-4} at beta=1, a=1e-2:", 6 * math.exp(-9) * 1e8)

# --- 8. Conditional variance counterexample used against 2602.0041v2 Lemma 5.10:
# Y fair Bernoulli{0,1}, X fair sign, g = Y X.  Var(g | Y) = Y, Var(g) = 1/2.
vals = [(y, x) for y in (0, 1) for x in (-1, 1)]
Eg = sum(F(y * x, 4) for y, x in vals)
Var = sum(F((y * x) ** 2, 4) for y, x in vals) - Eg ** 2
print("\nVar(YX) =", Var, "; Var(YX | Y=1) = 1 > Var(YX): pointwise monotonicity of conditional variance fails")

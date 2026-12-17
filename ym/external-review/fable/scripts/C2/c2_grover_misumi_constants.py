#!/usr/bin/env python3
"""Track C2, targets 2 and 4: arithmetic behind two attributions.

Target 2 (Grover, arXiv:2611.07400v1, Sec. III d, eqs. (3), (13), (14)).
  Grover's general-d statement:  a = 2^(d+1) - 1,
      Q(L,beta) = Z(2L,2beta) / Z(L,beta)^(2^(d+1)) >= 1 - 1/(2 a^2)
      ==>  gap > log 2 / beta_0  on every even hypercube of side >= L_0.
  The project's (P) in ym/reviews/lattice-frontier.md is Q_n = Z_{2n}/Z_n^16
  >= 1 - 1/450 with recursion u_{j+1} = 225 u_j^2 and rate log 2 / n.
  This script checks that those are exactly the d = 3 instance, that the
  telescoping identity Q = S_1^8 S_2^4 S_3^2 S_4 is an identity for any positive
  array, and compares Grover's total-ratio test with the project's one-axis test
  P(n) = Z(2n,2n,2n,2n)/Z(n,2n,2n,2n)^2 on a two-level toy trace.

Target 4 (Misumi, arXiv:2612.00849v1): omega_0 = 2 arcsinh(sin(pi/(2N))).
  The project states N*omega_0 = pi + O(N^-2). Checked numerically.

Exact rational arithmetic where possible; standard library only.
"""
import math
import random
from fractions import Fraction as F


def grover_instance():
    print("Target 2. Grover's constants at d = 3 (four Euclidean directions)")
    d = 3
    a = 2 ** (d + 1) - 1
    print("   a = 2^(d+1)-1 = %d ; exponent 2^(d+1) = %d ; powers %s sum to %d"
          % (a, 2 ** (d + 1), [2 ** i for i in range(d, -1, -1)], sum(2 ** i for i in range(d + 1))))
    thr = F(1, 2 * a * a)
    print("   threshold 1/(2a^2) = %s  -> Q >= %s" % (thr, 1 - thr))
    print("   recursion coefficient a^2 = %d" % (a * a))
    # Grover's step: intermediate purity >= 1 - a u, squared weights give
    # a^2 u^2 / (2 (1 - a u)^2) <= a^2 u^2 whenever u <= 1/(2 a^2).
    u = thr
    ok = F(a * a) * u * u / (2 * (1 - a * u) ** 2) <= F(a * a) * u * u
    print("   a^2u^2/(2(1-au)^2) <= a^2u^2 at u = 1/(2a^2): %s  (2(1-au)^2 = %s >= 1)"
          % (ok, 2 * (1 - a * u) ** 2))
    print("   j   u_j exact                      (1/a^2) 2^(-2^j)                 equal")
    for j in range(5):
        closed = F(1, a * a) * F(1, 2 ** (2 ** j))
        print("   %d   %-30s %-30s %s" % (j, u, closed, u == closed))
        u = F(a * a) * u * u
    # final Gibbs-weight step: a u_j / (1 - a u_j) < a^2 u_j <= 2^(-2^j)
    uj = F(1, a * a) * F(1, 2)
    print("   a u/(1-a u) < a^2 u at u = u_0: %s  => weight ratio <= 2^(-2^j) => gap > log2/beta_0"
          % (F(a) * uj / (1 - a * uj) < F(a * a) * uj))
    print()


def telescoping_identity():
    print("   Telescoping identity Q = S_1^8 S_2^4 S_3^2 S_4 for an arbitrary positive array")
    random.seed(20261217)
    table = {}

    def Z(*sides):
        if sides not in table:
            table[sides] = F(random.randint(1, 10 ** 6), random.randint(1, 10 ** 6))
        return table[sides]

    n = 3
    q = Z(2 * n, 2 * n, 2 * n, 2 * n) / Z(n, n, n, n) ** 16
    s1 = Z(2 * n, n, n, n) / Z(n, n, n, n) ** 2
    s2 = Z(2 * n, 2 * n, n, n) / Z(2 * n, n, n, n) ** 2
    s3 = Z(2 * n, 2 * n, 2 * n, n) / Z(2 * n, 2 * n, n, n) ** 2
    s4 = Z(2 * n, 2 * n, 2 * n, 2 * n) / Z(2 * n, 2 * n, 2 * n, n) ** 2
    print("   exact equality with random rational Z: %s" % (q == s1 ** 8 * s2 ** 4 * s3 ** 2 * s4))
    print("   (so, when every one-axis ratio is a purity <= 1, Q <= S_4 = the project's one-axis P)")
    print()


def two_level_comparison():
    print("   Two-level toy trace Z = 1 + x^V (V = product of the four sides), x^(8 n^4) = t")
    print("   t        one-axis P=(1+t^2)/(1+t)^2   Grover Q=(1+t^2)/(1+t^(1/8))^16   P>=.943  Q>=449/450")
    for t in (0.03, 0.0302, 1e-3, 1e-12, 1e-25, 1e-28, 1e-30):
        P = (1 + t * t) / (1 + t) ** 2
        Q = (1 + t * t) / (1 + t ** 0.125) ** 16
        print("   %-8g %.9f                  %.6e                    %-7s  %s"
              % (t, P, Q, P >= 0.943, Q >= 449 / 450))
    print("   -> on this toy the one-axis test at .943 passes from t ~ 0.03, while the total-ratio")
    print("      test at 449/450 needs t^(1/8) <~ 1.4e-4, i.e. t <~ 1.4e-31: the same framework,")
    print("      a much weaker seed. (Toy illustration only; no lattice data.)")
    print()


def misumi_scale():
    print("Target 4. Misumi: omega_0 = 2 arcsinh(sin(pi/(2N)))")
    print("   N        N*omega_0        (pi - N*omega_0) * N^2     pi^3/12 = %.6f" % (math.pi ** 3 / 12))
    for N in (2, 4, 8, 16, 64, 256, 1024):
        w = 2 * math.asinh(math.sin(math.pi / (2 * N)))
        print("   %-7d  %.9f      %.6f" % (N, N * w, (math.pi - N * w) * N * N))
    print("   -> N*omega_0 = pi - pi^3/(12 N^2) + ...: the free gap is pi/L in physical units,")
    print("      a Kaluza-Klein scale that vanishes as L = aN -> infinity.")


if __name__ == "__main__":
    grover_instance()
    telescoping_identity()
    two_level_comparison()
    misumi_scale()

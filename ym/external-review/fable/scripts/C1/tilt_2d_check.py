"""Track C1: special-case stress test of the project's "Gaussian tilt" bound (1) in
ym/reviews/lsi-claim.md section 4, the one ingredient of its obstruction (3) that is
NOT taken from Eriksson's 13 Dec 2026 manuscript (which uses a chessboard estimate
and needs 4 | L or 8 | L instead).

Claim (1):  mu[ exp(u beta sum_{p in F} s(U_p)) ] <= (1-u)^(-D|F|/2),  D = 2 n^2,
for G in U(n), any set F of distinct plaquettes, 0 <= u < 1.

Exactly solvable test bed: two-dimensional periodic L1 x L2 lattice.  There the
partition function with plaquette-dependent couplings b_p is
    Z(b) = sum_R prod_p a_R(b_p),   a_R(b) = (1/d_R) int exp(-b s(U)) chi_R(U) dU,
(torus, Euler characteristic 0), with
    U(1):  a_k(b) = e^{-b} I_k(b),                 k in Z,      D = 2
    SU(2): a_j(b) = e^{-b} 2 I_{2j+1}(b)/b,        2j = 0,1,..., D = 8
so the left side of (1) is Z(b')/Z(b) with b'_p = (1-u) beta on F and beta elsewhere;
on the 2D torus it depends on F only through |F|.
This tests the statement, not the proof, and only in d = 2 (abelian and SU(2)).
"""
import mpmath as mp

mp.mp.dps = 40


def a_u1(k, b):
    return mp.exp(-b) * mp.besseli(k, b)


def a_su2(twoj, b):
    return mp.exp(-b) * 2 * mp.besseli(twoj + 1, b) / b


def ratio(group, npl, nF, beta, u):
    bt = (1 - u) * beta
    num = den = mp.mpf(0)
    if group == "U1":
        K = int(20 + 12 * mp.sqrt(beta) + beta)
        for k in range(-K, K + 1):
            num += a_u1(k, bt) ** nF * a_u1(k, beta) ** (npl - nF)
            den += a_u1(k, beta) ** npl
    else:
        K = int(20 + 12 * mp.sqrt(beta) + beta)
        for twoj in range(0, K + 1):
            num += a_su2(twoj, bt) ** nF * a_su2(twoj, beta) ** (npl - nF)
            den += a_su2(twoj, beta) ** npl
    return num / den


worst = {}
count = 0
for group, D in (("U1", 2), ("SU2", 8)):
    w = mp.mpf(0)
    arg = None
    for (L1, L2) in ((2, 2), (2, 3), (3, 3), (4, 4), (6, 6)):
        npl = L1 * L2
        for nF in sorted(set([1, 2, 3, npl // 2, npl])):
            if nF > npl:
                continue
            for beta in (mp.mpf("0.3"), 1, 3, 10, 40, 150):
                us = [mp.mpf("0.1"), mp.mpf("0.5"), mp.mpf("0.9"), 1 - 1 / mp.mpf(max(beta, 2))]
                for u in us:
                    r = ratio(group, npl, nF, mp.mpf(beta), u)
                    bound = (1 - u) ** (-mp.mpf(D) * nF / 2)
                    q = mp.log(r) / mp.log(bound)   # must be <= 1
                    count += 1
                    if q > w:
                        w, arg = q, (L1, L2, nF, float(beta), float(u), float(r), float(bound))
    worst[group] = (w, arg)
    print(group, ": max over cases of log(LHS)/log(RHS) =", mp.nstr(w, 6), " at (L1,L2,|F|,beta,u,LHS,RHS) =", arg)
print("cases checked:", count, " bound (1) violated anywhere:", any(v[0] > 1 for v in worst.values()))

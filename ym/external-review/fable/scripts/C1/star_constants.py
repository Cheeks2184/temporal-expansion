"""Track C1: independent recomputation of the single-link "star" constants.

Purpose: decide whether the project's (3)/(3a) constants in ym/reviews/lsi-claim.md
are the same functions as those in Eriksson, AIRR ARR-2026-1EK8XY3VEJ9J78K0 v1
(13 Dec 2026), eqs. (1), (8), (11), (12) and Table 1, and check the project's
numerical claims (m_10 > 0.699, delta_10 > 2.12, J_n > 0.364 for n >= 10,
threshold 11 n (m_n + 4 J_n) > 24 pi^2 exactly from n = 10).

Uses mpmath only (50 digits). No external data is read. The handful of reference
values typed below are short quotations from Table 1 of the cited manuscript.
"""
import mpmath as mp

mp.mp.dps = 50
pi = mp.pi


def m_n(n):
    # project: m_n = n cos(2 pi/n) - (n-2) cos(pi/(n-2)); Eriksson eq. (1): m_1(N)
    return n * mp.cos(2 * pi / n) - (n - 2) * mp.cos(pi / (n - 2))


def delta_n(n):
    # project: delta = r - a_*, r = pi - pi/(n-2), a_* = 2 pi/n; Eriksson eq. (8)
    return pi - pi / (n - 2) - 2 * pi / n


def d_plus(n, g):
    a = 2 * pi / n
    return n * mp.cos(a) - mp.cos(a + g) - (n - 1) * mp.cos(a - g / (n - 1))


def phi(n, g):
    # project: d_+(g) + 4(1 - cos((delta-g)/4)); Eriksson eq. (12): Phi_N(g)
    return d_plus(n, g) + 4 * (1 - mp.cos((delta_n(n) - g) / 4))


def J_n(n, grid=4000):
    d = delta_n(n)
    # coarse grid then local refinement by golden section on the bracketing cell
    best_i = min(range(grid + 1), key=lambda i: phi(n, d * i / grid))
    lo = d * max(best_i - 1, 0) / grid
    hi = d * min(best_i + 1, grid) / grid
    gr = (mp.sqrt(5) - 1) / 2
    for _ in range(200):
        c = hi - gr * (hi - lo)
        e = lo + gr * (hi - lo)
        if phi(n, c) < phi(n, e):
            hi = e
        else:
            lo = c
    g = (lo + hi) / 2
    return phi(n, g), g


# Table 1 of Eriksson (13 Dec 2026): N, delta_N, m_1(N), g_*(N), Delta_cube(N), Delta_4(N)
TABLE = {
    5: ("0.837758041", "0.045084972", "0.544373822", "0.043253534", "0.218099107"),
    6: ("1.308996939", "0.171572875", "0.535095466", "0.137909128", "0.723209386"),
    8: ("1.832595715", "0.460701827", "0.536649676", "0.304461892", "1.678549395"),
    10: ("2.120575041", "0.699133684", "0.544289255", "0.421434662", "2.384872331"),
    12: ("2.303834613", "0.881739682", "0.552187751", "0.504450754", "2.899542699"),
    20: ("2.652900463", "1.294590772", "0.574977916", "0.679288477", "4.011744681"),
    100: ("3.046703733", "1.853023655", "0.615653955", "0.899045163", "5.449204307"),
}

print("n | delta_n | m_n | g_* | J_n | m_n+4J_n | 11n(m_n+4J_n) | > 24pi^2 ?")
thr = 24 * pi ** 2
maxdev = mp.mpf(0)
for n in [5, 6, 7, 8, 9, 10, 11, 12, 16, 20, 50, 100]:
    J, g = J_n(n)
    tot = m_n(n) + 4 * J
    expo = 11 * n * tot
    print(n, mp.nstr(delta_n(n), 10), mp.nstr(m_n(n), 10), mp.nstr(g, 10),
          mp.nstr(J, 10), mp.nstr(tot, 10), mp.nstr(expo, 8), bool(expo > thr))
    if n in TABLE:
        ref = [mp.mpf(x) for x in TABLE[n]]
        mine = [delta_n(n), m_n(n), g, J, tot]
        dev = max(abs(a - b) for a, b in zip(mine, ref))
        maxdev = max(maxdev, dev)
print("24 pi^2 =", mp.nstr(thr, 10))
print("max |mine - Eriksson Table 1| over listed ranks =", mp.nstr(maxdev, 3))

# N -> infinity limit of the cube term: min_g (1-cos g) + 4(1-cos((pi-g)/4)) = 5(3-sqrt5)/4
lim = min((1 - mp.cos(pi * i / 20000)) + 4 * (1 - mp.cos((pi - pi * i / 20000) / 4))
          for i in range(20001))
print("limit cube term (grid) =", mp.nstr(lim, 10), " 5(3-sqrt5)/4 =",
      mp.nstr(5 * (3 - mp.sqrt(5)) / 4, 10))

# project's stated loose bounds
print("m_10 > 0.699:", bool(m_n(10) > mp.mpf("0.699")), " m_9 < 0.588:", bool(m_n(9) < mp.mpf("0.588")))
print("delta_10 = 27 pi/40:", mp.nstr(delta_n(10) - 27 * pi / 40, 3), " > 2.12:", bool(delta_n(10) > mp.mpf("2.12")))
print("J_n > 0.364 for n in 10..200:", all(J_n(n, 800)[0] > mp.mpf("0.364") for n in range(10, 201)))
print("m_n > 0 for n in 5..200:", all(m_n(n) > 0 for n in range(5, 201)),
      "; m_4 =", mp.nstr(4 * mp.cos(pi / 2) - 2 * mp.cos(pi / 2), 5))

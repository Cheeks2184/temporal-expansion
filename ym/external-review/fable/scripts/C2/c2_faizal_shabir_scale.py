#!/usr/bin/env python3
"""Track C2, target 1: reproduce the scale computations behind the project's
challenge to Faizal-Shabir, arXiv:2606.19362v1, section 10.

Nothing here takes input from the paper's PDF. The script only encodes the
paper's own stated conventions (quoted in the report) and checks elementary
consequences. Pure standard library; single thread; well under 100 MB.

Conventions copied from the paper (PDF pages 110, 117, 122 of v1):
  * one RG step is a blocking from mesh a_k to a_{k+1} = b a_k, b > 1;
  * g_k is "the gauge coupling at the block scale b^k", matched to the MS-bar
    coupling at momentum mu_k ~ b^{-k};  "mu_k = mu_0 b^{-k}";
  * (10.57):  mu dg/dmu = -beta0 g^3 + O(g^5),  beta0 = 11N/(48 pi^2) > 0;
  * (10.55):  g_{k+1} <= g_k - beta0' g_k^3;
  * (10.54):  g_k <= (2 beta0' k + C)^{-1/2};  text: "sum_k g_k^2 converges";
  * (10.63):  g_k = (1+o(1)) / sqrt(2 beta0 k).

Sections
  A  sign of the one-step change implied by (10.57) for either direction of mu_k
  B  the decreasing recursion: k g_k^2 -> 1/(2B), partial sums of g_k^2 diverge
  C  the exact comparison sequence g_k = (C+2Bk)^(-1/2) used by the project
  D  rescue attempt: are differences of two trajectories summable anyway?
  E  the K recursion with additive source c1 g_k^2
  F  can c3(g|K| + |K|^2) be absorbed into (beta0/2) g^3 on a product polydisc?
  G  what the correctly signed coarsening recursion does to "persistence"
"""
import math

BETA0 = 11 * 3 / (48 * math.pi ** 2)   # SU(3) value of 11N/(48 pi^2)
LOGB = math.log(2.0)                   # block factor b = 2


def one_loop_step(g, log_ratio):
    """Exact solution of mu dg/dmu = -beta0 g^3 across log(mu'/mu) = log_ratio.
    d(g^-2)/dlog(mu) = 2 beta0."""
    return (g ** -2 + 2 * BETA0 * log_ratio) ** -0.5


def section_a():
    print("A. One-step change of g implied by (10.57), exact one-loop solution")
    print("   beta0 = %.6f (N=3), b = 2, beta0*log b = %.6f" % (BETA0, BETA0 * LOGB))
    print("   g        (g'-g)/g^3 for mu'=mu/b    (g'-g)/g^3 for mu'=mu*b")
    for g in (0.5, 0.2, 0.1, 0.05, 0.01):
        down = one_loop_step(g, -LOGB)   # mu_{k+1} = mu_k / b  (paper: mu_k = mu_0 b^-k)
        up = one_loop_step(g, +LOGB)     # mu_{k+1} = mu_k * b  (Theorem 10.7 wording)
        print("   %-7g  %+.6f                  %+.6f" % (g, (down - g) / g ** 3, (up - g) / g ** 3))
    print("   -> descending momentum (coarsening): increment is +beta0 log b g^3 > 0;")
    print("      ascending momentum (refining):    increment is -beta0 log b g^3 < 0.")
    print()


def section_b():
    print("B. Recursion g_{k+1} = g_k - B g_k^3 (the sign of (10.55)), B = beta0 log b")
    B = BETA0 * LOGB
    g, s = 0.3, 0.0
    marks = {10 ** j for j in range(2, 8)}
    print("   k          g_k           2B k g_k^2    S_k=sum_{j<k} g_j^2   S_k - log(k)/(2B)")
    for k in range(0, 10 ** 7 + 1):
        if k in marks:
            print("   %-9d  %.6e  %.6f      %.4f              %.4f"
                  % (k, g, 2 * B * k * g * g, s, s - math.log(k) / (2 * B)))
        s += g * g
        g = g - B * g ** 3
    print("   -> 2B k g_k^2 -> 1 (this is (10.63)); S_k grows like log(k)/(2B): the sum")
    print("      of g_k^2 DIVERGES (harmonic), contrary to the sentence after (10.55).")
    print()


def section_c():
    print("C. Project's exact comparison sequence g_k = (C + 2Bk)^(-1/2)")
    B, C = BETA0 * LOGB, 11.0
    print("   k        g_k          (g_k-g_{k+1})/g_k^3   [(g_k-g_{k+1}) - B g_k^3]/g_k^5   -(3/2)B^2")
    for k in (0, 10, 100, 1000, 10 ** 5):
        gk = (C + 2 * B * k) ** -0.5
        gk1 = (C + 2 * B * (k + 1)) ** -0.5
        dec = gk - gk1
        print("   %-7d  %.6e  %.8f            %+.6f                        %+.6f"
              % (k, gk, dec / gk ** 3, (dec - B * gk ** 3) / gk ** 5, -1.5 * B * B))
    n = 10 ** 6
    tail = sum(1.0 / (C + 2 * B * k) for k in range(n))
    print("   B = %.6f.  Decrement = B g^3 + O(g^5), yet sum_{k<1e6} g_k^2 = %.3f" % (B, tail))
    print("   and (1/2B) log((C+2B*1e6)/C) = %.3f: unbounded." % (math.log((C + 2 * B * n) / C) / (2 * B)))
    print()


def section_d():
    print("D. Rescue attempt: two trajectories of the SAME scalar recursion")
    B = BETA0 * LOGB
    g, h = 0.30, 0.25
    s_diff, s_major = 0.0, 0.0
    marks = {10 ** j for j in range(2, 7)}
    print("   k          |g_k-g'_k|     k^1.5 |g_k-g'_k|   sum|g-g'|    sum (g^2+g'^2)")
    for k in range(0, 10 ** 6 + 1):
        if k in marks:
            print("   %-9d  %.6e   %.6f           %.6f     %.3f"
                  % (k, abs(g - h), k ** 1.5 * abs(g - h), s_diff, s_major))
        s_diff += abs(g - h)
        s_major += g * g + h * h
        g, h = g - B * g ** 3, h - B * h ** 3
    print("   -> |g_k - g'_k| ~ const * k^(-3/2) IS summable, but the majorant the paper")
    print("      actually states, C(g_j^2 + g'_j^2), is NOT. The written inference fails;")
    print("      the coupling part of the conclusion might be recoverable by a sharper")
    print("      (C^1 / Lipschitz-in-initial-data) argument that the paper does not give.")
    print()


def section_e():
    print("E. K recursion with additive source: K_{k+1} = theta K_k + c1 g_k^2")
    B, theta, c1 = BETA0 * LOGB, 0.5, 1.0
    g, K, sK = 0.3, 0.0, 0.0
    marks = {10 ** j for j in range(2, 7)}
    print("   k          K_k           K_k/g_k^2 (limit c1/(1-theta)=%.1f)   sum K_j" % (c1 / (1 - theta)))
    for k in range(0, 10 ** 6 + 1):
        if k in marks:
            print("   %-9d  %.6e  %.6f                            %.3f" % (k, K, K / (g * g), sK))
        sK += K
        K = theta * K + c1 * g * g
        g = g - B * g ** 3
    print("   -> K_k tracks g_k^2 ~ 1/k: polynomial, not exponential, decay, and not")
    print("      summable. (10.3)/(10.34) therefore do not give 'K_k -> 0 exponentially'.")
    print()


def section_f():
    print("F. Absorbing c3 (g|K| + |K|^2) into (beta0/2) g^3 on {|g|<=eps, |K|<=delta}")
    c3 = 1.0
    print("   delta      g          c3(g*delta+delta^2)   (beta0/2) g^3     ratio")
    for delta in (1e-2, 1e-4, 1e-8):
        for g in (1e-1, 1e-2, 1e-3):
            lhs = c3 * (g * delta + delta * delta)
            rhs = 0.5 * BETA0 * g ** 3
            print("   %-9g  %-9g  %.3e             %.3e         %.3e" % (delta, g, lhs, rhs, lhs / rhs))
    print("   -> for every fixed delta > 0 the ratio -> infinity as g -> 0: domination")
    print("      needs a cone |K| <= A g^2 with c3 A < beta0/2, not a product polydisc.")
    print()


def section_g():
    print("G. Correctly signed coarsening recursion g_{k+1} = g_k + B g_k^3")
    B = BETA0 * LOGB
    for g0, eps in ((0.05, 0.3), (0.1, 0.3), (0.2, 0.3)):
        g, k = g0, 0
        while g <= eps and k < 10 ** 7:
            g = g + B * g ** 3
            k += 1
        est = (g0 ** -2 - eps ** -2) / (2 * B)
        print("   g_0 = %-5g eps* = %-4g : leaves |g| <= eps* after %d steps (one-loop estimate %.0f)"
              % (g0, eps, k, est))
    print("   -> under blocking the coupling grows and the trajectory EXITS any fixed")
    print("      weak-coupling polydisc after about (g_0^-2 - eps^-2)/(2 beta0 log b) steps.")
    print("      'Enters and persists' is the behaviour of the reversed (refining) direction.")


if __name__ == "__main__":
    section_a()
    section_b()
    section_c()
    section_d()
    section_e()
    section_f()
    section_g()

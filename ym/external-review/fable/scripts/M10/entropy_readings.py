#!/usr/bin/env python3
"""M10 checks of the general (non-Yang-Mills) parts of ledger ED, entropy-volume.md.

Part 1 (identity (4) and the dilute limit (5)).  A stationary +-1 Markov chain
(infinite Ising chain) with binary readings Y_x ~ Bernoulli(p(sigma_x)) on a
grid of spacing s.  With u_y^2 = prod_x p_x^{y_x} (1-p_x)^{1-y_x},
    sum_y Ent(u_y^2) = I(sigma ; Y),
and the information per reading J_s tends, as s -> infinity, to
    E h(E[p | tail]) - E h(p).
For an ergodic chain the tail is trivial and the limit is the one-reading
information h(E p) - E h(p).  For a 50/50 mixture of two chains with opposite
fields the limit is the smaller, phase-conditional value.  Computed exactly by
enumerating all reading patterns (forward algorithm), no sampling.

Part 2 (why the surface cost in the REVERSE direction is needed).  The law
nu = (rho_+^{tensor} + rho_-^{tensor})/2 on circle-valued spins,
rho_+-(theta) ~ exp(+- a cos theta).  Each component has a log-Sobolev constant
C_a <= exp(2a) (Holley-Stroock from the circle constant 1), so on every window
    Ent_nu(u^2) <= 2 C_a E_nu(u) + log 2 * nu(u^2):     defect log 2 = o(volume).
Yet the tight inequality fails on cylinders at every constant: for the linear
statistic f = sum_{i<=m} cos(theta_i), Var/E grows linearly in m.  The script
evaluates Var/E exactly (Bessel functions by quadrature) and estimates, by
quadrature in the two sufficient statistics, the forward mutual information
I(V_A;V_B) <= log 2 and the reverse relative entropy D(nu_A x nu_B || nu),
which grows like the volume.  entropy-volume.md (11) needs the reverse quantity
to be of surface order; this toy shows that the hypothesis cannot be dropped.

numpy only.
"""
import sys
import itertools
import numpy as np


def hbin(q):
    q = np.clip(q, 1e-300, 1 - 1e-300)
    return -q * np.log(q) - (1 - q) * np.log(1 - q)


def chain(beta, field):
    """Stationary law and transition matrix of the +-1 chain with weights
    exp(beta s s' + field (s+s')/2) (infinite Ising chain in a field)."""
    s = np.array([-1.0, 1.0])
    Tm = np.exp(beta * np.outer(s, s) + field * (s[:, None] + s[None, :]) / 2)
    w, v = np.linalg.eigh(Tm)
    lam, phi = w[-1], np.abs(v[:, -1])
    P = Tm * phi[None, :] / (lam * phi[:, None])
    pi = phi * phi / np.sum(phi * phi)
    return pi, P


def pattern_probs(pi, P, s, m, p_of_sigma):
    """Probabilities of all 2^m reading patterns for readings s sites apart
    (vectorised forward algorithm: one row of alpha per pattern prefix)."""
    return prefix_probs(pi, P, s, m, p_of_sigma)[-1]


def prefix_probs(pi, P, s, m, p_of_sigma):
    """List over t = 1..m of the probabilities of all 2^t prefixes."""
    Ps = np.linalg.matrix_power(P, s)
    emit = np.stack([1 - p_of_sigma, p_of_sigma])  # emit[y, sigma]
    alpha = np.stack([pi * emit[0], pi * emit[1]])  # shape (2, 2)
    out = [alpha.sum(axis=1)]
    for _ in range(1, m):
        prop = alpha @ Ps
        alpha = np.concatenate([prop * emit[0], prop * emit[1]])
        out.append(alpha.sum(axis=1))
    return out


def entropy(pr):
    pr = pr[pr > 0]
    return float(-(pr * np.log(pr)).sum())


def part1():
    print("== Part 1: information per reading, exact enumeration ==")
    p_of_sigma = np.array([0.2, 0.8])  # P(Y=1 | sigma=-1), P(Y=1 | sigma=+1)
    m = 12
    beta = 0.8
    print(f"   chain coupling beta={beta}, readings p(-)=0.2, p(+)=0.8, m={m} readings")
    print("   (a) ergodic chain, zero field")
    pi, P = chain(beta, 0.0)
    cond = float(pi @ hbin(p_of_sigma))
    one = float(hbin(pi @ p_of_sigma) - cond)
    print(f"       one-reading information  h(E p) - E h(p) = {one:.6f}")
    print("        s    I(sigma;Y)/m     H(Y_m|Y_<m)-E h(p)   [-> one-reading value]")
    for s in (1, 2, 4, 8, 16, 32):
        pm = pattern_probs(pi, P, s, m, p_of_sigma)
        pm1 = pattern_probs(pi, P, s, m - 1, p_of_sigma)
        Hm, Hm1 = entropy(pm), entropy(pm1)
        print(f"       {s:3d}    {Hm/m - cond:.6f}         {Hm - Hm1 - cond:.6f}")
    print("   (b) 50/50 mixture of chains with fields +0.6 and -0.6 (non-trivial tail)")
    comps = [chain(beta, 0.6), chain(beta, -0.6)]
    cond = float(np.mean([pi_ @ hbin(p_of_sigma) for pi_, _ in comps]))
    pbar = float(np.mean([pi_ @ p_of_sigma for pi_, _ in comps]))
    one = float(hbin(pbar) - cond)
    tail = float(np.mean([hbin(pi_ @ p_of_sigma) for pi_, _ in comps]) - cond)
    print(f"       one-reading information  h(E p) - E h(p)         = {one:.6f}")
    print(f"       tail-conditional value   E h(E[p|tail]) - E h(p) = {tail:.6f}")
    print("        s    I(sigma;Y)/m     H(Y_m|Y_<m)-E h(p)   [-> tail-conditional value]")
    for s in (1, 2, 4, 8, 16, 32):
        pm = 0.5 * sum(pattern_probs(pi_, P_, s, m, p_of_sigma) for pi_, P_ in comps)
        pm1 = 0.5 * sum(pattern_probs(pi_, P_, s, m - 1, p_of_sigma) for pi_, P_ in comps)
        Hm, Hm1 = entropy(pm), entropy(pm1)
        print(f"       {s:3d}    {Hm/m - cond:.6f}         {Hm - Hm1 - cond:.6f}")
    print("       the remaining gap at m=12 is the phase not yet identified by 11 noisy")
    print("       readings; at fixed spacing s=8 the conditional value decreases with m:")
    print("        m    H(Y_m|Y_<m)-E h(p)")
    pref = [prefix_probs(pi_, P_, 8, 20, p_of_sigma) for pi_, P_ in comps]
    ents = [entropy(0.5 * (pref[0][t] + pref[1][t])) for t in range(20)]
    for mm in (2, 4, 8, 12, 16, 20):
        print(f"       {mm:3d}    {ents[mm-1] - ents[mm-2] - cond:.6f}")
    print()


def vonmises_moments(a, n=20001):
    th = np.linspace(-np.pi, np.pi, n)
    w = np.exp(a * np.cos(th))
    Z = np.trapz(w, th)
    c1 = np.trapz(w * np.cos(th), th) / Z
    c2 = np.trapz(w * np.cos(th) ** 2, th) / Z
    s2 = np.trapz(w * np.sin(th) ** 2, th) / Z
    return c1, c2, s2


def part2():
    print("== Part 2: mixture of two product laws on the circle ==")
    a = 1.0
    c1, c2, s2 = vonmises_moments(a)
    print(f"   a={a}: E cos = +-{c1:.6f}, Var cos = {c2-c1*c1:.6f}, E sin^2 = {s2:.6f}")
    print(f"   Holley-Stroock bound on each component's constant: exp(2a) = {np.exp(2*a):.4f}")
    print(f"   defect of the mixture on any window: at most log 2 = {np.log(2):.6f}")
    print("   Poincare ratio of f = sum_{i<=m} cos(theta_i) under the mixture:")
    print("        m     Var_nu(f)/E_nu(f)    (exact: [m Var cos + m^2 (E cos)^2]/(m E sin^2))")
    for m in (1, 4, 16, 64, 256, 1024):
        var = m * (c2 - c1 * c1) + m * m * c1 * c1
        en = m * s2
        print(f"       {m:5d}   {var/en:12.4f}")
    # forward MI and reverse KL between A (m sites) and B (m sites)
    print("   two adjacent windows A, B of m sites each (Gaussian quadrature in the")
    print("   sufficient statistics S_A, S_B; CLT approximation for m >= 8):")
    print("        m    I(V_A;V_B) forward    D(nu_A x nu_B || nu) reverse    reverse/m")
    v = c2 - c1 * c1
    xs, ws = np.polynomial.hermite_e.hermegauss(80)
    ws = ws / ws.sum()
    for m in (8, 16, 32, 64, 128, 256):
        mean, sd = m * c1, np.sqrt(m * v)

        def lr(SA, SB):  # log [ nu_A x nu_B / nu ]
            return (np.logaddexp(a * SA, -a * SA) + np.logaddexp(a * SB, -a * SB)
                    - np.logaddexp(a * (SA + SB), -a * (SA + SB)) - np.log(2))

        fwd = 0.0
        rev = 0.0
        for sgA in (1, -1):
            for sgB in (1, -1):
                SA = sgA * mean + sd * xs[:, None]
                SB = sgB * mean + sd * xs[None, :]
                W = ws[:, None] * ws[None, :]
                val = np.sum(W * lr(SA, SB))
                rev += 0.25 * val            # under nu_A x nu_B all four sign pairs
                if sgA == sgB:
                    fwd += 0.5 * (-val)      # under nu only equal signs
        print(f"       {m:4d}      {fwd:10.6f}            {rev:12.4f}              {rev/m:8.4f}")
    print(f"   predicted reverse/m for large m: a * E cos = {a*c1:.4f}")


def main():
    part1()
    part2()


if __name__ == "__main__":
    sys.exit(main())

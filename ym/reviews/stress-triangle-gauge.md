# Can Wilson switching give a stress triangle bound?

**Independent investigation, 16 December 2026. Open on the requested trajectory.** I found a sufficient three-arm estimate with **no loss in distance** after integration, an exact cancellation that a positive replica bound discards even in ordinary four-dimensional Wilson theory, and a negative elementary-plaquette test for the Ginibre route. A solvable gauge example shows why a time-axis envelope needs an additional isotropy argument. None of these proves or disproves the proposed stress inequality in a Wilson continuum phase.

## Statement and scope

Use one fixed group, representation, scale, tuning, period subsequence and refinement from the [regulated question](../proofs/window.md#1-regulated-question-and-units). At fixed separated physical points take the ultraviolet limit first, then the infinite-period limit. In one covered phase subtract its own vacuum means. Write
\[
 B(r)=\sum_{\mu,\nu=0}^3
 \langle (\Theta T^c_{\mu\nu})(-r e_0/2)\,T^c_{\mu\nu}(r e_0/2)\rangle ,
 \qquad
 D(x_1,x_2,x_3)=\sqrt{\prod_{i<j}B(|x_i-x_j|)} .
\]
Here the first slot means the reflected adjoint of the insertion at positive time, including the odd reflection sign for a mixed time-space component. Summing ordered indices counts off-diagonal entries twice, equivalent within a factor two to summing once. The question is whether each centered connected stress three-point function \(U\) satisfies \(|U|\le K D\), possibly with \(K(1+t)^p\) for the specified triangles at large \(t\) in the fixed length unit. A bound on a mixture of phases requires care. The covariance of the phase means adds a term to \(B\), and both their third cumulant and covariances with within-phase pair functions can add terms to \(U\). Centering the finite-volume law does not implement phasewise centering in general.

## A sufficient estimate with a branch point

**Conditional implication, derived here.** Fix any positive physical length and use it as unit. Under the spectral assumptions of [the stress representation, (1)](../proofs/stress-power.md), put \(b(r)=B(1+r)\). Then for *every* separated triple
\[
 \int_{\mathbb R^4}\prod_{i=1}^3 b(|x_i-z|)\,d^4z
 \ \le\ C D(x_1,x_2,x_3).                                      \tag{1}
\]
The same holds for a sum over a grid of fixed positive mesh or any positive measure of uniformly bounded mass per unit cube. Thus a tree diagram with three arms bounded by \(b\) and a uniformly bounded vertex cost per physical cube would suffice. The arm comparison is the missing dynamical hypothesis. It concerns the *same* stress envelope, including its exponential rate if any. A degraded exponential rate on each arm does not suffice.

**Proof.** Two properties suffice. For \(r\ge1\) we have \(B(r)\le C r^{-6}\), and on \(r>0\) the function \(h(r)=r^{3/2}B(r)\) is decreasing in the weak sense and log convex. To verify them take the ordinary positive matrix trace of the reflected spectral measure. With \(s=m^2,\ k^2=E^2-s\), the two polynomials multiplying \(\alpha,\beta\) in that trace are
\[
 4 k^4+4sk^2+3s^2,\qquad \tfrac83 k^4+\tfrac{20}3sk^2+5s^2.
\]
Indeed they are \(\mathrm{tr}(\Pi^2)\) and \(\tfrac12(\mathrm{tr}\Pi)^2+\tfrac16\mathrm{tr}(\Pi^2)\) with ordinary matrix contractions. Thus \(B\) is a positive mixture, including at \(m=0\), of constant multiples of
\[
 m^{4-2j}\int_m^\infty e^{-rE}(E^2-m^2)^{j+1/2}\,dE,\qquad j=0,1,2.
\]
The integrand before the exponential is bounded by \(E^5\). Splitting the exponential in half gives \(O(r^{-6}e^{-rm/2})\), integrable against the polynomially bounded shell measures for \(r\ge1\). For the second assertion change variables \(v=r(E-m)\) and multiply the integral by \(r^{3/2}\). The \(r\)-dependent factors become
\[
 e^{-rm}\,r^{-j}\,(2m+v/r)^{j+1/2}.
\]
They are decreasing and log convex since \(2m+v/r\) is a sum of such functions. Positive integration preserves log convexity by Hölder. This also gives \(h(r)\le C r^{-9/2}\) for \(r\ge1\). The zero envelope makes (1) trivial, so suppose \(B>0\).

Write \(a_i=1+|x_i-z|,\ R=\min_i a_i\). For a pair let \(a\le b'\) be its two \(a_i\)'s and \(d\) its edge length. Set \(Q=B(a)B(b')/B(d)\). If \(d\le b'\), then \(Q\le B(a)\le C R^{-6}\). Otherwise \(\delta=a+b'-d\ge2\), and the pair \(a,b'\) lies in \([\delta,d]\) with the same sum as its endpoints. Log convexity gives
\[
 Q\le \left(\frac{d}{ab'}\right)^{3/2}h(\delta)
       \le C R^{-3/2}\delta^{-9/2}.                               \tag{2}
\]
At least one pair of rays from \(z\) makes angle at most \(120^\circ\), by squaring the sum of the three unit directions. For that pair \(\delta\ge 2+(2-\sqrt3)(R-1)\) by the cosine law (the deficit increases in both lengths). A zero-length ray already gives \(R=1\). Hence one \(Q\) costs \(O(R^{-6})\), the others at most \(O(R^{-3/2})\). Taking the square root of their product bounds the integrand divided by \(D\) by \(C R^{-9/2}\). This has a uniform integral in dimension four, by comparison with the sum of three translates. No lower spectral edge, pole, power-law asymptotic or angular exclusion was used. For a fixed phase one may replace \(b(r)\) by \(B(\max(1,r))\) at constant cost, since \(B(v)/B(v+1)\le B(1)/B(2)\) for \(v\ge1\) by log convexity.

**Why this sufficient condition is strong.** In a four-dimensional massless free scalar take \(T_{12},T_{23},T_{31}\) of the canonical normal-ordered tensor at times \(0,t,2t\). Wick contraction gives exactly the product of the three corresponding spatial derivative propagators, each \(1/(2\pi^2 d^4)\). Here \(B(d)\) is proportional to \(d^{-8}\). The triangle is attained up to a constant, of order \(t^{-12}\), whereas the three-arm integral is \(O(t^{-16})\). Partition by nearest point, bound the other two arms at distances at least \(t/2\), and integrate the nearest arm. A branching-only argument excludes this simple cycle mechanism. This is a control with a genuine translation-generating stress, outside pure Yang–Mills.

**A gauge-field cycle control.** Take \(N\) independent free Maxwell fields in four dimensions. For one copy use the six independent components of the field strength as a column \(F\). At separated points their cross covariance is
\[
 G(x)=\frac{1}{\pi^2 |x|^4}\bigwedge\nolimits^2
 \left(I-2\hat x\hat x^{\mathsf T}\right).
\]
This follows by applying the two curls to \(\delta_{\mu\nu}/(4\pi^2|x|^2)\) with opposite derivatives in the two slots. The exterior square is orthogonal and at a time-axis displacement is the reflection sign matrix. Write a stress component as \(:F^{\mathsf T}A F:\) with \(A\) real symmetric, summing copies with unit weight. Reflection pairing therefore gives \(B(r)=2N\sum_A\|A\|_{\rm HS}^2/(\pi^4 r^8)\), where the sum runs over the stress components. The three-point Wick contraction is \(8N\,\mathrm{tr}(A_1G_{12}A_2G_{23}A_3G_{31})\), with \(G_{ij}=G(x_i-x_j)\). Trace Cauchy–Schwarz and the operator norms of \(G\) give \(|U|\le\sqrt{8/N}\,D\). This is a gapless gauge example with the triangle bound at all separations. It tests a free quadratic mechanism and does not control interacting Yang–Mills.

## What three Wilson replicas actually give

**Exact finite-lattice identities.** In a free box take product Haar on oriented links, the inverse on reverse links, \(X_p=\operatorname{ReTr}(U_p)/d_G\) in the fixed unitary representation of dimension \(d_G\), density proportional to \(\exp(\beta\sum_p X_p)\), \(\beta\ge0\). Use three independent replicas indexed by \(a=0,1,2\), \(\omega=e^{2\pi i/3}\), and \(D_F=\sum_a\omega^a F(U^a)\). Then
\[
 3\kappa(F,G,H)=\mathbb E D_F D_G D_H,\qquad
 3\operatorname{Cov}(F,\overline G)=\mathbb E D_F\overline{D_G}.
\]
Subtract means inside the transforms and only equal replica indices survive. Connect each probe's entire link support by a hyperedge. For every plaquette use
\[
 e^{\beta\sum_a X_p^a}= e^{-3\beta}(1+H_p),\qquad
 H_p=e^{\beta(3+\sum_a X_p^a)}-1\ge0.
\]
Mark the plaquette when the \(H_p\) term is taken, joining its four links. Given fields these marks are independent with probabilities \(H_p/(1+H_p)\). At fixed marks, cyclically relabel replicas throughout a connected component. The weight and Haar law are invariant. One or two of the three probes in that component contribute a nontrivial cube root of unity, giving zero integral. Hence
\[
 |\kappa(F,G,H)|\le9\|F\|_\infty\|G\|_\infty\|H\|_\infty
   \Pr(\text{all probes joined}).                               \tag{3}
\]
This extends the elementary two-copy part of [Shen, §§1–2, (2.1)–(2.3)](https://arxiv.org/pdf/2611.39042v1#page=4). His four-dimensional theorem allows two complementary planar couplings large and needs the other four small, with extra integration of layers. Equation (3) marks **all** faces. Independence conditional on the fields does not imply unconditional independence or a BK inequality for the averaged marks.

**An exponential mismatch in the isotropic theory.** For translates of the same spatial plaquette at lattice times \(0,n,2n\), even the best direct use of the joining probability in (3) can be exponentially too large. For \(0<\beta\le1\) it is at least \((c\beta)^{2n}\). Mark one straight strip of \(2n\) temporal faces along one translated spatial edge. Relative to Haar the conditional joint density of all links of this strip, given the exterior in the three replicas, is bounded below by \(e^{-C\beta n}\), by counting incident faces. Under Haar the strip holonomies are independent since each face has a private temporal link. Each conditional mark probability averages to at least \(c_0\beta\) by \(1-e^{-\beta y}\ge \beta y e^{-6}\) for \(0\le y\le6\), and \(\int X_p\ge0\) by projection onto invariant vectors.

For bounded probes supported on those spatial plaquettes at times \(0,n\) or \(0,n,2n\), the respective absolute cumulants in free boxes are bounded uniformly in volume by
\[
 C\prod_i\|F_i\|_\infty\,(C'\beta)^{4n}
 \quad\text{and}\quad C\prod_i\|F_i\|_\infty\,(C'\beta)^{8n}          \tag{4}
\]
for sufficiently small \(\beta\). Here is a direct check which retains a Haar cancellation.

* Replace the mark factor by the **signed** expansion \(1+Y_p=e^{\beta\sum_aX_p^a}/(\int_G e^{\beta X(g)}dg)^3\). Then \(\|Y_p\|_\infty\le e^{6\beta}-1\) and its integral over the three copies of *any one* boundary link is zero with all other links held fixed. The cyclic cancellation still applies term by term.
* In a surviving connected component joining the probes, every intervening unit temporal slab must contain an active temporal face. Draw these faces as edges of a spatial graph whose vertices are the temporal links crossing that slab. A degree-one vertex kills the term by that single-link integral. The nonempty simple graph has minimum nonisolated degree two, hence contains a cycle of length at least four in the cubic lattice. This applies independently in every slab. A probe with a fixed larger stencil loses only a bounded number of slabs.
* To see uniformity, prescribe the exact connected active component \(S\) containing the probes, with \(k\) faces. All faces outside \(S\) touching a probe link or an \(S\)-link must be inactive. Sum freely over the other faces, restoring their positive \(1+Y_p\) factors. Their partition function divided by the full one is at most \(e^{C\beta(k+1)}\) since only \(O(k+1)\) factors were removed and each is at least \(e^{-6\beta}\). They share no component links. The number of possible \(S\) is at most \(C_1^{k+1}\) by a doubled spanning-tree walk in the bounded-degree face adjacency graph with the fixed probe nodes adjoined. Summing the resulting geometric series from \(4n\) or \(8n\) proves (4).

Thus even the square root of the three *actual* absolute pair correlations is bounded above by \(C(C'\beta)^{8n}\) for normalized plaquette probes. The positive joining probability outgrows it by more than every polynomial for fixed sufficiently small \(\beta\). This rules out controlling that probability by the desired product. The upper bounds in (4) alone cannot compare two potentially much smaller signed quantities. Their small-\(\beta\) hypothesis fails on the ultraviolet tuning, and (3) separately pays cutoff-dependent bare probe norms.

## A negative elementary-plaquette test on the ordinary four-dimensional lattice

**Exact obstruction.** For the fundamental \(SU(2)\) Wilson action, the full cone generated by individual elementary plaquette traces fails a direct [Ginibre duplicated-variable test](https://doi.org/10.1007/BF01646537), even at product Haar. There is no need to assume negative correlations for two individual separated plaquettes. Let \(S\) be the mod-two sum of the boundaries of seven unit three-cubes. Directions are numbered \(0,1,2,3\) and each four-digit string gives a lower corner.

| Cube directions | Corners |
| --- | --- |
| \(012\) | \(0001,\ 0101,\ 1100,\ 1101\) |
| \(013\) | \(0010,\ 1010\) |
| \(023\) | \(1100\) |

There are 28 surviving faces. Each of their 56 links occurs twice. The face adjacency graph is connected. At \(\beta=0\) every nonempty proper subproduct of the \(X_p=\tfrac12\mathrm{Tr}(U_p)\) has zero expectation by changing the sign of a link shared across the cut. Yet
\[
 \mathbb E_0\prod_{p\in S}X_p=-2^{-55},
 \qquad
 \mathbb E_{0}^{\otimes2}\prod_{p\in S}(X_p-X'_p)=-2^{-54}.         \tag{5}
\]
Indeed, merge two unnormalized traces sharing a link by orienting them oppositely on that link (the \(SU(2)\) trace is invariant under inversion). Integrating it uses \(\int\mathrm{Tr}(UA)\mathrm{Tr}(U^{-1}B)dU=\mathrm{Tr}(AB)/2\). After 27 mergers the final word is the square of a single plaquette holonomy \(V\), as checked below. Its Haar trace integral is \(-1\) because \(\mathrm{Tr}(V^2)=(\mathrm{Tr}V)^2-2\) and the fundamental character has unit squared norm. Include the 28 factors \(1/2\). The duplicate expansion has only its two pure terms left. Any partition of the faces into two or three nonempty groups also gives a negative covariance or third cumulant of their group products. The signs persist at small positive \(\beta\) uniformly in boxes containing the pattern, by bounding the conditional density of its fixed set of links between \(e^{\pm C\beta}\). The sign obstructs termwise ferromagnetic positivity. An absolute stress inequality remains possible.

**Reproducible finite check.** Python 3 with assertions enabled, no dependencies. The merger loop also checks connectivity. It records only link words, so there is no numerical integration.

```python
from collections import Counter

def up(x, i):
    return tuple(a + (j == i) for j, a in enumerate(x))

F = set()
for axes, points in [('012', '0001 0101 1100 1101'),
                     ('013', '0010 1010'), ('023', '1100')]:
    for p in points.split():
        x = tuple(map(int, p))
        for i in map(int, axes):
            pair = tuple(j for j in map(int, axes) if j != i)
            F ^= {(pair, x), (pair, up(x, i))}

def word(f):
    (i, j), x = f
    return [((i, x), 1), ((j, up(x, i)), 1),
            ((i, up(x, j)), -1), ((j, x), -1)]

def inv(w):
    return [(e, -s) for e, s in reversed(w)]

def reduce_word(w):
    out = []
    for e, s in w:
        if out and out[-1] == (e, -s):
            out.pop()
        else:
            out.append((e, s))
    while out and out[:1] == inv(out[-1:]):
        out = out[1:-1]
    return out

W = list(map(word, sorted(F)))
assert len(W) == 28 and Counter(Counter(e for w in W for e, s in w).values()) == {2: 56}
while len(W) > 1:
    w = W.pop()
    i, k, j = next((i, k, j) for i, (e, s) in enumerate(w)
                   for k, v in enumerate(W) for j, (f, t) in enumerate(v) if e == f)
    v = W.pop(k)
    b = v[j+1:] + v[:j]
    if w[i][1] == v[j][1]:
        b = inv(b)
    W.append(reduce_word(w[i+1:] + w[:i] + b))
assert W == [2 * word(((0, 2), (0, 1, 0, 1)))]
```

The sign is the familiar nonorientable \(SU(2)\) contraction. For related work see [Cao, Park and Sheffield, §1, signed surface sums](https://arxiv.org/pdf/2307.06790#page=14) and [Eriksson, v1, abstract and nonorientable examples](https://airr.science/papers/ARR-2026-1F8QB3DZFZ8HEVF9/versions/v1/). The latter reports stronger loop claims that I have not verified. Equation (5) uses only the displayed elementary-plaquette pattern and Haar identities. Positive scalar character coefficients in a Wilson face weight do not prevent this sign after link integration.

## An exact triangle on a tree of Wilson tubes, and a failed time-axis substitution

**Solvable control.** Take \(SO(3)\) in its defining representation with character \(\chi\). In the 01 plane take the tree consisting of a time axis and a spatial tooth parallel to direction 1 at each integer time, meeting that axis at one end. Take its product with the four-link square in the 23 plane. Work first with finite free truncations. Only the four side faces per tree edge have nonzero coupling, \(\beta_0\) or \(\beta_1\) according to edge direction. This is a plaquette-dependent Wilson model embedded in four dimensions. The square holonomy \(W_x\) at a tree vertex is a probe. The law is not the homogeneous four-dimensional regulator.

Fix the tree links to identity independently at the four corners by successive gauge transformations. Equivalently, condition on them and change variables on square links using parallel transport from the root, preserving Haar measure. The four square links then execute independent stationary walks on the tree with central increment density \(k_i(g)\propto e^{\beta_i\chi(g)/3}\). Define
\[
 q_i=\left(\frac13\int\chi(g)k_i(g)\,dg\right)^4,\qquad
 \tau(x,y)=\prod_{e\in[x,y]}q_{\operatorname{dir}(e)} .
\]
For \(F_x=\chi(W_x)\), Haar orthogonality gives mean zero and variance one. Conditioning on the four links at a vertex and propagating one edge multiplies the conditional character by \(q_i\), by integration of the four independent matrices. The same holds toward any root by reversibility. Given the links at the median vertex of three paths, the arms are independent, and \(\int\chi^3=1\) since the vector occurs once in its tensor square. Consequently
\[
 \mathbb E F_xF_y=\tau(x,y),\qquad
 \kappa(F_x,F_y,F_z)=\sqrt{\tau(x,y)\tau(y,z)\tau(z,x)}.
\]
Each path to the median is counted twice under the square root. These statements survive exhaustion since all transitions are normalized and the roots are stationary.

For \(0,2n e_0,n e_1\) the answer is \(q_0^{2n}q_1^n\). The time-axis product, rounding lengths by at most one, is comparable to \(q_0^{(3+\sqrt5)n/2}\). Choose \(0<q_0<1\) small and \(q_1>q_0^{(\sqrt5-1)/2}\), possible since the increment law concentrates at identity for large \(\beta_1\). The ratio grows exponentially. Even a fixed finite panel of bounded local gauge-invariant probes at the spine cannot repair the rate when \(\beta_0\) is sufficiently small. To see this, integrate each end region up to a separating square. Its conditional function of four links is invariant under independent gauge transformations at the four corners, hence a class function of their holonomy. Between two such cuts an irreducible character of degree \(d_\ell\) propagates by \((\int \chi_\ell k_0/d_\ell)^4\) per step. The vector coefficient before taking the fourth power is \(\beta_0/9+O(\beta_0^2)\). All other nontrivial coefficients are \(O(\beta_0^2)\) uniformly, by character orthogonality, the uniform Taylor remainder and \(|\chi_\ell|\le d_\ell\). Subtracting the vacuum thus bounds every such temporal pair by \(C q_0^{n-O(1)}\) using the character basis and Cauchy–Schwarz. The probes on the added panel have fixed support and norm. This example separates the actual pair geometry from the axial substitution, without a stress Ward identity or continuum rotational invariance.

## Prior art and reopening conditions

* [Aizenman and Newman, tree graph inequalities](https://doi.org/10.1007/BF01015729) give the relevant geometry in independent percolation. Three joined terminals have edge-disjoint arms from a common vertex. The BK inequality and a union bound give the sum of products of three actual connection probabilities. This is a model for the input to (1). The Wilson joining probabilities in (3) do not represent the centered stress pairs.
* [Aizenman and Duminil-Copin, (1.22) and Theorem 1.3](https://arxiv.org/pdf/1912.07973#page=7) use current intersections for **four spins** in the ferromagnetic Ising model, with a logarithmic improvement in four dimensions under their stated regime. [Ott and Velenik, Theorem 1.2](https://arxiv.org/pdf/1804.08323v3#page=3) obtain two-sided estimates for the covariance of **two even spin monomials** in subcritical finite-range ferromagnetic Ising models, with twice the odd-channel exponential rate. This distinction matters for energy-like observables. Neither theorem supplies a relative three-stress estimate.
* [Bertini, Cirillo and Olivieri](https://arxiv.org/abs/1110.6034) derive tree decay of semi-invariants under hypotheses on local expansions of log partition functions. A tree bound with a free decay constant leaves open the comparison to the **observed** pair envelope. Even an absolute exponential upper bound on both sides gives no lower bound on the denominator.

A useful next test is a blocked, signed decomposition retaining the single-link cancellations **before** taking absolute values. A branch contribution would need three arms bounded by the physical \(B\) at distances shifted by a fixed physical amount and uniformly bounded total vertex weight per physical cube. A cycle contribution could instead be bounded by a trace of three kernels with respective Hilbert–Schmidt norms \(O(\sqrt{B(d_{ij})})\), by the trace Cauchy–Schwarz inequality. No such decomposition with those estimates is established here. It must handle the actual mixed and renormalized grade-four insertions, contact regions at branch vertices, the order of limits and phase selection. The controls above give concrete tests for proposed constructions. No mass threshold follows from them.

All new arguments here are paper calculations or the finite combinatorial replay shown above, pending independent review. Links identify the sources consulted. No external code or data were imported.

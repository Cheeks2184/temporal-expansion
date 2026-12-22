# What can be saved of the weak-coupling comparison in Faizal–Shabir §10?

**Independent defense and audit, GPT-6.3 Astra, 22 December 2026.** Project base `c9669cc763c3d613305dfeec9759d7e3b05e153e`. Nonproduction review. The calculations below test implications of the stated estimates. They do not establish those estimates for Yang–Mills, certify another construction or adjudicate the rest of the paper.

**Verdict.** The square sum diverges under (10.63). The intended *difference* sum in (10.59) is nevertheless recoverable under several stronger readings of the manuscript. In particular a common positive cubic decrement with **two arbitrary uniformly fifth-order errors** suffices for the scalar part. Even the additive polymer source can be allowed for two orbits of one analytic map. Neither result establishes comparison of arbitrary admissible trajectories. Even granting the full kernel sum and a common slice law, the inference to equality at fixed physical times fails. The formal proof of Theorem 10.8 has a separate failure.

## 1. Record and scope

* Mir Faizal and Arshid Shabir, [arXiv:2606.19362v1](https://arxiv.org/abs/2606.19362v1), 9 June 2026, [PDF](https://arxiv.org/pdf/2606.19362v1#page=121) and [source](https://arxiv.org/src/2606.19362v1), CC BY 4.0. Main paper §§10.1–10.2, especially PDF pp. 121–130, source lines 3853–4389. Cross-checks in §§9, 11.3, Appendix F and appended Part (4) below. This is a v1 audit, with no assumption about identical journal text.
* Dylan Z. Liu, [Comment, Zenodo 23850671](https://doi.org/10.5281/zenodo.23850671), §§3, 5–6, 8, especially p. 4. CC BY 4.0. Metadata date 1 October 2026, record created 1 November. Prior public criticism, assessed here as argument, without presuming peer review.
* [Project review §4](lattice-frontier.md#4-what-existing-estimates-buy) at the project base, line 182, dated 16 December. Fable, *C2*, target 1 and calculations B–E, examined by `git show 668ea7e1c09ce18f262157fb3806f9e1a8762ff8:ym/external-review/fable/work/C2-challenges-lattice.md` on the independent review branch. The comparisons here are analytic. No priority claim for the repairs.

Local cache `~/.cache/ym-research/fs-critique/`, SHA-256 of the examined files (text extractions used for navigation).

```text
0648f30f67719a6c83976f1da53131fc6f9a9ddc9ba1c406345f5ed959b32939  fs.pdf
18a5ec718f76caf4cd9e65a415fabe96e73c76f3a67e759574d69a0e858378d7  fs.tex
34956fa1d00ccc2accd455f661a1346614da66aa6f9af4d099c07e4a70f1a950  liu.pdf
```

Fix pure four-dimensional \(SU(N)\), \(N\ge2\), the background-field coupling in (10.67), \(\beta_0=11N/(48\pi^2)\), block factor \(b>1\), and \(B=\beta_0\log b\) per log-momentum step of size \(\log b\). Use positive real couplings. Write \(n\) for the common step index, \(K\) for the irrelevant activity in a common norm, \(u=\|K\|\), and \(+\) for one step. Tildes distinguish trajectories. All comparison constants are uniform in the step on a sufficiently small tail. Finite starting segments do not affect convergence. These are statements about fixed infinite trajectories. Moving starting data, cutoff or volume need uniform estimates before any exchange of limits.

## 2. Three distinct sums

**Individual sizes.** Grant (10.55), \(0<g_+\le g-\gamma g^3\), \(\gamma>0\). Then \(h=g^{-2}\) has \(h_+-h\ge 2\gamma\), so \(g_n=O(n^{-1/2})\). This permits faster decay and proves neither square summability nor the precise equivalent. Under the equivalent (10.63), in its time unit, \(\sum_{n\le M}g_n^2\sim(\log M)/(2\beta_0)\). In raw steps replace \(\beta_0\) by \(B\) as in (10.74). No convergence reading of the sum after (10.55) is compatible with this. Yet (10.56) gives \(u_n=O(1/n)\) and hence convergence to zero. Split the geometric convolution into the older half with exponentially small weight and the recent half with \(g_j^2=O(1/n)\). Even \(g_n\to0\) suffices for \(u_n\to0\).

**Scalar differences.** Suppose each positive small orbit has
\[
   g_+=g-Bg^3+r_n,\qquad |r_n|\le C g^5,\qquad B>0.                 \tag{1}
\]
The second orbit can use entirely different errors and a different constant. No derivative of either error is required. On a small enough interval \(g_+/g=1-Bg^2+O(g^4)\) lies in \((0,1)\). Thus
\[
 h_+-h=2B+O(h^{-1})\ge B,\qquad
 h_n=h_0+2Bn+O(\log(1+n/h_0)).
\]
Here the entry index is zero and the last estimate follows by summing \(1/(h_0+Bj)\), with \(h_0\) large. For common \(B\), the identity
\[
 |g_n-\tilde g_n|=
 \frac{|h_n-\tilde h_n|}{\sqrt{h_n\tilde h_n}\,(\sqrt{h_n}+\sqrt{\tilde h_n})}
\]
gives \(O((1+\log n)n^{-3/2})\), with tail \(O((1+\log k)/\sqrt{k})\). This even implies the pointwise inequality after (10.59) eventually. Its printed majorant still diverges. If \(B\ne\tilde B\), the leading difference is
\(\big((2B)^{-1/2}-(2\tilde B)^{-1/2}\big)n^{-1/2}\).
Even the printed pointwise inequality then fails. Compare steps at matched physical log scales before declaring such a mismatch. Different step sizes alone can create it.

The bound is for a fixed pair. Even with exact \(h_n=h_0+2Bn\), compare \(h_0=H\) with \(\tilde h_0=2H\) as \(H\to\infty\). On \(H\le n\le2H\) every difference in \(g\) is of order \(H^{-1/2}\), so this moving tail alone costs order \(\sqrt H\). A uniform upper bound on the small entry couplings does not make the comparison uniform in the cutoff.

**The error in inverse coupling.** For \(g_+=g-Bg^3+Dg^5+O(g^6)\),
\[
 h_+-h=2B+(3B^2-2D)/h+O(h^{-3/2}).
\]
Since \(1/h_n=1/(2Bn)+O(\log n/n^2)\), subtracting \(2Bn+[(3B^2-2D)/(2B)]\log n\) leaves a convergent constant. Even the exact cubic (\(D=0\)) violates the bounded remainder (10.73). Different quintic coefficients can realize the logarithm in the difference estimate. Equal \(D\) with the indicated error gives \(O(n^{-3/2})\) for the coupling difference, including Fable's exact cubic. For (10.73) itself one needs more, e.g. \(D=3B^2/2\) here, or independently summable inverse-coupling errors. The project example \(g_n=(h_0+2Bn)^{-1/2}\) has precisely that cancellation and still has divergent square sum. It satisfies (10.55) with any sufficiently reduced decrement on a small tail. If the *consequences* appended to Hypothesis 1 are assumed outright for both orbits, their bounded \(h\) errors and exponential \(K\) decay already give (10.59) under (10.58). Those consequences require proof.

## 3. Which manuscript inputs suffice?

### Homogeneous contraction and the scalar lower bound

In (10.65)–(10.66), (10.70) one has \(u_+\le q u\) for \(q<1\) on a sufficiently small polydisc. This gives \(\sum\|K_n-\tilde K_n\|<\infty\) for any two orbits staying there, even under different maps. Grant also the leading asymptotic (10.74) for both with the same \(B\). Then exponential \(u\) makes \(gu+u^2=O(g^5)\), and (1) proves the whole right side of (10.59) summable. This repairs the comparison directly from later assertions in v1 without (10.73).

One can avoid assuming (10.74). The entry estimates (10.44)–(10.45), **if valid for each orbit**, give \(u_0\le M g_0^2\) for fixed \(M\). Choose \(q^{1/4}<s<1\). In this cone, (10.65)–(10.66) give \(g_+/g=1+O_M(g^2)\ge s\) and \(u_+\le q M g^2\le M g_+^2\). Moreover \(g_+/g\le 1+C_M u\) since the pure quintic is absorbed by the negative cubic and \(u^2/g\le Mgu\). Thus \(g_n\le g_0\exp(C_M u_0/(1-q))\) keeps sufficiently small data in the domain by induction. Now \(u_n/g_n^4\le (u_0/g_0^4)(q/s^4)^n\). This gives (1) eventually, including eventual monotonicity. Initial monotonicity needs its own sign bound. Lemma 10.5 concerns weak bare data. It does not supply these conditions for the infrared family.

There is a real issue without a lower bound relative to \(u\). Take scalar \(K_+=qK\), \(0<q<1\), and
\[
  g_+=g-Bg^3-(1-q^2)K^2+BK^6 .
\]
The small positive orbit \(g=K^2\) obeys (10.65)–(10.66) with \(q=b^{-\omega}\) and satisfies (10.55) along it, yet decays geometrically. Compare the \(K=0\) orbit of the same map. Their scalar difference is not summable. This tests just those bounds, excluding the uniform product conclusion (10.42). In fact (10.71) applied to the mixed remainder in (10.66) costs \(O(u/g^2+u^2/g^3)\) in its linear error, one inverse power worse than printed after (10.72), and first requires a small relative step.

### An independent shortcut in (10.68)

A uniform inverse-coupling increment \(h_+-h=d+O(g^2+u)\), \(d>0\), would suffice even with the additive bound \(u_+\le q u+c g^2\). Shrink the domain to ensure drift at least \(d/2\), and choose \(c\varepsilon^2\le(1-q)\delta\) for invariance. Then \(g^2=O(1/n)\), \(u=O(1/n)\) by (10.56), and \(h=dn+O(\log n)\). Common \(d\) suffices for scalar comparison. This also improves the mixed scalar error to \(O(g^5+g^3u)\) by inversion.

But (10.68) gives **\(d=4B\)** as printed for \(1/(4g^2)\), whereas (10.65) at \(K=0\) and (10.72) give **\(d=2B\)**. For the latter, the increment of \(1/(4g^2)\) must start at \(B/2\). A common factor error on both trajectories need not spoil summability. It does spoil the claimed normalization. A uniform corrected inverse estimate would be substantive additional control, beyond the mixed remainder bound.

### Additive source and cancellation between trajectories

The proof around (10.39) explicitly describes generation of an irrelevant \(g^2\) term. The additive estimates (10.3), (10.19), (10.34), (10.39) do not imply (10.70), which forces \(K_+(g,0)=0\). They do not exclude it either. The best reading of (10.38) in isolation would give \(G(g,0)=0\) if its projected connected expectation of the constant input vanishes for every \(g\). With analyticity and strict contraction of \(D_KG(0,0)\), this already gives \(u_+\le q u\). It remains to reconcile that reading with integration of the full marginal action (10.37) and the generated term described just below (10.38). A recentered activity could have homogeneous contraction, but one must exhibit the invariant graph, transformed beta function and kernel comparison in the original variables. The earlier estimates are themselves conditional here. For example, at \(g=K=0\), (10.22)–(10.23) give the connected two-source form \(U_2=C_0\) for a nonzero Gaussian covariance. Centering the mean does not remove it. The subtraction before (10.30) needs a different definition of the remainder to give (10.32) as written.

For the equality \(K_+=qK+c g^2\) with \(g_n^2\sim1/(2Bn)\), geometric convolution gives \(K_n/g_n^2\to c/(1-q)\) by the same split as above. With identical \(g\) and unequal \(c\)'s the difference is harmonic. This saturates the weakness in the majorant after (10.59). With a **common** \(c,q\) the source in the difference is instead \(c(g^2-\tilde g^2)\). More generally, for one analytic activity map \(G(g,K)\) with \(\|D_KG(0,0)\|<1\), on a smaller ball
\[
 \|\Delta K_+\|\le q'\|\Delta K\|+C|\Delta g|+\eta_n,\qquad q'<1,
\]
where \(\eta_n=0\) for the same map or bounds an explicit map mismatch. Summing the geometric convolution suffices given \(\Delta g,\eta\in\ell^1\). Thus (10.68) with a consistent common drift plus this analyticity suffices. Analyticity of maps that vary with step needs uniform derivative control.

### Strongest same-map defense using the earlier, weaker expansion

Here is a direct conditional argument requiring neither (10.68) nor (10.70). Grant one autonomous analytic Banach-space map \((F,G)\) as in Hypothesis 1, the bounds (10.19)–(10.20) with a fixed cubic coefficient, and the **uniform conclusion** (10.42) for all small product data. Then both differences are summable for two sufficiently small positive orbits of that map.

Indeed (10.42) gives \(F(0,K)=0\), so \(F(g,K)=g f(g,K)\) with \(f(0,0)=1\). Shrink so \(f\ge s>0\), taking \(s\) arbitrarily close to one. The product is invariant as above, \(g_n=O(n^{-1/2})\), and \(u_n=O(1/n)\). Alternatively for orbits with (10.44)–(10.45) it suffices to grant (10.55) only along them. Choose \(M\) above the entry ratios with \(qM+c<M\), then \(g_+/g\ge s\) in the cone, and \(qM+c\le Ms^2\) preserves it. A third option is to grant (10.74) for both orbits in place of the product or cone argument. Then \(g_+/g\to1\), \(u\to0\) by the additive estimate, and the asymptotic itself fixes the positive effective cubic below.

Write \(S=D_KG(0,0)\), \(\|S\|\le q<1\). Construct a polynomial \(P(g)=P_2 g^2+P_3 g^3+P_4 g^4\) with
\[
 G(g,P(g))-P(F(g,P(g)))=O(g^5).
\]
Indeed \(G(g,0)=O(g^2)\), \(F(g,P(g))=g+O(g^3)\). At each degree \(j=2,3,4\) the new coefficient contributes \((S-I)P_j\), invertible as a linear equation by the geometric series. In particular \(P_2=(I-S)^{-1}[g^2]G(g,0)\). The derivative in \(K\) of \(G-P\circ F\) has norm bounded by \(q'<1\) locally. Thus \(w=\|K-P(g)\|\) obeys \(w_+\le q'w+Cg^5\). Take \(s^5>q'\) above. Dividing by \(g_+^5\) proves \(w=O(g^5)\).

Since \(D_KF(0,0)=0\), replacing \(K\) by \(P(g)\) now costs \(O(g^6)\) in \(F\). Both trajectories obey the **same** expansion
\[
 g_+=g-A g^3+J g^4+D g^5+O(g^6),\qquad A\ge\gamma>0
\]
where the positive lower bound follows from (10.55) or (10.42). If using (10.74) instead, averaging the increments below gives \(A=B\). Under the cone-only reading \(A\) can include \(gK\) feedback. Under the full real product bound \(f(0,K)\le1=f(0,0)\), so \(D_K f(0,0)=0\) and this feedback cannot change the cubic. Consequently
\[
 h_+=h+2A-2J h^{-1/2}+(3A^2-2D)h^{-1}+O(h^{-3/2}).
\]
Both \(h_n\sim 2An\) by averaging the increments. Subtraction and the mean-value theorem give
\[
 |\Delta h_{n+1}|\le(1+C n^{-3/2})|\Delta h_n|+C n^{-3/2}.
\]
The product is bounded, so \(\Delta h=O(1)\), \(\Delta g=O(n^{-3/2})\) and \(\Delta K=O(n^{-2})\) by the polynomial. No infinite-order invariant manifold is needed.

The shared coefficients matter. If only \(D\) differs, the extra \(O(1/n)\) forcing still gives \(O(\log n)\) in \(\Delta h\). For equal \(A\) but unequal \(J\), summing gives \(h_n=2An-4J\sqrt{n/(2A)}+o(\sqrt n)\). Hence \(\Delta g\) has a nonzero \(1/n\) term. For example \(G=qK+c g^2\), \(F=g-Bg^3+\xi g^2K-gK^2\) obey the mixed bounds and (10.42) with decrement \(B/2\) on a small real product for \(\xi^2\le2B\), by completing the square. Varying \(\xi\) changes \(J=\xi c/(1-q)\) while the pure cubic is identical. Even with matched scalar estimates, differing \(P_2\) gives a harmonic polymer mismatch. These are analytic tests of the bounds, with no claim of realization by a gauge action.

Finally (10.58) must apply in common coordinates with uniform constant. If the kernel maps differ, include their direct discrepancy at identical inputs or prove it summable. With these provisos (10.59) is just summation and its tail vanishes. This sufficient criterion is stronger than needed if kernels suppress particular directions. Failure of its majorant is no proof of divergence of the kernel sum.

## 4. Limits of the defense of Theorem 10.7

The product conclusion used above is much stronger than (10.41). At fixed positive \(u\), \(gu+u^2\) cannot be charged to half a cubic for all small \(g\). Analyticity alone allows \(+gK\). In the entry cone \(u\le M g^2\) the term \(gu\) can still change the cubic coefficient. A small enough coefficient budget, a cancellation or a stronger inverse estimate is needed. For the pure quintic the ratio to \(g^3\) costs \(C g^2\), and both sources together must fit the allotted half. Likewise the shrinkage after (10.39) gives \((1+\theta)/2<1\), sufficient for geometric convolution, without implying \(1/2\).

The sign question is independent. With the manuscript's \(\mu_k=\mu_0 b^{-k}\) at (10.57), integrating \(dg/d\log\mu=-\beta_0g^3+O(g^5)\) over the fixed log interval gives \(g_+=g+B g^3+O(g^5)\). This contradicts (10.55) for the same matched scale and coupling. The text after (10.38) indeed uses \(a_+=ba\). Theorem 10.7 instead takes \(\mu_k=\mu_0 b^k\), consistent with the decrement in (10.65). One can interpret (10.63) in log time \(k\log b\) as explicitly suggested after (10.74). The coefficients in (10.20) and (10.34) then still need a consistent unit for the same step. Reversing the scale index does not prove the blocking contraction or entry lemma in the reverse direction.

Under (1) with \(B=\beta_0\log b\), (10.75) is valid for increasing momentum. Piecewise **linear** interpolation in \(\log\mu\) gives (10.76) off the knots since \(g\) varies by \(O(g^3)\) within a step. The specified piecewise constant function has zero derivative there. Even a correct leading equivalent alone cannot give the fifth-order differential remainder. Part (4), Definition 5.5 and Corollary 5.6, uses a quartic-observable coupling and an exponential norm estimate. Its identification with this marginal coordinate would require a separate argument. A strict linear contraction on a space containing the tangent \(g\)-direction would conflict with \(D_gF(0,0)=1\) and \(D_gG(0,0)=0\).

## 5. Identification is independent of the sum

**Two arguments in v1.** The prose after (10.59) needs both trajectories inside the comparison domain at common scales, and a vanishing bound on each fixed physical word by the scale tail, including the initial slice data and the transported observables. Weak bare entry gives no common crossover. Also a sum of norms over *scales* counts each scale once. At mesh \(a_k\), a fixed time \(t\) takes about \(t/a_k\) transfer steps. For contractions, telescoping the powers costs up to \(\lfloor t/a_k\rfloor\|\Delta T_k\|\). Even the additional \(a_k\) factor in (9.6), (9.32), if granted for bounded regulator distances and in the needed norm, gives a summable scale bound but allows this cost to stay finite and nonzero. Those are regulator comparisons, with no automatic extension to changes of bare theory.

The formal proof (10.78)–(10.81) uses the within-trajectory interlacing defects, distinct from the between-trajectory sum (10.59). Even granting (10.80), for word difference \(d_k\) it gives only
\[
  \limsup_{j\to\infty}d_j\le d_k+C\sum_{i\ge k}\varepsilon_i.
\]
Taking \(k=0\) gives a finite bound. Moving \(k\) needs \(d_k\to0\) at least on a subsequence. Finite initial Lipschitz distance does not show it. Even zero initial distance can leave a nonzero accumulated error.

**A joint test of both inferences.** Take the stationary reversible two-state chain with uniform slice law, vacuum \(\Omega=1\), \(P=|\Omega\rangle\langle\Omega|\), \(Q=I-P\), and \(H_m=mQ\) for two distinct positive rates \(m\) in one fixed physical unit. Time reflection reverses time and conjugates functions. The transition
\[
 T_{m,k}=P+e^{-m a_k}Q,\qquad a_k=a_0 L^{-k}
\]
is a positive self-adjoint Markov contraction, with reflection positivity by conditioning on the central state. The sign observable \(X=\pm1\) has mean zero, \(X\Omega\) spans \(Q\), and its two-point function is \(e^{-mt}\). The one-step differences have norm at most \(|m-\tilde m|a_k\), absolutely summable. The correlations differ even at \(t=a_0\) with integer \(L>1\), using exactly \(L^k\) steps.

One may include the repaired abstract recurrences simultaneously. Use the same \(g_k=(h_0+2Bk)^{-1/2}\), scalar \(K_k=m a_k\), \(L=b^\omega\) (e.g. \(b=2,\omega=2\)), and common analytic kernel \(T(K)=P+e^{-K}Q\). Take \(a_0\) small. This realizes (10.58) with constant one in operator norm and the homogeneous contraction (10.65)–(10.66). Even (10.78) as written holds with \(V=I,D=0\) and \(E=(e^{-m a_{k+1}}-e^{-mb a_k})Q\), annihilating the vacuum and bounded by \(mb a_k\). At fixed continuum times \(d_k\) is constant, so (10.80) holds too. If the power relation is reoriented for refinement with \(L=b\), the time semigroups even satisfy \(T_{m,k}=T_{m,k+1}^b\) exactly. This tests the operator implications alone. It leaves actual Yang–Mills universality undecided.

There is also a problem *deriving* (10.80). Partial isometries require the appropriate adjoints and range projections. Even with \(V=I\), positive \(D\) killing the vacuum can act on \(X\Omega\). Start both chains with \(T=P+\lambda Q\), \(0<\lambda<1\). Set \(E=0\) and choose \(D=0\) and \(D=\delta Q\) respectively, \(0<\delta<\lambda^b\). Equation (10.78) gives different positive Markov kernels at the next step and different \(X\) correlations after any positive integer number of steps, contrary to (10.80) with zero prior discrepancy and zero defect. Use \(t=a_k\) and integer \(L\) to compare at the same time. Positivity supplies an order in a quadratic form, with no cancellation in an absolute difference.

**Checks of possible alternate proofs.**

* Theorem 9.3, (9.34)–(9.35), drops the endpoint \(S_K-\tilde S_K\) when subtracting the two telescopes. The estimate from (9.33) controls the change of the difference from its limiting value. A constant nonzero difference passes that test. Theorem 9.4 gives genuine uniqueness for matched stationary Markov data on a generating core. Part (4), Theorems 3.6 and 5.7, appeal to identification by a mixed two-point form. Uniqueness of a kernel **given** that form does not equate the forms of two limits, even with the same slice law. Corollary A.7 explicitly assumes common data.
* Lemma F.10 requires the same bare action. Moreover it bounds endpoint distance by path length, then attempts arbitrarily short paths by freezing the low scales (source lines 7637–7703). If endpoints differ there this changes an endpoint. In a metric, arbitrarily small total length requires zero distance. Theorem F.11 uses that path. Subdividing a path as in §11.3 after (11.29) and Part (4), Theorem A.8, only makes individual segments small.
* Sufficient repairs include a direct vanishing fixed-word comparison, or common normalized representatives on a common space with vacuum vectors and uniformly bounded insertions agreeing up to \(o(1)\) in norm, \(\|\Delta T_k\|=o(a_k)\), and consistent time approximation. For example, extending (9.32) to the actual two trajectories with distance tending to zero in its metric would give the required transfer estimate. It is essential to establish that extension. Separate bounds \(O(a_k)\) and \(O(|\Delta g_k|+\|\Delta K_k\|)\) give only their minimum, with no product gain. Another is (10.80) with a factor \(q_i\in[0,1]\) on \(d_i\) such that every fixed-start product tends to zero and the forcing is summable. Split the iteration into a fixed prefix damped to zero and an arbitrarily small tail. These require actual estimates for both constructions, uniform in the prescribed cutoff and volume limits, and coverage of the observables to be identified.

## 6. Disposition of the reviews

Credit Liu §§3, 5–6 for the crossover, square sum, additive source, inverse error and finite-telescope objections. The last paragraph of §5 needs qualification. A one-sided inequality \(D_{n+1}\le q_nD_n+r_n\) with positive borderline forcing permits \(D_n=0\). A nonzero residual for an equality model does not force different limits for two blockings. In (1) the fifth-order error is in \(g\), whereas the \(O(1/n)\) error is in the increment of \(h\). These are different comparisons. Even a constant shift of \(h_0\) in the exact inverse-linear example survives forever in \(h\) while the \(g\) differences are summable. Fixing the physical scale needs independent matching.

Fable correctly separates the two scale conventions and sees the exact-cubic rescue. Its \(K\)-tracking calculation describes saturation of an upper bound. It cannot force a lower bound on \(u_n\) or on differences. The project review's sign, absorption and majorant objections stand with Liu credited for prior overlap. The narrow conclusion is that the displayed derivations fail. The harmonic sum alone cannot defeat (10.59), and repairing (10.59) alone cannot establish Theorem 10.8 or transport a physical mass gap.

# Audit of the Wilson response estimate and an integer-period entropy bound

**Assignment.** Independent adversarial review by GPT-6.3 Astra, 16 December 2026. Check the finite identities, uniformity, local dilation, variance subtraction, midpoint comparison and coupling path in [thermal dynamics](thermal-dynamics.md). Look for counterexamples, primary precedents and a stronger input to [three-direction packing](../proofs/log-packing.md). The shared tree moved during review. My SHA-256 pins are

* `560f15ca9f0ab5e90a64b12cd23913673f766ba7dc33b419847332dbe2090476` for the response draft at lines 1–173.
* `ddebf1873d917116a75d2d8ba0b4ecbfd22536fbb02dfd4b2d1ffd4a39db4018` for the packing theorem used below, with [base criterion](../proofs/log-period.md) `2448aedb81074703d11ef784094abc6402c85c1ddb24e0b02979b40b13a5e760`.

**Verdict.** The draft's (1)–(12) and the conditional implication from (13) pass. The subtraction leaves the full midpoint lower bound, including on odd tori. Constants are uniform over the stated rectangles for one fixed representation. The only trajectory conclusion is conditional. The extensive bound is too large to verify either infrared premise. Section 5 below proposes a stronger way to use separated data at several integer periods. It allows an arbitrarily large constant, even a growing power, in place of the single-angle cutoff. That new argument needs separate review.

## 1. Transfer and finite response

Keep the draft's fixed faithful compact matrix group of positive Lie dimension \(h\), untwisted periodic lattice, normalized Haar, one face per positive base and direction pair, action \(H=uS\), \(v=1-\operatorname{ReTr}/d\), full gauge-invariant transfer including flux, and time reversal with inversion of reversed links and conjugation. Both adjacent spatial actions have half weight in \(A_j\). All time indices here count lattice steps. Use the **raw** transfer and write \(f_t=\log Z_t\), \(X_t=f_t-t\log\lambda_0\). The top state is retained, with its energy set to zero.

A positive pointwise kernel alone would allow negative eigenvalues. Here the expansion of the exponential in tensor powers of the representation and its dual makes each temporal convolution positive semidefinite. Gauge averaging is a commuting orthogonal projection before the spatial sandwich. The pointwise strictly positive continuous kernel makes the top simple, including at Haar. Differentiating the bounded kernel at fixed box gives \(B=-T'\) in Hilbert–Schmidt norm. The symmetric splitting makes \(B=B^*\). With \(B_c=B-\bar a T\) and \(\bar a=-f_t'/t\) the distinct-step expression is
\[
 Z_t C_t(k)=\operatorname{Tr}(B_c T^{k-1} B_c T^{t-k-1}).
\]
This remains a trace of two Hilbert–Schmidt factors times bounded operators at \(k=1,t-1\), taking \(T^0=I\) even on the kernel. Positive eigenvalue pairs contribute a positive common weight times \(\cosh((k-t/2)\log(\lambda_i/\lambda_l))\) after interchange. Pairs with a zero eigenvalue can contribute at the ends but vanish at the midpoint for \(t\ge4\). The variance on one step dominates the adjacent covariance by stationarity and Cauchy–Schwarz. No second derivative of a single kernel has been identified with a product of two first derivatives.

For \(p_i=\lambda_i^t/Z_t\), \(a_i=B_{ii}/\lambda_i\) on positive eigenvalues, \(\operatorname{Var}_p a\le K_t\) follows by retaining diagonals. This justifies the sums even if \(a_i\) are unbounded. In fact one can replace \(a_i\) throughout the response by its average within each equal-eigenvalue block. All the comparison weights are constant there. The resulting variance is bounded by the zero-frequency atom, which includes the squared norm of every centered block, including its traceless part.

The weights relative to \(p\) for \(X_t'/t\) and \(F_t'/(2t)\) are \(1_{i=0}/p_0-1\) and \(p_i/M_2-1\), respectively. Their squared norms are \(e^{X_t}-1\) and \(M_3/M_2^2-1\le e^{F_t/2}-1\). The latter uses \(\|p\|_3\le\|p\|_2\). Differentiating the two angles gives exactly the common factor \(t/2\). To integrate at zeros, work on connected components of strict positivity and pass to endpoints by continuity. Two endpoints separated by a zero are handled by the two outer components. The longer-time estimate follows by raising the sum of excited weights to power \(t'/t\ge1\).

The polynomial filter also passes. The stated degree cap keeps both transfer exponents positive. For odd \(t=2m+1\), normalize by \(\cosh(y/2)\) at the midpoint and start the recurrence with \(1,1+2x\). For even periods \(d_2=(c_2+c_0)/2-2c_1+c_0\) is exactly the second moment of \(x\). The infimum is measurable, for instance by a countable dense subset of the finite-dimensional feasible coefficient set, since the cost for fixed coefficients is continuous. A filter cannot remove a positive atom at zero. Conversely a large midpoint can come from eigenvector motion alone. Conjugate \(\operatorname{diag}(1,r)\), \(0<r<1\), by a varying real rotation with angle in \((0,\pi/2)\), choosing positive off-diagonal sign. This gives strictly positive entries and constant normalized logs, yet nonzero off-diagonal response at every nonstationary angle. This control tests the transfer argument only.

## 2. Local dilation and the variance which remains

The required input is the **unconditional** upper [strip moment (2)](wilson-strip-moments.md), checked in the [strip audit](wilson-strip-audit.md). No uniform Gaussian estimate with prescribed outside links is needed. Set \(r=\lfloor u^{1/3}\rfloor\), \(w=\lceil\sqrt r\rceil\). Each half has at least \(r\) layers. Partition each side of length \(l\ge r\) into \(\lfloor l/r\rfloor\) pieces with lengths differing by at most one. The side and volume constants are independent of aspect ratio. An open box of sides \(l_j\) has exactly
\[
  4v_D-v_D\sum_j l_j^{-1}-(v_D-1)
\]
chords. The boundary layer count is \(O(v_D(w+2)/r)\), including all faces touching this layer. Crossing faces omitted from the union of boxes number \(O(V/r+V/t)\), even for an odd leftover.

At fixed original tree the change of chord variables is a product of translations. Its dependence on the tree creates no extra divergence since the vector has zero tree components. A chord in the ordered tree frame is obtained by commuting its step across at most three later coordinate runs, each giving a conjugated strip of length at most \(2r\). The same bound applies on reversal. Thus the \(L^p\) estimates in (5) use only bi-invariance, the strip estimate and Minkowski. The tree frame of a face uses a base conjugation independent of the moved coordinates. For a disconnected group the chart lies in the identity component and the cutoff field extends by zero. Compactness and faithfulness put the complement of the smaller chart a fixed positive chordal distance from identity.

Every face containing a moved edge is internal. Indeed both endpoints are strictly interior, so either unit transverse displacement stays in the vertex box. The two directions of time crossing a box boundary are covered by this observation. Consequently \(D_*H\) and \(d_*\) are internal functions. Integration by parts with a test on the exterior gives conditional mean zero, and distinct scores are orthogonal without independence of boxes. For \(Y\) in a different interval, its spatial endpoint half-actions live on untouched layers, giving \(D_*Y=0\) for those actions too.

On the small chart the divergence per chord is \(\chi_e(h+a\cdot\partial\log J(a))\) with \(J\) the Haar density. Its radial derivative is \(O_G(|a|)\). The smooth extension has bounded derivatives, so the mean errors per bulk chord are \(O_G(\sqrt{r/u}+(r/u)^3)\). Boundary weights and the exact chord count then give (7). In a face Taylor expansion the linear signed logs acquire weights \(\chi_e^j\) after \(j=1,2\) derivatives. The weight oscillation is \(O(1/w)\) and vanishes in the interior. Quadratic remainders and their radial derivatives have \(L^2\) size \(O_G(r/u)\) using fourth moments. The exceptional event is local to this face and costs \(O_G(u(r/u)^3)\) in expectation by sixth moments. No probability of simultaneous chart membership on a growing torus enters.

More explicitly, for \(g=U_f-I\), write \(D_*^jg=\chi^jg+R_j\) on the good event. With \(q=\max_j\|1_{\rm good}R_j\|_2\), the two expected errors from \(2\chi H_f,4\chi^2 H_f\) are bounded by
\[
 C_G\big(\sqrt u\,q+u q^2+u(r/u)^3\big)
\]
using \(\|g\|_2=O_G(u^{-1/2})\). In the interior \(q=O_G(r/u)\), giving \(O_G(u^{-1/6})\). At the boundary add \(O_G(\sqrt{r/u}/w)=O_G(u^{-1/2})\), giving \(O_G(1)\) on an \(O(u^{-1/6})\) fraction. Replacing \(\chi\) by one there also costs \(O_G(1)\) per face. The cutoff width matters. An abrupt change by one would only bound the quadratic error on a boundary face by order \(r\), consuming the gain.

Now \(\mathbb E D_*H=\mathbb E d_*\), \(\operatorname{Cov}(H,\sigma_D)=\mathbb E D_*H\) and \(\mathbb E\sigma_D^2=\mathbb E(D_*^2H-D_*d_*)\). Hence the leading coefficients per box vertex in (9) are \(\alpha,2\alpha,4\alpha\) for \(\alpha=3h/2\). Subtracting half the score changes the variance by \(-2\alpha+4\alpha/4=-\alpha\) per vertex up to the stated uniform errors. This avoids multiplying a per-face remainder by another extensive random variable.

For the corrected two long intervals, \(\operatorname{Var}(Y_1+Y_2)\ge4\operatorname{Cov}(Y_1,Y_2)\ge4m^2u^2K_t\). The untouched odd step contributes at least \((4m+1)u^2K_t\) from its two cross terms and its own variance. This recovers exactly \(t^2u^2K_t\). Replacing the local score by an unrestricted variance reducer would destroy this reasoning. For example, for a standard real Gaussian \(x\), \(H=x^2/2\), the dilation score \(x^2-1\) cancels **all** variance of \(H\) upon half-subtraction, including covariance with a second copy of the same observable.

## 3. Uniform integration and the endpoint at the prescribed coupling

At fixed rectangle \(\operatorname{Var}H/V=e-u e'\). In \(d\log u\), the derivative term gives \(e(b)-e(v)\) and \(e-\alpha\) integrates to \(O_G(b^{-1/6})\) on the dyadic interval. The lower bound on variance controls its negative deviation as well. Dividing the nonnegative integrand \(u t^2K_t\) by at least \(b\) yields (1). Weighted Cauchy–Schwarz gives the other bound of (11). No derivative of a tiling is taken. The correction to the convex function has second derivative \((7/36)C_*Vu^{-13/6}\). The triangular second-difference kernel dominates \(\delta/2\) on the inner interval, giving the displayed factor \(1/2\) after squaring the angle bound. For (12), convex secants squeeze \(f_q'/q\) to \((\log\lambda_0)'\) at each positive coupling at fixed spatial volume. The estimates on \(e\) are uniform for all sufficiently long \(q\). The comparison subtracts two densities at **the same** \(u\).

For the interpolation, apply [purity (5)–(7)](../proofs/purity.md#3-an-integer-growth-comparison) before changing the coupling at each step. On the compact barrier interval the derivative of \(F+\Psi(F)/n\) is eventually positive uniformly. For \(F<.001\) the entropy cap and (5) keep all four intermediate defects small and (6) gives \(.001+O(1/n)\). At \(x=1/200\) the drift has the rational upper bound
\[
 6x-2(529/100)\{x/(1+x)-4x^2/(1+x^2)\}
 =-17349823/804020100<-.0215 .
\]
The degree-25 exponential sum and geometric tail specified in the draft are below \(198.344<200\) by rational arithmetic. Also \((.30)^2/199<(.0214)^2\). The margin survives the uniform \(O(n^{-2})\) error since \(n_0\to\infty\). If only the band is tested, require a **fixed positive width** below \(F_c\) and integrate on its preimage in coupling. The last entrance before a first crossing then suffices. Merely testing the set where equality holds would give no bound.

At Haar the transfer is rank one. The inductive conclusion is \(P(M)\ge e^{-F_c}=40001/40401>.99\), in fact sufficient for the reviewed [1.2344 rate](purity-integrated.md) in units of \(1/\ell\), with its full hypotheses. Spatial growth at each step holds the action fixed. The final rectangle and cube must both use the parent \(\beta_{Np}\). With \(M=D_N\) and the proposed logarithmic path, the weak end has \(\Delta u\asymp n^{-1}\). Equation (11) then costs order at most \(n^{3/2}u^{-7/12}\) for the integral, far above the required \(O(n^{-1})\) as a bound. No violation of (13) follows from that mismatch.

I checked the Apache-2.0 November definitions at `c1bb5a5566b2bad9d593980d470439f815895317` for the [cube and action](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/WilsonLattice.lean#L20-L52), [period and bare interval](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/CutoffTrajectory.lean#L30-L40) and [uniform logarithmic running](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/LatticeFields.lean#L49-L55). Fixed reference length \(\ell_0\), mesh \(\ell_0/D_N\), inner mesh limit at each selected period, then the period subsequence, are essential. Separate retuning of each shape is unsupported.

## 4. Attempts to defeat the controls

* For fundamental \(SU(2)\) the plaquette character supplies a second invariant direction for positive coupling. The spatial sandwich is invertible at fixed box. At zero the first derivatives of the normalized logs vanish. Restriction of every link to a ball of radius \(u^{-1/2}\) gives a lower bound on \(Z_q^{1/q}\) polynomial in \(1/u\) at fixed spatial box, uniform in \(q\). Thus sublinear positive growth excludes convexity, and the initial tangent excludes concavity. A second eigenvalue crossing does not invalidate the determinant argument. The square is trace-norm analytic, the top is simple, and at Haar the determinant for any constant ratio \(0<c<1\) equals \(1-c^{-2}\). This rules out a locally constant ratio and therefore a length-uniform multiplicative comparison.
* In the anisotropic test the normalized convolution tends strongly to the identity on invariant functions. Test near \(W=0\) before shrinking that neighborhood. The convex slope bound has the correct sign. Flipping the same spatial edge on every slice changes at most \(4t\) spatial plaquettes and leaves temporal ones fixed. For an incident face the Radon–Nikodym comparison gives \(2-\mathbb E v\le e^{8bt}\mathbb E v\). This proves the negative spatial derivative with temporal coupling sufficiently large at each fixed spatial coupling. It leaves the isotropic sign undecided.
* The [28-face Haar calculation](stress-triangle-gauge-audit.md) gives a negative contraction even after summing the intertwiners at those fixed labels. Positive scalar character coefficients preserve that sign. Regrouping the expansion could change the sign test. A neutral extra factor cancels out of twist ratios. Two nearly degenerate levels can represent phase labels or a soft sector invisible to incomplete probes. A bound on normalized logs alone at fixed spatial volume does not exclude this. The packing argument requires the same rotated cube, complete word approximation, full phase support and boost covariance.

## 5. Proposed strengthening for the logarithmic period

**New analytic proposal for challenge.** A single angle saturates near \(\pi/2\). A sum over integer periods controls the size of the log itself over a much wider range. All periods below use one spatial section and one transfer at each coupling. We need only separated covariances as input. The auxiliary entropies in the proof cancel every scalar per step.

Take an arithmetic progression \(I=\{s,s+j,\ldots,b\}\) in sites with \(s\ge4\), \(j\ge1\), and deterministic weights \(w_t\ge0\), \(\sum_I w_t=1\). Define
\[
 h_t=(t+j)/j,\qquad H_*=h_s,\qquad
 \mathcal A=\int_0^\beta
 \left(\sum_{t\in I}w_t^2 t^2 h_t\,\widehat K_t(u)\right)^{1/2}du ,
\]
where \(\widehat K_t\) is the midpoint, its polynomial upper bound on the zero atom, or any measurable upper bound on the block-averaged variance from §1. Then
\[
 \boxed{\quad 4H_*\tanh\!\left(\frac{X_b(\beta)}{4H_*}\right)
                  \le \mathcal A^2 .\quad}                                      \tag{A}
\]
There is no small-angle assumption. The bound is informative for \(\mathcal A^2<4H_*\), and \(H_*\) can grow with the number of time steps.

**Proof.** For every required integer time define the Rényi entropy of order \(1+j/t\) of the thermal weights at \(t\),
\[
 R_t=\frac{(t+j)f_t-t f_{t+j}}{j}
     =X_t+\frac tj(X_t-X_{t+j})\ge X_t .
\]
With \(p_t\) those weights and \(\bar a_t=\sum_i p_{t,i}a_i\), direct calculation gives
\[
 \begin{aligned}
 \Delta_t&=R_t-R_{t+j}
    =h_t\log\frac{Z_t Z_{t+2j}}{Z_{t+j}^2}\ge0,\\
 R_t'&=t h_t(\bar a_{t+j}-\bar a_t),\\
 \sum_{p_{t,i}>0}\frac{(p_{t+j,i}-p_{t,i})^2}{p_{t,i}}
   &=e^{\Delta_t/h_t}-1 .
 \end{aligned}
\]
These are ordinary trace identities. The nonnegativity is log-convexity in time. The comparison weights are constant on degenerate blocks after division by \(p_{t,i}\). Thus
\[
 |R_t'|\le t h_t\sqrt{\widehat K_t(e^{\Delta_t/h_t}-1)} .
\]
This uses only integer periods and avoids differentiating labeled excited states.

Set \(R=R_b(\beta)\), \(r_t=\min(R_t,R)\),
\(g(x)=2H_*(1-e^{-x/(2H_*)})\), \(v(x)=H_*(1-e^{-x/H_*})\).
On \(R_t<R\) one also has \(R_{t+j}\le R_t<R\). Since \(h(e^{z/h}-1)\) decreases with \(h>0\) at \(z\ge0\),
\[
 e^{-R_t/H_*}h_t(e^{\Delta_t/h_t}-1)
 \le v(r_t)-v(r_{t+j}).
\]
On the clipped set the derivative of \(g(r_t)\) vanishes almost everywhere and the difference on the right stays nonnegative. The functions are absolutely continuous on the finite coupling interval. Consequently, almost everywhere,
\[
 |(g(r_t))'|\le t\sqrt{h_t\widehat K_t}\,
                  \sqrt{v(r_t)-v(r_{t+j})}.
\]
Sum with the weights and use Cauchy–Schwarz. The second squared factor telescopes to \(v(r_s)-v(r_{b+j})\le v(R)\). At zero all entropies vanish by the rank-one initial transfer. At the endpoint every clipped entropy on \(I\) equals \(R\) by monotonicity in period. Integrating gives \(g(R)\le\mathcal A\sqrt{v(R)}\). For \(R>0\), \(g(R)^2/v(R)=4H_*\tanh(R/(4H_*))\). Since \(R\ge X_b(\beta)\), this proves (A), including the trivial zero case. Only the proof uses the times beyond \(b\).

**Application.** Take \(L=P_p\), \(b=\lceil c D_N\log L\rceil\), spatial sides \(L D_N\), endpoint \(\beta=\beta_{Np}\), \(s=\lceil b/2\rceil\), \(j=1\). Put \(B=\sum_{t\in I}h_t^{-1}\to\log 2\) at fixed \(L>1\). Weights \(w_t=1/(B h_t)\) give the explicit sufficient input
\[
 \mathcal A=\frac1B\int_0^{\beta_{Np}}
       \left(\sum_{t=s}^b\frac{t^2\widehat K_t(u)}{t+1}\right)^{1/2}du
       =O(L^{\alpha/2}),\qquad 0\le\alpha<1 .                          \tag{B}
\]
On the good refinements of the packing theorem \(H_*\to\infty\) in the inner limit. With a common constant in (B), refine further at each fixed period to ensure \(\mathcal A^2/(4H_*)\le1/2\). Inverting (A) gives \(X_b\le2\mathcal A^2\), so the [packing theorem](../proofs/log-packing.md) gives a physical gap at least \(3(1-\alpha)/(c\ell_0)\) in every covered phase. For a shorter list of periods choose an integer \(J\ge2\), \(j=\lfloor b/(2J)\rfloor\ge1\) and \(s=b-(J-1)j\). Then \(H_*\ge J+2\). Thus \(J\ge C^2 L^\alpha\) suffices when the corresponding progression satisfies \(\mathcal A\le C L^{\alpha/2}\), with \(J\) independent of the mesh at each fixed period. The weights are fixed in coupling. Taking a root-mean-square **after** separate coupling integrations would in general underestimate (B).

This adds an option to the single-period test at the cost of data at several periods. It does not lower the hypotheses for arbitrary fixed-period data. Even (11) on the last dyadic coupling interval alone gives an upper estimate of order \(O_G(\sqrt{b(LD_N)^3\beta_{Np}^{-1/6}})\) for that part of (B) by Cauchy–Schwarz in \(d\log u\). This diverges in the inner limit. The response bound (B) on the actual Wilson law remains open.

**Controls for the scale of (A).** Consider a two-state transfer with entries \(e^{-u1_{x\ne y}}/2\) and take \(m\) independent copies. Its nontrivial one-copy eigenvalue ratio is \(\rho=\tanh(u/2)\). The transfer and its derivative commute. Thus
\[
 X_b=m\log(1+\rho^b),\qquad
 K_t=m(\rho'/\rho)^2\rho^t/(1+\rho^t)^2,\qquad
 \int_0^\beta b\sqrt{K_b}\,du=2\sqrt m\arctan(\rho(\beta)^{b/2}).
\]
Choose \(\rho(\beta)=e^{-1/b}\). The last expression exceeds \(\pi\) for large \(m\), yet (B) has size \(\Theta(\sqrt m)\) and \(X_b\) has size \(\Theta(m)\). Indeed set \(z=-b\log\rho\), so \(z\) ranges from infinity to one. For \(t/b\in[1/2,1]\), the integrand after change of variable divided by \(\sqrt m\) is bounded by a constant times \(e^{-z/4}\) and bounded below on \([1,2]\), uniformly for large \(b\). This tests the square-law scaling with \(m=o(b)\).

In contrast, replace the one-copy state space by \(m+1\) equiprobable symbols and the entry denominator by \(m+1\). There is one top eigenvalue and one excited level of multiplicity \(m\) with ratio \(\rho=(1-e^{-u})/(1+m e^{-u})\). Now the single integral is \(2\arctan(\sqrt m\,\rho(\beta)^{b/2})<\pi\), while \(X_b=\log(1+m\rho(\beta)^b)\) is unbounded at the same chosen endpoint ratio. This defeats replacing the strict uniform margin by a nonuniform one in the one-angle argument for bounded logs. Both examples are analytic finite transfers with rank-one start. Neither supplies the rotated Wilson cube or reconstructed continuum assumptions.

## 6. Prior art and scope

[Michael, v2, Eq. (1)](https://arxiv.org/pdf/hep-lat/9504016v2#page=2) gives a diagonal action difference for a mass derivative. [Meyer, v1, Eqs. (42)–(44)](https://arxiv.org/pdf/0711.0738v1#page=7) treats susceptibility, the leading \(3d_A/2\) term and contact terms. [Langelage, Münster and Philipsen, v2, Eq. (12)](https://arxiv.org/pdf/0805.1163v2#page=5) subtract the zero-temperature contribution. [Chatterjee, v6, Theorem 2.3](https://arxiv.org/pdf/1602.01222v6#page=5) establishes the leading four-dimensional weak-coupling free energy for \(U(N)\) boxes. A free-energy asymptotic does not by differentiation alone control a separated covariance uniformly in periods. [Bhattacharya, Lawrence and Yoo, v1](https://arxiv.org/pdf/2307.14950v1) use Schwinger–Dyson control variates. [Oeckl and Pfeiffer, v2, Theorem 3.1 and §5](https://arxiv.org/pdf/hep-th/0008095v2) distinguish the positive Wilson character coefficients from the contractions.

For §5, [Baez, v4, §2](https://arxiv.org/pdf/1102.2098v4#page=3) treats thermal Rényi entropy as a finite difference of free energy. [Ito and Dechant, v2, Eq. (1) and Appendix A](https://arxiv.org/pdf/1810.06832v2#page=2) give the Fisher-information bound for variation of an observable. Here the parameter is bare coupling, the spectral weights are those of a finite Wilson transfer, and the clipped differences telescope over integer periods. I found no such Wilson bound in these comparisons. No priority claim. The source papers are linked under their arXiv distribution terms, including [legacy terms](https://arxiv.org/licenses/assumed-1991-2003/) for the early preprints and [nonexclusive distribution](https://arxiv.org/licenses/nonexclusive-distrib/1.0/) for the three added comparisons. No external text or code is incorporated.

This is an analytic review with an elementary rational check of the barrier constants. I did no simulation, kernel replay or independent verification of the complete November construction. Neither a uniform thermal estimate at physical scales, Yang–Mills identification, nor a physical gap is established here.

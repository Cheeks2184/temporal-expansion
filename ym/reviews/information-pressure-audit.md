# Audit of the information bound and physical gap criterion

16 December 2026. Independent analytic review of [information-pressure.md](information-pressure.md), SHA-256 `2c24091cb116ba9c90224e40f08dc1c13636a167937d84ecd256226b912e1754`, 203 lines, on a tree initially at `fc77c9e26efba48db194ecfefc109b732e73d6fb`. Equation numbers refer to that draft. I checked the charter, [working state](../../STATUS.md), [roadmap](../../ROADMAP.md) and [ledger](../LEDGER.md).

**Disposition.** The finite estimates, full-exterior counterexample and conditional implication with the full rate pass. The counterexample in this revision uses **majority**, with a specially weighted tie event. A plain parity example breaks the sum of conditional informations but need not break the claim for local residuals. The upper limits in (6) and (9) are safe. A lower-limit variant needs the simultaneous choices in §4 below. I find no deduction of either dynamical input on the Wilson run. The physical conclusion needs both on the same witnesses, plus reconstruction and coverage. Sections 3 and 5 give further arguments for independent scrutiny.

## 1. Counting information once

Fix the draft's compact simple group, faithful unitary representation of dimension \(d\), normalized Haar links, price \(\beta(1-\operatorname{ReTr}U/d)\) per based unoriented plaquette, time last, and ordinary trace including all gauge-invariant sectors. At each finite cutoff the two spatial half-weights and the temporal thread integral give a continuous symmetric transfer. The overlap exponential is a Gram kernel by its tensor power expansion. Equivalently the thread integral averages endpoint gauge rotations of that kernel. Invariance under simultaneous rotations makes this a commuting orthogonal projection. Thus the Perron-normalized \(A\) has \(0\le A\le1\), with eigenvalue one retained. Gauge null modes on Haar space cost zero in positive powers. Compare [the seam check](thermal-wilson-audit.md#1-the-trace-and-the-seam) and the November `YM/Slice/Hamilton.lean` definition of `weight`.

On the stationary cylinder, disintegrate each time half given its adjacent slice. The two conditional path laws (including internal threads) occur unchanged in both the joint and the product measure. The density ratio is therefore \(K_q(x,y)/(\psi(x)\psi(y))\), with \(K_j\) the Haar kernel of \(A^j\) and \(\int\psi^2=1\). Its product-law second moment is exactly \(\int K_q^2=e^{X(2q)}\). This proves (1) by Jensen under the joint law. The entropy itself generally falls strictly below this log moment. Reflection reverses the links and conjugates the observable, giving the same conditional test on the two seams. Use square-integrable probes here.

**Parent torus.** Label the four seams cyclically \(x,y,y',x'\). The gap lengths are \(q,q'\), the observed lengths both \(h\). Let \(Z=e^{X(M)}\) for \(M=2h+q+q'\). The entire mutual information equals that of the two endpoint pairs, since the two interior bridges are conditionally independent with unchanged conditional laws. The joint density on endpoints is
\[
 J=K_q(x,y)K_h(y,y')K_{q'}(y',x')K_h(x',x)/Z.
\]
The actual first marginal is \(K_h(x,x')K_{M-h}(x,x')/Z\). It is essential to distinguish it from the auxiliary density \(Q_1=K_h(x,x')\rho_q(x)\rho_{q'}(x')/a_*\), where \(\rho_i^2(x)=K_{2i}(x,x)\), \(a_*=\langle\rho_q,A^h\rho_{q'}\rangle\). Write \(Q_2\) for its reflected copy. Relative entropy against \(Q_1 Q_2\) exceeds mutual information by the two marginal divergences. Cancelling one internal kernel on each side gives
\[
 \int J^2/(Q_1Q_2)=(a_*/Z)^2\operatorname{Tr}(L_q A^h L_{q'} A^h),\qquad
 L_i(x,y)=K_i(x,y)^2/(\rho_i(x)\rho_i(y)).
\]
Weighted Schur with \(L_i\rho_i=\rho_i\) gives norm at most one. Hilbert–Schmidt Cauchy–Schwarz bounds the trace by \(e^{X(2h)}\), and \(a_*^2\le e^{X(2q)+X(2q')}\). This proves the first inequality in (5) for **any** positive lengths. Taking \(q'=q+(M\bmod 2)\) gives integral \(h\ge q\) once \(M\ge4q+1\), when the cost is at most \(3X(2q)\). Both site and link reflections work, including \(q=1\). The factor \(-2X(M)\) has the correct sign. [An alternative product reference](log-period-independent.md#1-information-across-two-unequal-gaps) gives a different estimate useful for one very long gap.

For the ordered filtration the integrand is \(f_i b_i\) under the conditional joint law minus its conditional product. This gives \(2B_0^2 I(Z_i;D\mid\mathcal F_{i-1})\) after Pinsker, averaging and squaring, without a second factor from the size of the residual. Initial information \(I(W;D)\) is left unused. Independent observation coins add no information about the other slab. On the parent this yields \(\overline C_r^2\le24X(2q)/n\) for \(n\) readings. The scalar projection comparison presupposes that the earlier observations are exterior-measurable, or include independent coins only. An arbitrary initial \(W\) containing the current cell would invalidate that comparison.

## 2. Attacks on the examples

* **Parity versus majority.** Summing full-exterior conditional informations gives (2) by the finite entropy chain rule, with positive sign on the DTC *after* conditioning on the future. For uniform independent signs per slice and the rank-two transition of the draft with \(h=\prod_j x_j\), the path can be generated by a stationary Markov parity and independent uniform completions at each slice. The other \(n-1\) columns are independent of the parity path. Each omitted column then supplies all the missing parity information, so the sum is \(n I(h_0;h_q)\) while the budget of actual mutual information is \(I(h_0;h_q)\). But \(g_i=x_i(0)\) has zero overlap with \(h_0\) for \(n>1\), hence zero reflected correlation. Using \(h_0\) as every probe loses disjoint support.
* **The draft's stronger example works.** Put \(\mathcal E_i=\sigma(x_j(t):j\ne i,\ t\le0)\), \(p_i=E[x_i(0)\mid\mathcal E_i]\). Off the current tie \(h_0\) is exterior-measurable. On the tie it equals \(x_i(0)\), and conditioning also on the entire preceding slice gives mean \(\rho h_{-1}\) by the two equal stationary completion weights. Taking the conditional expectation back gives \(|p_i|\le\rho\) there, even for an infinite exterior. The tie probability is exactly
\[
 (n+1)/(4n)+2^{-n}{n-1\choose(n-1)/2}.
\]
Thus \(E[g_i h_0]=E[1_{\rm tie}(1-p_i^2)]\ge3/16\) at \(\rho=1/2\). The centered projection onto the rank-two transfer yields \(C_{g_i}(1)\ge9/512\). Already \(n=6001\) gives \(n(9/512)^2/8>\log(5/4)\). For the identity perturbation of weight \(u=2^{-n}\), condition additionally on branch and preceding state before lower bounding the variance. The original contribution is multiplied by \(1-u\) since that branch gives the old stationary pair. The \(h\) eigenvalue becomes \((1-u)\rho+u\), the extra contribution to the trace of the square is \((2^n-2)u^2\), and the violation persists for large odd \(n\).
* **Two-dimensional Wilson control.** Fixing a spatial tree leaves a Haar holonomy modulo conjugation. Each link convolution has normalized multiplier \(I_{j+1}/I_1\) on spin \(j/2\), from the sine character formula and integration by parts. There is one class character per spin, so no dimension squared enters the trace. Log concavity follows from the stated Toeplitz product argument (truncate the intermediate sum, then pass to the limit). With \(b_1^n=1/2\) this gives \(\sum_{j\ge0}b_j^{2n}\le4/3\), while the half-character has squared norm \(1/4\). A simultaneous central flip across one cut at all times fixes the exterior, hence the residual is the original half-character. The winding supports coincide. Neither example decides an inequality for separated local cells of the four-dimensional plaquette action.

## 3. What the weak observation test requires

Use the same \(n\) real bounded readings \(F=(f_i)\) at every separation for a fixed grid and approximation. With conditionally independent signs of means \(\gamma f_i\), \(a_i=E[f_i\mid Z_{<i}]\), \(\widehat a_i=E[a_i\mid B]\), the integrated residual is \(\gamma(f_i-\widehat a_i)\). Separate coins in the reflection are needed even at the joined seam. The endpoint bound becomes
\[
 \overline C_{f-\widehat a}(q_s)
 \le\gamma^{-2}\sqrt{24X(2q_s)/n}.
\]
The chain rule against independent fair signs \(Q_0\) charges the divergence of a binary sign of mean \(\gamma a_i\) at each step. This is at least \(\gamma^2 a_i^2/2\). Jensen for \(\widehat a_i\), then Jensen for log under the sign law \(Q\), give (10) since
\[
 E_{Q_0}(dQ/dQ_0)^2=E_{F,F'}\prod_i(1+\gamma^2 f_i f'_i).
\]
Each factor is positive and bounded by the corresponding exponential. In particular the predictor error in the reflected norm is at most \(\sqrt{2D(Q\Vert Q_0)/(n\gamma^2)}\). The one-sided test also passes by applying reflected Cauchy–Schwarz only to \(\overline{\langle r_i,f_i\rangle}\). To use (3) one still needs the actual conditional predictors. Absorbing an error fraction \(\theta(t)<1\) costs \((1-\theta(t))^{-2}\) in the squared bound. Its logarithm must be \(o(t)\) to retain the rate by the second interpolation.

**Strength of (9).** On a fixed grid the iterated upper envelope of \(\Phi_n\) is convex, starts at zero and lies between zero and \(z\) for \(z\ge0\). Convexity follows by applying the two limsups to the convexity inequality. Thus the liminf of its slopes is the right derivative. Condition (9) is equivalent to an eventual exponential upper tail for every fixed positive overlap \(F\cdot F'/n>\epsilon\). For necessity choose \(z>0\) with upper slope below \(\epsilon/2\), relax to \(3\epsilon/4\) on the tails and use exponential Markov. Sufficiency follows by splitting the moment as in the draft. No assertion about finite-volume derivatives alone is adequate.

**Further criterion, derived here.** On a fixed grid with \(n\to\infty\) in the stated order, the weaker condition
\[
 \liminf_{\gamma\downarrow0}\mathcal L^+\frac{D(Q\Vert Q_0)}{n\gamma^2}=0
 \tag{A}
\]
is equivalent to the following version allowing rare exceptions. For each \(0<\epsilon,\delta<1\) there is \(c>0\) and, eventually, a measurable set \(G\) of readings of probability at least \(1-\delta\) such that
\[
 \Pr(F,F'\in G,\ F\cdot F'>\epsilon n)\le e^{-cn}.                 \tag{B}
\]
The set can vary by regulator. No conditioning of the transfer or modification of the physical probes is needed.

Given (B), use convexity of the sign divergence in the mixing law, splitting on \(G\). The excluded part costs at most \(\delta n\gamma^2\) since a sign of mean \(x\) costs at most \(x^2\) by \(\log(1+y)\le y\). The good conditional law costs at most
\(\log(e^{\epsilon n\gamma^2}+(1-\delta)^{-2}e^{n(\gamma^2-c)})\)
by the second moment. Take the ordered limits at fixed \(\gamma^2<c\), then small \(\gamma\), then \(\epsilon,\delta\downarrow0\). This even gives a zero limsup in (A).

Conversely choose fixed \(\gamma\) with ordered upper ratio in (A) below \(\delta\epsilon^2/64\). Set \(c=\gamma^2\epsilon^2/16\). Greedily remove from the remaining readings any cap \(v\cdot F>\epsilon n,\ |v_i|\le1\) of remaining mass greater than \(e^{-cn}\). At most \(e^{cn}\) caps are removed. Under \(Q_0\) the event that some removed center satisfies \(v\cdot Z>\gamma\epsilon n/2\) has probability at most \(e^{-cn}\) by the bounded independent sign tail and the union bound. Under \(Q\), conditional on any removed reading, its corresponding test succeeds with probability at least \(1-e^{-2cn}\) by the same tail around the conditional mean. If removed mass exceeds \(\delta\), binary data processing gives divergence at least \(\delta(1-e^{-2cn})cn-\log2\), impossible eventually. The residual set works in (B) by taking \(v=F'\) and averaging. This equivalence uses one law of readings for all \(\gamma\). The draft's sufficient diagonal choice of different grids at different \(\gamma\) needs no converse.

## 4. Limits and the November reconstruction

Use \(\hbar=c_{\rm light}=1\), lengths in the reference unit \(\ell_0\) fixed before spectral tests, \(L=P_p,\ a=1/D_N,\ M=L D_N,\ V=L^3\). Reserve \(N\) for mesh and \(n\) for observations. Use the parent coupling \(\beta_{Np}\) and transverse volume even in \(X(2q_s)\). With the selected refinement \(p_j\), write \(\mathcal L^+=\limsup_j\limsup_N\). The finite inequalities apply at each regulator. No transfer to a vacuum cylinder is implicit.

1. Fix a strictly ordered word on a nested physical grid, a backward shift \(b>0\) on that grid and a bounded substitute at a fixed accuracy. Fit the insertions with strict time margins into a slab of width \(w\ge1\) steps bounded **in physical units**, including the shift. Use the same source at all separations. Work first with a real difference divided by a fixed cap, \(|f|\le1\). Fix the grid of translates with \(n/V\ge d_*>0\) eventually, the ordered data and the noise \(\gamma>0\). Their laws can depend on \(N,p\). Enlarging a slab to length \(h\) in (5) must not change the data fed to its predictor. In particular an exterior predictor recomputed on a different past for each \(s\) cannot itself be interpolated this way. It may bound a fixed scalar predictor by nested projections.
2. At fixed \(0<t<s\), \(a q_r\to r\) for both \(r=t,s\). First take sufficiently large periods to fit every placement and then sufficiently fine meshes depending on period. The insertion kernel \(U\) of any fixed reading on the \(w\)-slab is dominated by its cap times \(K_w\). Expanding \(\operatorname{Tr}(U A^k U^* A^{M-2w-k})/Z\) gives (7), including the zero modes with \(A^0=1\). Hölder on the sum over the two spectral indices **and** readings proves the log chord. No factorization of readings is used. Integration of independent coins is done first. Apply the ordered upper limits at fixed \(t,s\), with \(q_t/q_s\to t/s\). The two endpoint bounds for the integrated residual are \(4\) and \(\gamma^{-2}\sqrt{24/d_*}\exp[-ms+o(s)]\) by (6). Let \(s\to\infty\) along the good sequence. The resulting bound is \(4 e^{-mt}\). Rounding is harmless by continuity of powers on bounded nonnegative bases with limiting exponent in \((0,1)\). The thermal duration is \(2s\). If the right side of (6) were \(e^{-ms+o(s)}\), the resulting rate would be \(m/2\).
3. Triangle in the reflected direct sum gives (8) since the predictor's reflected pairing is bounded by its ordinary second moment. Now send \(\gamma\) to zero along (A) or (9), or improve the prediction grid in the deterministic version. This works separately at each fixed target time. The \(4e^{-mt}\) survives unlimited deterioration of \(d_*\) between these choices. Multiplying back the cap gives a constant depending on accuracy. Real and imaginary parts can be added because the real reflection form is symmetric. For a fixed unscaled substitute \(B\) one now has \(\mathcal L^+ C_B(T)\le K_B e^{-mT}\) for each fixed positive grid time \(T\).
4. Interpolate **that same** \(C_B(t)\) between \(0\) and \(T>t\), take the ordered limits again, then \(T\to\infty\). This gives \((\mathcal L^+ C_B(0))e^{-mt}\), also when the short endpoint vanishes. Only now take the substitute error to zero. Equivalently one can nest both chords at finite regulator and take limits in the order mesh, selected period, \(s\), predictor accuracy, \(T\), substitute accuracy. No convergence of the substitute moments and no moving-time continuum estimates are required.
5. **Qualification on line 115.** If the pressure uses only an iterated liminf, one can still prove the literal target inequality. At fixed \(t,T,s\) and accuracies choose cofinally many periods each with arbitrarily fine meshes satisfying the pressure bound up to tolerance at \(s\). Use both finite chords on those same pairs. Take the tolerance to zero, then the preceding outer limits. All other upper bounds must hold there, including both parts of complex tests. The literal endpoint moments have their original iterated limits, so they can be compared on those pairs. This does **not** give the displayed full-sequence limsup for residuals from a pressure liminf. Separate good subsequences for pressure and observability would be insufficient. With volume first, an unrelated diagonal, or Perron boundary conditions one must supply the endpoint comparisons and reconstruction for that order anew.

**Source inspection.** I checked the local [November Lean snapshot](https://github.com/yang-mills-group/OpenAI-YM-20261104/tree/c1bb5a5566b2bad9d593980d470439f815895317/lean) at `c1bb5a5566b2bad9d593980d470439f815895317` (Apache 2.0 with notices). Paths below are relative to its `lean/` or `lean/YangMills/` directory. These are source-level dependencies, without a fresh kernel replay.

* [Construction](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/WilsonProof/Construction.lean#L95-L103), `WilsonProof/PublishedLattice.lean` and `PerturbativeMatching/NativeLattice.lean` tie the matched refinement to the chosen `construction.{0}` paths, family, couplings, and literal `seen` insertions. Use this specific witness for the [bounded approximation argument](pressure-audit.md#obtaining-bounded-probes-on-the-published-run). Two unrelated existential witnesses cannot be combined.
* In `YM/FullVolume/Cross.lean` the first output of `Run.again` supplies the original family's `Ties`. The inputs to `Accent.inTime` in `YM/MergeProof/South/FinalG.lean` and the definition of `Origin.honest` in `YM/Next/UV_STRESS/Atom.lean` concern the bounded interior replacement and replicated **difference** root. Use `Extraction.Order.full` in `YM/Extraction/Orders.lean:42–51`. The cap is fixed before the eventual mesh and period tails. A fixed sufficiently fine cell works. No shrinking support refinement beyond this is needed.
* The centered grid, `root_oriented` and `tariff` in `YM/Push/GRID_APPROXIMATION/{Geometry,Translate,Telescope}.lean` allow product errors at **distinct** grid cells. With original roots bounded by \(c_i\) from a first approximation and the triangle bound, the error is at most \(\prod_i(c_i+\epsilon_i)-\prod_i c_i\). Use actual mirror links and `starToken` from `WilsonProof/NativeSupport/IssuedRuns/FinalWilsonData.lean`. Apply the comparison separately to the four expanded difference pairings at \(0,t\). The insertion centers are strictly separated even at zero gap. This argument supplies neither single-site ordinary \(L^2\) closeness nor a comparison of a growing array's tilted moment. Observability must be established for the bounded readings themselves.
* `YangMills/FiniteVolume.lean:33–43` then `YangMills/Existence.lean:20–33` give literal convergence on fixed separated configurations. Use `CorrelationHierarchy.lean:117–144` for coverage, phase continuity, mixture and full support, and `VacuumReconstruction.lean:92–149` for ordered waves in **every** phase. Conditional on the [point-word lemma](../proofs/window.md#2-why-the-point-words-see-the-physical-space), the averaged pairing is the Laplace transform of \((1-e^{-bE})^2d\mu_{\chi,W}(E)\) integrated over the phase law. The difference kills phase constants. Any positive averaged mass on \([u,v]\subset(0,m)\) contradicts the bound along unbounded grid times. A continuous nonnegative bump in \(e^{-\tau E}\) inside the interval has a continuous phase integral by polynomial approximation, using grid times \(k\tau\) including zero. Full support removes the exceptional phases separately for each word. Exhaustion, strict-order norm continuity and cyclicity then kill the spectral projection on \((0,m)\).

Thus a common rate gives \(d_{\rm phys}\ge m/\ell_0\) with this dimensionless convention. Nonempty excitation spectrum still uses the separate trace and faithfulness argument in [the word lemma](../proofs/window.md). A subnet can miss a tensor factor with soft excitations. Energy density alone gives only \(m/(2\ell_0)\) via [the separate stress theorem](../proofs/stress.md) with its own hypotheses.

## 5. Exactly soluble and adverse controls

**Four-dimensional massive real Gaussian field.** Use the periodic isotropic lattice action \(\tfrac12\langle\phi,(-\Delta_a+\mu^2)\phi\rangle_{a^4}\) with \(\mu>0\), including the spatial zero mode. In an orthonormal real spatial Fourier basis each factor has kernel proportional to
\[
 \exp[-(x-y)^2/(2a)-a\omega_a^2(x^2+y^2)/4],\qquad
 \omega_a^2=\mu^2+4a^{-2}\sum_j\sin^2(ap_j/2).
\]
[Mehler's identity, DLMF 18.18.28](https://dlmf.nist.gov/18.18.E28) after Gaussian weighting and rescaling gives normalized eigenvalues \(e^{-kaE_a}\), \(k\ge0,\ E_a=2a^{-1}\operatorname{arsinh}(a\omega_a/2)\). Indeed the cross coefficient divided by twice the absolute diagonal coefficient is \(1/(1+a^2\omega_a^2/2)=1/\cosh(aE_a)\). Thus
\[
 \lim_{L\to\infty}\lim_{a\downarrow0}X(2q_s)/L^3
 =\int_{\mathbb R^3}\!-\log(1-e^{-2s\sqrt{\mu^2+|p|^2}})\frac{d^3p}{(2\pi)^3}
 \sim (\mu/(4\pi s))^{3/2}e^{-2\mu s}.
\]
At fixed \(L\) the sum over \(p\in(2\pi/L)\mathbb Z^3\) in the Brillouin zone is dominated by an exponentially summable envelope since \(E_a\ge c_\mu\sqrt{\mu^2+|p|^2}\) for \(a\le1\). Then take the Riemann limit. For the asymptotic use the first log term and \(p=\sqrt{\mu/s}\,u\), with exponentially small tails outside a neighborhood of zero.

For bounded Lipschitz functions of finitely many smooth compact spacetime smearings take normalized time differences on disjoint spatial translates with fixed positive density. Conditional on the independent second copy, \(H=\sum_i v_i f_i\), \(|v_i|\le1\), is centered by time translation and its gradient in the \(a^4\) norm has squared norm at most \(Cn\) by disjointness. The covariance norm is at most \(\mu^{-2}\). Hence \(\Phi_n(z)\le Cz^2/(2\mu^2)\) uniformly. For a direct check whiten the Gaussian, interpolate two standard copies at correlation \(r\in[0,1]\), and differentiate \(E[H(X)e^{zH(Y_r)}]\). Gaussian integration by parts gives \(zE[e^{zH(Y_r)}\nabla H(X)\cdot\nabla H(Y_r)]\). Integrating \(r\) bounds the log moment derivative by \(zCn/\mu^2\). Smooth approximation handles Lipschitz tests.

The test sees the true edge. For a nonzero nonnegative smooth smearing \(g\) at positive times the one-field reflected measure is the pushforward of
\[
 \left|\int e^{-t\omega_p}\widehat g(t,p)\,dt\right|^2
 \frac{d^3p}{(2\pi)^3\,2\omega_p},\qquad \omega_p=\sqrt{\mu^2+|p|^2},
\]
by \(p\mapsto\omega_p\), with nonzero weight arbitrarily near \(\mu\). The difference preserves that weight. Smooth smear covariance convergence follows from the Fourier multiplier and rapid Fourier decay, and fixed smeared moments are uniformly bounded by Gaussian moments. Clipping at growing caps therefore gives the required endpoint comparisons by Cauchy–Schwarz. The free oscillator spectrum has no excitation below \(\mu\). This checks the factors of two, physical units and nonzero signal in a continuum model, independently of Wilson dynamics.

**Strictness of (A).** At \(n=L^3\) sites take \(n+1\) independent fair telegraph spins of one-step correlation \(e^{-a\mu}\) and an independent common flag resampled each step with probability \(\eta_n=e^{-\sqrt n}\) of being on. These are reversible positive semidefinite transfers with strictly positive entries. The flag has rank one, so \(X(2q_s)=(n+1)\log(1+e^{-2a\mu q_s})\). Read the local spin unless flagged, when all sites read the extra spin. Take half the difference at two times separated by fixed \(b>0\). On the periodic parent, conditional on both flags off, the observations at distinct sites are independent and centered, so the output sign law is fair product. By convexity \(D/(n\gamma^2)\le2\eta_n\). Yet both flags on in both copies, with the extra spin making the same prescribed change, costs only \(e^{-4\sqrt n}\) times a probability bounded below for large periods. Indeed the periodic bit correlation at \(k\) steps is \((r^k+r^{M-k})/(1+r^M)\), \(r=e^{-a\mu}\). The overlap on this event is one per site. Consequently \(\mathcal L^+\Phi_n(z)=z\) for \(z>0\). This common flag is an abstract, spatially nonlocal control.

**Failure of local-limit reasoning.** In §7 of the draft the repeated array has only \(k^3J\) independent bits. Even on periodic loops each fixed bit has the preceding periodic correlation formula with mass \(2^{-j}\). Fixed windows converge by independence on distinct cells and summable weights. The extension by exceptional states preserves stochasticity and scales every nonconstant old eigenvalue by \(1-\epsilon_L\), by integration against the new stationary law. For periodic loops the repeated-state indicator has the iid reference weights tilted by the old loop trace only on the all-repeated path. A fixed window encounters an exception with probability at most its length in steps times \(\epsilon_L\). For mesh first one can take \(\epsilon_{L,a}=a^2/(1+L)\). Ordered pressure density vanishes for all fixed positive times, although the limiting local difference has weights down to zero. In fact (A) fails on the full grid. The two endpoint bit patterns give at most \(2^{2k^3J}=\exp(o(n))\) possible repeated reading vectors. Their squared norm per site has a positive limiting expectation from the first bit alone, hence stays above some positive constant with positive probability. Those vectors as cap centers violate the small removed-mass conclusion in §3. This failure survives fixed-window convergence to a spatially independent law.

## 6. Reproduction and prior art

I ran the following single-threaded Python check. The first part enumerates both endpoint marginals for a nonuniform Perron vector, in floating point. It is diagnostic. The second part checks the likelihood-square identity for a correlated four-sign prior with exact fractions.

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
python3 -B - <<'PY'
from itertools import product
from math import log, sqrt, prod
from fractions import Fraction as F
r, v = 0.6, (0.6, 0.8)
def K(k, i, j):
    return (i == j)*r**k + (1-r**k)*v[i]*v[j]
def X(k):
    return log(1+r**k)
def R(k, i):
    return sqrt(K(2*k,i,i))
for h,q,g in ((1,1,1),(2,1,2),(3,2,3),(4,3,3)):
    M = 2*h+q+g
    E = list(product(range(2), repeat=2))
    w = {(i,j):R(q,i)*K(h,i,j)*R(g,j) for i,j in E}
    a = sum(w.values())
    J = {((i,j),(l,m)):K(h,i,j)*K(h,l,m)*K(q,i,l)*K(g,j,m)/(1+r**M)
         for (i,j),(l,m) in product(E,repeat=2)}
    p = {x:sum(J[x,y] for y in E) for x in E}
    I = sum(b*log(b/p[x]/p[y]) for (x,y),b in J.items())
    D2 = log(sum(b*b*a*a/w[x]/w[y] for (x,y),b in J.items()))
    bound = X(2*q)+X(2*g)+X(2*h)-2*X(M)
    assert abs(sum(p.values())-1)<1e-12 and I<=D2+1e-12<=bound+2e-12
    print(M, *(round(u,8) for u in (I,D2,bound)))
n, gamma = 4, F(1,2)
S = list(product((-1,1),repeat=n))
P = {x:sum(prod(F(2+t*i,4) for i in x) for t in (-1,1))/2 for x in S}
L = {z:sum(P[x]*prod(1+gamma*i*j for i,j in zip(x,z)) for x in S)
     for z in S}
two = sum(P[x]*P[y]*prod(1+gamma**2*i*j for i,j in zip(x,y))
          for x,y in product(S,repeat=2))
assert sum(P.values())==1 and sum(L.values())==2**n
assert two==sum(b*b for b in L.values())/2**n
print(two)
PY
```

For periods \(4,7,11,14\) I obtained mutual informations \(0.40444952,0.26448734,0.09059504,0.04684919\), all below the corresponding product-reference log second moments and (5). The exact sign second moment is \(67073/65536\).

[Van Erven and Harremoës v2, Theorems 3 and 31](https://arxiv.org/pdf/1206.2459v2) give divergence monotonicity and the variation normalization. [Austin v4, (32)](https://arxiv.org/pdf/1809.10272v4#page=25) gives conditional DTC. [Calmon et al. v1, §2](https://arxiv.org/pdf/1704.00820v1) supply the conditional-expectation singular value viewpoint. [Perry et al. v2, §§3.2 and 3.6](https://arxiv.org/pdf/1609.05573v2) use independent-copy likelihood moments and conditioning to handle rare signals in a different inference problem. These comparisons concern the methods. I make no priority claim. No external code or data were copied.

**Open.** Prove a thermal bound and one adequate observation estimate on the same tuned periodic family, or dispense with the latter by exploiting additional Wilson structure. The finite-control calculations, the further equivalence (A)–(B), and the free-field test supply no such estimate. Full Yang–Mills identification and independent verification remain separate.

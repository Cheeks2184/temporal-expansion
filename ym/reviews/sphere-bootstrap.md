# Independent review of the stress sphere criterion

**Verdict, 16 December 2026.** The implication holds conditionally. I examined the statement before seeing a proposed proof. The short proof below uses Euclidean rotations and the forward cone to control a derivative. It works without disintegration into mass shells. I also give a stronger constant using the conserved stress spectral representation. Neither the required infrared estimate nor the small initial value has been established here for Yang–Mills.

## Statement reviewed and attempted counterexamples

Fix one nontrivial phase in one November hierarchy with all the hypotheses of the [local charge reduction](../proofs/stress.md). Use the same group, Wilson tuning, volume refinement, phase, stress normalization and fixed length unit $\ell_0$ throughout, as in [the point-word construction](../proofs/window.md). The argument concerns the reconstructed infinite-volume theory, after the fixed-period continuum limits and then the chosen period limit. Time $0$ in tensor indices denotes the source's last axis. Write $S_A$ for the Euclidean Ward stress centered in this phase, $A=(a,b)$ for **ordered** indices, $\epsilon_A=(-1)^{\#\text{ time indices in } A}$, and $J=\operatorname{diag}(\epsilon_A)$. Define
\[
 C(s)=\sum_A\epsilon_A\langle S_A(0) S_A(se_0)\rangle,
 \qquad X(t)=t^8(t/t_0)^{2k} C(t).
\]
At separated points the expectation of three centered fields equals the third cumulant. The proposed hypothesis for $t\ge t_0>0$, $u\in S^3$, $k\ge0$, $0<K<\infty$ is
\[
 |\langle S_D(tu) S_A(0) S_B(2te_0)\rangle|
 \le K(t/t_0)^k\sqrt{C(2t)}\,C(t).                                      \tag{1}
\]
Only $D=(a,0)$ and $A=B$ are needed. For a registered $R\ge t_0$ it suffices to have (1) at $t=2^jR$ for every integer $j\ge0$.

* A massless free real scalar with canonical stress is gapless and satisfies (1) with $k=0$. Wick contraction gives $C(t)=a t^{-8}$ with $a>0$ and the centered three-point function is homogeneous of degree $-12$ and bounded at unit scale on this compact separated family. Thus the envelope by itself is insufficient. Below, its Ward normalization forces $BK\sqrt a\ge1/4$ at $k=0$, too large for either smallness test.
* A spectator massless sector tensored with a massive sector would defeat a measurement of the massive stress alone. That tensor fails the implementation identity on the spectator fields. Taking only a massive cyclic algebra also fails cyclicity on the product. A mixture with different stress means has extra zero-energy covariance. Centering must use the fixed phase, or an additional argument must remove and control the mixture terms.
* A Laplace transform with a very soft tail can have arbitrarily small logarithmic slope on some scales. Mere positivity cannot replace the angular argument below. Integrating the Ward upper bound out to infinity using $C(s)\le C(t)$ for $s\ge t$ gives a divergent majorant.

**Quantitative conclusion.** Take $B=128\pi$ and $L=1$ in the direct proof, or $L=3$ using the conserved spectral representation in [the power note](../proofs/stress-power.md) and contracted below. If
\[
 q=2^{8+2k}(BK/L)^2 X(R)<1,
 \qquad\text{then}\qquad
 0<\frac{\log(1/q)}{2R\ell_0}\ \le\ \Delta_{\rm phys}<\infty.           \tag{2}
\]
In a nontrivial phase satisfying the charge reduction, $C(t)>0$ for every $t>0$. Otherwise positivity and strict positivity of the heat multiplier would give a vanishing connected energy-density measure, so the charge reduction with arbitrarily large thresholds would leave no excited spectrum. The same reasoning and the inequalities below rule out $K=0$.

## A slope estimate without a mass-shell theorem

The relevant [November structures](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/Existence.lean#L17-L35) include the Euclidean Ward laws, table laws, reconstruction and phase sources on the same hierarchy. In [VacuumReconstruction](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/VacuumReconstruction.lean#L35-L153), the Minkowski label is $-\zeta_a\zeta_b$ times the Euclidean one with $\zeta_0=-i$ and $\zeta_j=1$ in space. Hermiticity and antilinearity therefore give the adjoint sign $\epsilon_A$, also after centering by the unit. In particular, the time-time coefficient is $+1$. Define the $16\times16$ matrix
\[
 G_{AB}(z)=\langle S_A(0) S_B(z)\rangle,\quad
 M(s)=J G(se_0),\quad F(s,x)=\operatorname{tr}\big[J G(se_0+x)\big]
\]
for spatial $x$. The ordered two-point function is translation invariant by translation covariance with fixed labels and the ordered continuation. One-point functions are constant by the same argument. The centered tensor transforms covariantly since its mean transforms covariantly and unit insertion deletes a slot.

For clarity, take $0<h<s/2$ and the centered point vectors $v_A$ at height $h$ and spatial origin. The [ordered-wave lemma](../proofs/window.md#2-why-the-point-words-see-the-physical-space) gives
\[
 M_{AB}(s)=\langle v_A,e^{-(s-2h)H}v_B\rangle,\qquad
 F(s,x)=\int e^{-(s-2h)E+i\mathbf p\cdot x}\,d\nu_h(E,\mathbf p),
 \quad \nu_h=\sum_A\langle v_A,P(\cdot)v_A\rangle .
\]
Spatial momentum sign can be reversed throughout. The mixed pairing follows by polarization or the same joined wave, with spatial translation of the right point. These uses require the common adjoints, joint tempered boundary, slice bounds and agreement at ordered imaginary times, in addition to W0–W2. The point vectors are obtained by bandlimited approximate identities on a fixed positive-height slice. No unsmeared real-time operator on the vacuum is assumed. In particular $M(s)\succeq0$, $F(s,0)=C(s)$ and $C(s)\to0$ as $s\to\infty$ by centering, the cone and uniqueness of the translation-invariant vacuum. Differentiation at $s>2h$ is legitimate since $|\mathbf p|\le E$ and the residual exponential dominates every polynomial.

Let $r=(s^2+|x|^2)^{1/2}$. Choose a Euclidean rotation $U$ sending $re_0$ to $se_0+x$. For $D=U\otimes U$ the separated tensor law gives $G(se_0+x)=D G(re_0)D^T$. The full ordered-index sum ensures $D$ is orthogonal. Thus
\[
 |F(s,x)|=|\operatorname{tr}(D^T J D J M(r))|\le \operatorname{tr} M(r)=C(r).
\]
The inequality follows by diagonalizing the positive matrix and using the unitary norm of $D^T J D J$. Equality holds at $x=0$. Restrict to $x=ze_j$ and compare second derivatives of $\operatorname{Re}F$ and $C(r)$ there. This gives
\[
 \int p_j^2 e^{-(s-2h)E}\,d\nu_h\ \ge -C'(s)/s.
\]
Summing over the three axes and applying the cone yields $C''(s)\ge-3C'(s)/s$. Since $h$ was arbitrary, $s^3[-C'(s)]$ is nonincreasing on $(0,\infty)$. Integrate $-C'$ from $s$ to infinity using this bound to obtain
\[
 C(s)\le \tfrac{s}{2}[-C'(s)],\qquad
 -C'(2t)\ge L C(2t)/t,\quad L=1.                                  \tag{3}
\]
The angular comparison uses positive semidefiniteness of the full OS-paired matrix. Positivity of its trace alone would be insufficient. Omitting the mixed-component signs or counting each symmetric off-diagonal entry only once without compensating weights would invalidate this argument.

## From the Euclidean identity to the exact sphere

Use [StressTensor, lines 28–49 and 71–87](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/StressTensor.lean#L28-L87) and [Reconstructed.permutation and smooth](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/CorrelationHierarchy.lean#L117-L135). Apply the translation identity with direction $0$ to the two fixed centered labels at $0,2te_0$. They are grade-four linear combinations with the unit. The shell insertion can also be centered because its constant mean multiplies a two-point function independent of the integration variable and $\int\partial_a\chi=0$. The first-slot derivative with the other point fixed is $-C'(2t)$ after the signed sum. There is **no factor two** from differentiation of the separation parameter.

Choose a nonnegative smooth approximate delta $\rho_\delta$ of integral one supported in $(t-\delta,t+\delta)$, $0<\delta<t/2$, and $\chi(y)=\int_{|y|}^\infty\rho_\delta(r)\,dr$. This is a smooth compact window, constant near both insertions with values one and zero respectively. Set
\[
 V_a(y)=\sum_A\epsilon_A\langle S_{a0}(y)S_A(0)S_A(2te_0)\rangle.
\]
The minus sign in the source's flux cancels the negative radial derivative. In polar coordinates the result is
\[
 -C'(2t)=\int \rho_\delta(r) r^3\int_{S^3} u\cdot V(ru)\,d\sigma(u)\,dr
        =t^3\int_{S^3}u\cdot V(tu)\,d\sigma(u).                        \tag{4}
\]
The second equality follows by taking the limit of the first expression at fixed $t$. Smoothness on the compact separated annulus gives uniform continuity, including where the insertion has equal Euclidean time with the first point. The shell can cross time orderings. The unordered smooth table and permutation law cover them. We need no extension of an ordered Wightman wave to collisions. Every test $\partial_a\chi$ vanishes on neighborhoods of the insertions, annihilating even derivatives of delta terms supported there. The enclosed translation action already appears on the right of the given Ward law. Separated conservation alone would leave the value of the flux undetermined. Crucially, (1) is applied **after** taking this limit, so no nearby-radius bound with displaced spectator is required.

For $U$ fixing $e_0$, the contraction over $A$ is invariant because $D^T J D=J$, hence $V(Uy)=U V(y)$. Rotate the spatial part of $u$ onto one axis before applying (1). The modulus of the contraction is at most
\[
 16\big(|u_0|+\sqrt{1-u_0^2}\big)K(t/t_0)^k\sqrt{C(2t)}\,C(t).
\]
The two angular integrals are $8\pi/3$ and $16\pi/3$ respectively, using $d\sigma\mapsto4\pi\sqrt{1-z^2}\,dz$ for $z=u_0$. Thus
\[
 -C'(2t)\le B K t^3(t/t_0)^k\sqrt{C(2t)}\,C(t),\qquad B=128\pi.         \tag{5}
\]
A check without spatial alignment gives $B=16\cdot4\cdot8\pi/3=512\pi/3$ from $\sum_a|u_a|$. Both constants use ordinary area, $|S^3|=2\pi^2$.

## Iteration and physical spectrum

Equations (3) and (5) give $\sqrt{C(2t)}\le(BK/L)t^4(t/t_0)^k C(t)$. With $A_*=2^{8+2k}(BK/L)^2$ this is
\[
 X(2t)\le A_* X(t)^2,\qquad A_* X(2^j R)\le q^{2^j}.
\]
Set $m=\log(1/q)/R$. Positive weight of $\nu_h$ in any $(0,d]$ with $d<m$ would lower-bound $C(2^jR)$ by that weight times $e^{-d(2^jR-2h)}$, contradicting the dyadic upper bound. Positivity of each summand excludes this interval for the time-time point vector. Via spatial and temporal translations and removal of the height multiplier on compact time frequencies, this is the hypothesis on all smeared energy densities in [the charge reduction](../proofs/stress.md#the-actual-wilson-target). Its locality, analytic completion, common domain, covered cyclic algebra and continued finite-cutoff translation commutators give the full spectral exclusion $(0,m/2)$. This last step is a separate dependency. A hole for the stress vacuum vectors alone would not exclude hidden sectors. Nontriviality and vacuum uniqueness give a nonzero positive spectral projection in some bounded interval by countable exhaustion. These prove (2).

## Sharper slope from conservation

Here is a separate check using the positive matrix spectral representation (1) in [the power note](../proofs/stress-power.md), including its treatment of exceptional null weight. The time-time estimate in that note alone would not control the sum. At invariant mass squared $b$ and $v=|\mathbf p|^2=E^2-b$, the ordinary component trace of the scalar projector numerator is $3b^2+4bv+4v^2$. The spin-two trace is $5b^2+(20/3)bv+(8/3)v^2$. Indeed $\operatorname{tr}\Pi=3b+2v$, $\operatorname{tr}\Pi^2=3b^2+4bv+4v^2$, and the spin-two trace is $(\operatorname{tr}\Pi)^2/2+\operatorname{tr}\Pi^2/6$. All Minkowski-to-Euclidean label factors have modulus one in the adjoint pairing.

After angular integration the shell measure is $2\pi\sqrt v\,dE$. In $s^6 C(s)$ substitute $x=sE$, $z=s^2 b$, $w=x^2-z$. Apart from $2\pi e^{-x}$ the two kernels have the form
\[
 H(z,x)=\sqrt w\,(a z^2+dzw+e w^2),\qquad w>0,
\]
extended by zero for $w\le0$, with $(a,d,e)$ as above. At fixed $x$,
\[
 2\sqrt w\,\partial_z H=-a z^2-(3d-4a)zw-(5e-2d)w^2.
\]
These expressions reduce to $-3z^2-12w^2$ and $-5z^2$. Each kernel is continuous and nonincreasing in $z$, including the endpoint. Integrate against the positive shell measures to conclude $s^6C(s)$ is nonincreasing. This includes a possible null atom and avoids differentiation of a moving shell edge. Smoothness now gives (3) with $L=3$.

## Scope, controls and prior art

* For the massless example, substitute $-C'(2t)=8a/(2t)^9$ in (5) to get the stated obstruction. For a nonvacuous positive control take the massive free real scalar of mass $M>0$ with normal-ordered canonical stress on its full field space. Each centered triangle contraction joins all three edges. The massive Euclidean propagator $M K_1(Mr)/(4\pi^2 r)$ and its first two Cartesian derivatives are $O_{M,t_0}(r^{-3/2}e^{-Mr})$ for $r\ge t_0$. The three distances are $t,2t$ and at least $t$, giving $O(t^{-9/2}e^{-4Mt})$. A spatial diagonal stress has nonzero two-particle creation amplitude near the two rest momenta from its time-derivative and mass terms. Restricting both momenta to balls of radii proportional to $s^{-1/2}$ gives $C(s)\gtrsim s^{-3}e^{-2Ms}$ for large $s$. Positivity and continuity cover the remaining compact interval. Thus (1) holds with $k=0$, and two-edge Wick contraction gives the matching upper bound and eventual smallness. The lower bound in (2) tends to $M/\ell_0$ as $R$ increases when $M$ is in reference units. These examples test the general mechanism, without claiming a Wilson realization.
* The criterion is only a one-scale test **given** an unbounded sequence of infrared estimates. A finite list of checks of (1) cannot bootstrap indefinitely. The signed angular flux bound (5) alone suffices. In that weaker form it is directly a differential constraint on $C$ by (4). An absolute angular average is intermediate. Reflection positivity of two-point data by itself gives none of these upper bounds. A bound with an unknown normalization growing with the registration scale does not certify (2).
* One can replace $K(t/t_0)^k$ at $t_j=2^j R$ by positive $K_j$. For $Y(t)=t^8C(t)$, iteration gives $2^{-n}\log Y(t_n)\le\log Y(R)+\sum_{j<n}2^{-j-1}\log[2^8(BK_j/L)^2]$. A strictly negative finite limit superior on the right suffices, with its negative divided by $2R\ell_0$ as a physical lower bound. The polynomial case recovers (2) since $\sum_{j\ge0}j2^{-j-1}=1$. This identifies the exact accumulated cost of nonuniform bounds in this argument.
* [Osborn and Petkou, §§6–7](https://arxiv.org/pdf/hep-th/9307010#page=21) analyze stress three- and two-point Ward identities, coincident singularities and a separated Hamiltonian insertion in conformal theories. [Karateev, equations (3.47)–(3.51)](https://arxiv.org/pdf/2012.08538#page=21) gives the conserved spectral decomposition with a qualification at zero invariant mass. [Simon, Theorems 1.1–1.3](https://math.caltech.edu/SimonPapers/127.pdf#page=1) derives exponential decay from separating-set inequalities and finite-scale smallness in ferromagnets. [Aizenman and Simon](https://doi.org/10.1007/BF01982713) use local Ward identities for multicomponent ferromagnets. These are precedents for parts of the method. Their model-specific correlation inequalities and conformal constraints supply no estimate (1) for a reconstructed four-dimensional Yang–Mills phase. I make no priority claim.

**Disposition.** Accept the conditional implication. Keep the actual infrared envelope, a certified seed with the same constants, and physical Yang–Mills identification open. This is an analytic review of the statement and source interfaces, without a Lean replay of the argument.

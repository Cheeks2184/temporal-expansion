# Which wavefunctions can certify the short-axis test?

## 1. A sufficient variance test

Use the full periodic Wilson transfer $T$ on a spatial torus of sides $2n$, with even time period $n$, at exactly the bare coupling in [the purity test](purity.md). Put $K=T^{n/2}$, $Z_n=\operatorname{Tr}T^n$, $\rho_n=T^n/Z_n$ and $W(dx)=\rho_n(x,x)\,dx$ in probability Haar coordinates. The slice includes all spatial bonds. For a smooth strictly positive gauge-invariant trial $\psi$ of unit $L^2(dx)$ norm suppose
\[
 \operatorname{Var}_{\psi^2 dx}(g)\le C\int |Dg|_A^2\psi^2 dx
\]
on smooth invariant functions, with $A(x)$ a bounded positive semidefinite weight on derivatives in a common invariant orthonormal frame. Take gauge-covariant weights to make the expression invariant. The hypothesis can fail, for instance if the derivative misses a gauge-invariant disconnected sector.

Let $b_+,b_-$ be the spatial logarithmic derivatives at $x$ of the weights of the two adjacent steps, each with half the spatial action. Use the same frame, including the derivative of the inverse link in the incoming step. No extra reflection sign occurs. Given $x$ and the opposite slice $y$, the two interiors are independent, and either score has conditional mean $D_x\log K(x,y)$. Writing $h=D\log\psi$, this gives the nonnegative expectation
\[
 E=\mathbb E[(b_+-h)^\top A(x)(b_--h)]
   = Z_n^{-1}\iint |D_xK-hK|_A^2\,dx\,dy.
\]
For fixed $y$, $K(\cdot,y)$ is invariant by independent endpoint projection. Apply the variance inequality to $K(\cdot,y)/\psi$ and integrate in $y$. The mean-square term gives $\|K\psi\|^2/Z_n$. Thus
\[
 1-CE\le \langle\psi,\rho_n\psi\rangle\le
 p_0=\|\rho_n\|,\qquad
 \operatorname{Tr}\rho_n^2\ge p_0^2 .
\]
In particular $CE\le .028$ implies purity at least $.972^2=.944784$. At the [specified periods and refinements](purity.md) this would imply a physical gap of at least $.0318/\ell$, subject to the stated continuum hypotheses. The variance constant itself is not a physical Hamiltonian gap. This is a conditional sufficiency result. The [independent proof](../reviews/electric-test.md) checks the transfer normalization, sectors, both conditionings, an optimized score, and prior art.

## 2. An obstruction for the actual Wilson law

For probability laws use affinity $\mathcal A(P,Q)=\int\sqrt{dP\,dQ}$. Kernel Cauchy–Schwarz gives $|\rho_n(x,x')|\le\sqrt{\rho_n(x,x)\rho_n(x',x')}$. Hence, even without smoothness or positivity,
\[
       \langle\psi,\rho_n\psi\rangle\le
                   \mathcal A(W,|\psi|^2dx)^2 .                       \tag{1}
\]
The same bound works on any rectangular spatial torus with even time period. The diagonal measure is an exact thermal slice. No identification with a pure ground-state density has been made.

For $\beta\to\infty$ let $\log\beta\le M\le\beta^{1/6}$, with every side at least $M$. Distances are in sites using the periodic graph on initial vertices of positive links. A trial component has strictly positive a.e. Haar density and each one-link full conditional depends only on other links within radius $R$. Neither gauge invariance nor homogeneity of a component is required. The following conclusion uses [the enlarged microscopic comparison](maxwell-scale.md) and the [planar-curl argument](../reviews/mesoscopic-markov.md), with [a second proof check](../reviews/mesoscopic-audit.md). For $T_*=M^{1/4}$, $L=\max(L_0,\lceil R+1\rceil)$, $C_0 L\le k\le T_*$, and any mixture $Q$ of $J$ such components,
\[
          \mathcal A(W,Q)
             \le C_G k/T_* +\sqrt J\,e^{-c(k/L)^3}.                    \tag{2}
\]
All constants here are uniform in the trials. To see exactly how the stronger comparison changes the reviewed result, the comparison input is used only once, after restricting to a raw spatial $k$-cube. Keep the raw tree bonds and the scaled logs of all tree-fixed chords in one frame. In Wilson measure the raw tree is independent Haar by vertex invariance. For the other law it must be kept as conditioning information. By ordering time first, the four-dimensional tree contains the spatial tree. The TV cost for Wilson versus product tree Haar and the Gaussian cycles is $C_G k^2/\sqrt M$. Its contribution to affinity is at most the square root of twice that cost. This step precedes any decomposition of $Q$.

For clarity, the rest of the comparison has the following mathematical content.

1. In one color the spatial covariance on cycle currents is the multiplier $1/\sqrt{s(s+4)}$, with $s=\sum_{i=1}^3|e^{ip_i}-1|^2$. This follows by integrating the fourth Fourier variable of the exact curvature projection. The **marginal** chord precision on the open patch has a variational formula over currents supported there. On compact transverse directions of depth $m+2$ its quadratic deficit from the full multiplier $\sqrt{s(s+4)}$ is at most $C m^{-2}$ times the covariance form, by polynomial approximation of that square root to uniform error $C/m$. See [the derivation](../reviews/mesoscopic-markov.md#1-the-actual-precision-on-an-open-patch).
2. Horizontal discrete curls in cubes of side $L$, paired at vertical separation $4L$, have cross precision bounded away from zero at depth at least $A L$ for a sufficiently large fixed $A$. The [positive resolvent integral](../reviews/mesoscopic-markov.md#2-a-scale-independent-cross-term) prevents cancellation. Pack $N\ge c(k/L)^3$ pairs, putting their two halves into separated sets of chords $X,Y$. After conditioning on the other degrees of freedom, the Gaussian precision restricted to these directions has bounded norm and off-diagonal block of squared Frobenius norm at least $cN$. Whitening the diagonal blocks gives a cross matrix $B$ with $\|B\|_F^2\ge c'N$.
3. Every component has $X$ independent of $Y$ given the other patch links. The one-link conditionals pass to the marginal for interiors, and changing one coordinate at a time in the positive density ratio proves the assertion. The raw tree is in the complement. Conditional independence survives separate coordinate changes and further separate conditioning on each side. The overlap of a product density with the conditional Gaussian is at most $\det(1-B^*B)^{1/8}\le e^{-cN}$ by the fourth Schatten norm of the square-root density kernel. These estimates are for one joint Gaussian and allow correlations between different pairs. See [the proof and positivity limitation](../reviews/mesoscopic-markov.md) and [independent audit](../reviews/mesoscopic-audit.md). Subadditivity of the square root and Cauchy–Schwarz on the component weights give (2).

It follows that if
\[
                 1+\log J=o\big(M^{3/4}/(R+1)^3\big),
\]
the overlap in (1) tends to zero. Choose $k/L$ much larger than $(1+\log J)^{1/3}$ but much smaller than $T_*/L$. In particular $CE\ge1-o(1)$ whenever the trial in §1 belongs to this class. For fixed range, [another argument](../reviews/slice-markov.md) deals with certain singular or approximately local trials. One-link conditional independence by itself can be vacuous under hard constraints. A mixture here is of densities. A coherent superposition of amplitudes need not have such a density.

For a general mixture over a standard Borel label, the [information test](../reviews/mesoscopic-audit.md#information-required-even-of-a-continuous-label) bounds the necessary mutual information on one patch. Controlling the whole volume requires a separate argument because the label could be reused. A local form for a coarse field at long distances is compatible with this obstruction to global microscopic overlap. Nonlocal weak-coupling kernels have long been considered, for example by [Greensite and Olejník](https://arxiv.org/pdf/1310.6706v1#page=2). No priority claim is made. The entire obstruction occurs already at the Gaussian comparison level. It implies neither presence nor absence of a physical gap.

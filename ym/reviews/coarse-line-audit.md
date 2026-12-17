# Retained strips, time displacements and the physical edge

Independent analytic review, GPT-6.3 Astra, 16 December 2026 (Chicago). The requested [proof](../proofs/coarse-line.md) SHA-256 `783922a90c349b0e725f1fb9741f1c2aabacf5f13812cc5776cd5524d87f5c12` was just §5 (19 lines). I then audited the full text in commit `0374a66b9c646ff0dc98600d4d36eea4eda7ea10`, SHA-256 `da92482869c67393287fd1a164d23f706bbac7ef1a422e8a90ec2df0e41e7cc4`. The last 19 lines reproduce the requested digest exactly.

**Verdict.** The two sufficient conditions pass, with the qualifications in §1. I found no decay estimate for the unmodified information per length. There is a uniform estimate on the actual Wilson law for a different experiment. From a distant strip of arbitrary length, the information about a noisy time difference of *any* bounded retained reading is at most $O(s^{-2})$. There is a summable bound over scales. The same exponent holds for distinguishing two placements of a whole fixed window of raw retained links. A particular mixture of displacements gives an exponentially small information ceiling with explicit normalization. **Vanishing after that normalization is open** and would exclude exactly the desired open energy interval under the stated coverage. Sections 2–5 are new arguments for separate review.

## 1. Audit of the submitted argument

Use the group, faithful unitary representation, reference length $\ell_0$, time last, ordinary periodic Wilson action and selected history of [the history analysis](coarse-information.md#1-law-and-order-of-quantifiers). Thus $d=D_N$, mesh $\ell_0/d$, period $L\ell_0=P_p\ell_0$, dimensionless energy $\ell_0 H_{\rm phys}$. Use probability Haar, one positive square per unordered coordinate pair and cost $\beta_{Np}(1-\operatorname{ReTr}U_\square/\dim\rho)$, the actual coupling on that cube. There is no projection onto one phase or electric sector in the regulator. Time reflection conjugates and reverses normal links. The physical conclusion concerns the cyclic gauge-invariant representation in each phase and excludes an **open** interval above the vacuum.

* **Spatial estimate.** The schedule has $4\mid L$. At the fine meshes in use one can take an even interior width $w$ with the stated margins. Adjacent pads in the cyclic product give $T^{d-w}$, also across the last seam and in the alternating adjoint product. This justifies the even Schatten bound even for odd $d$. The chord on $[-1,1]$ must be applied to the random readings **before** conditional averaging. The independent auxiliary variables required there are conditional on the fine field. The singular-vector argument works by taking real parts, dropping $-\langle z_i,S z_i\rangle$, and applying Jensen with the missing norm mass placed at zero. The constants $5/2$ and, with [Bhatia–Zhan, (1.8)](https://www.theta.ro/jot/archive/2003-050-001/2003-050-001-003.pdf#page=2), $3/2$ check out. The [odd-line review](odd-line.md) covers the operator and parity issues.
* **Entropy.** Condition the joint law on $Y=y$ and use the unconditional $X$ law as reference. The conditional entropy cost averages to $I(X:Y)$. If private coins are used, append the same emission channel to the conditional and reference laws, or work directly with the observed output marginals. The optimizing real source gives $\sum_j\|E[F_j\mid Y]\|_2^2/(4C)$. This needs $F_j$ measurable on $X$ with at most private, independently generated extra randomness. Conditional independence given the fine field alone would not ensure the data-processing step for a hypothetical additional reader. The actual lenses and §5 coins meet the stronger requirement. Identical unit translates need equal *pairings*, not equal conditional regressions near the strip ends. The four real components, caps $2M$ on both sides and $2\sqrt{CI/J}$ give $32M^2\sqrt{CI/J}$. For bit experiments one may expand the real part of the final pairing and use one real second bit per term. Their finite sum of informations is safe. Separate lower limits of different experiments would be unsafe.
* **Retaining bounded functions.** I checked the selected construction and the kernel, support and lens steps against the [November Lean tree](https://github.com/yang-mills-group/OpenAI-YM-20261104/tree/c1bb5a5566b2bad9d593980d470439f815895317/lean) at `c1bb5a5566b2bad9d593980d470439f815895317` (Apache 2.0 with notices). In `YangMills/WilsonProof/PublishedLattice.lean` it is the same chosen family. In `YM/OPE/Therm/Law.lean`, `retro` uses the forward conditional pullback. In `YM/RG/Block.lean` the site tag enters **both** endpoint connectors. Integrating unused bonds and then sites in `YM/Push/GRID_APPROXIMATION/KernelLocal.lean` gives factorization on disjoint site sets. For a union of windows one can expand each constituent and take their union, then iterate this argument. `YM.Push.GridApprox.scales_budget` (in `Geometry.lean`), `Iterate.lean` and `Many.lean` give the vanishing collar, signed covariance and product rule. This works for joint readings even if windows within one reading overlap. Independence between the two summands of (5) is unnecessary.
* In `YM/MergeProof/South/FinalG.lean`, the accuracy inequality in `inTime` is eventual in the lens level **before** selection of one index. Intersect it with the finitely many other inequalities and room conditions first. In `Dine.lean`, `dials` controls the coefficient sum, `lens_supply` bounds the lenses before pullback, and the witness in `dine` is the indicated linear combination of pullbacks. Take the same coefficients on the actual coarse field, including the chart mask, and use linearity and `realityC`. These coefficients can vary with the parent but are chosen independently of the sampled field. Keep one choice through all translations. The [root telescope](coarse-information.md#3-retaining-the-actual-coarse-functions-in-the-approximation) uses four separate products of distinct slots. The positive and negative heights stay apart at zero shift. A literal $L^2$ approximation at a single site is unnecessary. Even with both spatial shifts the distance from the nominal cell center is below $1/20+2/20+1/40<1/2$. These are source-level checks of the cited implications, without a new replay of the construction.
* **Order of limits.** In (7) the open insertion and both arcs give the nonnegative squared-entry expansion, including $0^0=1$. At fixed $s>t>0$, the two literal approximations are uniform on the required tails. Replace their endpoints by the literals plus tolerance, then minimize the monotone continuous right side first in mesh, next in selected period, then in length. The literal limits are already fixed on all such refinements. Zero information is harmless. Read the zero exponent in (8) at $t=0$ as omitting that factor, or just use $t=0$ directly. With $J=L$ the normalization is $I/L$ inside the period lower limit. In (2) the time is fixed at each inner lower limit and $s_L/\log L\to c$ before changing the level. In both tests the cap disappears at fixed accuracy before the next, finer choice. Fixed-window weak convergence alone would not control the moving arrays.
* **Small box.** Ordered holomorphic uniqueness holds on a product of disjoint imaginary subintervals, followed by continuation in the connected time domain. For tensor tests with compact time-frequency supports the suffix translated as a whole has energy bounded by the sum of its frequency radii. This follows by pairing with common-domain vectors, Fourier transforming the common translation and using spectral uniqueness. The cone bounds its momentum. Moving the prefix by adjoints gives separate compact spatial Fourier support for the scalar pairing in each intermediate shift. Domain approximation of the bra preserves that support since the joined tempered distribution bounds the translated word norm polynomially. Successive uniqueness, partitioning spatial tests into translates and tensor density now work. No unbounded field was applied after an arbitrary spectral projection. The boost argument needs the projection to vanish on the **whole** range of the spatial difference after density. A single vector in a plane of momentum would not give that support argument. Full phase support with continuous polynomial moments transfers positive spectral exclusions to every phase. The vacuum and finite positive spectral nonemptiness use the separate [reconstruction inputs](../proofs/window.md#2-why-the-point-words-see-the-physical-space).
* **Ceiling.** The last translated noise density on $b$ bonds lies in $[K^{-1},K]$ for $K=\exp(4b\widehat\beta_{k+1}\kappa_k)$ with the uniform fixed-level penalty bound. This follows by bounding numerator and normalizer in $[e^{-2\beta\kappa_k},1]$. The count in §5 upper-bounds the number of bonds, also at a periodic identification. Conditional on predictions the last noises separate. The average KL cost to Haar dominates the information by the chain rule. At fixed $k,J,s$ equicontinuity and the two-sided bounds really do give density and KL convergence on weakly convergent subsequences, by compactness and uniqueness with full-support Haar. The two-chain example has covariance $\rho^s/2$ and information $2J\psi(\rho^s)$ with $\psi$ as below. It checks sharpness of the square root in general.

## 2. Prediction of a time difference on the actual law

Use only a fixed interior time window $[1/8,3/4]$ in the positive unit slab, and its reflection on the negative side. Let $X_j$ be the raw links in the negative window shifted $j$ **reference units farther into the past**, identified back to the same coordinates, with the reflection orientation understood. The spatial footprint may contain the whole strip. Let $Y_s$ be any retained reading in the positive window shifted by $s$, even all spatial links and internal bonds there. Choose $k$ sufficiently large for the cones of these windows to lie inside their respective unit slabs. This is a deterministic collar choice by expanding the union of radius-one bond neighborhoods, independent of strip length. The two sides use one realized history. Changing $j$ only selects another reading from that history. The full second time strip $[s,s+1]$ also works with reflection at $s-1$ and the corresponding one-unit reduction in the estimates below, since its enlarged support fits $[s-1,s+2]$.

Let $f$ be any bounded first-window function, $P(z)=\sum_{j=0}^R p_j z^j$ real, $P^\#(z)=z^R P(1/z)$ extended polynomially, $s\ge1$ integer and
\[
 L-2\ge4s+2R,\qquad
 b_s(P)=\max_{0\le z\le1} z^s\max(|P(z)|,|P^\#(z)|).
\]
Then
\[
 \boxed{\quad
 \left\|E\left[\sum_{j=0}^R p_j f(X_j)\mid Y_s\right]\right\|_2^2
   \le 2 b_s(P)^2 E|f(X_0)|^2 .\quad}                                      \tag{A}
\]
The constant is independent of the number of links, the thermal partition function, the running coupling and any phase choice.

**Proof.** Pull the first function to the fine field and let $B$ be the positive unit-slab insertion for its conjugate reflection. Put $T$ equal to the fine time transfer to the power $d$, with eigenvalues $x_i\ge0$, $Z=\operatorname{Tr}T^L$. Include the same scalar in $B$ as in $T$. For any test $v(Y_s)$ the two pullbacks factor term by term. Reflect the fine path about time $s$. Both supports fit the respective half circles by the displayed length condition. Reflection Cauchy–Schwarz bounds the squared pairing by the reflected self-pairing of the first sum times $E|v|^2$. Indeed the reflected norm of the second pullback is at most its ordinary $L^2$ norm by ordinary Cauchy–Schwarz and reflection invariance, and conditional expectation is a contraction. No reflection positivity of the coarse law is required. Take the dual $L^2$ supremum. The resulting upper bound is exactly
\[
 Z^{-1}\sum_{i,l}|B_{il}|^2 x_l^{L-2}
       (x_i/x_l)^{2s}|P(x_i/x_l)|^2 .                                     \tag{B}
\]
Read this as the homogeneous polynomial from the product before division. Its term with $p_jp_{j'}$ has powers $2s+j+j'$ and $L-2-2s-j-j'$. Thus zeros cause no singularity.

For $x_i\le x_l$ put $z=x_i/x_l$. For $x_i>x_l$ use $z=x_l/x_i$ and the factor $z^{L-2-2s-2R}|P^\#(z)|^2$ against $x_i^{L-2}$. The exponent is at least $2s$. Each of the two endpoint sums with weights $x_l^{L-2}$ and $x_i^{L-2}$ is at most $E|f|^2$ after normalization. They are reflected pairings of the single pullback across either edge of its slab. This proves (A). The full-strip variant requires both half circles to fit, which holds with the original length condition for $s\ge2$ and sufficiently large $L$.

**One noisy bit.** Take $P(z)=(1-z)^r/2^r$, $r\ge1$, and real $|f|\le1$. Emit a sign $U$ with conditional mean $\sum p_j f(X_j)$ by a fresh private coin. It is fair by translation invariance. Oddness in a spatial cell can be kept by choosing $f$ odd. The time difference itself is enough for the estimate. For $|u|\le1$ set
\[
 \psi(u)=\tfrac12[(1+u)\log(1+u)+(1-u)\log(1-u)],\qquad
 u^2/2\le\psi(u)\le u^2 .
\]
The lower bound follows from $\psi''\ge1$ and the upper from $\log(1+v)\le v$. Hence
\[
 I(U:Y_s)=E\psi(E[U\mid Y_s])
 \le 2\,4^{-r}\left(\frac{s}{s+r}\right)^{2s}
                  \left(\frac{r}{s+r}\right)^{2r}.                        \tag{C}
\]
This also bounds the average per cell if one index is selected uniformly and disclosed. It does **not** bound the information of a simultaneous vector of bits. For fixed $r$ these are power laws.

For $r=1$ there is a stronger statement with the same $f$ at all times. Take the supremum over admissible $s\ge q$ of (B) for this filter, using zero for an empty range. Bound each spectral term by the same term with $z^{2q}$ on its respective side. Then
\[
 \sum_{q\ge1}q\sup_{s\ge q} I(U:Y_s)\le E|f|^2/8,
 \qquad
 \sum_{q\ge1}qz^{2q}(1-z)^2/4=\frac{z^2}{4(1+z)^2}\le1/16                 \tag{D}
\]
for $0\le z<1$, with zero sum at $z=1$. Both arcs have been counted. The supremum may include all choices of the distant observation at each admissible time. No common optimizing prediction is needed.

## 3. A secret displacement of an unmodified window

Fix the first footprint, for instance $B_1$ from the proof. For nonzero $P$ with $P(1)=0$ let $H=\sum_j|p_j|$. Independently draw an index $D$ of law $|p_j|/H$. Keep its sign $U=\operatorname{sgn}p_D$ secret and show the observer $(X_D,Y_s)$, with no absolute placement label. Define
\[
 \mathcal J(P,s)=I(U:X_D,Y_s).
\]
This is the equal-prior Jensen–Shannon divergence between the two mixtures of **raw link laws**. Either window alone gives zero information about $U$. A common time-independent phase can correlate the two windows, but identical contributions to the two mixtures cancel.

Let $g_x$ be the density at $x$ of $X_0$ conditional on the fine field. The last noise gives $K^{-1}\le g_x\le K$ from §1, and $\int E g_x^2\,dx\le K$ for probability Haar $dx$ on the first window. This function can be taken local on the same enlarged footprint by integrating out the unused seeds. Given $Y_s$, write $a_j(x)$ for the density of $X_j$. It is the prediction of the translated $g_x$ because the random inputs on the two sides separate given the fine field. Put $a=\sum |p_j|a_j/H\ge1/K$. Bayes' rule gives
\[
 H^2\mathcal J(P,s)
 = H^2 E\int a\,\psi\left(\frac{\sum p_j a_j}{Ha}\right)dx
 \le K E\int |\sum p_j a_j|^2 dx
 \le 2K^2 b_s(P)^2.                                                       \tag{E}
\]
The last step applies the fine version of (A) to $g_x$, with ordinary norm $E g_x^2$. In particular the raw displacement comparison for $P=1-z$ obeys (C) times $K^2$ at $r=1$, and (D) with right side $K^2/8$. For this fixed first window the latter persists under ordered lower limits by finite sums and Fatou. A decreasing envelope with finite $\sum q$ times its value is $o(q^{-2})$, by summing from $\lceil q/2\rceil$ to $q$. This gives genuine decay without assuming any nonzero physical edge. The cost $K$ grows with the first window, so dividing by its length and taking that length to infinity would not yield (1) of the proof.

One can also compare placements separated by the **entire distance**. For $s=2^a$, $a\ge0$, use $P(z)=1-z^s$, $H=2$ in (E). In (B) each arc costs at most its corresponding endpoint weight times $z^{2s}(1-z^s)^2\le z^{2s}-z^{4s}$. Telescoping over the dyadic $s$ gives
\[
 \sum_{a\ge0:\,6\cdot 2^a+2\le L}
      \mathcal J(1-z^{2^a},2^a)\le K^2/2 .
\]
Thus the equal-prior information distinguishing gaps $s$ and $2s$ tends to zero along the dyadic sequence after the ordered lower limits. This leaves the static part entirely free.

A direct infrared test uses $P=(1-z)^2$. The signed pairing of a bounded word against its reflected copy then equals $C_A(s)-2C_A(s+1)+C_A(s+2)$, the autocorrelation of $(1-\tau_1)A$. Its absolute value is at most $HM^2\sqrt{2\mathcal J}$ for a cap $M$ on either side, by the lower bound on $\psi$ and Cauchy–Schwarz. The same argument works with only the noisy first bit in (C), against the bounded second reading, splitting complex functions into real components and requiring one good subsequence for their finite sum of informations. Thus an information exponent $-2m$ in the ordered sense of (1) on cofinal fixed levels suffices by the fixed-time chord. Here use the four endpoint approximations for the two time translates, obtained by the very same distinct-slot telescope as in §1. The multiplier $1-e^{-H_{\rm coord}}$ vanishes only at zero on the physical energy axis. No spatial boost is needed for this version. The proved $O(s^{-4})$ for $r=2$ supplies no such exponent.

## 4. One comparison with a bounded normalization test

Here is an alternative to prescribing an exponent below a power ceiling. Use a *fixed* symmetric pair of windows as in §2 with spatial box $B_1$. Fix a proposed coordinate edge $m>0$, $b=e^m-1$, and for large integer $s$ set
\[
 R_s=2\left\lfloor\frac{bs-s^{2/3}}{2}\right\rfloor,\qquad
 P_s(z)=\sum_{\substack{2\le r\le R_s\\r\ {\rm even}}}
               \binom{s+r-1}{r}(1-z)^r,\qquad H_s=P_s(-1).
\]
Use $s$ with $R_s\ge2$. Coefficient signs alternate, so $H_s$ is the coefficient absolute sum and the hidden sign in §3 is the parity of the displacement. For $0\le z\le1$,
\[
 0\le P_s^\#(z)\le P_s(z),\qquad 0\le h_s(z)=z^sP_s(z)\le1 .
\]
The first inequality follows termwise from $z^{R_s-r}(z-1)^r$. The second follows by summing the full negative-binomial series for $z>0$ and using the polynomial value at zero. Thus on the actual retained law
\[
 \boxed{\qquad H_s^2\mathcal J(P_s,s)\le2K^2,\qquad L-2\ge4s+2R_s .\qquad} \tag{F}
\]
The normalization is substantial. By bounding the sum for $H_s$ between its largest term and $R_s$ times that term, Stirling gives
\[
 s^{-1}\log H_s\to (1+b)\log(1+b)-b\log b+b\log2>0.
\]
Consequently the **unscaled** information is exponentially small even for gapless controls. A bound $O(1)$ in (F) cannot prove a gap.

**Additional sufficient input.** On an unbounded set of fixed $k$ with common $m$, require
\[
 \liminf_{s\to\infty}\liminf_{i\to\infty}\liminf_{N\to\infty}
      H_s^2\mathcal J_{k,N,p_i}(P_s,s)=0.                                    \tag{G}
\]
This is a little-$o$ improvement on the explicit ceiling along common witnesses. The conclusion is exclusion of $(0,m/\ell_0)$ in every covered phase. The argument also works along a moving $s\to\infty$ on selected periods satisfying the displayed fit, with the mesh lower limit taken at each period. No easy experimental precision or independent proof of (G) is implied.

**Band property.** For $0<z<1$, let $N_s$ count failures before $s$ successes of probability $z$. Its mass at $r$ is $\binom{s+r-1}{r}z^s(1-z)^r$. Its mean and variance are $s(1-z)/z$ and $s(1-z)/z^2$, by summing $s$ independent geometric variables. Its even probability is $[1+(z/(2-z))^s]/2$, by the generating series. Subtract the $r=0$ mass $z^s$ and discard the tail beyond $R_s$. Chebyshev's inequality now gives
\[
 h_s(z)\longrightarrow \tfrac12\mathbf1_{(e^{-m},1)}(z)
       \quad(0\le z\le1),                                                   \tag{H}
\]
uniformly on each compact subinterval of the open band. At $z=e^{-m}$ the sublinear subtraction exceeds the standard deviation by a diverging factor. Both endpoints zero and one are killed exactly. Even orders keep the polynomial nonnegative also on ratios $z>1$.

**Passing to literal words without amplifying their errors.** Use the bounded coarse function $F$ of §3 of the submitted proof, replacing it here by its spatial difference so that precisely its stated approximation hypothesis suffices. Denote this replacement by $f$, with cap $M$, fine pullback $A$, and positive-slab insertion $B$. All supports fit the smaller windows above. Let $C_A(t)$ be its fine reflected pairing. For this one choice of coefficients and lenses at each parent, (G) controls
\[
 0\le \sum_{j=0}^{R_s} p_j C_A(s+j)
 = H_s E[U\overline{f(X_D)} f(Y_s)]
 \le M^2\sqrt{2H_s^2\mathcal J(P_s,s)} .                                    \tag{I}
\]
Here $p_j=[z^j]P_s$ and the first argument has been geometrically identified by reflection. The expectation is real by the transfer identity. The upper bound uses the conditional mean of $U$ against the observed pair. For nonnegativity, split the exact squared-entry expansion into
\[
 C_A(t)=\int_{[0,1]}z^t\,d\mu(z)+\int_{[0,1)}z^{L-2-t}\,d\nu(z).
\]
For $x_i\le x_l$ put the weight $|B_{il}|^2 x_l^{L-2}/Z$ at $z=x_i/x_l$ in $\mu$. For $x_i>x_l$ put $|B_{il}|^2 x_i^{L-2}/Z$ at $z=x_l/x_i$ in $\nu$. Omit double zeros. Each mass is at most $M^2$. The first contribution in (I) is $\int h_s\,d\mu$. The second is $\int z^{L-2-s-R_s}P_s^\#(z)\,d\nu\ge0$. In particular neither near-degenerate pairs nor the return arc can cancel an interior band.

Set $\widetilde\mu=\mu+\delta_1\int z^{L-2}d\nu$. Its mass is exactly $C_A(0)$ and its fixed moment of order $t$ differs from $C_A(t)$ by at most $M^2t/(L-1-t)$ for $t<L-2$, since $1-z^t\le t(1-z)$ and $\max z^n(1-z)\le1/(n+1)$. Take any continuous $0\le g\le1$ supported compactly inside $(e^{-m},1)$. For large $s$, $g\le4h_s$ there and both vanish at one. Along (G), (I) bounds $\int g\,d\widetilde\mu$ by a quantity tending to zero in the same ordered lower limits.

To see that moving approximants cannot hide weight, **first** approximate $g$ uniformly to $\delta$ by a fixed polynomial $Q(z)=\sum a_tz^t$. Then choose accuracy $\eta$ and a sufficiently fine good level for those finitely many literal endpoints. Their selected limits are the moments of the phase-averaged physical measure $\lambda$ of the spatially differenced word pushed to $z=e^{-E}$. In order mesh, selected period, then separation along the information witnesses,
\[
 \int g\,d\lambda
 \le \delta\{2\lambda([0,1])+\eta\}+\eta\sum_t |a_t|.
\]
This follows from the two uniform polynomial errors, the mass identity, the fixed-moment estimate and the literal tolerance. Send $\eta$ to zero, then $\delta$ to zero. No factor $H_s$ multiplies a field error. Full support, small-box density and boosts apply as in §1. Using the undifferenced endpoint comparison instead dispenses with the boost step. This argument distinguishes finite transfer eigenvalue ratios from physical energies until the literal moment comparison is made.

**What (G) measures on a common cluster law.** For a fixed window and $k$, take a common ordered cluster for the raw pair densities at all fixed nonnegative integer separations. These densities exist along refinements by §1, including zero since the actual windows have interior margins. Write $p_t(x,y)$ for their kernels on the common Haar $L^2$ space, with the first window geometrically reflected. They have a positive operator-valued moment representation
\[
 p_t=\int_{[0,1]}z^t\,d\mathsf M(z),\qquad \operatorname{Tr}\mathsf M([0,1])\le K.
\]
Indeed at finite cutoff apply the preceding $\widetilde\mu$ construction to every bounded $f$. Each weight is a positive rank-one form from its linear insertion entry. For a finite orthonormal list of bounded $f$ the total masses sum to at most $\int E g_x^2 dx\le K$ by the zero-time contraction on the fine pullbacks and Bessel. At fixed moments the return-arc error vanishes. On a countable dense linear set of bounded functions over the complex rationals take scalar weak limits, unique by polynomial density, and polarize. Positive forms bounded by $K\|f\|_2^2$ extend, with countable additivity by the scalar measures and domination by the finite trace measure. This gives the claimed trace-class representation. No coarse one-step Markov property enters.

For this **one law**, (H) and dominated convergence against that trace measure give
\[
 \sum_j p_j^{\rm coeff}\,p_{s+j}
    \ \longrightarrow\ \tfrac12\mathsf M((e^{-m},1))\quad\text{in trace norm},
 \qquad p_j^{\rm coeff}=[z^j]P_s .
\]
Here the average joint density of the two parity mixtures lies in $[K^{-2},K^2]$. The bounds on $\psi$ sandwich $H_s^2\mathcal J$ between $1/(2K^2)$ and $K^2$ times the squared Hilbert–Schmidt norm of the left side. Thus normalized vanishing on that law is **equivalent** to a hole in its retained-window measure. The equivalence is not an identification of that measure with the full physical Hilbert space. A single common cluster can suffice for the upper test, whereas the iterated lower limits need not pick one common cluster for all $s$. The preceding finite argument avoids such an assumption.

## 5. Controls, prior art and verification

**Slow bit.** In the stationary two-state chain of eigenvalues $1,z$ with sign observable, the prediction from the future sign of the first-order half-difference is exactly $z^s(1-z)/2$ times that sign. Taking $z=s/(s+1)$ at each test and using $\psi(u)\ge u^2/2$ shows why no better uniform power follows from transfer sign alone. For instance, setting $z=e^{-1/s}$ keeps the dyadic comparison between $s$ and $2s$ bounded away from zero at that chosen scale. With the parity comparison on the two raw signs, for observed signs $x,y$ the secret's posterior mean is
\[
 \frac{xy\,h_s(z)}{H_s(1+xy\bar c)},\qquad
 \bar c=\sum_j |p_j|z^{s+j}/H_s\le z^s .
\]
Thus $H_s^2\mathcal J\to1/8$ for $e^{-m}<z<1$ and tends to zero for $0<z\le e^{-m}$. A static shared label independent of the chain cancels from the contrast, though raw information can persist. Independent chains of rates $1/n$ have no positive common threshold. For example the bounded reading $\sum_{n\ge1}2^{-n}\sigma_n$ has positive spectral weight at every such rate and obeys (C)–(D). A separate unobserved tensor factor can likewise be gapless while all visible tests pass, explaining the coverage requirement.

**Simultaneous noisy rows can retain extensive information.** Here is a local coordinate-reflection-positive control, a simplification of the [plaquette sign example](conditional-slices.md#4-why-even-time-odd-conditional-concentration-fails). On a periodic four-dimensional lattice place a fair spin at each site under the uniform constraint that every plaquette product is $+1$. Necessarily $\sigma(x)=\prod_{\mu=1}^4 r_\mu(x_\mu)$ with independent fair signs in each coordinate list. Indeed every forward bond sign depends only on its own coordinate and the reconstruction from the lists has constant multiplicity. In each transfer direction the crossing plaquette constraints are equality kernels on the transverse bond lists, hence positive semidefinite. Splitting internal weights between endpoints preserves this. Replacing the forbidden weight by $\delta\in(0,1)$ changes each equality kernel on a pair of bond signs to the positive matrix with diagonal one and off-diagonal $\delta$. Schur products and endpoint congruence preserve positivity and give strictly positive finite weights. At any fixed regulator the hard law is approached by taking $\delta\downarrow0$.

Take disjoint spatial pairs $(x_i^-,x_i^+)$ reversed about their own cell centers and two distinct times per reading, disjoint between strips. At fixed spectator coordinates the doubly odd reading is
\[
 F_i=\tfrac14[\sigma(x_i^+,t_1)-\sigma(x_i^-,t_1)
              -\sigma(x_i^+,t_0)+\sigma(x_i^-,t_0)]=v_i D .
\]
The $v_i$ are iid half-differences of independent signs. Absorb the common spectator sign into $D$, a temporal half-difference. The second strip uses the same $v_i$ and an independent $D'$ of the same symmetric law. Each individual first bit of mean $\epsilon F_i$ has zero information even about the entire distant strip. Now emit all bits on both sides independently given the spins with these means, $0<\epsilon\le1$. Given $D,D'$ each paired cell has fair marginals and correlation $\epsilon^2DD'/2$, independently across cells. The marginal law of either row is uniform independently of $D,D'$. Conditioning and then paying at most the entropy of those two variables gives
\[
 I(\text{row}_1:\text{row}_2)\ge\tfrac J4\psi(\epsilon^2/2)-\log9 .
\]
This persists at arbitrary separation. Total variation continuity at each finite regulator allows strictly positive softenings with arbitrarily small changes in these finite bit entropies. The example is outside Wilson dynamics and relativistic reconstruction. It blocks an upgrade of (C) by joint revelation, even for spatially and temporally odd bits.

**Prior art.** The [usual mutual-information correlation bound](https://arxiv.org/pdf/0704.3906v1) and [Lin, §IV](https://www.cise.ufl.edu/~anand/sp06/jensen-shannon.pdf#page=3) supply context for the two information comparisons. [Le Merdy and Xu, v1](https://arxiv.org/pdf/1011.1360v1) treat discrete square functions for analytic contractions. The weights in (D) are classical in that setting. The [earlier thermal calculation](thermal-filter-audit.md#1-placement-normalization-and-the-short-chord) already exhibits the first time difference of a periodic insertion. The negative-binomial weights are those of [Meyer–König–Zeller approximation](https://gdz.sub.uni-goettingen.de/download/pdf/PPN356261603_0005/PPN356261603_0005.pdf#page=26). [Bailas, Hashimoto and Ishikawa, v1](https://arxiv.org/pdf/2001.11779v1) reconstruct smeared hadron spectral functions by polynomial transfer approximations. I did not find this parity experiment with the two-arc prediction bound in those sources. This is a limited search, with no priority claim. No external text or code was imported.

**Verification.** I checked the source pins and the two proof hashes, ran the [finite odd-line regression](../experiments/odd_line.py) successfully and checked the filter algebra on 132 rational triples. To reproduce the latter, use Python's standard-library Fraction and comb. For $s\in\{1,2,5,9\}$, $R\in\{2,4,10\}$ and $z=i/10$, $0\le i\le10$, form $p_j=(-1)^j\sum_{2\le r\le R,\ r\ {\rm even}}\binom{s+r-1}{r}\binom{r}{j}$ with the out-of-range terms zero. Check $\sum p_j=0$, $\sum|p_j|=\sum_r2^r\binom{s+r-1}{r}$, $0\le\sum p_jz^{R-j}\le\sum p_jz^j$ and $z^s\sum p_jz^j\le1$. These checks are regressions only. No Wilson measurements, kernel replay or proof of (G), raw strip decay, phase uniqueness or [Jaffe–Witten completion](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf) are claimed.

# Which low energies are visible to local fields?

Independent spectral research, GPT-6.3 Astra, 16 December 2026 (Chicago). **Conditional analytic arguments for separate review.** Project HEAD advanced from `5fddd596c9d8a7f5c2f6949f721ad40a1c709d93` to `961b04e4f727d2dbd4138f5434475762fcc9102e` during inspection and reached `c0c3c4aecdd4c1314e0d4a1e89ce4b984730e2f7` during final checks. I used [retained gap through §7](../proofs/retained-gap.md) (SHA-256 prefix `dab8aaa2ce45c50d`), [retained completeness](retained-completeness.md) (`e6fb00bc32cfa974`), [whole-word audit](whole-word-audit.md) (`2a31834692681b18`) and the source interfaces below. No new kernel replay. No assertion of a positive rate, an inverse completeness theorem for Wilson theory or a solution of the identification problem.

**Result.** On one matched extraction the unselected local-word space $K$ embeds **isometrically**, with its heat operator, into the Hilbert inductive limit $\mathcal H$ of the retained spaces. This uses the signed grid error *before* it is weakened to a comparison of like pairs. On the simply connected repair and localization inputs, for
\[
 X_k=\bar\beta+b_G\log D_k,\qquad g_k=\frac{3D_k}{8X_k^2},
\]
the whole auxiliary energy band $[0,g_k)$ of $\mathcal H$ already belongs to $H_k$ at every sufficiently fine fixed $k$. Thus the same band of $K$ is an actual reducing subspace there, even without a retained gap hypothesis. This includes the character vacuum space. In fact the characters are a measurable factor of the stationary information of $V_k$. The converse for **all** retained modes remains open. The exact obstruction is a complementary reducing projection. Below I distinguish it from missing spectral support and give tests for both.

## 1. A common Hilbert space, including the buffer

Use the [November Lean archive](https://github.com/yang-mills-group/OpenAI-YM-20261104/tree/c1bb5a5566b2bad9d593980d470439f815895317/lean) at local Git revision `c1bb5a5566b2bad9d593980d470439f815895317`, Apache 2.0 with notices. Source paths below start at its `lean/`. As in [the matching audit](whole-word-audit.md#1-the-matched-run-and-order-of-choices), take $E=$ `construction.{0} g hg`, $R=E.\mathrm{paths}$, $C=R.\mathrm{family}$, the actual selected $C.\mathrm{path}$ and one matched refinement. Use the fixed faithful unitary realization of a compact connected simple group, $d$ its matrix size, $c=\hbar=1$, reference length $\ell_0$ fixed before limits. Coordinate mesh $a_i=1/D_i$, physical mesh $\ell_0 a_i$. On periodic four-cubes of side $P_pD_N$ sites use normalized probability Haar on the positive links, density proportional to
\[
 \exp\left[-\beta_{NpN}\sum_{x,\mu<\nu}
 (1-d^{-1}\operatorname{ReTr} U_{x,\mu\nu})\right].
\]
Keep the ordinary trace with all sectors, and generate all $V_i$ in one history using $\beta_{Np,i+1}$ in step $i+1\to i$. Time last, $\tau_s$ translates supports forward by $s$ coordinate units, $\Theta$ reflects in zero, inverts reversed links and conjugates values. All energies here are dimensionless, so the physical rate is the displayed energy divided by $\ell_0$.

Take $N\to\infty$ first at each fixed selected period, then the increasing selected periods. Refine for all fixed retained windows and running couplings simultaneously, retaining any prescribed matching accumulation at $k$. Use iterated ultralimits $\mathcal L$ along these extractions for bounded varying arrays. All calculations with finitely many fixed supports take place eventually away from the other seam. No ordinary infinite-volume joint law of the **literal** fields is required.

There is an ordinary joint probability law of the fixed retained levels. Here are details that avoid a continuity assumption on the frame selection.

* On every fixed finite set of output links at level $j$, the last noises give a mixture of products of translates of $e^{-\beta\kappa\,\mathrm{price}}/Z_{\beta\kappa}$ with $\beta$ in a fixed compact band. These densities are uniformly bounded and equicontinuous in the outputs. Weak convergence implies uniform convergence of densities by compactness and full Haar support. This holds for disconnected sets. See `YM/RG/History.lean:70–78,194–231`, `YM/RG/Block.lean:17–74` and `YM/Push/GRID_APPROXIMATION/KernelLocal.lean:28–150`.
* For a joint finite window start at its highest fixed level, enlarged by the finitely many needed ancestor neighborhoods. On these fixed lifts the intervening local kernels have the same patch and tag rules for all large periods. Only the noise parameters vary with the parent and period. After extracting those scalars, the kernels on the required outputs converge **in total variation uniformly over inputs**. Indeed only finitely many output noises matter and their translated densities converge uniformly in predictor and output. The same tags and branch decisions can be used at identical input. Iterating the probability kernels now gives total variation convergence for the joint window. This proves consistency, the conditional kernel formulas and the common integer-shift symmetry in the limit. Alternatively only the individual marginal density limits and finite-cutoff pullbacks are needed for the Hilbert inclusions.

Put $\rho_i=30a_i(J_i+5)$. Use local invariant functions with all endpoints at times **strictly above** $\rho_i$. The support budget `Geometry.lean:93–160`, `KernelLocal.back_local` and `Iterate.lean:105–143` in the same grid directory imply that a pullback from $i$ to $j>i$ enlarges each site's neighborhood by at most $\rho_i-\rho_j$ in coordinate units. Take unions, allowing all overlaps within a reading. Disjoint opposite cones use independent random choices given the higher level, including the site tags shared by incident bonds. Thus
\[
  \iota_{ji}[F]=[P_{ji}F],\qquad
  P_{ji}F=\mathbb E[F(V_i)\mid V_j]
\]
is isometric for $( [F],[G])=\mathbb E[(\Theta F)G]$. It intertwines integer time shifts and composes by the Markov property in **level**. Conditional expectation also turns any finite product of buffered functions at different levels into a vector at its highest level. The squared norm of its difference from that conditional mean is zero by the same disjointness. Gauge covariance preserves invariance. Restrict the ordinary probability space throughout to the sigma field generated by single-level gauge-invariant cylinders and their products.

For positivity use the [fine Wilson transfer and chord argument](retained-completeness.md#2-a-common-projection-with-a-buffer) also for the shift by $a_i$. Both the unshifted and shifted reflected forms are positive by the nonnegative two-arc trace, with the two readings pulled separately to the parent. Symmetry, log convexity and the ordinary $L^2$ bound on all forward translates give a positive contraction $S_i$ on the quotient for this native shift. Set $T_i=S_i^{D_i}$. The inductive limit $\mathcal H=\overline{\bigcup_i H_i}$ carries $0\le T\le1$ with $T|_{H_i}=T_i$. Each $H_i$ reduces $T$ by self-adjointness.

**No atom at transfer zero.** A fixed buffered $F$ has some slack $\delta>0$ above $\rho_i$. Pull to $j$ with $a_j<\delta$. The pullback can be shifted back one native step while staying buffered. Thus its class belongs to $\operatorname{ran}S_j$, orthogonal to $\ker T_j$. Density gives $\ker T=0$. Consequently any strictly larger fixed time buffer, including time two for sufficiently fine levels, generates the same space by density of $\operatorname{ran} T_i^n$. This also identifies the spaces defined by the polynomial list using ordinary local $L^2$ density. Define $A=-\log T$ by spectral calculus. On every available grid $T^{1/D_i}|_{H_i}=S_i$ by uniqueness of the positive root. No local Hamiltonian interpretation of $A$ on the whole auxiliary space is assumed.

## 2. Strong convergence to the literal vectors

Adjoin temporarily the literal, normalized grid words in strictly ordered positive times, including all counterterms, with their actual $\Theta$ mates. Their reflected Gram entries converge by `YangMills/FiniteVolume.lean:33–43`, `Existence.lean:20–36`, `LatticeFields.lean:49–85` and the [point-word lemma](../proofs/window.md#2-why-the-point-words-see-the-physical-space). Pairing one of these words with any fixed buffered retained reading at the parent is bounded on the ordered tails by reflected Cauchy–Schwarz. Indeed the literal self-norm is eventually bounded by convergence and the retained self-norm by its cap. Take $\mathcal L$ on all such Gram entries, including bounded varying retained arrays. Finite Gram positivity passes to the limit. This makes the mixed pairing meaningful without a continuum assertion about arbitrary retained spectators.

On each fixed footprint uniformly bounded varying readings can be replaced in this space by their weak-star limit against product Haar. For the norm square of the difference use the uniform density limit on the disjoint reflected footprints, approximating that limiting density in $L^1$ by finite sums of separated products. Each product vanishes in the limit by weak-star testing on both factors. This is [retained completeness §3](retained-completeness.md#3-varying-predictions-on-fixed-footprints). Null vectors pair to zero also against the adjoined literal vectors. On disjoint footprints products of the varying readings have the products of their weak-star limits by the same tensor test. None of this asserts ordinary $L^2$ convergence of the readings.

Here is the decisive **mixed** estimate. Follow [the source extraction](coarse-information.md#3-retaining-the-actual-coarse-functions-in-the-approximation) for a fixed word $W$ at nested grid points. Fix a placement grid $h$ above its slots' reference levels and resolving its slots, then the common comparison station. In `YM/MergeProof/South/FinalG.lean:48–74` the error tends to zero for all sufficiently high reading levels $j$ **before** existential choice. Use `Dine.lean:48–80`, `Lens.lean:21–52` and the real projection there to keep the actual bounded, masked level-$j$ fits $F_{j,i}$ with pulled readings $Z_i=P_{Nj}F_{j,i}$. Split complex slots if needed. Write $O_i$ for the literal readings. In the centered placement-cell chessboard seminorm $z_h$ at the parent,
\[
 z_h(Z_i-O_i)\le e_{j,i}\longrightarrow0,\qquad z_h(O_i)\le c_i<\infty .
\]
The second bound follows from one preliminary bounded fit and the seminorm triangle inequality. Transport the chosen fits themselves, including orientation and conjugation, by `YM/Push/GRID_APPROXIMATION/Translate.lean:59–109` and `YM/Work/B15.lean:16–23`. By `Many.lean:43–54` all slots on the two sides have disjoint cones above sufficiently high $j$. Hence the reflected difference for $F_j(W)=\prod_i F_{j,i}$ against the literal word is the fine reflected difference using $\prod_i Z_i$.

Expand **both** products minus their literal counterparts around the $O_i$. Every term has a nonempty difference subset on *each* side. All cells are distinct, including at zero extra lag. Apply `rooted_translates` from that file to these heterogeneous arrays, exactly the estimate inside `Telescope.lean:34–83`. For one product this gives
\[
 \big\|[F_j(W)]-[W_{\rm lit}]\big\|^2
 \ \le\ \left(\prod_i(c_i+e_{j,i})-\prod_i c_i\right)^2.             \tag{1}
\]
Use the triangle inequality for finite sums. In particular one may replace only some slots, or use different fits on the two sides. All data are fixed before the parent limits. The prior step of adjoining literal vectors avoids any need for common fitting choices across different placement grids. No unbounded literal insertion is charged by an ordinary uniform cap.

It follows that $[W_{\rm lit}]\in\mathcal H$ since the retained completion is closed in the enlarged Hilbert space. Its identification with the point-word vector extends isometrically to the unselected completion $J:K\to\mathcal H$. The action of the integer shift agrees, either by translating the fits or by testing all Gram entries at lags zero, one and two. Thus $J e^{-H}=T J$ for the unselected coordinate generator $H$. The image reduces $T$ and intertwines every spectral projection, and likewise the positive heat semigroups. The same construction intertwines the available common grid **spatial** translations, by first representing the approximants on a grid carrying the translation. We have used no spatial continuity assertion for the rest of $\mathcal H$.

A comparison of two like-pair limits alone could have yielded just convergence of moments. For example, on $L^2([0,1],dx)$ with transfer multiplication by $x$, normalized shrinking indicators about $x_0\in(0,1)$ converge in spectral moments to a point mass but give no $x_0$ eigenvector. Equation (1) addresses precisely this issue.

## 3. Stabilization of the entire auxiliary low band

Assume here the simply connected hypothesis and the actual quadratic transport, repair, rarity, ratio and [signed localization](../proofs/signed-locality.md) inputs of [the whole-word audit](whole-word-audit.md). There is a useful strengthening of [the projection estimate](retained-completeness.md#4-the-projection-estimate-and-the-price-of-a-radius). Use
\[
 Q_k=1-P_{H_k}
\]
in the inductive limit, in place of a projection onto a hypothesized spectral hole. It commutes with $T$ and kills every buffered retained predictor at $k$, with **no assumption on $T_k$**.

For $j>k$ fixed and $F$ one buffered invariant polynomial on $V_j$, abbreviate $f=\mathbb E[F\mid V_k]$, $f_r=\mathbb E[F\mid V_k|_{B_r}]$ with $r$ in $k$ sites around a fixed projected anchor. Take these expectations at finite cutoff. The inputs give
\[
 \mathbb E|\operatorname{Cov}(\Theta F,\tau_{2n} F\mid V_k)|
        \le C_F e^{-2\alpha_k n},\qquad
 \mathbb E|f-f_r|\le C_F e^{-\lambda_k r/D_k},\qquad
 \alpha_k=3D_k/X_k^2,\quad \lambda_k=\alpha_k/4.                      \tag{2}
\]
Constants may depend arbitrarily on $F,j,k$. The uniformity concerns only the exponents. Integer shifts respect the projected anchors. In the second estimate the factor four comes from the observed ball in (17) of signed localization.

**Additional input for unmasked polynomials.** For the conclusion about $K$ alone it suffices to use (2) on the fitted words in (1). To obtain the entire $\mathcal H$ assertion I use the [unhealthy-stencil construction](coarse-innovation.md#2-what-the-november-machinery-must-supply), [checked separately in §6](whole-word-audit.md#6-bypasses-adverse-cases-and-prior-work). I checked the relevant slots in `YM/QuadraticLocal/Advent.lean:76–79`, `Manifold.lean:31–41`, `Lamps.lean:35–55` and `YM/Progress/DIRECTED_RECIPE/Pellets.lean:171–220`. In particular `tile_test` requires precisely the assigned inventory, and `HasSlots.forced_zero` keeps the quiet coefficient unchanged. A regular row alone would mask out part of $F$.

For clarity, split each $1+z_i F_i$ into the healthy and unhealthy factors using $z_i^2=0$. In each hard packing merge marked unhealthy footprints and all selected partners meeting them by connected components of intersection. Each component with marks contains an owned flag by compulsory coverage. Use a distinct dormant label for its internal marks and partner set, with union support, union inventory, product weight and the internal tests. Partners are mutually disjoint, and all exterior chosen labels must avoid that union. These two rules make splitting inverse to merging. The majorant before shrinking radii is at most
\[
 \prod_{i\in I}\|F_i\|_\infty
 \exp\left(100\sum_{i\in I}d_j(Y_i)+\eta_j\sum_{i\in I}|Y_i|\right)
\]
for each nonempty mode $I$. Here $d_j$ is the connected cover number, $Y_i$ contains its root, and $\eta_j<1$ is the original quiet hard hit bound. Covers concatenate at intersections and every partner hits the marked union, so summing over partner subsets costs at most the exponential of that one-label sum. The regular nominal polynomial has finite derivative cost on the fixed footprint. Shrink the two radii against the remaining budgets, then use the same chain throughout the localization proof. This costs no inter-word separation. Only fixed smooth test functions are needed, followed by density **after** the spectral argument.

Take $r=nD_k-c$ with a fixed integer $c$ making $\tau_n f_r$ buffered. The predictor has a fixed footprint at each fixed $n$, so its class belongs to $H_k$ by §2. With $v=[F]$ the tower identity before extraction gives
\[
\begin{split}
 \|T^n Q_k v\|^2
 &\le \|T^n v-[\tau_n f_r]\|^2\\
 &=\mathcal L\,\mathbb E\left[
 \operatorname{Cov}(\Theta F,\tau_{2n}F\mid V_k)
           +(\Theta(f-f_r))\,\tau_{2n}(f-f_r)\right]\\
 &\le C'_F(e^{-2\alpha_k n}+e^{-\lambda_k n}) .
\end{split}                                                        \tag{3}
\]
Conjugation is in $\Theta$. Both residual cross terms vanish and one localization residual costs at most $2\|F\|_\infty$. Positive spectral moments give $1_{[0,g_k)}(A) Q_k v=0$, **including** the stationary projection. Take the dense polynomial span over all fixed $j$ to obtain
\[
 \boxed{\quad 1_{[0,g_k)}(A)\mathcal H
      =1_{[0,g_k)}(A|_{H_k})H_k
      \ \supseteq\ J1_{[0,g_k)}(H)K .\quad}                          \tag{4}
\]
There is no conclusion at $g_k$. In particular any extra subthreshold sector would already be present on every sufficiently fine grid of this history. Taking finer and finer tests with the same construction cannot make it disappear.

For any $b<g_k$, $E_b=1_{[0,b]}(A)$, (3) gives an explicit recovery formula in $H_k$,
\[
 E_b Jv(W)
    =\lim_{j\to\infty}\lim_{n\to\infty}
       (e^{nA}E_b)|_{H_k}\,[\tau_n f_{j,nD_k-c_j}].                 \tag{5}
\]
Use the fitted $F_j(W)$, with its own offset $c_j$, and first take the ordered parent limits at each $j,n$. The inverse multiplier is bounded by $e^{bn}$ and (3) gives norm error $O_j(e^{-(g_k-b)n})$ at fixed $j$. Then (1) applies. A moving $j$ inside this error is unjustified. Formula (5) involves conditional means from the higher levels, so it does not turn an unspecified marginal into a reconstruction algorithm.

## 4. Which phases are in the image?

Write $(X,\nu)$ for the compact character space and full-support probability of the hierarchy, $K_\chi$ for its cyclic physical spaces, $v_\chi(W)$ for point vectors, and $\sigma_W(\chi)$ for the unreflected expectation of $W$. Use `YangMills/Phases.lean:16–49` (separation and trains), `CorrelationHierarchy.lean:117–134`, `VacuumReconstruction.lean:92–149` and the point-word hypotheses. A countable family of nested-grid placements and grade bases suffices by continuity, multilinearity and coverage. This gives the measurable field by its Gram matrices. Strictly ordered signatures separate characters since distinct-site words can be perturbed, permuted and translated into this class and the correlations are continuous away from collisions. Reflected translates give complex conjugates.

**The unselected completion fills the direct integral.** Mixture embeds it into $\int_X^\oplus K_\chi\,d\nu$. For ordered $W,B$, the section for $W\tau_n B$ converges in norm there to $\sigma_B v(W)$. Indeed against a test section $a(\chi)v_\chi(V)$ with $a$ bounded, put the entire first cluster $(\Theta V)W$ strictly to the left of a fixed intermediate plane. The matrix coefficient then has a free positive heat gap tending to infinity. Rank-one vacuum convergence gives the pointwise limit, with a uniform bound by the two fixed reflected norms, continuous over the compact character space. The squared norm converges to $\int|\sigma_B|^2\|v_\chi(W)\|^2\,d\nu$ by the three-cluster train $(\Theta B,\ (\Theta W)W,\ B)$ translated to centers $0,n,2n$. This bounds the sequence for the weak convergence argument on the total test sections and upgrades weak to strong convergence. The image therefore reduces all signature multipliers. Stone–Weierstrass and fiber totality give
\[
 K=\int_X^\oplus K_\chi\,d\nu,\qquad
 \ker H=L^2(X,\nu)\Omega .
\]
One can use all positive grid heights here. Heating by a fixed amount has dense range and permits a late buffer. No individual zero-measure fiber has been included by evaluation.

**The actual invariant factor.** Let $\mathcal I$ be the invariant sigma field of the integer time shift on the joint observable probability space of §1, and $\mathcal I_k$ its counterpart using $V_k$ alone, all modulo null sets. Denote joint probability by $\mathbb P$. The ground space of $A$ identifies with $L^2(\mathcal I,\mathbb P)$. Indeed forward Cesàro averages of any local reading are eventually averages of buffered functions up to negligible initial terms. Their ordinary $L^2$ limits span the invariant space. The linear geometric reflection is a self-adjoint involution on that space, since it conjugates the shift to its inverse. It is positive there by buffered reflection positivity and ordinary $L^2$ approximation, hence equals the identity. Thus the quotient is isometric there, and the same averages converge in the quotient to the ground projection. In particular the projection of $[F]$ is $\mathbb E[F\mid\mathcal I]$. Bounded invariant multipliers $M_a$ act on the quotient with norm at most $\|a\|_\infty$. Approximate them by uniformly bounded future functions in ordinary $L^2$ (approximate by local functions and translate far forward). For bounded future $F$ apply positivity also to $(\|a\|_\infty^2-|a|^2)^{1/2} F$, using reflection invariance of $a$. This proves the norm bound and the adjoint and product rules follow on bounded functions. The action is normal by dominated convergence on bounded vectors. It commutes with $T$. The single-level identification gives $\mathcal I_k=\mathcal I$ when (4) holds, since the two ground spaces coincide and their ordinary representatives are isometric in the joint space.

There is an $\mathcal I$-measurable random character $\pi$ with law $\nu$, and for every bounded invariant $a$,
\[
 (Jv(W),M_a Jv(V))=
 \int a\,\langle v_{\pi}(W),v_{\pi}(V)\rangle\,d\mathbb P .          \tag{6}
\]
Here are details, since an abstract Hilbert embedding of vacuum spaces alone need not respect multiplication.

1. Write $U:L^2(X,\nu)\to L^2(\mathcal I)$ for $J$ on ground vectors, $U1=1$. For the moment replace the integrand after $a$ in (6) by $U(\chi\mapsto\langle v_\chi(W),v_\chi(V)\rangle)$. This identity follows by using common fits in the left side and taking the conditional expectation of $(\Theta F_j(W))F_j(V)$ given $\mathcal I$. Translate the **entire product** by a fixed integer to buffered positive heights, which leaves its invariant projection unchanged. The translated product is a fit of one ordered word. By (1) its ground projection converges in $L^2(\mathcal I)$ to the claimed $U$ image. Signed reflection of the chosen fit has the required root error, and the two fixed footprints are disjoint for large $j$. No product of divergent caps is passed through the limit.
2. Replace $W,V$ simultaneously by $\tau_n W,\tau_n V$ and send $n\to\infty$. On the left use strong ground convergence and on the right use the pointwise rank-one limit bounded by the original two norms, uniformly in $\chi$. Testing all bounded $a$ yields
\[
 U(\overline{\sigma_W}\sigma_V)=\overline{U\sigma_W}\,U\sigma_V .
\]
The linear span of the signatures is dense in $L^p(X,\nu)$ for $1\le p<\infty$. Indeed $\sigma_{W\tau_n V}\to\sigma_W\sigma_V$ in every such norm by the two-cluster argument with fixed reflected norms. Induct on product length by approximation of each factor in $L^{2p}$ and use Stone–Weierstrass. The displayed identity thus extends to $L^4$ arguments by $L^2$ convergence on the left and $L^1$ convergence on the right.
3. In particular $U$ sends indicators to indicators, preserves intersections and complements, and preserves probabilities. Countable operations follow by $L^2$ continuity. The resulting map of measure algebras is pullback by a random character $\pi$ since $X$ is compact metric (equivalently use nested finite Borel partitions of vanishing mesh). This proves (6). By (4) the random character is already measurable on $V_k$ at every sufficiently fine simply connected stop.

It follows that $J$ intertwines the character multipliers with $M_{f\circ\pi}$, by computing the squared difference using (6). More generally, $a(\omega)v_{\pi(\omega)}(W)\mapsto M_a Jv(W)$ extends to an isometry
\[
 \int^\oplus K_{\pi(\omega)}\,d\mathbb P_{\mathcal I}(\omega)
       \ \longrightarrow\ \mathcal H
\]
onto the closed span of the invariant multiples of $JK$, using a standard probability realization of $\mathcal I$. It intertwines heat and is linear over the invariant multipliers. Thus one has actual fiber embeddings almost everywhere after disintegration, also below the cap in $H_k$. Equality of $\mathcal I$ with the **character** sigma field, or generation of every excited vector by these multiples, does not follow. This distinction matters even if all time-invariant information stabilizes.

## 5. Central support depends on which observables one keeps

There are three different senses of containment. The [parallel band argument](../proofs/retained-band.md) independently reaches the mixed embedding and joint **weak** containment. I saw that draft (SHA-256 prefix `22695d490c457719`) and [retained stability](retained-stability.md) (`f3a6a53f9c7dc6aa`) after deriving §§1–4. Here are additional consequences for spectral types.

* For **character multipliers**, $JK$ carries the full $L^\infty(X,\nu)$ by §4. Atoms give canonical subspaces, with the appropriate square-root probability normalization. At a null character, evaluation of continuous functions has no normal extension to that measured algebra. Even though every nonempty open set has positive mass, putting a vector on a null fiber gives the zero section. Taking invariant multiples instead gives the larger space at the end of §4.
* For **joint translations**, use continuous functions of heat and the three spatial lattice unitaries. The spectral support on $K$ is the closure of the union of the phase supports. Indeed word diagonals are continuous in $\chi$ first for polynomials in heat and Laurent polynomials in the unitaries by separated correlation continuity, then for continuous functions by uniform approximation. A nonnegative bump detected in any phase has positive mixture average. The opposite implication is direct by integration. Polarization and totality justify the PVM statement. Restrict to the open band of (4) for the inclusion into $H_k$. This proves weak containment. Absolute continuity of the joint spectral measures would require additional input. For instance, direct-integrate free scalar vacuum theories with masses uniform on $[1,3/2]$. The one-particle shells sweep four-dimensional measure, yet the shell of a particular mass has zero mixture projection. Below energy two the multiparticle spectrum cannot help. Spatial folding on a sufficiently fine lattice changes nothing there. This example concerns representations alone.
* For **time alone**, in these relativistic physical spaces there is more than weak containment. Write $\delta_\chi=\inf\operatorname{spec}(H_\chi|_{\Omega_\chi^\perp})$ and $\delta=\inf_\chi\delta_\chi$. Nonvacuity and finiteness use [the unit and trace argument](../proofs/window.md#2-why-the-point-words-see-the-physical-space). Allow $\delta=0$. On positive energies the maximal spectral type in each phase is equivalent to $1_{(\delta_\chi,\infty)}\,dE$ and the multiplicity is countably infinite almost everywhere there. The same holds for $K$ with $\delta$. In particular **each** phase, even a null phase, admits a noncanonical isometric *time-only* intertwiner into $K$, hence into $H_k$ on the band. Map its vacuum to the common unit. These individual isometries need not have mutually orthogonal ranges or preserve spatial momenta, observables or the character action.

**Proof of the time assertion.** Use the full Poincaré implementation in `YangMills/Wightman.lean:123–208,213–265` and `VacuumReconstruction.lean:92–149`. Unitarity and the group law give covariance of the joint PVM by Fourier uniqueness under the dual Lorentz action (the sign convention for spatial momenta is immaterial). The cone excludes all but the vacuum at energy zero. In a phase take a finite maximal joint measure $\rho$ off the origin by a positive summable sum of diagonals on a countable dense family of unit vectors. Its null sets are Lorentz invariant **as a measure class**. Average its translates over the proper orthochronous group against a strictly positive integrable density relative to Haar. The result is equivalent to $\rho$ since each translate is equivalent to it.

For a point $p\ne0$ of invariant mass $m=\sqrt{p_0^2-|\mathbf p|^2}$ the orbit map is a smooth submersion onto the positive mass shell, or the punctured future light cone if $m=0$. Indeed the three infinitesimal boosts give the three independent spatial velocities $p_0 e_i$. Local product charts and the strictly positive Haar density give precisely the ordinary spatial Lebesgue measure class in shell coordinates. On any fixed open patch of directions, polar coordinates $|\mathbf p|=\sqrt{E^2-m^2}$ give the Lebesgue energy class on $(m,\infty)$, with no atom at rest. Tonelli now gives that class on $(\operatorname{ess\,inf}_{\rho}m,\infty)$ for the full measure and for every such patch. The endpoint is $\delta_\chi$ by the spectral definition. Countably many disjoint positive-area open patches give mutually orthogonal reducing subspaces of that same energy class. This proves infinite multiplicity, with separability from the words.

For the mixture use the same countable word family of diagonals, with summable positive weights normalized by their uniform bounds. Its measure is the integral of phase maximal measures. The joint PVM is measurable in the word realization by the translation matrix elements, or by continuous approximation with heat and spatial characters followed by monotone classes. The essential infimum of $\delta_\chi$ is its infimum over **all** characters by the positive continuous bump argument above. Integrating the angular result gives the claimed type and multiplicity on $K$. The spectral multiplicity theorem then gives the time-only embeddings.

**Explicit central carrier.** In $\mathcal H$ let $P=JJ^*$ and take its central support in the commutant $\{T\}'$, whose center is $W^*(T)$. It is
\[
 c(P)=1_{\{0\}}(A)+P_{\rm ac}(A)1_{(\delta,\infty)}(A).             \tag{7}
\]
Here $P_{\rm ac}$ denotes the absolutely continuous spectral part relative to $dE$. Indeed decompose one finite maximal auxiliary measure into its singular and absolutely continuous parts. In the multiplicity representation the central support is the indicator of fibers where $P$ is nonzero, equivalently the carrier of the restricted maximal measure relative to the ambient one. The ground atom and the class just proved give (7). Within $[0,g_k)$ the same formula restricted to the band holds in $H_k$. This is also the join of the time carriers of the individual phases under time-only embeddings. It need not equal $P$ even with no missing energies. A singular auxiliary measure can live inside the same topological support. In contrast, in the joint representation at energies $<g_k<\pi D_k$ the cone prevents physical folding. A shell of zero mixture mass is still null for the physical subspace there, regardless of whether it lies in the closed union.

More precisely, away from the origin write $\zeta_\chi$ for the pushforward of the chosen phase maximal measure by $p\mapsto m(p)$, and $\zeta=\int\zeta_\chi\,d\nu$ using the common measurable choice above. In $(0,g_k)$ the joint physical class has the form
\[
                   d\zeta(m)\,d^3\mathbf p,\qquad
       E=\sqrt{m^2+|\mathbf p|^2}<g_k .
\]
This is an equivalence of null sets, by the same orbit averaging and Tonelli argument. In the commutant of the joint translations the central carrier of the physical projection in this band is therefore the support **in measure** of this class relative to the maximal joint retained measure. In particular a null character with $\zeta_\chi\not\ll\zeta$ on $[0,g_k)$ cannot embed jointly in the mixed physical band. Domination alone still leaves a fiber multiplicity question. None of these commutant statements identifies the center of a larger algebra of bounded local observables.

### A weaker sufficient infrared test than an open spectral hole

Fix $k$ as in (4). Let $f_l$ enumerate a dense countable polynomial span in $H_k$. For the matrix measures
\[
 M_{lm}(B)=(f_l,1_B(A|_{H_k})f_m)
\]
take the Lebesgue densities of their absolutely continuous parts on $(0,g_k)$, simultaneously off a null set. Let $r(E)$ be the supremum of the ranks of their leading finite principal matrices at $E$. This is the absolutely continuous multiplicity almost everywhere. For example in the spectral representation projected onto the absolutely continuous part these are the fiber Gram matrices. Their vectors span each fiber almost everywhere, since a measurable orthogonal complement on a positive-measure set would give a nonzero global vector orthogonal to the dense family (use measurable Gram–Schmidt and finite-measure truncation).

**If $r(E)<\infty$ on a set $B\subset(0,g_k)$ of positive Lebesgue measure, every covered physical edge is at least $\operatorname{ess\,sup}B/\ell_0$.** Otherwise (4) and the angular argument force infinite rank almost everywhere on the part of $B$ above $\delta$. No common finite rank bound on $B$ is required. In particular a singular retained spectrum there would suffice even with dense point support. One may instead test vanishing of the absolutely continuous part in just one fixed positive open angular patch, using folded momentum with $0<|\mathbf p|<\pi D_k$ and the same low energies. The cone and sufficiently large $k$ justify the momentum convention. The matrix measures are determined by all integer reflected heat moments by compact moment uniqueness in $e^{-E}$. This does **not** make their density ranks a fixed finite matrix test. I have no Wilson rank estimate. This test is insensitive to additional singular modes in a way the one-step contraction is not.

### An integer-moment version with a fixed minor order

The rank hypothesis has a positive scalar test using only the retained time moments. On a nondegenerate closed interval $I\subset(e^{-g_k},1)$ of heat values put $h=\lfloor nx\rfloor$ and form
\[
 B^{(n)}_{lm}(x)=(n+1)\binom{n}{h}
       (f_l,T_k^h(1-T_k)^{n-h} f_m),\qquad x\in I .
\]
For each $n$ this is a positive Gram matrix, piecewise constant in $x$, calculated by **finite** binomial differences. In exact arithmetic its entries converge almost everywhere to the Lebesgue densities of the heat spectral measures. Indeed the kernel $(n+1)\binom{n}{h}y^h(1-y)^{n-h}$ has integral one on $[0,1]$. At $y=h/n$ it is $O_I(\sqrt n)$ by Stirling. The second derivative of its log is at most $-n$, giving a bound $C_I\sqrt n\exp[-c n(y-x)^2]$ including rounding. At a Lebesgue differentiation point subtract the constant density times $dy$. The remaining total variation on a centered interval of radius $s$ is $o(s)$ almost everywhere, including the singular part. The central interval of radius $n^{-1/2}$ and successive doubled annuli give convergence to zero by the Gaussian bound, with exponential decay outside any fixed neighborhood. Intersect the full-measure sets for all entries. Changing $x=e^{-E}$ multiplies the density matrix by a nonzero scalar Jacobian, preserving rank.

Fix one integer $R\ge0$ and set
\[
 D_{R,n}(x)=
 \sum_{\substack{J\subseteq\{1,\ldots,n\}\\ |J|=R+1}}
   2^{-\sum_{l\in J}l}\min\{1,\det B^{(n)}_{J,J}(x)\}.
\]
The weights sum to at most one even over all such finite subsets, by comparison with ordered tuples and $\sum_l 2^{-l}=1$. Thus $0\le D_{R,n}\le1$. By summable domination its limit vanishes exactly where the limiting density has rank at most $R$, almost everywhere. Consequently
\[
 \lim_{q\to\infty}\lim_{n\to\infty}
       \int_I(1-D_{R,n}(x))^q\,dx
       =|\{x\in I:r(-\log x)\le R\}| .                               \tag{8}
\]
Here $r(\cdot)$ on the right denotes the rank function above. **Strict positivity** forces a common physical lower bound at least $-\log(\sup I)/\ell_0$. Conversely if the finite-multiplicity test succeeds on a positive-measure set, some fixed $R$ and some such rational interval have positive score by countable exhaustion. Only one minor order is required, with all choices of rows at that order. The integral at fixed $n,q$ is a finite sum. The ordered Wilson limits precede $n$, which precedes $q$. Taking $q$ first could demand exact degeneracy of the smoothed matrices even when the limiting densities are rank deficient. High differences may be badly ill-conditioned. This is an analytic reformulation, with no estimate of the score on the trajectory.

**Arithmetic check.** For Lebesgue moments, the kernel integral against $y^s$ is
\[
 (n+1)\binom{n}{h}\sum_{i=0}^{n-h}(-1)^i\binom{n-h}{i}
             (h+i+s+1)^{-1}=\prod_{j=1}^s\frac{h+j}{n+1+j}.
\]
This follows by the beta integral. I checked normalization, mean and variance with exact rational arithmetic at every $1\le n\le24,\ 0\le h\le n$, using $s=0,1,2$. The variance $(h+1)(n-h+1)/((n+2)^2(n+3))$ is positive at every finite order. Thus even the two probes $1,y$ in a multiplicity-one Lebesgue representation have a full-rank smoothed Gram matrix at every finite order. Their limiting density has rank one, illustrating the order-of-limits issue.

## 6. The unresolved inverse and falsification controls

For actual access in the matched embedding, the required equality on a positive band $B\subset(0,g_k)$ is
\[
             (1-P)1_B(A)H_k=0 .                                   \tag{9}
\]
If invariant multiples are allowed, replace $P$ by the projection onto the larger image in §4. Merely asking that no retained energy fall below the common physical edge is weaker still. The following gives a scalar formulation of the missing inverse estimate. For $0<b\le g_k$, a dense retained list $f$, $u_n=T^n(1-T)f$, and nested finite lists of spanning physical words $W_i$ exhausting a countable total set, put
\[
 R_f(n)=\|u_n\|^2-\sup_L c_L^* G_L^+c_L,\quad
 (c_L)_i=(Jv(W_i),u_n),\quad (G_L)_{ij}=(v(W_i),v(W_j)).
\]
The superscript $+$ is the Moore–Penrose inverse. The supremum gives the squared projection norm by finite least squares and closure, including null relations. Every mixed entry has the bounded approximation (1). Hence $R_f(n)=\|T^n(1-T)(1-P)f\|^2$. Equation (9) for $(0,b)$ is equivalent to $\liminf_n R_f(n)^{1/(2n)}\le e^{-b}$ separately for each $f$. This is positive spectral support applied to the residual, allowing the word list to grow before the lag. It separates exact coverage from the retained gap test, which asks for decay of the **whole** norm.

**Source search and disposition.** In `YangMills/LatticeFields.lean:29–49,73–85` the surjections cover the graded tokens and projected fields. In `FieldMeasurements.lean:24–34` the separating probes distinguish prescribed free-sector columns. The inverse in `ScalingLimits.lean:128–137` acts on $T.\mathrm{Field}\ d$. The completeness identity in `OPECoefficientLaws.lean:32–37` resolves a physical label into channels. In `CorrelationHierarchy.lean:59–94` both the shrinking inputs and the spectators are hierarchy tags. The matching inverse in `YM/MergeProof/South/Dine.lean:27–47` spans the finite coefficient chart. I also checked the scope of `YM/Next/RANK/Tuning.lean:30–66` (scaled placements) and `YM/X/Rank/Approx.lean:1–61` (compact moment coordinates). None of these statements estimates the residual above for a fixed retained cylinder. The transport of general marked densities in §3 goes to a **coarser law**, without replacing its full test algebra by field words. Shrinking one stencil at fixed engineering degree and passing to the cutoff limit is different from resolving the pullback of a macroscopic fixed cylinder on an increasing number of sites. A sufficient new input would be an inverse estimate on that family in the reflected norm after low-energy projection, or the residual bound directly. I did not find it in the inspected November sources.

**Positive noisy observation control.** At all nested times take two independent stationary symmetric continuous-time signs, with correlations $e^{-M|t|}$ and $e^{-u|t|}$, $0<u<M$. At level $N$ sample both on the mesh. At $i+1\to i$ restrict to the coarser times and independently flip each surviving sign with probability $p_i=cD_i^{-6}$ for a sufficiently small fixed $c>0$ (take $D_i=3^i$). The one-site output channels are strictly positive, reflected separated cones factor and the fine transfers are positive. One can use the periodic Markov trace and take the two ordered limits. Let the literal words read **only the first sign**. The level-$j$ readings converge for every fixed word in ordinary $L^2$, hence in reflected norm, since the total flip probability per slot is $O(D_j^{-6})$. The second sign at $k$ has reflected two-point function $\left(\prod_{i\ge k}(1-2p_i)\right)^2 e^{-u(2t+n)}$ at positive height $t$ and lag $n$. It gives a genuine extra eigenvector orthogonal to the word sector. There is just one stationary direction by mixing of the two chains with independent time-local emissions.

Even fast conditional localization is compatible with this example. For either sign, condition on the noisy $k$-grid. The hidden $k$ samples have nearest-neighbor Markov weights with off-diagonal probability $(1-e^{-v/D_k})/2$ for $v=M,u$, and independent observation error $q\le\sum_{i\ge k}p_i$. At each site the posterior odds against the observed sign given both neighbors are at most
\[
   \frac{q}{1-q}\left(\frac{1+e^{-v/D_k}}{1-e^{-v/D_k}}\right)^2
       =O_v(D_k^{-4}).
\]
Thus the sum of the two single-neighbor influences is below $1/2$ for all large $k$, uniformly in observations and period. Coupling single-site updates with the same uniforms bounds disagreements inside an interval by the influence matrix times neighboring disagreements, with boundary disagreements bounded by one. At stationarity iteration gives $O(2^{-r})$ at distance $r$ from the boundary. This also bounds covariances by conditioning on the exterior and bounds prediction errors with truncated observations by comparing boundary laws. Given hidden grid endpoints, intervening bridges and per-time noise histories are conditionally independent across disjoint intervals (attach each endpoint's noise to that endpoint). Fixed finer windows therefore cost only fixed enlargements. The conditional exponent in reference units grows at least proportionally to $D_k$. The retained slow sign persists despite this. This control tests the abstract inference only.

**Other controls.** In the noiseless restriction model one can add countably many independent signs with rates $1/i$, all observed at every grid, to get a gapless hidden sector with exact bridge localization. This variant drops the finite-alphabet positive-noise condition. An extra stationary random sign instead enlarges $\mathcal I$ while disappearing from $(1-T)$ tests. A second independent chain at the *same* rate $M$ gives identical time support below $2M$ with a missing orthogonal direction at $M$. More generally the tensor product of a physical word theory with a decoupled observable sector preserves its word identities when only the first factor is labeled. Translation by the first stress tensor then generates translations on the labeled cyclic space, with no such identity forced on the larger space. These examples refute formal shortcuts, without asserting the occurrence of extra modes in the actual run.

**Prior art.** [Lüscher](https://bib-pubdb1.desy.de/record/396349) treats Wilson transfer positivity. [Neeb and Ólafsson](https://arxiv.org/abs/1312.6161) treat reflection-positive semigroups and dilations. [Lang, Liegener and Thiemann](https://arxiv.org/pdf/1711.05685#page=6) discuss isometric OS embeddings and the separate issue of Hamiltonian consistency. Here the fixed integer shift intertwines exactly by the buffered kernel identities. [Bostelmann, §IV and Appendix](https://arxiv.org/pdf/math-ph/0409070#page=9) explicitly separates a point-field generated subspace from a possibly larger theory even under microscopic phase-space hypotheses. The additions here concern the specific mixed root estimate, the invariant character factor, the time-only carrier and the multiplicity test on this matched history. No priority claim. The outstanding Wilson question is an infrared estimate or inverse control on these same witnesses.

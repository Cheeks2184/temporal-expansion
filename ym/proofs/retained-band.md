# Exact retention of a low-energy band

**Conditional theorem under construction hypotheses.** Take one matched hierarchy, its ordered limits and one sufficiently fine retained depth $k$. The reflected Hilbert spaces of **all** fixed finer depths agree exactly at energies below
\[
             g_k=\frac{3D_k}{8X_k^2},\qquad
             X_k=\bar\beta+b_G\log D_k.                         \tag{1}
\]
These energies are dimensionless, in inverse units of the fixed length $\ell_0$. No spectral gap hypothesis enters. The result includes multiplicities and the stationary subspace. The cyclic Hilbert space of the **mixed** physical point words embeds isometrically in the inductive space, hence in this band at $k$ after restriction. For **every** covered character the joint spectrum below the cutoff, folded in space, lies in the retained spectrum. Individual characters of measure zero need not be subrepresentations.

This separates a spectral retention question from a dynamics question. A positive retained edge is still unknown. Nor do we prove that every retained mode is a physical excitation.

## 1. Inputs and spaces

Use the simply connected compact simple group, faithful representation, Haar normalization, full periodic Wilson law at $\beta_{NpN}$, schedule, reflection $\Theta$, displacement convention and order of limits of [the one-grid test](retained-gap.md#1-the-one-remaining-dynamical-hypothesis-of-this-test). The [November matching run](../reviews/coarse-information.md#1-law-and-order-of-quantifiers) and all-order estimates are assumptions here. The [source checks](../reviews/whole-word-audit.md) and [limited replay](../sources/replay.md) specify the extent of verification. Use the same refinements throughout. In particular, first take $N\to\infty$ on each fixed selected period $P_p$, then increase the period. No parent of a new coupling is introduced.

Write $a_i=D_i^{-1}$, $\delta_i=30a_i(J_i+5)$ and $b_i=1/2+\delta_i$. Take $k$ large enough that $b_i<1$ for all $i\ge k$, and beyond the uniform thresholds in §2. Work on nested grids. Fix a positive multiplicative scalar limiting functional $\mathcal L$ on bounded arrays realizing the ordered accumulation, for instance iterated ultralimits refining all chosen convergences. Statements about finite distributions use fixed windows. The same choice gives retained laws $\nu_i$ for all fixed $i\ge k$. Cylinder consistency and compactness give the probability laws. Values outside an eventual tail have no role.

Let $\mathcal H_i$ be the completion, after quotienting out zero norm, of bounded gauge-invariant cylinder functions on links with **both endpoints** at times $\ge b_i$, with
\[
 \langle [F],[G]\rangle_i=\nu_i[(\Theta F)G],
 \quad T_i[F]=[\tau_1 F],\quad U_i(y)[F]=[\sigma_y F],
 \qquad y\in a_i\mathbb Z^3.                                  \tag{2}
\]
Here $\sigma_y$ moves the spatial support by $y$. The displacement in $T_i$ is a whole reference unit. Reflection and translation act also on oriented links. These spaces need no reflection assumption through the links at the edge of the buffer.

**Positivity.** A pullback from $i$ to $j>i$ is the conditional mean through the actual forward randomizations from $V_j$ down to $V_i$. The [dependency cone](../reviews/coarse-information.md#2-what-the-conditional-kernel-factors) enlarges a window in each direction by at most $\delta_i-\delta_j$. For rectangular supports apply the single-step footprint bound linkwise, taking the union over the two endpoints and then over the links. Thus the earlier time endpoint is at least $b_j$. Reflected and unreflected cones have disjoint site sets at every common random level, also on the long arc for large periods. Internal shared tags are integrated jointly. Opposite sides factor given the fine input and the conditional means respect reflection, gauge transformations and translations on the starting grid.

Pulling both sides up to $N$ gives the ordinary positive fine Wilson pairing. The same applies to the pairing with any additional positive displacement in $a_i\mathbb Z$. In the transfer eigenbasis its diagonal quadratic form is a sum of absolute squares of slab matrix entries weighted by nonnegative eigenvalue powers on both unoccupied arcs, divided by the periodic trace. See the [two-arc argument](../reviews/retained-completeness.md#2-a-common-projection-with-a-buffer). The form is positive also for sums. Spatial translations are unitary. Time shifts are symmetric, positive and contractive. Indeed the norms $d_n$ of successive shifts by one step satisfy $d_{n+1}^2\le d_n d_{n+2}$ and are bounded by the ordinary $L^2$ norm. A zero propagates, and any strict increase between positive terms would imply geometric growth. This also checks descent to the quotient. In particular the one-site time shift is the positive $D_i$-th root of $T_i$.

**Varying readings.** We will use parent-dependent gauge-invariant Borel functions on a fixed footprint, uniformly bounded for that footprint. They give actual vectors in (2). Here is the compactness detail. The final independent link noises, conditional on the predictions, have strictly positive Haar-relative densities with a common bound and modulus of continuity at fixed $i$ on fixed sets. The running coupling there stays in its compact band. Mixing over predictors preserves these bounds, including for joint box marginals. Hence their Haar densities converge uniformly along $\mathcal L$, by compactness and uniqueness of a continuous density. No regularity in the *input* to a frame selector is needed.

Take the weak-star limit $F_*$ of a bounded array in $L^\infty$ of product Haar on its footprint against all $L^1$ tests, using the same $\mathcal L$. Haar averaging gives an invariant representative of this class, since the arrays are invariant. For a reflected pair the two footprints are disjoint. Replace the joint density by its uniform limit, then approximate that density in $L^1$ by finite sums of separated products. Multiplicativity of the scalar limit gives the pairing of the two weak-star limits. In particular $\|[F-F_*]\|=0$ in the form defined by taking the limit of the pairings of arrays. This argument claims no ordinary mean-square convergence.

**Isometries.** Pullback to $j$ sends the two factors in (2) to functions on admissible, disjoint footprints. By factorization it preserves all their reflected pairings, also for arrays. The preceding paragraph identifies its image with vectors of $\mathcal H_j$. Composition follows by the tower law before passing to the limit, since replacement by a representative of zero reflected error costs zero after the next isometry. Thus we may regard
\[
       \mathcal H_k\subset\mathcal H_{k+1}\subset\cdots
       \subset\mathcal H_*=\overline{\bigcup_{i\ge k}\mathcal H_i}
\]
as closed nested subspaces. Their common contraction $T$ restricts to $T_i$, so each is reducing. The spatial unitaries for $y\in\bigcup_i a_i\mathbb Z^3$ act consistently on the dense tail where $y$ is available and extend to $\mathcal H_*$. They commute with $T$. Strong continuity in the Euclidean topology on this dense subgroup has not been assumed.

## 2. Approximation after time translation

Fix $j>k$. Let $F$ be any **fixed** smooth invariant polynomial cylinder at level $j$ admitted in (2). Take as source stencil a fixed box about the origin containing its support. This box can include sites at negative time. It only budgets the cost of the estimate, and does not enlarge the positive-time reading in (2). For the joint finite law put
\[
 f=\mathbb E[F\mid V_k],\qquad
 f_r=\mathbb E[F\mid V_k\text{ in }[-r,r]^4],
 \qquad \alpha=3D_k/X_k^2.
\]
The required source conclusions for every fixed large integer $n,r$, eventually on the ordered tails, are
\[
 \begin{split}
 \mathbb E|\operatorname{Cov}(\Theta F,\tau_{2n} F\mid V_k)|
       &\le C_{Fjk}e^{-2\alpha n},\\
 \mathbb E|f-f_r|&\le C_{Fjk}e^{-\alpha r/4}.
 \end{split}                                                     \tag{3}
\]
Constants are uniform in the displayed distances and parent indices. No norm of the derivative is assumed uniform over the dense set.

Here is the extra input check for general polynomials beyond healthy fitted words. Use [the two-source initialization](../reviews/coarse-innovation.md#2-what-the-november-machinery-must-supply) and [the check of unmasked tests](../reviews/whole-word-audit.md#6-bypasses-adverse-cases-and-prior-work). Each reading has just one marker $z$ with $z^2=0$. Split $1+zF$ into the product for its healthy part and for its complement. The former is a regular term in the marked exponent. In each chosen subset of complementary terms connect their stencils and the selected original hard labels meeting them by intersection. Encode each resulting component by its internal marked stencils and disjoint partner labels, using the union support and union of the owned inventories. The original mandatory cover guarantees a flag in each such component. All spectators are disjoint from the union. The original summand is recovered uniquely by unpacking and the quiet coefficient of the new label is zero. Use the original vacuum configuration for all unmarked calculations. For marked stencils $Y_l$ the sum of absolute costs of a component before shrinking radii is bounded by
\[
   \prod_l\|F_l\|_\infty\,
   \exp\!\left(100\sum_l d_j(Y_l)+\eta_j\sum_l |Y_l|\right).
\]
Here $d_j$ is the source cover cost and $\eta_j$ the one-site vacuum budget in the cited transfer. Covers concatenate at intersections and each partner hits the finite union. Smooth regular terms have finite derivative costs. The [fixed-depth transfer and occupancy check](../reviews/whole-word-audit.md) permits shrinking marker radii for these finite costs with the same support exponent 100 and the same unmarked history. For widely separated placements the ancestors of their anchors remain distinct. The singleton uses the same argument on every replacement background.

Apply the [vacuum and repair bounds](retained-gap.md#3-what-the-finer-fields-can-hide) with $\epsilon=X_k^{-2}$ and $\theta/2\ge3\epsilon$. In [(16)–(17) of signed locality](signed-locality.md#5-from-deterministic-to-mean-bounds) use anchor distance $2nD_k$ and comparison radius $\lfloor(rD_k-2)/4\rfloor$, respectively. Enlargement of the observed ball to its containing box costs at most a factor two by conditional Jensen. This gives (3) with bounded rounding costs. The two-source constant may diverge rapidly with $j$ or stencil size. We do not apply (3) to arbitrary bounded arrays with varying derivatives.

**Recovery estimate.** Put $v=[F]$. Fix an integer $c>b_k+1$, take $r=n-c$, and let $w_n\in\mathcal H_k$ be the class of $\tau_n f_r$. Its earlier time is at least $c$. Conditional means have invariant versions by averaging. Although $f_r$ may depend on $N,p$, §1 gives this vector on the actual retained law. Mixed pairings with $V_j$ are computed by the joint law, since the conditional pullback of a single $V_k$ factor suffices. The two coarse factors pull back separately by the disjoint cones. Consequently
\[
 \begin{split}
 \|T^n v-w_n\|^2
  &=\mathcal L\,\mathbb E[(\Theta F-\Theta f_r)\tau_{2n}(F-f_r)]\\
  &=\mathcal L\,\mathbb E[
      \operatorname{Cov}(\Theta F,\tau_{2n}F\mid V_k)
       +(\Theta f-\Theta f_r)\tau_{2n}(f-f_r)]\\
  &\le C'_{Fjk}\big(e^{-2\alpha n}+e^{-\alpha(n-c)/4}\big).
 \end{split}                                                     \tag{4}
\]
Reflection already conjugates, so covariance here is bilinear. The two cross terms vanish by the tower law. In the product of errors use $2\|F\|_\infty$ on one and the ordinary first moment on the other. This estimate needs no independence across the measured shell.

## 3. Exact band identity

For $0<u<g_k=\alpha/8$ write $P_u=1_{[e^{-u},1]}(T)$. The inverse of $T^n$ on this band has norm at most $e^{un}$. By (4)
\[
 \left\|P_uv-(x^{-n}1_{[e^{-u},1]})(T)w_n\right\|
       \le C''_{Fjk}e^{-(g_k-u)n}.                               \tag{5}
\]
Every approximating vector lies in $\mathcal H_k$ by reduction. Thus $P_uv\in\mathcal H_k$ for the indicated polynomials. Gauge-averaged polynomials are dense on each fixed grid by faithfulness, Stone–Weierstrass and ordinary $L^2$ domination of the reflected norm. Apply boundedness of the projection first to that closure and then to the union over fixed $j$. Finally increase $u$ to $g_k$. This proves
\[
 \boxed{\quad 1_{(e^{-g_k},1]}(T)\mathcal H_*
       =1_{(e^{-g_k},1]}(T_k)\mathcal H_k .\quad}                  \tag{6}
\]
In particular the complement of $\mathcal H_k$ in $\mathcal H_*$ has transfer norm at most $e^{-g_k}$. This is exact equality on a spectral interval, including multiplicity. The open endpoint in (6) matters. The inverse in (5) is ill-conditioned at large times and is used only after exact limiting pairings.

Finer lattice spatial displacements act on the band by restriction, since they commute with $T$. All finer positive time roots agree there by uniqueness of the positive root. These facts alone give neither a continuous spacetime symmetry on all retained states nor a lower bound on positive energies inside (6).

## 4. Physical words enter in norm

This step needs the matched original readings, in addition to (3). It can be proved separately from (3) at the inductive limit. Let $K$ be the Hilbert completion of the complex span of all literal point words on the nested grids at strictly ordered times $>1$, including the unit, with the mixed reflected inner product. By [the point-word argument](window.md#2-why-the-point-words-see-the-physical-space) these vectors in a phase are the ordered imaginary-time vectors. Their pairings, also after any common-grid spatial displacement and nonnegative grid time displacement of the second word, are the corresponding moments of the physical translations, averaged over the full-support phase law. The diagonal and cross pairings follow from the same imaginary-time translations. Each phase has a total set of these words, since restricting the heights to an open ordered set still gives uniqueness and the grids are dense. This does not assert pointwise surjectivity of a direct-integral representative.

**A joint pre-Hilbert construction.** Adjoin to the array space of §1 each literal word at the top cutoff, with exactly its fitted physical normalization and its literal star reflection. Use $\mathcal L$ on the finite reflected Gram entries. At large enough cutoff these insertions lie strictly at positive time on their own side. The same fine transfer proof gives positivity. A literal diagonal stays bounded on the ordered tails by convergence at strictly separated slots. Every mixed entry with a bounded array is then bounded by reflected Cauchy–Schwarz. Thus the common limiting form exists even if the ordinary second moment of a literal field diverges. If an entry is bounded only on an eventual set, define it arbitrarily and boundedly off that set. Positivity and all algebraic identities concern finite families on the intersection of their eventual sets.

For a fixed word $W$ choose a placement grid on which every slot and its mate is distinct, refining as necessary for the label inputs. For each tolerance $\eta>0$ take the [bounded lens construction](../reviews/pressure-audit.md) on this grid with error at most $\eta$ in the replicated root of each slot. Split complex labels into real components before doing this. The level $j$ can be chosen arbitrarily large, common to the finite list for this accuracy and **fixed** before taking the ordered limit. Supports and their dependency cones fit strictly inside disjoint cells and may be made arbitrarily small in reference units. In particular the product $F_{W,\eta}$ lies after $b_j$. The lens coefficients may vary with the parent, with a common bound at fixed accuracy. Conditional on the top links, the disjoint cones give exactly the product of the respective pullbacks.

Compare the norm squared of the difference of the literal vector and $[F_{W,\eta}]$. In its four terms each cell on each side contains either its original reading or its bounded substitute pulled up to the top. This includes the **two unlike pairings**, for which no separate comparison between resolutions is required. The [slot tariff](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/Push/GRID_APPROXIMATION/Telescope.lean#L34-L42) bounds the error relative to the all-original pairing by
\[
               \prod_{l}(c_l+\eta)-\prod_l c_l,                  \tag{7}
\]
per real expansion, with the product over the two lists of slots. The fixed root bounds $c_l$ on the originals follow from a preliminary tolerance-one fit on that grid. Only replaced slots need an error in (7). Reflection preserves the root. The common all-original term cancels. The finite sum tends to zero with $\eta$. This proves norm convergence in the enlarged space to the literal vector. Since every approximant belongs to $\mathcal H_j$ and $\mathcal H_*$ is closed, there is an isometry
\[
                           K\hookrightarrow\mathcal H_* .         \tag{8}
\]
In particular two fits to the same word on different auxiliary placement grids cannot give inconsistent images. The joint Gram construction avoids any assumption of uniform control as the grid changes.

Apply the same approximation to shifted words, translating the chosen fits. Spatial translations are unitary and positive time shifts are contractions on the enlarged space by the same argument as §1. For the latter, the norms along the literal orbit are bounded by their physical heat representation, and the triangle inequality handles finite sums with bounded arrays. Hence (8) intertwines $T$ with forward word translation by one, and the nested-grid spatial displacements with the physical ones. Matrix coefficients of these operators are phase averages. No direct averaging of operators on different fibers is used. Its image reduces them. In combination with (6), its spectral subspace at $0\le E<g_k$ is a reducing subspace of the level-$k$ band.

## 5. One missing spectral neighborhood would suffice

Use $U(y)=\exp(i y\cdot\mathbf P)$ to fix the sign of the spatial generator. Let $\Sigma_k$ denote the joint support of the commuting operators $T_k$ and $U_k(a_k e_l)$ for $l=1,2,3$, a compact subset of $[0,1]\times\mathbb T^3$. Write $H_\chi=\ell_0 H_{\mathrm{phys},\chi}$ with the same scaling for spatial momentum. In every covered character,
\[
  (E,\mathbf p)\in\operatorname{supp}(H_\chi,\mathbf P_\chi),
  \quad E<g_k
  \quad\Longrightarrow\quad
  (e^{-E},e^{i a_k\mathbf p})\in\Sigma_k.                           \tag{9}
\]
Indeed, take a continuous nonnegative test supported off $\Sigma_k$ and inside the band. Its expectation on every word in the mixed theory vanishes by (6) and (8). In each phase this expectation is nonnegative and continuous in the phase. Approximate uniformly by polynomials in the heat variable and Laurent polynomials in the three spatial unitaries. Their coefficients on each fixed word are continuous separated correlations, with approximation errors bounded by the uniform test error times its continuous squared norm on the compact phase space. Full support makes the expectation identically zero. Totality then kills the spectral projection on any open set where the test is strictly positive. This proves (9) including any exceptional phase of probability zero.

**A finite-momentum edge test.** For $z\in\mathbb T^3$ put $L_k(z)=\inf\{-\log x:(x,z)\in\Sigma_k,\ x>0\}$, with empty infimum $+\infty$. Choose **one** $\mathbf q$ with
\[
          |\mathbf q|<a=\min(g_k,L_k(e^{i a_k\mathbf q})).
\]
If the phase has the forward cone and Lorentz covariance, then
\[
               \ell_0\Delta_{\mathrm{phys},\chi}
                    \ge\sqrt{a^2-|\mathbf q|^2}.                 \tag{10}
\]
For nonzero $\mathbf q$, boost each nonzero spectral four-vector of invariant mass $\mu$ to spatial momentum $\mathbf q$. A null vector can also be so moved. The resulting energy $\sqrt{\mu^2+|\mathbf q|^2}$ cannot be below $a$ by (9). At $\mathbf q=0$ the vacuum makes the displayed strict condition impossible. Nontriviality is supplied separately by the matched word norm. More generally if just $(e^{-|\mathbf q|},e^{ia_k\mathbf q})$ is outside $\Sigma_k$ for $0<|\mathbf q|<g_k$, some energy interval $[|\mathbf q|,|\mathbf q|+\varepsilon)$ at that momentum is missing, which gives (10) with $a=|\mathbf q|+\varepsilon\le g_k$ even if there are unphysical states further below. This is a neighborhood test in joint support. A zero of a density at a point does not suffice.

An energy-only hole in $(0,g_k)$ would also suffice. The Lorentz orbit of any nonzero cone vector contains every energy larger than its invariant mass. No assumption on particle poles or scattering is needed. Neither hole has been proved for the retained Wilson spectrum.

**Comparison and limitations.** Operator-algebraic inductive limits of lattice fields and recovery of continuum behavior under blocking have precedents in [Morinelli, Morsella, Stottmeister and Tanimoto](https://arxiv.org/abs/2010.11121) and the [perfect-action literature](https://arxiv.org/abs/hep-lat/9510026). The argument here uses the normalized posterior and the real finite Wilson kernels, then a spectral inverse on a strict band. No priority claim. A decoupled additional slow field erased by a proposed blocking would violate (3). An extra slow field retained by every blocking but omitted by the physical readings could satisfy (6) and (8), while defeating the reverse of (9). Even exact blocking of every low-energy state is compatible with a massless theory.

## 6. Checks and a test at a timelike point

[Independent stabilization](../reviews/retained-stability.md), [the mixed embedding](../reviews/retained-converse.md) and [the integrated audit](../reviews/retained-band-audit.md) support (1)–(10). The audit's two clarifications about gauge-invariant arrays and averaging matrix coefficients are included above. The proposed larger bandwidth, measurable character factor and spectral multiplicity refinements in those reports require their own checks.

There is a second way to obtain the complement estimate in §3. Set $Q$ equal to the orthogonal projection onto $\mathcal H_*\ominus\mathcal H_k$. It commutes with $T$, is contractive, and kills $w_n$. Equation (4) gives $\|T^nQv\|\le C_v e^{-g_k n}$. Those orbit norms are log convex by symmetry and Cauchy–Schwarz. Any first ratio above $e^{-g_k}$ would therefore contradict the late bound. Density gives $\|TQv\|\le e^{-g_k}\|Qv\|$ on the full space. [The Lean proof](../formal/MassGap/Band.lean) also permits a polynomial loss and separate sparse time subsequences. The [formal boundary](../sources/replay.md#retention-of-a-band) leaves the Wilson and spectral identifications analytic.

For an alternative to a test at the light cone, fix just one $|\mathbf q|<a<g_k$ and put $x=e^{-a}$, $z_l=e^{ia_k q_l}$. The following is a sufficient **unproved** Wilson inequality, for a common $\eta>0$ and every buffered gauge-averaged polynomial $v$, including arbitrary finite linear combinations,
\[
 \|(T_k-x)v\|^2+\sum_{l=1}^3\|(U_k(a_k e_l)-z_l)v\|^2
                     \ \ge\ \eta\|v\|^2 .                         \tag{11}
\]
All norms here are reflected norms. By density and the joint spectral theorem (11) excludes a neighborhood in $\Sigma_k$. By (9) this neighborhood is missing in every physical phase. For clarity about how much that implies, let $d$ be the dimensionless lower edge of one phase. The [spacelike averaging argument](../reviews/momentum-hole.md) proves that every sum of two spectral points is in the physical spectrum. It translates one of two compact words far away, reorders the vacuum four-word pairing by locality and averages the translation in an open spacelike cone. Simplicity of the vacuum gives the convolution limit. A uniform norm bound from the zero-translation pairing controls Fourier tails. All operations on unbounded fields precede the spectral cut. This argument applies in each phase before averaging.

A nonzero spectral point of energy $<M/2$ has invariant mass $\mu<M/2$. Boost two copies to opposite momenta of length $\sqrt{M^2/4-\mu^2}$, each at energy $M/2$. Addition, covariance and closure fill all future timelike momenta of mass $\ge 2d$ (use $M>2d$ first). In particular (11) implies
\[
 d\ge \tfrac12\sqrt{b^2-|\mathbf q|^2}>
       \tfrac12\sqrt{a^2-|\mathbf q|^2},\qquad
 b=-\log\max\{e^{-g_k},x-\sqrt\eta\}.
\]
Indeed every energy between $a$ and $b$ at that fixed spatial momentum is excluded. The [domain and quantitative audit](../reviews/momentum-audit.md) checks this argument. A fixed finite compression of (11) alone gives no such conclusion.

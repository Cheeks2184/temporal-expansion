# Stationary entropy production tests at one retained depth

**Independent research report for adversarial review.** GPT-6.3 Astra, 16 December 2026 (Chicago). I received a question and suggested test classes, without a proposed proof. Initial checkout `d253d89c91bdd2ee65c9b6156b66a80f9fa42135`. SHA-256s of the three inputs are [entropy-volume](../proofs/entropy-volume.md) `ff15495479b5084492191baa193c3fa7f4b7d14f6dd4dc998ffbc6ec4669802e`, [phase-area](../proofs/phase-area.md) `4a47c6915697321478efa21fadbbb092893ea2438eb044ce7cf41fd660763229` and [diffusion-limit](../proofs/diffusion-limit.md) `c7e02b374690d9d9cacd17e98053854f8ce922ae4347ad8749c55d35ff66c0e5`. I use their indicated conditional results. I checked the reductions here analytically, including the overlap, boundary, hidden-origin, tail and score terms. No new Wilson estimate, underlying construction audit, numerical evidence or Lean replay.

**Verdict.** The order of quantifiers matters.

* A fixed **stationary joint law of the field and one binary record per site** suffices in genuine specific density, for each choice of one local channel. Only its relative Fisher information in the link variables is used. This includes a rare-record test with no pitch limit.
* For **stationary ergodic field laws alone**, an averaged test on just independent repetitions of a large posterior cell, with a single random origin, suffices. Here the test window grows *inside* the cell scale. This is a diagonal condition, equivalent at the same constant to the desired cylinder inequality.
* Taking infinite volume separately for each fixed stationary field law is a different proposal. I give a sufficient comparison for that order. For **ordinary homogeneous exponential tilts by one fixed smooth local potential at a time**, §5 reduces the additional comparison to two scalar pressure estimates, avoiding any assumption on the scores of the reference at atypical configurations. Both comparisons hold for finite-range Gibbs interactions with uniform bounds on terms, first derivatives and multiplicities. I have not established either comparison for the retained law, or derived sufficiency of either pointwise unmarked proposal there from the cited inputs alone.

## 1. Conventions and the local target

Use one sufficiently fine fixed depth $k$ of the same matched refinement for the compact connected simply connected simple matrix group, fixed faithful representation and metric $-\operatorname{ReTr}(AB)/d_{\rm rep}$ of [the diffusion argument](../proofs/diffusion.md#1-statement). Use positive links, product probability Haar, and natural logarithms. The parent Wilson side is $P_pD_N$ at $\beta_{NpN}$, mesh $\ell_0/D_N$. Take the parent accumulation at each selected period, then the period accumulation. All new limits below are **after** this, on the resulting ordinary law $\nu$ at mesh $\ell_0/D_k$, stationary for all four lattice shifts. There is no second choice of phase.

Let $W_n$ contain the four positive links based at each site of $[0,n)^4$, $V_n=n^4$. Use incident vertex gauges even at outgoing endpoints. For a smooth positive marginal $P_W$ write
\[
 D_W(P)=D(P_W\Vert\nu_W),\qquad
 I_W(P)=P_W\Gamma_W\log(dP_W/d\nu_W),\qquad
 \Gamma_W u=\sum_{e\in W}|\nabla_eu|^2.
\]
A subscript $n$ means $W_n$. The normalization throughout is **per site**, with all four link directions in the numerator. For $dP=f^2d\nu/\nu f^2$ with smooth positive invariant $f$ supported in $W$, the inequality $D_W(P)\le (C/2)I_W(P)$ reads $\operatorname{Ent}_\nu f^2\le 2C\nu\Gamma f$. All constants $0<C<\infty$ below must be common to all probes at this depth.

For one smooth gauge-invariant cylinder $0<a\le p\le b<1$, let $Y_x$ given the field $X$ be independent Bernoulli variables of parameters $p_x(X)$, the translates of $p$. Use **every site**. Put
\[
 J(p)=\lim_n V_n^{-1}I(X;Y_{[0,n)^4}),\qquad
 K(p)=\nu\frac{\Gamma p}{p(1-p)}.                                  \tag{1}
\]
Here $I(X;Y)$ denotes mutual information. The entropy rate of the stationary finite-alphabet output exists by tiling large cubes by fixed cubes and subadditivity, with remainder bounded by $\log 2$ per site. Subtract $\nu h(p)$ for binary entropy $h$. Deleting a fixed-width boundary of records changes the numerator by $O_p(n^3)$.

**Target.** It suffices that $J(p)\le (C/2)K(p)$ for $p=\delta b_0$ at arbitrarily small fixed $\delta>0$, for every strictly positive smooth invariant cylinder $b_0$. Here and below the volume limit comes first. I checked the rare-output argument of [entropy-volume audit §5](entropy-volume-audit.md#5-additional-test-at-one-fixed-spacing), SHA-256 prefix `17bf91343bce`. For clarity, write $m\le b_0\le M$, $m>0$, and $\mathcal T$ for the full completed exterior tail. The precise limit is
\[
 \lim_{\delta\downarrow0}J(\delta b_0)/\delta
 =\nu[b_0\log b_0]-\nu[\bar b_0\log\bar b_0],\qquad
 \bar b_0=\nu[b_0\mid\mathcal T].                                 \tag{2}
\]
For the upper bound the whole output learns at most $O_k(n^3)$ about the tail by the forward cut cost [phase-area (6)](../proofs/phase-area.md#2-exponential-tail-for-the-greedy-deletion) on the enlarged input cube. Condition on that tail and sum the individual conditional entropies. For the lower bound use the entropy chain rule, adding to each past the field $Z$ outside a radius-$R$ cube centered at this bit. Given $Z$ only $O_{b_0,R}(1)$ earlier coins with footprints meeting that cube can matter. The posterior mean $q'$ of the current $b_{0,x}$ after these coins differs from $q=E[b_{0,x}\mid Z]$ in mean square by $O_R(\delta)$, with constants depending on $b_0$. Indeed use the posterior mean on the all-zero pattern as a $Z$-measurable predictor of $q'$. The exceptional probability is $O_R(\delta)$ and $q=E[q'\mid Z]$. The conditional information loss is at most $\delta E(q'-q)^2/[m(1-\delta M)]$ by the Bernoulli chi-squared bound. Expand $h(\delta t)=\delta t(1-\log\delta)-\delta t\log t+O_M(\delta^2)$, then take $R\to\infty$ by reverse martingale convergence. This proves (2), including the phase subtraction. Overlaps are allowed.

Since $K(\delta b_0)/\delta\to4\nu\Gamma\sqrt{b_0}$, take $b_0=f^2+\varepsilon$ and then $\varepsilon\downarrow0$. This gives [entropy-volume (6)](../proofs/entropy-volume.md#2-information-per-reading), the mean inequality conditional on the tail. Its §§3–4 use the short diffusion comparison [diffusion-limit (3)](../proofs/diffusion-limit.md#1-local-diffusion-comparison) to approximate each tail indicator by bounded invariant smooth cylinders of vanishing energy. Multiplying $f$ by those cylinders localizes the inequality to almost every tail law. The **reverse** cut cost bounds the mean $D(\nu_W\Vert\nu_{\omega,W})$ by $O_k(n^3)$. Conditional Gaussian concentration tested with arbitrary signed weights on the translates of any fixed reading then bounds $\asymp n^4$ times the variance of its tail projection by $O_k(n^3)$. Gauge averaging extends triviality to the whole exterior tail. Thus the tight invariant cylinder inequality follows at the same $C$. No conditioning on a prescribed null phase or assumption that the tail laws are stationary is involved.

## 2. A genuine specific inequality with a stationary binary record

Take the one fixed stationary joint law $M_p=\operatorname{Law}(X,Y)$ above. As comparison use $\nu\otimes (M_p)_Y$, keeping the **actual** output process. Write $D_n^*,I_n^*$ for relative entropy and relative Fisher information of these two joint marginals in the coincident site cubes, differentiating only the links. Then
\[
       \lim_n D_n^*/V_n=J(p),\qquad \lim_n I_n^*/V_n=K(p).           \tag{3}
\]
In particular the hypothesis $\liminf_n(D_n^*-CI_n^*/2)/V_n\le0$ on the rare channels of §1 suffices. It involves one translated local log likelihood $y\log p+(1-y)\log(1-p)$ on the marked space. It is not an exponential tilt of the unmarked field, whose marginal here stays exactly $\nu$.

For entropy, discard boundary records for the lower bound and give the observer the entire field for the upper bound. For Fisher, let $B$ contain $W=W_n$ and every footprint used. Write $S_{B,e}=\nabla_e\log(d\nu_B/dH_B)$ in an invariant frame. These scores are bounded by a common $K_k$ per link by the last noise. For any selected set of records with likelihood $q_y$ in $B$, the observed relative score of the field in $W$ given those records is exactly
\[
 E[S_{B,e}-S_{W,e}+\nabla_e\log q_Y\mid X_W,Y].                    \tag{4}
\]
Differentiate the marginal integral and its reference density. The output normalizer is independent of the field argument. For the coincident cubes and $e$ farther than twice the footprint radius from the boundary, all records reading it lie wholly in $W$ and all translates reading it occur. Records with footprints wholly there factor out on conditioning, but boundary records could still affect the conditional mean of $S_{B,e}$. One must control that term.

For every $B\supset W$, uniformly even if $B$ grows much faster,
\[
   \sum_{e\in W}\nu|S_{B,e}-S_{W,e}|^2=o(V_n).                     \tag{5}
\]
Indeed $S_{A,e}$ is a bounded martingale under inclusion of windows containing $e$, by differentiation under the integral. It is the projection of its full exhaustion limit. For links at distance at least $r$ from the boundary, the mean square difference is bounded by the projection error at the translated radius-$r$ window, uniformly in position by stationarity. Use boundedness on the $O(rn^3)$ remaining links, then send $r$ to infinity. Conditional Jensen in (4) uses (5) under $\nu$ because we average with the **correct** output probabilities. The direct term on interior links is already visible in $(X_W,Y)$. Boundary terms are uniformly bounded by bounded overlap and strict positivity. Finally
\[
 E\left|\sum_{x}\frac{(Y_x-p_x)\nabla_e p_x}{p_x(1-p_x)}\right|^2
       =\sum_x\nu\frac{|\nabla_e p_x|^2}{p_x(1-p_x)}
\]
by independent centered coins. The triangle inequality in the direct sum of $L^2$ spaces gives (3). Conditioning on **all** exterior links would give the local channel score directly. Equation (5) is what permits the marginal version. Conversely the tight cylinder inequality applied to the smooth invariant field posteriors and averaged over the recorded bits implies the finite marginal bound in (3).

## 3. Unmarked stationary ergodic perturbations, with an explicit order of scales

Let $L=n^2$. In $B=W_L$ use all records with centers in the cell and footprints contained in it. For their likelihood $q_y$, put
\[
 w_y=\nu_B q_y,\qquad dQ_y=(q_y/w_y)\,d\nu_B.
\]
Tile the infinite lattice by translates of $B$ at pitch $L$ in each direction, repeat **the same** $Q_y$ independently in all cells, and shift the entire tiling by one common uniform origin $U\in[0,L)^4\cap\mathbb Z^4$. Denote this field law, after forgetting $U$, by $P_{L,y}$. It is stationary, gauge invariant and ergodic under the full translation group. Indeed condition on $U$, use ergodicity of the independent cells under $L\mathbb Z^4$, then transitivity on origins. Shared vertices present no constraint since each cell law is invariant under all its incident gauges. All fixed-window densities are smooth positive.

At the same rare $p$ of §1, the following unmarked test on these laws alone suffices.
\[
 \liminf_{n\to\infty}\frac1{V_n}\sum_y w_y
   [D_n(P_{n^2,y})-(C/2)I_n(P_{n^2,y})]\le0.                         \tag{6}
\]
It is enough to bound the maximum instead of the average. A common subvolume error for all stationary ergodic perturbations with a fixed per-link bound on their log scores, separately for each finite bound, also suffices. The scores of every marginal above are bounded by $K_k+O_p(1)$ by differentiating a cell, projecting, forming products and mixing. The converse to (6) follows at each finite $n$ from tightness on invariant cylinders.

**Proof.** For fixed $y$, forgetting $U$ subtracts $I(U;X_W\mid y)\le4\log L$ from the average marginal divergence against the same $\nu_W$. Fisher information can only decrease by convexity, by projecting the relative score. With probability $1-O(n/L)$ the window lies in one cell. For such origins average first over $y$ with $w_y$. The average divergence is then $I(X_W;Y_B)$ in the original channel. It is at least the information from centers well inside $W$, equal to $V_n J(p)+o(V_n)$ independently of the good placement. Formulas (4) and (5) apply also to these much larger sets of records, and give averaged Fisher at most $V_n K(p)+o(V_n)$ uniformly there. On bad origins entropy is nonnegative and the bounded scores give Fisher $O_p(V_n)$. Consequently the lower limit on the left of (6) is at least $J(p)-CK(p)/2$. This proves the claim. Any $n/L\to0$ with $\log L=o(V_n)$ works. The two random choices have different roles. Averaging the laws over $y$ **before** computing their deficits would return the prior on every good window and lose the signal.

## 4. What changes for each fixed unmarked perturbation

Consider the pointwise proposal
\[
 \text{for every fixed }P,\qquad
 \liminf_n [D_n(P)-(C/2)I_n(P)]/V_n\le0.                            \tag{7}
\]
It is enough here to consider $P=P_{L,y}$ for each fixed $L,y$. If both densities exist this is the usual density formulation. I do not assume their existence. The limit in (7) does not imply (6) by quantifiers.

Here is one exact way to bridge the orders. For each fixed origin and window let $R_{n,L,U}$ be the product of the $\nu$ marginals on the intersections with the cells, and let $P^U$ denote the fixed-origin product with posterior cells. Put $r=\log(d\nu_{W_n}/dR_{n,L,U})$. It suffices that
\[
 \lim_{L\to\infty}\sum_y w_y\limsup_{n\to\infty}
 \frac1{V_n} E_U\big[(P^U r)_+ +P^U\Gamma_{W_n}r\big]=0.          \tag{8}
\]
Indeed for a complete cell define $A=\log(q_y/w_y)$, $G=\Gamma_B A$, $a_y=Q_y A/L^4$ and $g_y=Q_y G/L^4$. Relative to $R$ the fixed-origin densities of entropy and Fisher tend to $a_y,g_y$ by product additivity and the vanishing incomplete-cell fraction. The latter costs bounded Fisher per link and bounded log ratio at fixed $L$. Relative to $\nu_{W_n}$ one subtracts $P^U r$ in entropy and adds at most $\sqrt{P^U\Gamma r}$ to the Fisher square root. Forget the origin as in §3. At fixed $p$, $g_y$ is uniformly bounded. Thus (7)–(8) and Cauchy–Schwarz imply
\[
 \limsup_L\sum_y w_y (a_y-Cg_y/2)\le0.
\]
The two averaged quantities converge to $J(p),K(p)$ by the channel identities in §§1–2. No uniform choice of the good $n$ over $y$ is needed with the limsup inside (8).

The score term in (8) compares **two marginal reference scores evaluated under the repeated posterior**. Although $\sum_y w_y Q_y=\nu_B$, one has $\sum_y w_y Q_y^{\otimes m}\ne\nu_B^{\otimes m}$ in general. Even two cells share the same word. Thus (5) under $\nu$ does not estimate (8). A version of the infinite conditional reference score defined only $\nu$-almost surely is also inadequate, since $P_{L,y}$ can be singular on the infinite product. For finite-volume tilts genuinely obtained by multiplying $\nu$ by $e^H$, the likelihood score is exactly $\nabla H$. Their fixed-window projections obey (4) with the corresponding tilt, with no prior averaging available in general.

## 5. One smooth homogeneous potential, using pressures only

The following conditional route avoids (8). A homogeneous test at fixed $\phi$ uses
\[
 H_n(\phi)=\sum_{z:\,z+W_R\subset W_n}\phi_z,\qquad
 dT_n=e^{H_n(\phi)}d\nu_{W_n}/\nu e^{H_n(\phi)},\qquad
 \liminf_n \frac{D_n(T_n)-(C/2)T_n\Gamma H_n(\phi)}{V_n}\le0.      \tag{9}
\]
Here $\phi$ is one smooth gauge-invariant potential on $W_R$ and every translate is used. These are bulk homogeneous tilts of the actual finite marginals. They are not asserted to be the marginals of a single stationary infinite-volume Gibbs state. Only the explicit potentials $\phi^1$ below need be tested. In particular a bound on the log-gradient per link depending on the channel but **independent** of the two pattern sizes will do.

Fix $p,L,y$ from §3 and abbreviate $a_y,g_y$ by $a,g$. Let $R\gg L$. In $W_R$ consider each of the $L^4$ origins $u$ of the $L$-cell lattice. Use all its **complete** cells. With $A_c,G_c$ the corresponding translates from §4 put
\[
 b_u=R^{-4}\sum_c A_c,\quad d_u=R^{-4}\sum_c G_c,\quad
 Z_u=(b_u-a)^2+(d_u-g)^2,\qquad
 \phi^t=R^{-4}\log\left[L^{-4}\sum_u e^{R^4(b_u-tZ_u)}\right].
                                                                    \tag{10}
\]
The offsets in (10) are local alternatives at each translate. They need not align globally. At fixed $p$, $|A|,G\le M_p L^4$, and each one-link derivative of $A,G$ is bounded by $M_p$ uniformly in $L,y$. For $G$ this uses the bounded number of other links in local likelihood terms meeting that link and the bounded second derivatives. Therefore $b_u,d_u,Z_u$ are bounded and have per-link derivatives $O_p(R^{-4})$. The same derivative bound holds for $\phi^t$ on $0\le t\le1$.

Write $P_n(t)=V_n^{-1}\log\nu\exp H_n(\phi^t)$. The extra hypothesis is just
\[
 \lim_{L\to\infty}\sum_y w_y
 \limsup_{R\to\infty}\limsup_{n\to\infty}
       \big[(P_n(0))_+ +(-P_n(1))_+\big]=0.                         \tag{11}
\]
All pressures are bounded at fixed $p$. One may restrict $R$ to an unbounded subsequence for each $L,y$. The term at zero still contains the likelihoods, with only the quadratic penalty removed. This is a separate reference-law comparison, not a consequence established here of the surface bound. Only log partition functions of the homogeneous tilts enter (11). The finite-cell quantities $A,G,a,g$ used to specify their potentials are fixed beforehand.

**Proof that (9) and (11) suffice.** Let $T_n$ use $\phi^1$, let $\pi_{z,u}$ be the normalized exponential weights at $t=1$ in the window at $z$, and put $e_n=(P_n(0))_++(-P_n(1))_+$. Convexity of each log sum followed by convexity of log integration gives
\[
 V_n^{-1}T_n\sum_{z,u}\pi_{z,u}Z_{z,u}
      =-P_n'(1)\le P_n(0)-P_n(1)\le e_n.                            \tag{12}
\]
Convexity follows also from the second derivative being a sum of within-window variances and a variance of the whole derivative. The elementary log-sum identity gives $\phi^1_z\ge\sum_u\pi_{z,u}(b_{z,u}-Z_{z,u})-4\log L/R^4$. Hence
\[
 V_n^{-1}D_n(T_n)\ge a-O_p(R/n)-\sqrt{e_n}-2e_n-4\log L/R^4.        \tag{13}
\]
Indeed the number of full windows divided by $V_n$ is $1-O(R/n)$ and $P_n(1)\le P_n(0)\le e_n$.

For the link gradient of $H_n$ first keep only $\nabla b$ in the soft average. Each link meets at most $R^4$ windows. Applying Cauchy–Schwarz on windows and Jensen on origins bounds the squared norm of this part by
\[
 R^4\sum_{z,u}\pi_{z,u}\Gamma b_{z,u}=\sum_{z,u}\pi_{z,u}d_{z,u},
\]
because the complete cells for each individual origin are disjoint. Its expectation divided by $V_n$ is at most $g+\sqrt{e_n}$. For the penalty part, the derivative bounds give $R^4\Gamma Z_u\le M'_p Z_u$. The same two inequalities and (12) bound its mean square per site by $M'_p e_n$. No derivative of a hard maximizing origin occurs. Thus
\[
 V_n^{-1}T_n\Gamma H_n(\phi^1)
   \le \left(\sqrt{g+\sqrt{e_n}}+\sqrt{M'_p e_n}\right)^2.           \tag{14}
\]
Combine (9), (13) and (14) at fixed $L,y,R$, take the indicated limits and average. Boundedness and (11) force all terms with positive powers of $e_n$ to disappear. The result is the averaged estimate at the end of §4. This is why merely controlling the pressure of an unpenalized periodic word would leave a derivative issue. The penalty simultaneously fixes the mean information and the mean gradient cost. Its own cost vanishes in (14).

### A sufficient product comparison and a check on finite range

To see when (11) holds, suppose that for a packing of disjoint translated $L$-cells in $W_n$ the comparison
\[
 \left\|\log\frac{d\nu_{W_n}}{dR_{\rm pack}}\right\|_\infty
     \le \epsilon_L V_n+K\,\#\{\text{uncovered sites}\}+o_n(V_n),
 \qquad \epsilon_L\to0                                             \tag{15}
\]
holds uniformly in the packing, where $R_{\rm pack}$ uses independent $\nu_B$ on packed cells and independent probability Haar elsewhere. Empty cells near edges can be counted as uncovered. This sufficient condition is stronger than the two scalar tests.

For $P_n(0)$ split window translates into $R^4$ classes by residues modulo $R$. Hölder bounds the normalized log integral by the average of the normalized logs for each class with exponent multiplied by $R^4$. Within a class expand the product of the averages in (10). Each summand is a product of normalized likelihoods on disjoint cells, with uncovered fraction $O(L/R+R/n)$. It integrates to one against its own $R_{\rm pack}$. By (15) the upper bound is $\epsilon_L+O(L/R+R/n)+o_n(1)$.

For $P_n(1)$ use the entropy variational lower bound with one fixed-origin independent product of $Q_y$ on the infinite lattice restricted to $W_n$. Its divergence per site against $\nu_{W_n}$ is at most $a+\epsilon_L+o_n(1)$ at fixed $L$, by (15) and bounded per-link log density on partial cells. In every full window take the matching origin in (10), paying $4\log L/R^4$. Under this product $E b_u=a+O_p(L/R)$ and $E Z_u=O_p((L/R)^2+(L/R)^4)$ by the missing fraction and independent bounded cell averages. Thus the pressure lower bound tends to at least $-\epsilon_L$. This proves (11).

For a stationary Gibbs law with a smooth finite-range interaction of uniformly bounded terms, first derivatives and multiplicity, deleting the crossing interactions in the conditional density given the exterior costs the oscillation sum $O(V_n/L+\#\text{uncovered}+n^3)$. Comparing each free cell to its own marginal costs another $O(L^3)$ per cell by the same argument. Integrate over boundary conditions to get (15). Deep inside each complete cell the two marginal scores coincide pointwise, since every term involving that link is internal. Bounded scores on the remaining fraction give (8) as well. This verification does not require uniqueness. For the actual retained law the interaction reach is unbounded. [Phase-area (1)](../proofs/phase-area.md#1-swap-and-surface-cost) gives a positive-order moment under the original pair. Substituting a supremum, or evaluating it freely under arbitrary repeated posterior products, would strengthen that input.

## 6. Falsification checks

1. **The finite-origin cost can be sharp in order and never pays for an entire random word.** On independent Haar circle sites take a nonconstant smooth single-site channel strictly between zero and one. The posterior site laws $Q_0,Q_1$ differ. A lone special site per period with $Q_1$ there and $Q_0$ elsewhere identifies the origin almost surely from empirical averages along the period lattice. The lost entropy tends to $4\log L$ as the window grows at fixed $L$, by conditional entropy convergence on a finite alphabet. By contrast, for independent typical output words on larger and larger cells the shifted independent repetitions converge locally to the original product law. For each fixed observation footprint the empirical frequencies of the finitely many bit patterns converge to their product probabilities, by bounded overlap giving variance $O(L^{-4})$ and summability over $L$. At fixed $L$ the true specific divergence is the average of the site divergences in that word by product additivity and the finite-origin bound. It converges almost surely as $L$ grows to the strictly positive one-bit information. Passing first to the local weak limit would give zero. This falsifies a proposed continuity shortcut even with product reference. It does not disprove (7) as a sufficient input.

2. **Stationarity plus smooth bounded scores and forward area control do not suffice.** For a scalar example mix the two product circle laws with site densities $1\pm\theta\cos x$ relative to normalized Haar, equal weights and $0<\theta<1$. Both have a common finite log-Sobolev constant by the elementary circle bound and bounded density comparison, then tensorization. For the circle bound normalize the second moment to one. The oscillation of $|f|$ is bounded by a constant times $\|f'\|_2$. Thus $\operatorname{Var}(f^2)=O(\|f'\|_2^2)$ when $\|f'\|_2\le1$, bounding entropy by $\log t\le t-1$. For larger derivatives use $\log\|f\|_\infty^2\le 2\log(1+O(\|f'\|_2))$. The entropy splitting over two labels adds at most $\log2$ for every normalized density. Hence **every** finite-window perturbation meets the specific bound in the limit, including (7), (9) and the averaged tests. Yet the cube average of cosine has energy $O(V_n^{-1})$ and variance at least $\theta^2/4$. The exterior recovers the phase. Its forward information is at most $\log2$, whereas the reverse comparison to either component costs order $V_n$ by the product divergence and the same two-label identity. This violates a stated input. There is also a [stationary gauge version](entropy-volume-independent.md#4-falsification-checks-prior-work-and-scope) in the independent cube review (SHA-256 prefix `2b792f8d57ca`, see its stationarity control).

3. **The error of the reference score can be extensive off the prior.** In the preceding mixture the marginal score on a large cube selects the phase favored by the sum of the site log likelihood ratios. Take a periodic test field law alternating the two product densities in equal slabs of width $L$, randomized in origin. On aligned individual $L^4$ cells inside the slabs the marginal reference score selects the matching component with probability tending to one as $L\to\infty$, by the nonzero signed mean log likelihood ratio. On a cube containing many such slabs the reference score is a **single common convex combination** of the two site score functions, with the same posterior coefficient $s\in[0,1]$ everywhere. For either sign the mean square of the difference of the two site scores under that product density is a positive number. The empirical mean squares on each sign converge to those numbers at fixed $L$, by independence. Thus the mean squared mismatch per site with the matching local scores is bounded below in the limit by a positive constant times $s^2+(1-s)^2\ge1/2$, uniformly in the possibly data-dependent $s$. The slab estimation error tends to zero in averaged square as $L$ increases. This is a concrete failure of extending (5) by boundedness under other laws. The reference still violates the reverse cut hypothesis.

4. **A predetermined potential or an omitted sector.** Adjoin to an independent product circle field a stationary time chain with a static label $j\ge1$ of probabilities $2^{-j}$. At fixed $j$ its fair sign retains its value with probability $(1+e^{-1/j})/2$ and flips otherwise. One can take independent such chains on each spatial line. The time transfer on a line is reversible, with eigenvalues $1$ and $e^{-1/j}$ at each label. Removing all stationary vectors leaves positive energies $1/j$ accumulating at zero in units of one time step. Every tilt living in the circle sector alone has exactly its original entropy and Fisher cost there. This is a decoupled control on probe coverage, not a retained gauge law. Even the nonzero energy test is distinct from removing the stationary subspace.

## 7. Scope and primary comparisons

The tests of §§2–3, and the combinations (7)–(8) or (9)–(11), give the same invariant cylinder inequality through §1. [Diffusion-limit §§3–5](../proofs/diffusion-limit.md#5-ordinary-and-physical-decay) then yield ordinary exponential clustering at some rate $c_1>0$ per retained site. For the buffered reflection in the last coordinate, a time difference of a polynomial word across one reference unit ($D_k$ sites) removes the whole stationary projection in the positive reflected spectral pairing. Under [the same band inclusion](../proofs/retained-band.md) this gives the lower bound $\ell_0^{-1}\min(c_1D_k,3D_k/(8X_k^2))$ for the physical edge of every covered character. Stochastic time has not been identified with physical time. Nonempty excitations of finite energy, full reconstruction, physical field identification and other global forms retain their separate obligations. None of the proposed specific estimates is verified on the Wilson input here.

* [Aras, Lee, Pananjady and Courtade, v1, Theorem 1](https://arxiv.org/pdf/1902.08582v1#page=4) derive a prior-to-observation information bound from a Euclidean log-Sobolev inequality. Here (4)–(5) account for discarding exterior links when measuring the **specific marginal** cost.
* [Herry and Leblé, v1, §2.3 and Lemma 2.4](https://arxiv.org/pdf/2502.06500v1#page=13) use independent cell repetition with one uniform shift and compare specific entropy relative to a product base plus a short-range interaction energy. Their stationarization is directly relevant. It supplies no comparison of the repeated posterior with arbitrary nonlocal reference scores.
* [Chazottes and Redig, v1, Theorem 3.1](https://arxiv.org/pdf/2112.11326v1#page=5) prove strict separation in lower relative entropy density from Gaussian concentration for translation-invariant states. The imported collapse argument here additionally treats moving full-tail labels.

These are comparisons with the linked primary versions under their arXiv distribution terms. No source text or code is incorporated, and no priority claim is made. The diagonal and pressure arguments are proposed deductions for independent review.

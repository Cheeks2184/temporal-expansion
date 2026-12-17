# Audit of the thermodynamic entropy test

**Verdict.** I accept [entropy-volume §§1–5](../proofs/entropy-volume.md) as a conditional implication for both experiments, with exactly the same $C$ on smooth real **gauge-invariant** cylinders. I found one minor density ambiguity, resolved in §3 below. The averaged test (3) is actually equivalent to the tight limiting inequality even on the periodic sequence. The stronger periodic supremum test (2) has no such abstract converse (§6). Neither test has been established for the Wilson trajectory.

**Role and revision.** Independent GPT-6.3 Astra adversarial review of a supplied proof, 16 December 2026. The reviewed SHA-256 is `bcd7ab687b589f4cf68fe7765da97f44c0c450ec9354f749a4389ac2699ebfc3`, with checkout HEAD `0f6af6a358a5b0a937ce7230433748d4c6d4f8ca`. I take [phase-area (6)](../proofs/phase-area.md#2-exponential-tail-for-the-greedy-deletion) and [diffusion-limit (3)](../proofs/diffusion-limit.md#1-local-diffusion-comparison) as inputs, SHA-256 prefixes `4a47c6915697` and `c7e02b374690`. I checked the transfers below, without reauditing the underlying construction or replaying Lean. Sections 5–6 are additional analytic deductions for separate review.

## 1. Which limits and which observations

Use the specified compact connected simply connected simple group, its fixed faithful representation, probability Haar on positive links, and orthonormal frame for $-\operatorname{ReTr}(AB)/d_{\rm rep}$. Write $\Gamma f=\sum_e|\nabla_e f|^2$. Fix one sufficiently fine $k$. The full periodic Wilson law has side $P_pD_N$, mesh $\ell_0/D_N$ and coupling $\beta_{NpN}$. Its actual image has side $n=P_pD_k$ and mesh $\ell_0/D_k$. The matched limit takes the parent accumulation first at each selected period, then the periods. A diagonal sequence only has to realize the ordinary retained windows and any claimed bound **simultaneously**. If a normalized defect tends to zero along that accumulation, impose its upper bound $1/i$ together with the first $i$ ordinary window tolerances and growing period. A small defect on a different refinement does not suffice.

For the other experiment restrict the infinite law $\nu$ to all positive links based in a connected site cube, allowing outgoing links. A gauge at an incident vertex acts also at its boundary. No periodic identification is made on this marginal. The test may ignore links anywhere in the cube. Charging the enclosing volume works because at fixed spacing $s$, $m/n^4\to s^{-4}$.

Put $q_y=u_y^2$ and $w_y=\eta q_y$. Conditional on the field the bits have independent coins. With natural logarithms,
\[
 \frac1m\sum_y w_yD_{\eta,C}(u_y)
 =\frac{I_\eta(V;Y)}m-\frac{C}{2m}
                \sum_x\eta\frac{\Gamma p_x}{p_x(1-p_x)}.          \tag{A}
\]
Indeed the entropy sum is $\sum_y\eta[q_y\log(q_y/w_y)]$. The likelihood score is $\nabla\log q_y=\sum_x(y_x-p_x)\nabla p_x/[p_x(1-p_x)]$. Its conditional squared norm averages to the sum of the single-bit Fisher terms because the centered bits are conditionally orthogonal. The square root supplies $1/4$. This calculation even permits overlapping footprints. The last term in (A) tends to $2CG(p)$ by fixed-window convergence and stationarity. Since $\sum_y w_y=1$, an additive defect is paid only once. At the stated disjoint spacing the log-gradient bound per link is at most $\sup_e\|\nabla_e p\|_\infty/[2\min(\inf p,1-\sup p)]$. It may depend on the fixed reading.

## 2. The obstruction from conditioning at infinity

Weak local convergence cannot be applied directly to conditional laws given the rest of a torus, or to the entropy of a growing output alphabet. For example, duplicate every independent fair bit on a torus of even side at its first-axis antipode. Every fixed window is eventually independent, while the whole entropy per site is half the independent value. Even through independent bit flips of fixed probability in $(0,1/2)$ the entropy loss per site persists by the positive mutual information of the two noisy copies. This control violates the forward surface estimate on large blocks.

Here is the bound that prevents that failure. For fixed $s,l$, give a block of $l^4$ readings its own input cube of side $ls$, rounding the half pitch down on the lattice. The margin and spacing allow disjoint such cubes away from the seam. Let $H_l$ be the corresponding output entropy under $\nu$. For either experiment every subsequential limit $h_*$ of $H_\eta(Y)/m$ satisfies
\[
          H_l/l^4-K_k s^3/l\ \le h_*\le H_l/l^4 .
\]
In the chain rule subtract at most $I(V_B;V_{B^c})$ per block $B$ by applying independent channels to its two sides. This costs $O_k((ls)^3)$ by the forward part of the surface estimate. Discarded bits cost at most $\log 2$ each and have vanishing fraction at fixed $l,s$. The fixed block output probabilities integrate continuous products, with the same law at each translate. Let $l$ increase. Subtracting the additive conditional entropy per bit gives the same $J_s(p)$ for both experiments.

For clarity, both directions of the surface bound pass to $\nu$ by projecting first to a fixed interior and **finite** exterior, then using lower semicontinuity of relative entropy on fixed windows. Exhaust the exterior afterwards. The equality with the supremum over finite restrictions follows by uniformly approximating the continuous tests in the variational formula for relative entropy on the compact product. This also justifies using a whole exterior in the next two steps.

On $\nu$ let $W_r$ comprise all links based in the radius-$r$ cube about zero. Put $\mathcal F_r=\sigma(V_{W_r^c})$ completed, $\mathcal T=\bigcap_r\mathcal F_r$. With $h$ binary entropy the bounds are
\[
 \nu h(\nu[p\mid\mathcal F_{\lfloor s/3\rfloor}])
 \ \le J_s(p)+\nu h(p)\le \nu h(\nu[p\mid\mathcal T]).
\]
For the lower bound earlier bits factor through the translated exterior with fresh coins, for all sufficiently large $s$. For the upper bound the field outside the input cube carries the full tail, so the information of the output with that tail is $O_k(n^3)$. Use conditional subadditivity given the tail, then divide by $m$ and send $n$ to infinity **at fixed $s$** before taking $s$ large. The tail sigma field is preserved by translations, even if individual tail values move. Reverse martingale convergence gives exactly (5). A common latent bias detectable from the exterior contributes only one label to the whole output. Including its information afresh for every bit would give the wrong limit.

For positive bounded $b=f^2+\varepsilon$ put $p=\delta b$. The expansion $h(\delta t)=\delta t(1-\log\delta)-\delta t\log t+O_b(\delta^2)$ holds uniformly for $0\le t\le\|b\|_\infty$. The first term cancels in the entropy difference and
\[
 \delta^{-1}G(\delta b)
  =\nu\frac{\Gamma b}{4b(1-\delta b)}
  \ \longrightarrow\ \nu\frac{f^2\Gamma f}{f^2+\varepsilon}
  \le \nu\Gamma f .
\]
This gives (6) after $\varepsilon\downarrow0$, with no loss in $C$. At each fixed $p$ only an unbounded set of good fixed spacings is needed. Conversely, tightness in $\nu$ bounds (A) by zero on every marginal. Equality of the two limits of (A) therefore gives (3) on the tori as well, for every allowed $p,s$.

## 3. Tail localization and the gradient domain

Zero derivatives against individual links would leave a domain question. I checked the following construction of actual approximants. With $u=Q_j^t a$, $v=\Pi_r u$, $w=u-v$, take $j\ge r$ after $r$ contains the footprint of $a$. In the short-time comparison first hold both radii fixed and compare to the same full torus evolution. The two marginal solutions are fixed continuous cylinders for each $t$. The resulting bound holds with the same constants for every $t\in[0,1]$ and pair of radii. Absorbing the square root and polynomial factors gives (7). Hence $\|w\|_2\le A_a e^{-\gamma r}$ by best approximation.

Differentiating the marginal normalizer subtracts $v\Pi_r s_{e,j}$, so $\Pi_r\nabla_{W_r}w=-R$ with $R_e=\Pi_r(w s_{e,j})$. Thus $\langle w,L_j u\rangle=-\|\nabla w\|_2^2+\langle R,\nabla v\rangle$. For $d_r=K_k\sqrt{|W_r|}A_a e^{-\gamma r}$ this gives
\[
 \int_0^1\|\nabla w\|_2^2dt
      \le d_r(\|a\|_2/\sqrt2+d_r).
\]
Here $w(0)=0$, $\|\nabla v\|_2\le\|\nabla u\|_2+d_r$, and the integrated energy of $u$ is at most $\|a\|_2^2/2$. Outside $W_r$ the gradients of $u,w$ agree. Cauchy–Schwarz in time and over each shell of $O((1+r)^3)$ links gives the summable bound in (8), including the **sum of norms** used after (9). The finite inner core uses dissipation alone.

Write $H$ for a tail indicator. For a smooth exterior approximant $c$ to $H$, first fix $j$ and use the score of any larger marginal containing both supports. The direct derivative of $c$ vanishes on $W_j$, hence
$\|\nabla_e\Pi_j c\|_2\le K_k\|c-\Pi_j c\|_2$ there. Apply this to differences, using a common larger marginal. Smooth strict positivity on fixed $W_j$ gives the usual closed finite-dimensional Sobolev norm, so (9) follows with no growth estimate for the size of $W_j$. Pairing against $u$ now gives
$\nu[H(Q_j^1a-a)]\to0$ by the uniform sum of norms and $\|H-\Pi_jH\|_2\to0$.

**Minor clarification.** The blanket invariant-test convention could make the appeal to density in all $L^2$ after (9) ambiguous. The comparison is available for all smooth cylinders. Even using only invariant $a$, contraction and the last pairing give directly
\[
 \limsup_j\|Q_j^1a-H\|_2^2\le\|a-H\|_2^2.
\]
Approximate $H$ by smooth $[0,1]$ cylinders and average over their incident vertex gauges. The approximation error cannot increase since $H$ has a version off all affected links. The marginal heat flows commute with those isometries. Choose a diagonal of the last display to obtain invariant $b_l\to H$ in $L^2$. Writing $a_l$ for the initial approximants, the spectral theorem for each nonpositive symmetric marginal generator gives $2\mathcal E_\nu(b_l)\le\|a_l\|_2^2-\|b_l\|_2^2\to0$. This bypasses density of invariant tests in the full space and any identification of two infinite-dimensional form domains.

## 4. Conditional laws, directions of entropy and quantitative failure

In (6) test $b_l f$. Bounded convergence in $L^1$ of the squares and of their conditional expectations suffices by uniform continuity of $t\log t$ on the bounded range. The derivative cross term vanishes by Cauchy–Schwarz and (10). Thus the difference of conditional entropy and $2C$ times conditional energy integrates to a nonpositive number on every tail event. It is tail measurable, so it is nonpositive almost everywhere. The probability algebra is separable, so one can code this tail by countably many events modulo null sets and use regular conditional laws. A countable $C^1$-dense list of invariant smooth tests on every finite footprint then gives one conull set, also for exponential tests with arbitrary real weights.

The **reverse** cost has exactly the needed direction. For each finite $A$ realize that same countable code from $A^c$. Under $\nu_A\otimes\nu_{A^c}$ it has law $\rho$ independently of the interior, and under $\nu$ the interior given the code has law $\nu_{\omega,A}$. Data processing gives
\[
 \int D(\nu_A\Vert\nu_{\omega,A})\,d\rho
 \le D(\nu_A\otimes\nu_{A^c}\Vert\nu)\le K_k|\partial A|.
\]
The common exterior marginal resolves all version issues for this projection. No bound at a prescribed exceptional code follows.

For $F=\sum_{x\in Q}w_x a_x$, take $L_a>0$ with $\|\Gamma F\|_\infty\le L_a\|w\|_2^2$ by bounded overlap. The derivative of $t^{-1}\log\nu_\omega e^{tF}$ is at most $CL_a\|w\|_2^2/2$ by applying the conditional inequality to $e^{tF/2}$. In the entropy variational bound choose $w_x=(\nu a_x-\nu_\omega a_x)/(CL_a)$. The resulting squared differences integrate to
\[
 |Q|\operatorname{Var}_\nu(\nu[a\mid\mathcal T])
          \le 2CL_aK_k|\partial A|.
\]
Signed choices separately for each position prevent cancellation in an inhomogeneous fiber. Translation invariance is needed only for the full law and covariance of its tail projection under shifts. The ratio of boundary to placements tends to zero. Finite vertex averaging leaves each tail pairing unchanged, so density of general smooth cylinders now gives triviality of the whole tail. This justifies the passage from (6) to tightness.

**Failure probability.** By contraposition a failure forces a positive difference in (6) for some fixed $f$. The two small-parameter limits in §2 give the stated fixed $p$ and $2d>0$. At each sufficiently large fixed $s$, eventually $\mathbb E_{w} Z\ge d/2$ for $Z=D_{\eta,C}(u_Y)/m$. Since $q_y\le1$ and $w_y\ge\min(\inf p,1-\sup p)^m$, $Z\le B=\log(1/\min(\inf p,1-\sup p))$. Consequently
\[
 \Pr_w(Z\ge d/4)\ \ge\ \frac{d/4}{B-d/4}>0 .
\]
Some $Z$ is at least $d/2$ as well. Negative values are harmless. This is output law mass, with no claim about counting strings or keeping one particular string as $m$ grows. At one such fixed $s$ the supremum divided by $n^4$ has lower limit at least $d/(2s^4)$ even for the corresponding finite log-gradient cap.

## 5. Additional test at one fixed spacing

The large-spacing limit can be avoided altogether by making positive outputs rare. For **any fixed** integer $s\ge1$ and smooth invariant $0<a\le b\le M$ on a fixed footprint of radius $r$, use $p=\delta b$ with $\delta M<1/2$. If $s$ is small allow overlaps and use a fixed outer margin larger than $r+s$. I obtain for either experiment
\[
 \lim_{\delta\downarrow0}\frac1\delta
 \lim_{n\to\infty}\frac1m\sum_y w_yD_{\eta,C}(u_y)
 =\nu[b\log b]-\nu[\bar b\log\bar b]-2C\mathcal E_\nu(\sqrt b),
 \qquad \bar b=\nu[b\mid\mathcal T].                              \tag{B}
\]
In particular $s=1$ suffices if for every such $b$ the inner limit is nonpositive along arbitrarily small fixed $\delta$. The order of limits matters.

To include overlaps, in each side-$ls$ input cube discard readings within $r+1$ of its boundary. Their fraction is $O_{r,s}(1/l)$ and the remaining blocks obey §2, giving the same fixed-spacing limit in both experiments. The full gradient identity (A) already allows overlaps, with bounded multiplicity for the log-gradient cap.

Work now on $\nu$. For each current bit let $Z$ denote the field outside its translated $W_R$, $R>r$. Earlier bits whose footprints avoid this window can be ignored **given $Z$**, by the independent coins. Let $Y'$ consist of the remaining earlier bits, at most $N_R=(2R+2r+1)^4$. Write $q=\mathbb E[b_x\mid Z]$ and $q'=\mathbb E[b_x\mid Z,Y']$. Conditional variance is bounded by mean square distance from any $Z$-measurable predictor. Use the posterior value when $Y'$ is all zero, a positive-probability outcome given $Z$. Thus
\[
 \mathbb E (q'-q)^2\le (M-a)^2 N_R\delta M,\qquad
 I(Y_x;Y'\mid Z)
 \le \frac{\delta\,\mathbb E(q'-q)^2}{a(1-\delta M)} .
\]
The second inequality bounds Bernoulli relative entropy by chi-squared divergence for parameters $\delta q',\delta q$. Therefore the entropy of this bit given earlier bits is at least $\nu h(\delta\nu[b\mid\mathcal F_R])-O_{R,b}(\delta^2)$ by adding $Z$ to the conditioning. The upper bound from the tail in §2 remains valid. Subtract $\nu h(\delta b)$, divide by $\delta$, send $\delta$ to zero at fixed $R$, then send $R$ to infinity. This proves the entropy part of (B), and the score calculation gives the rest. Testing $b=f^2+\varepsilon$ recovers (6). Reversing the volume and rare-output limits would instead take a one-bit derivative at finite volume and could retain spurious information about a common phase.

## 6. A periodic converse fails under the abstract inputs

I strengthened the [rare-component control](diffusion-limit-audit.md#6-three-controls-on-the-logical-scope) to test the **extensive** defect. This is a synthetic gauge law, with no Wilson history. On even side-$n$ four-tori use product $SU(2)$ Haar $H$ in the defining representation. For each of four parities $\sigma$ of the first two coordinates let $z_x$ be half the real trace of the $(1,2)$ plaquette and take all $N=n^4/4$ bases of that parity. Within a class their links are disjoint. Set
\[
 dQ_\sigma=\prod_{x\in\sigma}(1+\theta z_x)\,dH,\qquad
 \eta=(1-w)H+\tfrac w4\sum_\sigma Q_\sigma,\qquad
 w=e^{-\alpha N},\quad 0<\theta<1 .
\]
This stationary gauge law converges to product Haar, which satisfies tight cylinder log-Sobolev by the [unit sphere inequality, (LS)](https://arxiv.org/pdf/2211.13180v1#page=1) on $SU(2)\simeq S^3$ and tensorization. Each component score is bounded per link, so the mixture score is bounded by a constant times the posterior probability of a rare component. Its per-link $L^2(\eta)$ norm is $O(\sqrt w)$. Duhamel comparison to product heat flow on a fixed smooth cylinder therefore costs $O_{T,f}(\sqrt w)$ in $L^2(\eta)$ on $[0,T]$, since the product flow keeps the same footprint and bounded gradients and the $\eta$ flow is contractive. This gives the requisite local comparison to the limiting marginal heat flows.

Even the exponential swap bound holds. Write $r=d\eta/dH$. For sufficiently small fixed $0<q<1$ with $q\log(1+\theta)<(1+q)\alpha$, $H r^{1+q}$ is uniformly bounded by the finite-sum power inequality, using $H(dQ_\sigma/dH)^{1+q}\le(1+\theta)^{qN}$. Since $r\ge1-w$, the positive exponential moment of the swap log ratio is bounded by $(1-w)^{-2q}(H r^{1+q})^2$ under $\eta^{\otimes2}$. The negative exponential moment is at most one by Hölder. This suffices for the area bound on every proper nonempty cut. Empty and full cuts have zero log ratio.

Take $b_0=\theta H z_x^2>0$, $m_\sigma=N^{-1}\sum_{x\in\sigma}z_x$, and a smooth $[0,1]$ switch $\phi$ zero up to $b_0/3$ and one from $2b_0/3$ onwards. Put $F=1-\prod_\sigma(1-\phi(m_\sigma))$. Under Haar $F=0$ except with probability $O(e^{-cN})$, and under each $Q_\sigma$, $F=1$ with the same exception bound by independent bounded sums in its own class. On these respective good sets $\nabla F=0$. Choose $0<\alpha<c$, $2t>\alpha$ and use the strictly positive $u=\exp[-tN(1-F)]$. Each link meets a bounded number of plaquettes, so $\sup_e\|\nabla_e\log u\|_\infty=O_t(1)$ and $\Gamma u=O_t(N)$ globally. Consequently
\[
 \eta u^2=w(1+o(1)),\quad
 |\eta(u^2\log u^2)|=O_t(Ne^{-2tN}+e^{-cN})=o(w),\quad
 \mathcal E_\eta(u)=O_t(Ne^{-cN})=o(w).
\]
Thus $D_{\eta,C}(u)=\alpha N+o(N)$ for every fixed finite $C$. The limiting inequality and averaged test can hold while the periodic supremum test fails even at a finite log-gradient cap. This supports the direction chosen in the proof and distinguishes rare global tilts from output-probability averages.

## 7. Comparison, sources and physical scope

The [independent cube argument](entropy-volume-independent.md) (`2b792f8d57ca`) gets the needed lower bound by conditioning on exteriors in $\nu$ directly. Its five-way stationary gauge mixture demonstrates why forward information alone is inadequate. The [separated translation variant](entropy-defect-independent.md) (`cffc6833101d`) uses a different geometry. It may move the reference in the time-component hull, but needs the same defect for arbitrarily scattered footprints of a given cardinality. The spectral extraction gives no packing density that would control the cost of the enclosing cube. Its projection retains the second exterior label under a two-copy exchange. Here the law tested in the marginal limit is $\nu$ itself and the reverse one-field cut suffices. Neither argument warrants applying the present cube proof to moving inhomogeneous references. I also checked the distinction about constants in that variant. For product Haar on the infinite grid, the links of one direction in a finite footprint form a forest. A vertex gauge trivializes them and preserves the conditional product Haar law on other links. Conditional second moments of invariant functions are constant, so averaging the four conditional entropy estimates gives $3C_G/4$ versus the optimal unrestricted single-link constant $C_G>0$. This forecloses an unrestricted same-$C$ conclusion.

* [Aras, Lee, Pananjady and Courtade, Theorem 1, v1](https://arxiv.org/pdf/1902.08582v1#page=4) give a Euclidean information and Fisher inequality. With prior equal to reference the factor is $C/2$, consistent with (A). The finite-output identity here follows directly on the compact link product.
* [Rudolph and Weiss, Theorem 0.1](https://annals.math.princeton.edu/articles/11136) address separated partition entropy under completely positive entropy. The present dilute identity allows a nontrivial exterior tail and uses its forward information cost. [Atar and Weissman](https://arxiv.org/abs/1101.0302) relate information derivatives to estimation loss for Poisson observations. Equation (B) uses Bernoulli outputs after the volume limit and an explicit bound on the information in nearby rare outputs.
* [Wang, Corollary 1.3, v6](https://arxiv.org/pdf/1305.4460v6#page=6) uses a conservative irreducible symmetric Dirichlet form and a fixed defect, giving existence of a tight constant. [Chazottes and Redig, Theorem 3.1, v1](https://arxiv.org/pdf/2112.11326v1#page=5) separate translation-invariant laws by lower relative entropy density under Gaussian concentration. The position-dependent optimization above accommodates nonstationary conditional laws. The citations are for comparison or the indicated control, with no external files imported and no priority claim.

Only with the other [limiting diffusion hypotheses](../proofs/diffusion-limit.md#5-ordinary-and-physical-decay) and [retained band inclusion](../proofs/retained-band.md) on this same refinement does the tight inequality yield a physical edge at least $\ell_0^{-1}\min(c_1D_k,3D_k/(8X_k^2))$ in each covered character. Auxiliary heat time is distinct from Euclidean time. The buffered reflected difference $f-\tau_1 f$ at displacement $D_k$ sites weights the transfer spectrum by $(1-x)^2$, removing the stationary projection before exponential decay excludes positive energies near zero. A visible gapless sector would contradict that exclusion. A decoupled sector outside the coverage hypotheses evades it. Coexistence can obstruct the entropy test even if each phase has a physical gap. No estimate here proves the needed Wilson bound, nonempty positive spectrum or full continuum identification.

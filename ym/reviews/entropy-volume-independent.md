# Does a subvolume entropy defect disappear?

**Role and revision.** Independent GPT-6.3 Astra research reviewer, statement-first falsification and derivation. I examined the proposed implication against [phase-area](../proofs/phase-area.md) and [diffusion-limit §§1–2](../proofs/diffusion-limit.md#1-local-diffusion-comparison), checked at `0f6af6a358a5b0a937ce7230433748d4c6d4f8ca`. No proposed proof was supplied. The estimates in those notes are inputs to this review.

**Verdict.** Yes for the specified limiting field, on the **same invariant class with the same constant**. Stationarity alone would fail. The two additional inputs used below are the local approximation of the marginal diffusions and the *reverse* relative entropy bound for cutting the interior from its whole exterior. A conditional inequality given the entire tail comes first. An argument that stops at that inequality or assumes that all tail variables cost zero energy would be incomplete.

Use the compact connected simply connected simple group, faithful realization, probability Haar, bi-invariant metric and positive links of [the short-path argument](../proofs/diffusion.md#1-statement). Fix its sufficiently fine depth $k$. The mixed law $\nu$ on the infinite grid is from the matched periodic Wilson run at $\beta_{NpN}$, mesh $\ell_0/D_N$, parent limit first at each fixed period, then the period limit. All cubes below are taken **after** these limits. Write $W_R$ for links based in the radius-$R$ site cube at zero, $\Gamma f=\sum_e|\nabla_e f|^2$, and $\mathcal E_\nu(f)=\nu\Gamma f$. Suppose along just one sequence $R\to\infty$ that every smooth real gauge-invariant test in $W_R$ satisfies
\[
 \operatorname{Ent}_\nu(f^2)\le 2C\mathcal E_\nu(f)+b_R\nu f^2,
 \qquad 0<C<\infty,\qquad b_R=o(R^4).                              \tag{1}
\]
The defect is for the enclosing cube. Constants as tests force $b_R\ge0$. Subsets of $W_R$ use its full price.

## 1. Independent observations given the field

Let $\mathcal F_m$ be the completed sigma field outside $W_m$ and $\mathcal T=\bigcap_m\mathcal F_m$. For $u\ge0$ bounded put
\[
 H_{\mathcal F}(u)=\nu\Phi(u)-\nu\Phi(\nu[u\mid\mathcal F]),
 \qquad \Phi(s)=s\log s,\quad\Phi(0)=0.
\]
This is the **mean conditional entropy**. I first obtain, for every fixed invariant smooth cylinder $f$,
\[
                H_{\mathcal T}(f^2)\le 2C\mathcal E_\nu(f).          \tag{2}
\]

Take $m$ large enough for the footprint of $f$. Pack $n$ disjoint translates of $W_m$ in $W_R$ on a grid of spacing $2m+1$. For fixed $m$ one has $n\asymp_m R^4$. At the original footprint set
\[
       g_1=\sqrt\delta f,\qquad
       g_0=\sqrt{1-\delta f^2},\qquad 0<\delta(1+\|f\|_\infty^2)<1 .
\]
Given the field $X$, produce independent bits $Y_i$ with probabilities $g_{j,i}(X)^2$ for bit value $j$, where $i$ indexes translates. For each string $y$ test (1) with $G_y=\prod_i g_{y_i,i}$. The sign of $g_1$ causes no regularity problem. Sum over all strings. With natural logarithms,
\[
 \begin{aligned}
 I(X;Y)&=\sum_y\operatorname{Ent}_\nu(G_y^2)\\
 &\le 2Cn\big(\mathcal E_\nu(g_1)+\mathcal E_\nu(g_0)\big)+b_R
 =2Cn\delta\,\nu\frac{\Gamma f}{1-\delta f^2}+b_R .
 \end{aligned}                                                     \tag{3}
\]
The first equality expands the joint likelihood. Disjoint supports and $\sum_j g_j^2=1$ give the energy identity pointwise after summing, followed by stationarity. In particular $\sum_y\nu G_y^2=1$ pays the *entire* defect once.

Let $x_i$ be the center of the $i$th translate. The preceding bits are generated from the exterior of $W_m+x_i$ and independent randomization. Thus $H(Y_i\mid Y_{<i})\ge H(Y_i\mid X_{(W_m+x_i)^c})$, where $H$ denotes Shannon entropy. Given $X$, the preceding bits give no further information. Subtract $H(Y_i\mid X)$ and sum by the chain rule to get
\[
 I(X;Y)\ \ge\ n\sum_{j=0}^1 H_{\mathcal F_m}(g_j^2)
       \ \ge\ n\delta H_{\mathcal F_m}(f^2).                       \tag{4}
\]
There is no assumption that the translated fields are independent or even approximately independent under a tilt.

Divide by $n\delta$. First let $R$ increase along the given sequence at **fixed** $m,\delta$, then $\delta\downarrow0$, then $m\to\infty$. Reverse martingale convergence and boundedness give (2). No dependence of the spacing on the volume is needed. This part uses only packing and stationarity. If the full tail were already trivial the proof would end here.

## 2. Why full-tail indicators admit zero-energy approximations

In general the coordinatewise vanishing of weak derivatives does not by itself place a function in the form closure of smooth cylinders. Here is a direct check using marginal diffusions. No irreducibility, ergodic decomposition or equality of minimal and maximal forms is needed.

For a fixed smooth local $a$ write $u_j(t)=Q^t_{\nu,W_j}a$, using the marginal generator $L_j$ of [diffusion-limit](../proofs/diffusion-limit.md#1-local-diffusion-comparison), and work on $0\le t\le1$. For $j\ge r$ large,
\[
  \sup_t\|u_j(t)-u_r(t)\|_{L^2(\nu)}\le A_a e^{-c r}.              \tag{5}
\]
Indeed compare each to the same torus evolution by (3) there, then take its limit for these two fixed windows. Absorb the polynomial and the square root into the rate. This is uniform for all pairs $j\ge r$ and gives the strong limit $P_t a$ of §2 there. The marginal scores $s_{e,j}=\nabla_e\log p_{\nu,W_j}$ are bounded by one $K_k$ per link by averaging the finite-torus scores and passing to fixed marginals. In a fixed invariant frame they form a martingale as $j$ increases past $e$, by differentiating out the extra coordinates. Hence they converge in $L^2$ to bounded $s_e$.

**Gradient estimates away from the support.** Set $w=u_j-u_r$. On $W_j$ it starts at zero and satisfies
\[
  \partial_t w=L_j w+
           \sum_{e\in W_r}(s_{e,j}-s_{e,r})\cdot\nabla_e u_r .
\]
The second term has space-time $L^2$ norm at most $2K_k |W_r|^{1/2}\|a\|_2/\sqrt2$, by dissipation of $\|u_r\|_2^2$. Pair with $w$ and integrate in time. By (5),
\[
 \int_0^1\nu\sum_{e\in W_j\setminus W_r}|\nabla_e u_j|^2\,dt
 \le\int_0^1\mathcal E_\nu(w)\,dt\le A'_a e^{-c' r}.               \tag{6}
\]
This uses only a bound on scores, with no prescribed speed of their martingale convergence.

Fix any full-tail indicator $h$. For each $j$ it has a version depending only on the exterior of $W_j$. Integration by parts then yields
\[
 \nu[h(u_j(1)-a)]
 =\int_0^1\nu\left[h\sum_{e\in W_j}
               (s_{e,j}-s_e)\cdot\nabla_e u_j\right]dt .          \tag{7}
\]
For detail first take a smooth exterior cylinder in place of $h$ and integrate in a still larger marginal containing both supports. Its link derivative in $W_j$ vanishes. Increase that larger marginal to get $s_e$, then approximate $h$ in $L^2$ by such exterior cylinders for this fixed $j$. A finite inner set on the right of (7) contributes $o_j(1)$ by score convergence and the total integrated energy bound. Each outer shell $W_{r+1}\setminus W_r$ costs at most $2K_k |W_{r+1}\setminus W_r|^{1/2}(A'_a e^{-c'r})^{1/2}$ by (6). This bound is summable uniformly in $j$. Thus $\nu[hP_1 a]=\nu[ha]$ for every smooth cylinder, and self-adjointness gives $P_1h=h$.

Choose smooth invariant $a_l\in[0,1]$ converging to $h$ in $L^2$. Indeed every finite vertex gauge transformation fixes $h$ modulo null sets by its exterior versions. Gauge averaging a cylinder approximation over the incident vertices therefore preserves the approximation bound, and compact smooth positive convolution can be used before averaging. For each $l$ take $j_l$ large enough that
\[
 h_l=Q^1_{\nu,W_{j_l}}a_l,\qquad
             \|h_l-P_1 a_l\|_2\le 1/l .
\]
These are smooth invariant cylinders in $[0,1]$ by gauge equivariance of the marginal generator and Markov contraction. Then $h_l\to h$ in $L^2$ and
\[
     \mathcal E_\nu(h_l)
       \le \tfrac12(\|a_l\|_2^2-\|h_l\|_2^2)\longrightarrow0.        \tag{8}
\]
The inequality integrates dissipation for one unit of auxiliary time, using decrease of energy under each symmetric marginal heat flow. This is the required approximation.

## 3. Localizing (2) and removing the tail

Apply (2) to $h_l f$. The left side converges to $H_{\mathcal T}(hf^2)$ by boundedness and $L^1$ convergence, including after conditional expectation. The gradient terms involving $\nabla h_l$ vanish by (8) and Cauchy–Schwarz. Since $h$ is a tail indicator, this gives
\[
 \nu\!\left[h\{\Phi(f^2)-\Phi(\nu[f^2\mid\mathcal T])\}\right]
                    \le 2C\nu[h\Gamma f].
\]
Consequently for a.e. tail value $z$ the conditional law $\beta_z$ satisfies ordinary invariant cylinder log-Sobolev with constant $C$. One can code the tail by countably many events modulo null sets by separability, disintegrate on the compact metric configuration space, and take a common conull set using countably many $C^1$-dense smooth invariant tests on each finite window. Continuity of $\Phi$ at zero handles vanishing norms. No stationarity of individual $\beta_z$ follows or is needed.

Now take a cube $A=W_R$ and let $\rho$ be the tail distribution. The reverse direction of [phase-area (10)](../proofs/phase-area.md#5-the-full-exterior) with both copies distributed as $\nu$, projected to the first field and weakened to relative entropy, gives
\[
  \int D(\nu_A\Vert\beta_{z,A})\,d\rho(z)
   \le D(\nu_A\otimes\nu_{A^c}\Vert\nu)
   \le K'_k|\partial A|.                                         \tag{9}
\]
Project to $(X_A,z)$ using versions of the countably many tail events measurable on $A^c$. Under the product law these have distribution $\rho$ independently of $X_A$. This proves the first inequality by data processing and disintegration. Ordinary mutual information has the opposite direction here. In particular there is no assertion that $\beta_z$ is in the hull of time components or that any exceptional exterior has a uniform comparison.

For a smooth invariant cylinder $a$ use all translates $a_x$ fitting in $A$, indexed by $Q_R$. For $F=\sum_x w_x a_x$, $\|\Gamma F\|_\infty\le L_a\sum_x w_x^2$ by bounded overlap. Apply conditional log-Sobolev to $e^{tF/2}$ and integrate the derivative of $t^{-1}\log\beta_z e^{tF}$ from $0$ to $1$. The centered log moment is at most $C L_a\sum_x w_x^2/2$. By the entropy variational bound against $\nu_A$ and optimization in the **signed position-dependent** weights,
\[
 \sum_{x\in Q_R}|\nu a_x-\beta_z a_x|^2
          \le 2C L_a D(\nu_A\Vert\beta_{z,A}).
\]
Integrating and using (9) yields
\[
 |Q_R|\,\operatorname{Var}_\nu(\nu[a\mid\mathcal T])
           \le 2C L_a K'_k|\partial W_R| .
\]
The left uses invariance of the tail as a sigma field under all translations and stationarity of $\nu$. Here the vanishing surface-to-volume ratio matters, since $|Q_R|\asymp R^4$ and $|\partial W_R|=O(R^3)$. In fact $o(R^4)$ in (9) along any unbounded sequence suffices. No separate ergodic theorem or assumption of spatial homogeneity on the fibers enters.

Every smooth cylinder has the same conditional expectation on the tail as its finite vertex gauge average. Thus density proves triviality of the **full** tail. Invariants of translation by $D_k$ time sites are included by approximating them by arbitrarily remote time translates of cylinders. Returning to (2) gives the ordinary inequality with exactly $C$.

**Quantitative converse.** If the ordinary inequality fails, (2) must fail for some fixed $f$ by §§2–3. Choose $m$ large and $\delta$ small so the bracket below is strictly positive. Equations (3)–(4) force every admissible defect to satisfy
\[
 b_R\ge n\delta\left[H_{\mathcal F_m}(f^2)
                  -2C\nu\frac{\Gamma f}{1-\delta f^2}\right].
\]
Thus either the optimal nonnegative defects vanish on every cube, or their ratio to volume has strictly positive lower limit. In fact it suffices to test (1) on the products $G_y$ used in §1 for all fixed choices of the local data and arbitrarily large packing cubes.

## 4. Falsification checks, prior work and scope

* **Stationarity alone fails even for gauge fields.** Mix five laws with equal weights. One is product Haar. For each of four parity choices $(x_1,x_2)\bmod 2$, take independent blocks on the disjoint $1,2$ plaquettes with that base parity, all $x_3,x_4$. Give their four links joint density $1+\epsilon a(U_p)$ against Haar, where $a$ is a smooth real nonconstant Haar-centered class function and $0<\epsilon\|a\|_\infty<1$. All unused links are independent Haar. The mixture is gauge invariant and stationary. Each law has one finite log-Sobolev constant by compact connected block log-Sobolev and tensorization. Splitting entropy over the five labels costs at most $(\log5)\nu f^2$, since each component mean of $f^2$ is at most five times the mixed mean. Yet an average of $a(U_p)$ over all $1,2$ plaquettes in a large cube has energy $O(R^{-4})$ and variance bounded below by the variance between component means. Those means tend to $0$ and $\epsilon\int a^2\,d\mathrm{Haar}/4$, since every proper block marginal is Haar. Even Poincaré fails. The exterior identifies the Haar component by these averages along dyadic cubes, using bounded-range dependence within each component. The reverse cost in (9) is extensive already on this label. Indeed $D(\nu_A\Vert\mathrm{Haar}_A)$ is at least the averaged component divergences minus $\log5$, and each tilted law pays a positive divergence per complete block.
* **Why other shortcuts fail.** A product of distant tilts alone may bias the law of every other block. Pairwise mixing of fixed observables would not justify multiplying a growing number of likelihoods. Direct Herbst integration of (1) incurs $b_R/t^2$ at zero. Discarding the full tail in (4) could miss information varying with position even if one time translation were ergodic. For a massless sector visible to the retained band the conditional spectral conclusion would exclude weight accumulating at positive energies tending to zero. An extra decoupled sector outside the covered word space evades that conclusion.
* **Comparison.** [Aras, Lee, Pananjady and Courtade, Theorem 1, v1](https://arxiv.org/pdf/1902.08582v1#page=4) give the mutual information versus Fisher information inequality for logarithmic Sobolev reference measures on Euclidean space. Equation (3) is the finite-output calculation with the prior equal to the reference and the defect retained. The exterior lower bound, the dilute binary observations and the order of limits in (4) supply the converse needed here. [Wang, Corollary 1.3, v6](https://arxiv.org/pdf/1305.4460v6#page=6) concerns a fixed defect and irreducibility, as in the [older finite-defect argument](phase-area-independent.md#4-a-finite-entropy-defect-suffices). Its conclusion is existence of a finite constant. [Chazottes and Redig, Theorem 3.1, v1](https://arxiv.org/pdf/2112.11326v1#page=5) compare translation-invariant laws under Gaussian concentration. Section 3 instead uses the signed-weight method of phase-area with the reverse comparison averaged over possibly inhomogeneous full-tail laws. Section 2 uses only marginal diffusions, in contrast to the [frozen-exterior form proof](diffusion-ergodic.md#4-the-form-domain-objection). References are for comparison only. No external text or code incorporated, priority claim or kernel replay.
* **Physical scope.** With the remaining hypotheses of [diffusion-limit §§3–5](../proofs/diffusion-limit.md#5-ordinary-and-physical-decay) and [retained-band](../proofs/retained-band.md), this supplies the invariant inequality used for exponential clustering and hence the lower bound $\ell_0^{-1}\min\{c_1D_k,3D_k/(8X_k^2)\}$ in every covered character. The reflected time-difference test removes the stationary projection. Auxiliary diffusion time is unrelated to physical time. There is no same-constant assertion for arbitrary non-invariant tests. Neither (1) on the actual Wilson trajectory nor the remaining construction and identification obligations are proved here.

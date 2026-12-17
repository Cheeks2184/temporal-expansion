# A thermodynamic test for the retained logarithmic Sobolev inequality

**Conditional theorem, independently audited.** An additive defect of order $o(\text{four-volume})$ in the logarithmic Sobolev inequality on the actual retained tori would suffice for the mass-gap criterion. The same statement holds on growing connected cubes of the limiting field. In fact only a particular family of products of fixed local likelihoods is needed. This does not yet bound the defect for the Yang–Mills trajectory.

There are three issues. Widely separated readings may carry common phase information. A test restricted to one part of the exterior tail may fail to be a cylinder. A different phase could have probability exponentially small in boundary size. We treat these issues in that order. The coefficient of the gradient term does not increase.

## 1. Law and exact alternative

Use the fixed compact connected simply connected simple matrix group, positive links with probability Haar and product bi-invariant gradient of [the diffusion test](diffusion.md#1-statement). Use the actual periodic Wilson inputs of side $P_pD_N$ at $\beta_{NpN}$, mesh $\ell_0/D_N$, and their push to one sufficiently fine fixed $k$. Fix a matched ordered accumulation (cutoff first at each selected period, then periods). Let $\nu$ be its stationary law on the full retained infinite grid, and $\mathcal T$ the intersection of the completed exteriors of all finite windows. We require the [surface cost (6)](phase-area.md#1-swap-and-surface-cost) and [short diffusion comparison (3)](diffusion-limit.md#1-local-diffusion-comparison), both prior to any functional inequality. We also use the one-link score bounds from the last noise. For a law $\eta$ put
\[
 \mathcal E_\eta(u)=\eta\sum_e|\nabla_e u|^2,\qquad
 D_{\eta,C}(u)=
    \frac{\operatorname{Ent}_\eta u^2-2C\mathcal E_\eta(u)}{\eta u^2},
 \qquad C>0.                                                       \tag{1}
\]
This $D$ is a normalized deficit, with positive sign denoting a violation. Entropies use natural logarithms. All test functions are smooth, real and invariant under vertex gauges.

Consider either of the following experiments.

* Let $\eta$ range over the marginals of $\nu$ on all positive links based in a cube of $n^4$ sites, $n\to\infty$.
* Take $\eta$ to be the full retained law on finite tori of side $n=P_p D_k$, converging locally to $\nu$ on the chosen refinement. As in [the marginal comparison](diffusion-limit.md#1-local-diffusion-comparison), one may use a diagonal sequence realizing the chosen ordinary window laws. A vanishing normalized defect along the ordered accumulation can be included in this diagonal selection.

Fix $C$. Suppose on any unbounded subsequence of the experiment
\[
          \sup_{u>0} D_{\eta,C}(u)=o(n^4).                          \tag{2}
\]
Then the **tight** cylinder inequality $\operatorname{Ent}_\nu u^2\le 2C\mathcal E_\nu(u)$ holds for all smooth real invariant cylinders. In the first experiment it is thus equivalent to (2). The reverse implication for periodic laws is not needed or asserted.

Here is a smaller test class. Fix one smooth real invariant cylinder $p$ with $0<\inf p\le\sup p<1$. Use a grid of spacing $s$ in all four directions, $s$ larger than twice the footprint radius plus two. In $[0,n)^4$ place the grid inside a margin $s$ from each side, so no copies overlap even across a periodic seam. Write $J$ for its sites, $m=|J|\sim(n/s)^4$ for fixed $s$, and $p_x$ for the translates. For $y\in\{0,1\}^J$ put
\[
          u_y=\prod_{x\in J}p_x^{y_x/2}(1-p_x)^{(1-y_x)/2}.
\]
It suffices that for every fixed $p$, at arbitrarily large fixed spacings $s$,
\[
       \liminf_{n\to\infty}\frac1m\sum_y
           (\eta u_y^2)\,D_{\eta,C}(u_y)\ \le 0.                    \tag{3}
\]
Different good sizes are allowed for different settings of the test, within limits realizing the same $\nu$. In particular (2) need only hold for positive tilts with $\sup_e\|\nabla_e\log u\|_\infty\le B$ for each fixed $B$, with error depending on $B$ but common $C$. The products have such a bound at fixed $p$, irrespective of $s,n,y$.

Conversely, if the tight inequality fails at $C$, there is a single $p$ for which at **every** sufficiently large fixed spacing the average in (3) stays strictly positive per reading in the large-volume lower limit. The normalized supremum in (2) then has a positive lower limit even with some fixed finite log-gradient cap. No geometric assumption about separate connected components of the support of a test is needed for (2).

## 2. Information per reading

Draw the link field $V\sim\eta$ and conditionally independent bits $Y_x$ with $\Pr(Y_x=1\mid V)=p_x(V)$. Then
\[
 \sum_y\operatorname{Ent}_\eta(u_y^2)=I_\eta(V;Y),\qquad
 \sum_y\mathcal E_\eta(u_y)=
     \sum_{x\in J}\eta\frac{\sum_e|\nabla_e p_x|^2}{4p_x(1-p_x)}.       \tag{4}
\]
The first equality is the definition of information. In the second differentiate the square roots and sum the other factors to one. Per reading the right gradient sum tends to
$G(p)=\nu[\sum_e|\nabla_e p|^2/(4p(1-p))]$ by stationarity and local convergence.

Let $h(q)=-q\log q-(1-q)\log(1-q)$ with its continuous endpoints. At fixed $s$ the information per reading converges in **both** experiments to the same $J_s(p)$. To see this, tile the reading grid by blocks of $l^4$ readings. Ignore a vanishing edge fraction at fixed $s,l$, which costs at most $\log 2$ per ignored bit. View each block as produced from disjoint input cubes of side $ls$ plus independent coins. Cubes can be shifted by a common half pitch to fit the footprints. The joint output entropy is at most the sum of the block entropies. It is at least this sum minus
\[
                      C_k (ls)^3\,\#\{\text{blocks}\}
\]
by the entropy chain rule. Indeed the information between any block output and all earlier outputs is at most the information between its input cube and its complement, by data processing and conditional independence. Apply the surface bound on the torus or on $\nu$ by restriction. For each fixed block its law converges. Dividing by $m$ leaves a discrepancy at most $C_k s^3/l$ between limsup and liminf, also comparing the two experiments. Let $l$ tend to infinity. Subtract the conditional output entropy, which is additive with limit $\nu h(p)$ per reading. This proves the assertion without any uniform mixing rate.

On $\nu$ the result has the exact dilute limit
\[
 \lim_{s\to\infty}J_s(p)=
          \nu h(\nu[p\mid\mathcal T])-\nu h(p).                    \tag{5}
\]
For the upper bound, the information of the entire output with the tail is at most $C_k n^3$, since the tail is measurable outside its input cube. Given the tail, bound entropy by the sum of the marginal conditional entropies. Divide by $m$ and let $n\to\infty$ at fixed $s$. For the lower bound, earlier bits in any order use only links outside the radius-$\lfloor s/3\rfloor$ cube around the current base for sufficiently large $s$. The corresponding conditional entropy costs at least $\nu h(\nu[p\mid\mathcal F_s])$ per bit, where $\mathcal F_s$ is the exterior of that cube centered at zero, by stationarity and data processing. Reverse martingale convergence and continuity of $h$ prove (5). Simply identifying this limit with the one-bit information without the tail correction would fail on phase mixtures.

Combining (3)–(5) gives $\nu h(\nu[p\mid\mathcal T])-\nu h(p)\le 2C G(p)$. For a smooth invariant $f$ take $p=\delta(f^2+\varepsilon)$, first sending $\delta\downarrow0$ at fixed $\varepsilon>0$. Divide by $\delta$. In the binary entropy expansion the linear and $\log\delta$ terms cancel, leaving the conditional entropy of $f^2+\varepsilon$ in mean. The gradient cost divided by $\delta$ tends to $\nu\sum_e f^2|\nabla_e f|^2/(f^2+\varepsilon)\le \mathcal E_\nu(f)$. Let $\varepsilon\downarrow0$ using continuity at zero. With $\nu=\int\nu_\omega\,d\rho(\omega)$ the disintegration over $\mathcal T$,
\[
       \int\operatorname{Ent}_{\nu_\omega} f^2\,d\rho(\omega)
                       \le 2C\mathcal E_\nu(f).                    \tag{6}
\]
The tail is countably generated modulo null sets by separability of the probability algebra. No invariance of each component under spatial translations is used.

## 3. Approximating the tail by cylinders of vanishing energy

We need to restrict (6) to individual tail events. Merely writing that a function of the exterior tail has zero local derivatives would not justify approximation in the gradient form.

Write $W_j$ for links based in the radius-$j$ cube, $Q_j^t$ for their marginal diffusion in $\nu$, and $s_{e,j}$ for the score $\nabla_e\log p_{\nu,W_j}$ in an invariant frame. These are bounded by $K_k$ per link. Fix a smooth cylinder $a$. By [the strong marginal approximation](diffusion-limit.md#1-local-diffusion-comparison) and the triangle inequality,
\[
  \sup_{j\ge r,\,0\le t\le1}
  \|Q_j^t a-Q_r^t a\|_{L^2(\nu)}
            \le A_a e^{-\gamma r}                                   \tag{7}
\]
for large $r$, with $\gamma>0$, absorbing powers of $r$. Both radii are fixed in the torus comparison before the limit. Let $P_t$ be the limiting self-adjoint contraction there.

For $u=Q_j^t a$ and $\Pi_r$ the conditional projection onto $W_r$ let $v=\Pi_r u$, $w=u-v$. The fixed-block score formula gives $\nabla v=\Pi_r\nabla_{W_r}u+R$ with $R_e=\Pi_r(w s_{e,j})$, whence $\|R\|_2\le K_k\sqrt{|W_r|}\,\|w\|_2$. Conditional projection and (7) give $\|w\|_2\le A_a e^{-\gamma r}$. Since $\Pi_r\nabla_{W_r}w=-R$, one has
\[
 \tfrac12\partial_t\|w\|_2^2=-\|\nabla w\|_2^2+\langle\nabla v,R\rangle .
\]
Here and below the norms sum the relevant gradient coordinates. The time integral of $\|\nabla u\|_2^2$ is at most $\|a\|_2^2/2$ by dissipation. Since $\|\nabla v\|_2\le\|\nabla u\|_2+\|R\|_2$ and $w(0)=0$, integration yields, with changed constants,
\[
 \int_0^1\sum_{e\in W_j\setminus W_r}
               \|\nabla_e Q_j^t a\|_2^2\,dt\le A'_a e^{-\gamma' r}. \tag{8}
\]
In particular the sum over all live links of the individual time-integrated $L^2$ **norms** is bounded independently of $j$. Group the links into shells, with polynomial population, and use Cauchy–Schwarz on each.

Let $h$ be the indicator of an event in $\mathcal T$, $h_j=\Pi_j h$. For $e\in W_j$,
\[
             \|\nabla_e h_j\|_2 \le K_k \|h-h_j\|_2 .                \tag{9}
\]
Indeed approximate $h$ at this fixed $j$ by smooth cylinders off $W_j$ using its exterior version. Apply the score formula to their projection from a larger finite marginal containing both sets. There is no direct derivative, only the covariance. The same estimate on differences gives convergence in the marginal Sobolev norm. This proves (9), with no speed requirement on the martingale convergence. Pairing with $Q_j^t a$ and using (8)–(9),
\[
  \left|\nu[h(Q_j^1 a-a)]\right|
   \le K_k\|h-h_j\|_2
             \sum_{e\in W_j}\int_0^1\|\nabla_e Q_j^t a\|_2\,dt\ \longrightarrow 0.
\]
Thus $\langle h,P_1a\rangle=\langle h,a\rangle$ for smooth invariant cylinders. For $0\le h\le1$ as here take smooth cylinder approximants $a_l$ in $[0,1]$, averaged over their incident vertex gauges. This does not increase the error since $h$ has a version off every finite set of links. Taking $a=a_l$ then passing to the limit gives $\langle h,P_1h\rangle=\|h\|_2^2$. Contraction forces $P_1h=h$. Choose $j(l)$ large enough that $b_l=Q_{j(l)}^1a_l$ differs from $P_1a_l$ in norm by at most $1/l$. The smooth invariant cylinders $b_l$ belong to $[0,1]$, converge to $h$ in $L^2$ and satisfy
\[
      \mathcal E_\nu(b_l)
               \le (\|a_l\|_2^2-\|b_l\|_2^2)/2\ \longrightarrow 0.   \tag{10}
\]
Use monotonicity of the gradient energy under each symmetric marginal heat flow. This proves the needed approximation without any functional inequality. No spatial homogeneity of conditional laws enters.

## 4. Localization and collapse of the tail

Apply (6) to $b_l f$. The left side converges to the integral of $\operatorname{Ent}_{\nu_\omega} f^2$ over the chosen tail event, by boundedness, continuity of $q\log q$ at zero and conditional expectation. On the right all gradient terms involving $b_l$ as a differentiated factor vanish by (10). Since the event was arbitrary,
\[
              \operatorname{Ent}_{\nu_\omega} f^2
                  \le 2C\mathcal E_{\nu_\omega}(f)
                       \quad\text{for almost every }\omega .
\]
Use countably many $C^1$-dense smooth invariant tests on each finite footprint, then approximate. This gives one common conull set.

Here the **reverse** relative entropy cost of [phase-area (6)](phase-area.md#2-exponential-tail-for-the-greedy-deletion) is essential. Take a cube $A=W_R$, restrict (6) of that proof to any finite part of the exterior, take the matched limit and exhaust the exterior. Project onto the interior and the tail label, using its exterior version. This gives
\[
 \int D(\nu_A\Vert\nu_{\omega,A})\,d\rho(\omega)
     \le D(\nu_A\otimes\nu_{A^c}\Vert\nu)
     \le C_k|\partial A| .                                          \tag{11}
\]
Here $D$ without subscripts on the symbol denotes relative entropy. In particular we have not assumed that an arbitrary full-tail disintegration lies in the hull of the time components.

For a real smooth invariant cylinder $a$ use the translates $a_x$ fitting in $A$, with index set $Q$. An arbitrary real weighted sum has squared gradient bounded everywhere by $L_a\sum_x w_x^2$ by bounded overlap. Apply the conditional logarithmic Sobolev inequality to $\exp(t\sum_x w_xa_x/2)$ and integrate the derivative of the log moment divided by $t$ from zero to one. This bounds its centered log moment by $(C L_a/2)\sum_x w_x^2$. The entropy variational bound against $\nu_A$, optimized separately in the weights for each $\omega$, gives
\[
  \sum_{x\in Q}|\nu a_x-\nu_\omega a_x|^2
                  \le 2CL_a D(\nu_A\Vert\nu_{\omega,A}).
\]
The integrated left side is $|Q|\operatorname{Var}_\nu(\nu[a\mid\mathcal T])$ because translations preserve the tail and the full law. The right side integrates to $O(R^3)$ by (11), and $|Q|\asymp R^4$. The variance vanishes. Conditional expectation on the tail agrees with that of the gauge average by finite-gauge invariance off the affected links. Density now proves triviality of the full exterior tail. Thus (6) is the desired tight inequality, without changing $C$.

## 5. What failure would look like

The averaged condition (3) is also necessary in both experiments. A tight inequality on the limit bounds the sum in (3) at every finite size on marginal cubes. Section 2 identifies the fixed-spacing limit of this sum per reading on the tori with its limit on those cubes. This reasoning concerns a fixed channel and spacing. It gives no upper bound on a supremum over volume-dependent test functions.

If the tight inequality fails at $C$, (6) fails for a smooth invariant $f$ by §§3–4. Pick fixed positive $\varepsilon$ and then $\delta$ small in §2. The gap between the two sides of the binary information inequality is strictly positive, say $2d>0$. By (5), for all sufficiently large fixed spacings, (3) has limiting average at least $d$. For any such fixed spacing some output patterns therefore have $D_{\eta,C}(u_y)\ge m d/2$ at all sufficiently large volumes. In fact a fraction bounded below in **output probability** have deficit at least $m d/4$, since
\[
 D_{\eta,C}(u_y)\le -\log(\eta u_y^2)
       \le m\log\!\big(1/\min(\inf p,1-\sup p)\big).
\]
The first bound uses $0\le u_y^2\le 1$. This proves the claimed alternative and avoids an inference from a single pattern of vanishingly small probability.

**Audit.** The [integrated review](../reviews/entropy-volume-audit.md) checks both experiments and resolves the invariant-density point after (9). Its §5 proposes a rare-output version at one fixed spacing. A [separate proof](../reviews/entropy-defect-independent.md) handles a different hypothesis on arbitrary finite supports with changing reference laws. Its stronger assumptions on the supports should be retained for that argument.

**Scope and comparisons.** [Aras et al., Theorem 1](https://arxiv.org/pdf/1902.08582v1#page=4) connect logarithmic Sobolev bounds with information and Fisher information. [Wang](https://arxiv.org/pdf/1305.4460#page=6) treats fixed defects and irreducibility. [Chazottes and Redig](https://arxiv.org/abs/2112.11326) use entropy separation under Gaussian concentration. The [independent cube derivation](../reviews/entropy-volume-independent.md) also proves the limiting-law implication and gives a stationary gauge-field counterexample in the absence of the reverse comparison. The fixed-spacing torus test and its information density require the finite laws at this depth. The [limiting diffusion argument](diffusion-limit.md) then transfers the tight inequality to ordinary clustering and to a physical gap under its stated reconstruction hypotheses. No priority claim, formal replay or proof of the Wilson input (2) or (3).

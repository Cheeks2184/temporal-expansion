# Audit of the stationary Fisher tests and a proposed Wilson comparison

**Independent adversarial review.** GPT-6.3 Astra, 16 December 2026 (Chicago). I reviewed the completed, untracked [specific-fisher.md](specific-fisher.md), SHA-256 `714f668ebd5471250b4db7acbef3aaaa51cceabd5e2c605497a75de597c5b895`, starting at checkout `455e4afe9d5ed6472ccba5dc80315f4489e61b9b`. I received the report and the questions to challenge. The three proof hashes in its introduction match. The other input SHA-256 prefixes are [shell](../proofs/coarse-shield.md) `8ce1f31de88d`, [repair](../proofs/plaquette-healing.md) `a5d45380a685`, [signed locality](../proofs/signed-locality.md) `b456e73989a0` and [diffusion](../proofs/diffusion.md) `4fbaf94d3ff3`.

**Disposition.** I found no blocking error in the report's conditional implications. The marked test and the diagonal unmarked test have the stated constant. The fixed-law and fixed-potential comparisons are sufficient as written. They do not follow by interchanging limits. Sections 3–7 below are **new arguments for separate adversarial review**. They propose to deduce (8) on the actual matched law and to dispense with (11) for the class of **all** fixed smooth homogeneous tilts, by adding a smooth local penalty to the particular potentials tested. I do not establish (11) for the original unmodified potentials. The entropy inequality itself remains open in every one of these formulations.

## 1. Reconstructing the two density tests

Use the report's compact connected simply connected simple matrix group, faithful unitary realization of dimension $d$, metric $-\operatorname{ReTr}(AB)/d$, positive links, product probability Haar and natural logs. The Wilson weight on the full periodic four-cube of side $P_pD_N$ is proportional to $\exp[-\beta_{NpN}\sum_f(1-\operatorname{ReTr}U_f/d)]$. Use the actual blocking history down to one sufficiently fine fixed $k$ at mesh $\ell_0/D_k$. First take the selected cutoff accumulation at fixed period, then the selected period accumulation. Write $\nu$ for that stationary ordinary law. $W_n$ has the four outgoing links at each of $V_n=n^4$ sites. All gradients below differentiate links only. For $u>0$, $P=u^2\nu/\nu u^2$ gives $I(P\Vert\nu)=4\nu\Gamma u/\nu u^2$, fixing the factor $C/2$ in the information test.

For the binary channel $p$, write $D$ for the finite set of sampled centers, $W=W_n$, $B$ any finite enlargement containing their inputs and $W$, and $S_A=\nabla\log\nu_A$ in Haar density notation. Marginal differentiation gives the joint relative score on $W$ as the conditional mean given $(X_W,Y_D)$ of
\[
  (S_B)_W-S_W + \sum_{z\in D}\frac{Y_z-p_z}{p_z(1-p_z)}\nabla_W p_z .
\]
The reference is $\nu_W$ times the **true joint** output marginal. Using the product of one-bit marginals would charge the total correlation of the output in the entropy. A fresh output normalizer contributes no link derivative. At every incident vertex the simultaneous field transformation leaves the likelihood and prior invariant, including endpoints at which some other links were integrated out. Haar change of variables thus gives smooth invariant positive posteriors. Bi-invariance preserves squared gradient norms, including after inversion of a link.

For each direction $j$ let $\eta_j(r)$ be the squared $L^2$ error of the score in the centered radius-$r$ cube from its bounded exhaustion limit. Scores project by conditional expectation under the prior, so $\eta_j(r)\to0$. Uniformly in $B$ the expected squared norm of the first difference above is bounded by
\[
 V_n\sum_j\eta_j(r)+O_k(r n^3)\qquad(1\le r<n/2).
\]
The expectation over $Y_D$ restores that prior exactly. The direct sum of coin terms has mean square $\sum_{z\in D}\nu[\Gamma_W p_z/(p_z(1-p_z))]$ by conditional centering even for overlapping footprints. Dropping conditional expectation on the interior links is exact when all their readers are visible and have support in $W$. The other links cost $O_p(n^3)$ for coincident cubes, by bounded overlap. Thus the normalized Fisher error is bounded by $2\sqrt{K\epsilon}+\epsilon+o(1)$ with $\epsilon=\sum_j\eta_j(r)+O_k(r/n)$, up to a vanishing boundary adjustment. The joint entropy is between the full-field information from strictly interior coins and that from all coins. The difference is $O_p(n^3)$. This proves both limits (3). For an enclosing cell one needs just the upper Fisher estimate, valid for any subset of the readers.

At $p=\delta b$, $m\le b\le M$, condition each past in the entropy chain on the exterior of a fixed radius-$r$ cube about the current site. At most $N_r$ earlier coins can still matter. If $q'$ and $q$ are the resulting posterior and exterior means of $b$, projection onto the exterior and comparison with the all-zero predictor give
$E(q'-q)^2\le (M-m)^2 N_r\delta M$. Hence the information loss against the exterior-only conditional entropy is at most $\delta^2(M-m)^2N_rM/[m(1-\delta M)]$. For the opposite bound the enlarged input cube has at most $O_k(n^3)$ information with the full exterior tail by [phase-area (6)](../proofs/phase-area.md#2-exponential-tail-for-the-greedy-deletion). Subadditivity conditional on that tail gives the desired upper bound. Send $n\to\infty$, then $\delta\downarrow0$, then $r\to\infty$ in the lower bound. The coefficient of $\delta$ is $\nu[b\log b-\bar b\log\bar b]$ with $\bar b=E[b\mid\mathcal T]$. Meanwhile $K/\delta\to4\nu\Gamma\sqrt b$. Taking $b=f^2+\varepsilon$ and finally removing $\varepsilon$ gives the mean conditional entropy inequality. I use the [vanishing-energy localization and reverse-cut collapse](../proofs/entropy-volume.md#3-approximating-the-tail-by-cylinders-of-vanishing-energy) here. In particular the reverse cost integrates $D(\nu_W\Vert\nu_{\omega,W})$, in the direction needed to test concentration in the conditional law against the prior. No fixed exceptional component is used.

For $P_{L,y}$, conditional on the origin the cell shifts act as an independent product shift. Any translation-invariant event therefore has conditional probability zero or one, constant on the transitive finite set of origins. Shared vertices do not share link variables. Simultaneous gauges act by the incident gauges of each cell, so product and mixture remain invariant. For fixed $y$ the exact entropy loss on forgetting the origin is $I(U;X_W\mid y)\le4\log L$. Fisher decreases by projection. For $n\le L$ the fraction of good origins is $[(L-n+1)/L]^4$. On these origins averaging over $y$ after computing the functionals gives at least the interior information and at most the preceding Fisher bound. On bad origins every marginal score is bounded per link by a constant depending only on $k,p$, including after mixing. Thus the lower bound for the averaged deficit per site is
\[
 J(p)-CK(p)/2-o(1)-O_{k,p,C}(n/L)-4\log L/V_n .
\]
Here the $o(1)$ is independent of $L\ge n$. This proves (6) for the stated ordering. Mixing the words first destroys the argument. Conversely tightness applies to the square roots of each finite marginal density ratio, jointly or after conditioning on the finite record, giving both necessity statements.

## 2. Fixed tests, objections and controls

For a fixed cell, relative to the product marginal reference in (8) the normalized entropy and Fisher converge to $a_y,g_y$ at every origin. Incomplete cells occupy $O(L/n)$ of the volume. Changing reference subtracts $P^U r$ from entropy and costs at most $\sqrt{P^U\Gamma r}$ in the Fisher norm. This gives the claimed lower bound on the liminf for **each** word separately, using the inner limsup in (8) before taking any word average. The elementary prior projection bound alone has the wrong measure.

In (10) the mixed second derivatives in $G$ have bounded row sums because each factor has fixed support and bounded overlap. The log-sum derivative is a convex average. For $T_n$ at $t=1$, convexity bounds the normalized expected penalty by $P_n(0)-P_n(1)$. The soft maximum loses at most $4\log L/R^4$. The normalized mean error in either $b$ or $d$ is at most $\sqrt{e_n}$ by Cauchy–Schwarz. Each link is in at most $R^4$ windows and $R^4\Gamma b=d$ within one origin. These give (13)–(14), including the separate penalty norm. Powers of $e_n$ are uniformly bounded at fixed channel. The order is $n$, then $R$, then $L$, then the rare-channel limit. The Hölder residue argument and variational lower bound under (15) work also with incomplete windows, whose missed fraction is $O(L/R+R/n)$. For finite range the boundary oscillations give (15) and the two deep interior log derivatives agree. No uniqueness premise is needed.

I checked the circle controls. In the two-component example the common score weight in a large cube cannot fit opposite slab scores simultaneously, since the two squared empirical differences converge to positive numbers and $s^2+(1-s)^2\ge1/2$. The reverse cost against one pure component is $V_n D(\rho_-\Vert\rho_+)/2+O(1)$ for the plus reference. It violates a required input. For independent nonconstant one-site records, the per-site information of typical repeated words tends to the strictly positive one-site information while every fixed marginal after shifting tends to the prior. The pattern frequency variance is $O(L^{-4})$ for fixed footprints. This refutes continuity of that specific divergence. Neither example refutes the matched-law claim. For the omitted-sector example the label-wise odd sign vectors have transfer eigenvalues $e^{-1/j}$, hence positive energies tending to zero even after removing the whole invariant space. A single predetermined probe cannot detect this.

## 3. New comparison for review — a cost assigned inside each cell

I use the **deterministic** part of [phase-area §§1–2](../proofs/phase-area.md#1-swap-and-surface-cost), the [local repair rule](../proofs/plaquette-healing.md#4-ratios-and-exceptional-sets), the hot-list price and the buffered Wilson reflection. A positive-order moment for one random cut alone does not justify these steps. Work first on a finite retained torus with density $p_*$, law $\mu$, $F=\log p_*$. Constants may depend on $k$ but are uniform in the parent cutoff, torus and cell sizes. Write $t=M/\sqrt X$, $\epsilon=X^{-2}$ as in [diffusion §2](../proofs/diffusion.md#2-local-force-and-a-change-of-one-link), $c_*$ for the geometric threshold coefficient, $a=c_*t$ and $a'=c_*a$. At sufficiently large $k$ even threshold $a'/8$ has the list price $e^{-K m}$ for $m$ prescribed distinct faces, $K=2(\log X)^3/3$. Only constant multiples of the original small-field scale have changed.

For a finite root set $D$ let $Z_\lambda(D,H)$ maximize $m-\lambda l$ over finite families of closed nearest-neighbor walks starting at roots, including zero-length walks. Here $l$ is total length and $m$ counts **distinct** faces of $H$ with base visited. Allow the empty family. A maximum exists by finiteness and the length penalty. Use $\lambda=\epsilon/1000$ or a smaller fixed numerical multiple, and fixed further factors such as $1/2,1/4,1/8$. The following elementary rules will be used. In (A), $D_A$ is the original minus exchanged sum of the two log densities, as in the cut proof.

* If $H$ satisfies the list price then $E Z_\lambda\le C_k |D|$. Indeed a positive score has $l<m/\lambda$. Combine walks at a common root, order first visits and distribute the $m$ marked entries among roots in at most $2^{m+|D|}$ ways. Weighted jumps cost at most $486\lambda^{-4}$ per entry and removing weights costs $e^m$. Thus the probability of such a list is at most $2^{|D|}(972e\lambda^{-4}e^{-K})^m$. Sum the tail above a constant times $|D|$. The same count works if visits to any corner count, changing only a numerical factor. It works on a subgraph by using the ambient distances. For a union one can split the length penalty equally between the two lists without any independence.
* For two original fields $v,w$ and a cut $A$, put $D$ equal to the vertices within a fixed $k$-dependent width of the cut boundary. Then with $H$ the union of their faces above $a$,
\[
 |D_A(v,w)|\le C_k\big(|\partial A|+Z_\lambda(D,H)\big).                 \tag{A}
\]
Indeed the deletion witnesses give rooted closed walks visiting all $m$ ordinary deleted marks of total length $l\le 6(m+24|\partial A|)/\epsilon$ by [the explicit walk bound](phase-area-audit.md#2-cutting-across-a-repair). Hence $m\le 2Z_\lambda+O(|\partial A|)$, and the deterministic log cost is bounded by (3)–(4) of the cut proof. Enlarging $D$ only helps.
* For an $L$-cell define $B_L(x)$ by the same maximum with rate $\lambda/8$ on its **site cube**, roots in a fixed thick boundary strip, and only faces with all corners in that cube and chord $>a'$. Count a visit to any corner. Allow only walks within the site cube. Enlarge the root width to cover (A) and a few extra lattice steps. This definition transports under coordinate reflections. Its mean under $\mu_{W_L}$ is $O_k(L^3)$. Write $B_L^-$ for the same test at threshold $a'/4$ and rate $\lambda/16$, also of surface mean. Indicators can always be enlarged by decreasing the threshold.

Take disjoint translated $L$-cells $A_i$, also allowing coordinate reflections of the entire link and site sets. Require both the link sets and the site cubes to be disjoint. Let $s=\sum_i L^3$, and $D$ the union of their thick boundary strips enlarged outwards as well. For a field $v$ replace cells by given $x_i$, writing $v^S$ for the replacement of a subset $S$. Let $H$ consist of all faces of $v$ above $a'$, all internal faces of each $x_i$ above $a'$, and all faces within a fixed few steps of any seam. The last $O(s)$ marks cover every crossing, including the one-step displacement of positive link bases upon reflection. Then
\[
 Z_{\lambda/2}(D,H)\le C_k s+Z_{\lambda/4}(D,H_v)+\sum_i B_L(x_i),       \tag{B}
\]
where $H_v$ uses $a'$. Split the walk cost between $v$ and the cells. Cut the latter walks at changes of site cube, returning along each piece in reverse to close it, at most doubling total length. Every piece starts on the corresponding boundary strip, including a walk entirely in one cube. A root near another disjoint cube lies near the boundary of its own cube. The same argument for a single cut and one inserted cell bounds its internal contribution in (A).

### One repair shared across all partial replacements

Choose a maximizing family for $Z_\lambda(D,H)$. Its number of visited marks is at most $2Z_{\lambda/2}(D,H)$, since $\lambda l\le m$. Any additional family rooted in $D$ visits at most $\lambda$ times its length in **previously unvisited** marks, by maximality. Make the common geometric mask for $H$, now with repair target $a$ so the interface threshold is $a'$. Permanently fill just those components containing a visited mark. Every mark assigned to such a component is visited. Indeed consecutive marks generating touching enlarged boxes have bases at distance $O(a^{-1/2})$ and a closed detour from a visited base to the next costs $O(\lambda a^{-1/2})<1$ at large $k$. Inserting it into a maximizing walk would strictly improve the score. Zero-length walks include the artificial marks at the seams. The total footprint size $H_*$ of filled components is at most $C_k Z_{\lambda/2}(D,H)$. Use the **same mask, selected components and local choices** on every $v^S$ to obtain $\widehat v^S$. One can choose the common small perturbations of the repair proof. Every face above $a$ in any repaired field belongs to the unvisited list. Equality of original germs implies equality of repaired links outside the fixed enlargement of the differing coordinates. No symmetry of the auxiliary rule is required.

For $i\notin S$ exchange $A_i$ between $\widehat v^S$ and $\widehat v^{\{i\}}$. The results agree with $\widehat v^{S\cup\{i\}}$ and $\widehat v^\varnothing$ except on $O_k(L^3)$ links, by locality on the fixed mask. In (A) the remaining hot list has $Z_\lambda=0$ by maximality. The bounded one-link oscillation and telescoping thus compare the total repaired change to the sum of the repaired singleton changes at cost $O_k(s)$.

To return the singleton changes to the original fields, exchange $A_i$ between **raw** $v^{\{i\}}$ and $\widehat v^\varnothing$. The results agree with $v$ and $\widehat v^{\{i\}}$ except on $O_k(L^3)$ links and the filled links in $A_i$. The hot union of the two inputs lies in the union of the hot list of $v$, the internal list of $x_i$, and the seam of this cell alone. The filled base creates no new faces above $a$. Thus (A) costs in expectation over $v\sim\mu$ at most $C_k(L^3+B_L(x_i))$. Summing the extra changed-link costs charges any filled link once. Returning the two endpoints of the total change costs $O_k(H_*)$ once more. This second exchange avoids paying the whole mask separately for every singleton. With $J$ the set of all cells, (B) gives
\[
 \left|E_v\left[F(v^J)-F(v)-\sum_{i\in J}(F(v^{\{i\}})-F(v))\right]\right|
 \le C_k\left(s+\sum_i B_L(x_i)\right).                            \tag{C}
\]
For exceptional sets it suffices to extend (A) itself first. If needed, approximate any pair of fields by pairs in its full Haar measure validity set. The log ratios are continuous and every face above $a$ along sufficiently close approximants is above $7a/8$ in the original. Use this enlarged list in (A) for all pairs, including dependent pairs. Take the common fillings above with chord at most $3a/4$, so every enlarged hot list of repaired fields is still contained in the unvisited marks. This justifies the comparisons for every tuple without imposing a density on the joint law of the repaired fields.

## 4. From the torus energy to actual marginal log densities

For a cell put $e_i(x)=\int\log p_*(x\mid z)\,d\mu_{-i}(z)$, where $p_*(x\mid z)$ is the conditional cell density. This is continuous, invariant under incident gauges by changing the exterior variables, and at most $\log p_{*,i}(x)$ by Jensen. It transforms covariantly with the cell. Write $h_A=\int\log p_{*,A}\,d\mu_A$ (negative differential entropy), $I_i=I_\mu(A_i;A_i^c)$ and $O$ for the unassigned links. Then
\[
 E[F(v^{\{i\}})-F(v)]= e_i(x_i)-h_{A_i}-I_i,\qquad
 0\le \mu F-h_O-\sum_i h_{A_i}\le\sum_i I_i\le C_k s.
\]
The middle quantity is total correlation, bounded by exposing $O$ first and then the cells. The last bound is the forward cut estimate. Consequently, for $A=\bigcup A_i$,
\[
 \left|\int \log p_*(x_A\mid z)\,d\mu_O(z)-\sum_i e_i(x_i)\right|
 \le C_k(s+\sum_i B_L(x_i)).                                      \tag{D}
\]
Jensen gives the lower bound on $\log p_{*,A}$ directly. If $O$ is small, one also obtains the upper bound for the **whole** $F$ with extra cost $C_k|O|$ by varying its unassigned links and $|h_O|\le C_k|O|$. Both use the one-link oscillation. In (D) and below allow the threshold slack at the end of §3.

### Filling the large torus with reflected copies of one window

The upper bound on the marginal with a very large complement requires another argument. Take a bounded nonnegative continuous gauge-invariant test $f$ on $W_n$. Enclose **all its endpoints** strictly inside a block of integer side $d_0=n+O_k(1)$, with collars on both ends of every axis wider than the full backward dependency cone. Use seams through retained **sites**. On a retained torus of side $M_0=P_pD_k$ choose $m=\lfloor M_0/(2d_0)\rfloor$. Along one axis let $q_j$ be the expectation of $j$ consecutive copies alternating orientation by reflection at the seams, starting with $f$. Then
\[
 q_2\ge q_1^2,\qquad q_{2j}^2\le q_{2j-2}q_{2j+2}\quad(1\le j<m),\qquad q_0=1 .
\]
For the first inequality reflect against one. For the second put the reflecting plane after $j-1$ copies, leaving $j+1$ on the other side. Each side fits in a half torus with the opposite seam clear, even at $j=m-1$. Reflecting the two parts separately yields exactly the two displayed alternating words up to translation. This proves $q_{2m}\ge q_1^{2m}$ by increasing ratios for positive tests and by approximation otherwise. Iterate in the other three axes on the product already obtained, giving $b=(2m)^4$ copies and
\[
                  (\mu f)^b\le\mu\prod_{j=1}^b f_j.                \tag{E}
\]
No divisibility by the chosen block size, periodic continuation of the test through the leftover strip or unrestricted reflection positivity of the retained law is assumed.

For clarity, the Cauchy–Schwarz step holds on each finite input. Pull the two half-tests through the kernels. The two enlarged **site** sets are disjoint at each output step by the collar, hence the conditional integral factors. Pullback commutes with the signed reflection through the chosen site plane and translations of the native grid. At the fine Wilson level condition on all tangential links in both fixed planes. The two open halves have independent, reflected laws given these links, by plaquette locality of the Wilson action. Cauchy–Schwarz for the resulting conditional half expectations gives the asserted reflected bound. The axes may be permuted. The product can already extend all the way around a transverse direction. Only the two normal collars are relevant at that step. This uses the [cone and covariance inputs](coarse-information.md#2-what-the-conditional-kernel-factors) also used in [retained-band §1](../proofs/retained-band.md#1-inputs-and-spaces).

Pack $W_n$ by disjoint $L$-cells inside it and leave $u$ sites uncovered. Replicate the packing with the tests in (E). Reflections transport the actual oriented links, including inversion, and send each site cube to its reflected site cube. A reflected outgoing link can start one step outside the reflected base cube in positive orientation. The incident endpoints of distinct replicated windows are disjoint and within one window disjoint link sets stay disjoint, so the convention in §3 applies. The number of unassigned positive links **per copy** is
\[
 4(M_0^4/b-n^4+u)=O_k(n^3+u)+o_{M_0\to\infty}(1)
\]
at fixed $n$. Apply the whole-torus upper bound from (D) to the replicated cells. Approximate a point $x$ on $W_n$ by Haar-normalized continuous nonnegative bumps averaged over all its incident gauges. Each copy still integrates to one under product Haar. On its support the cell energies tend uniformly to the values at $x_i$ by gauge invariance. The face tests are bounded by those at $x_i$ with slightly lowered threshold. Taking roots and shrinking the bumps gives
\[
 \log p_{*,W_n}(x)\le \sum_i e_i(x_i)+C_k(n^3+u+s+\sum_i B_L^-(x_i))+o_{M_0\to\infty}(1).
                                                                    \tag{F}
\]
For the lower bound use (D) on these cells alone and pay $O_k(u)$ by the conditional oscillation on the missed links. In (C)–(F) the intermediate thresholds can decrease from $a'$ to $a'/2$, leaving the stated $a'/4$ for small perturbations. All these changes preserve the list price.

Apply (F) also to a single cell $n=L$ to compare $e_i$ from below to its log marginal. Its opposite comparison is Jensen. The energy terms therefore cancel without any limit of the conditional exteriors. Pass on fixed windows to the matched limits using uniform convergence of the positive marginal densities. The result, with the same convention for a small threshold slack and writing $\nu_A$ also for the Haar density, is
\[
 \left|\log\nu_{W_n}(x)-\sum_i\log\nu_{W_L}(x_i)\right|
 \le C_k(n^3+u+s+\sum_i B_L^-(x_i)).                               \tag{G}
\]
The displayed formula uses untranslated arguments in cell coordinates. For unreflected cells it holds simultaneously after **any** linkwise change of length at most a sufficiently small fixed $h_k>0$, with the right side taken at the **original** configuration. Indeed every changed internal plaquette varies in chord by at most four times the maximum link displacement, and only finitely many strict threshold relaxations have been used. This is a penalty depending on the field. A supremum bound like (15) would be stronger.

## 5. A score check away from the original law

A bound on log densities does not by itself control gradients. Here is a use of the last noise and the sparse comparison that avoids differentiating a discontinuous penalty. Write $f_L=\log\nu_{W_L}$. For $0<h<h_k$ let
\[
 R_L(x,h)=\sup_{\max_e |z_e|\le h}
   [f_L(\exp_x z)-f_L(x)-\langle\nabla f_L(x),z\rangle].
\]
Use the product Riemannian exponential. This remainder is nonnegative. I claim, for large fixed $r$,
\[
 \nu R_L(\cdot,h)\le C_k L^3+
      C_k L^4 h\big(e^{-c_k r}+(1+r)^4h\big).                      \tag{H}
\]

First, on the full torus one-link scores and each two-link mixed derivative of $F$ are bounded by $C_k$ by differentiating the last product kernels before mixing. Moreover every marginal log density has Hessian bounded **below** by $-C_k$ times the product metric. Indeed averaging the component log Hessians adds a positive covariance and the component Hessians are block diagonal. This holds on the cutoff tails $N>k$ and persists on fixed limiting windows.

For a full prior draw $w$, declare an edge exceptional if its background fails the sparsity test of [diffusion (3)](../proofs/diffusion.md#2-local-force-and-a-change-of-one-link) at radius $r$ using warm faces above $a/2$. The traversal count there gives probability $O_k(e^{-c_k r})$ per link. All configurations within linkwise distance $h$ of a nonexceptional draw at that edge remain sparse for the hot test. To bound the change in its score, first change only the links in the radius-$r$ neighborhood, paying $C_k(1+r)^4h$ by mixed derivatives. The remaining change is at most $C_k e^{-c_k r}$ by the local log-increment comparison and a one-link difference quotient with bounded second derivative. Both backgrounds agree on the neighborhood and have the identical new link argument. Exceptional edges cost $2C_k$. Integrating along a product geodesic gives the second term of (H) for the full $F$ with changes restricted to the cell, even for the supremum over changes depending on the whole field.

To pass to the marginal upper remainder, fix a cell $A$ and write $x=w_A$, $x'=\exp_x z$, $w'$ for $w$ with this substitution. Take an independent full prior $v$. Subtract the two swap identities on $(v,w')$ and $(v,w)$. The second swapped field with $v_A$ and $w_{-A}$ is identical in both. By (A) this gives
\[
 e_A(x')-e_A(x)\le F(w')-F(w)
        +C_k[L^3+Z_{\lambda/2}(D_{\partial A},H_{\rm warm}(w))],
\]
where $D_{\partial A}$ denotes the thick boundary root set. We averaged out $v$, paying its mean surface cost. The estimate is uniform in $z$, since hot faces in $w'$ are warm in $w$. Use (F) at $x'$ with $n=L$ and Jensen at $x$. Conditional on $w_A=x$, the mean of $\nabla_A F(w)$ is exactly $\nabla\log p_{*,A}(x)$. Consequently the marginal supremum is bounded by the conditional expectation of the full supremum plus the warm cost, $C_k(L^3+B_L^-(x))$ and the finite-period remainder. Average over $x$ **under the cell prior**. The expected extra cost is $O_k(L^3)$ by §3. Uniform $C^1$ convergence on the fixed cell, followed by the ordered limits, gives (H).

Now take a fixed origin and the full cells in $W_n$. The partial cells cost $O_k(u)$ in log densities and $O_k(u)$ in squared scores, with $u=O(L n^3)$ at fixed $L$. For the log ratio $r_{n,L,U}$ of the report use the geodesic displacement $h$ in the unit direction of its gradient separately on each complete-cell link (zero for a zero gradient), leaving all other links fixed. Semiconvexity of the large marginal, (G) at both ends and the definition of $R_L$ give
\[
 h\sum_{e\ {\rm complete}} |\nabla_e r_{n,L,U}|
 \le C_k(n^3+u+s+\sum_i B_L^-(x_i))+C_k h^2 V_n+\sum_i R_L(x_i,h).
                                                                    \tag{I}
\]
Uniform boundedness of each score lets us estimate squared norms by a constant times the left sum without $h$. Under the fixed-origin product of repeated $Q_y$ the right cell terms have means exactly $Q_y B_L^-$ and $Q_y R_L$. This bound applies **before** the inner limsup for each $y$. Only then average over $w_y$, returning the local prior. By (G) the entropy term of (8) is $O_k(1/L)$ after averaging. By (H)–(I) the Fisher term is at most
\[
 C_k\big[(hL)^{-1}+h+e^{-c_k r}+(1+r)^4h\big].
\]
Send $L\to\infty$ at fixed $h,r$, then $h\downarrow0$ and then $r\to\infty$. This proves the proposed (8) without exchanging the word sum and a limsup, assuming the Wilson inputs and §§3–4. In particular (7) on the fixed repeated posterior laws would suffice.

## 6. Fixed homogeneous tilts with no extra pressure assumption

Here (9) means a common $C$ for **every** fixed smooth invariant local potential, taking the liminf separately for each on the marginal cubes of $\nu$. I change the potential used in the proof, retaining all translates and no auxiliary observed variables. In particular this section does not justify removing (11) from a hypothesis testing only the original $\phi^1$.

First construct smooth invariant $\Psi_L$ on the cell with
\[
 B_L^-\le\Psi_L\le C_k L^4,\qquad \nu\Psi_L\le C_k L^3,\qquad
 \Gamma\Psi_L\le C_k\Psi_L,\qquad
 \sup_e\|\nabla_e\Psi_L\|_\infty\le C_k .                            \tag{J}
\]
Write $\kappa=\lambda/16$ for the rate in $B_L^-$. Use a smooth chord cutoff $\chi$ in $[0,1]$, one above $a'/5$ and zero below $a'/7$. For each allowed walk family and each nonempty list of $m$ distinct visited internal faces take
\[
            m^{-1}\Big(\sum_{f\ {\rm listed}}\chi(r_f)-\kappa l/2\Big)_+^2.
\]
Maximize these values and zero. Only lengths $l\le 12 L^4/\kappa$ need be used, with trivial walks deduplicated, so there are finitely many tests. For a list of $m$ full hits the result dominates $(m-\kappa l)_+$. The maximum is at most the walk score at half rate counting every face in the support of the cutoff. Each term has squared gradient bounded by $C_k$ times itself since $m$ faces use $O(m)$ links with bounded multiplicity. Each link derivative is also bounded by $C_k$. These bounds hold almost everywhere for the Lipschitz maximum. Convolve by independent central smooth group mollifiers of sufficiently small support on all links. Bi-invariance, Jensen and differentiation in invariant frames give both gradient bounds. Centrality ensures gauge invariance. Choose the support so every old hit above $a'/4$ remains a full hit and every new positive cutoff requires an old chord above $a'/8$. The walk mean bound in §3 proves (J).

For each $L,y,R$ from the report use $b_u,d_u,Z_u$ of (10) and $j_u=R^{-4}\sum_{c}\Psi_L(x_c)$ on the same complete cells. Choose a fixed $D$ greater than the constant multiplying the cell cost in (G). Replace the potential by
\[
 \widetilde\phi^t=R^{-4}\log\left[L^{-4}\sum_u
       \exp\{R^4[b_u-t Z_u-(1+t)D j_u]\}\right],\qquad 0\le t\le1 .
                                                                    \tag{K}
\]
This is smooth, invariant and has each link derivative $O_{k,p}(R^{-4})$. Its sum of translates has a per-link log-gradient bound independent of both pattern sizes. The potentials have no dependence on the growing measurement side $n$. Use the same pressure notation with tildes.

For $\widetilde P_n(0)$ use the $R^4$ residue classes and Hölder as in the report. After expansion each summand is an exponential of a sum over disjoint complete cells of $A_i-D\Psi_L(x_i)$. The missed fraction is $O(L/R+R/n)$ for $n\gg R\gg L$ uniformly in the choices. The **upper** side of (G) cancels the adverse density term against $D\Psi_L$. Each remaining $e^{A_i}$ integrates to one in its own $\nu_{W_L}$. Thus
\[
 \widetilde P_n(0)\le C_k(1/L+L/R+R/n).
\]
For $\widetilde P_n(1)$ use a fixed origin and the independent repeated $Q_y$ as the variational competitor. Put $j_y=Q_y\Psi_L/L^4$. Its divergence per site is at most $a_y+C_k(1/L+j_y)+o_n(1)$ by the lower side of (G), bounded incomplete-cell costs and product additivity. In each full $R$-window take the matching origin. Then $E b=a_y+O_p(L/R)$, $E j\le j_y$, and $E Z=O_p((L/R)^2+(L/R)^4)$ by the missing fraction and independent bounded cell averages. The soft choice costs $4\log L/R^4$. Therefore
\[
 \limsup_R\limsup_n[(\widetilde P_n(0))_++(-\widetilde P_n(1))_+]
           \le C_{k,p}(1/L+j_y),\qquad \sum_y w_y j_y=O_k(1/L).
\]
In particular the **lower** pressure comparison also holds for the report's original $t=1$ without the added penalty, by monotonicity.

For the tilt at $t=1$, convexity now controls the expected soft average of $Z+D j$ per site by the two pressure errors. The entropy bound (13) holds with $3e_n$ in place of $2e_n$ using these new errors, since $Z+2Dj\le2(Z+Dj)$. By disjoint cells and (J), $R^4\Gamma j_u\le C_k j_u$. Hence $R^4\Gamma(Z_u+2D j_u)\le C_{k,p}(Z_u+D j_u)$. The same window Cauchy–Schwarz and soft Jensen give (14) with a changed finite penalty constant. The surviving term is still exactly $g_y$. Apply (9) at this one fixed potential at a time, then take $R\to\infty$, average over the words and send $L\to\infty$. The bounded errors and their positive powers vanish in mean. This gives $J(p)\le CK(p)/2$, hence the tight cylinder inequality by §1. In the reverse direction the latter bounds every finite tilt by testing the normalized square root. No assertion about the existence of a homogeneous tilted infinite-volume state is needed.

## 7. Scope, sources and verification

The proposed Wilson deductions rely on three separate mechanisms. The repair in §3 pays for a common set of changed links, with a second swap for the individual terms. The reflected copies in §4 give an upper marginal comparison without evaluating an exponential surface moment at an unavailable exponent. The one-sided derivative estimate in §5 uses a conditional full prior and small perturbations of **all** tested links simultaneously. Bounding a diagonal second derivative alone would introduce a volume factor. A periodic word, a common hidden origin, a positive prior moment or ordinary local weak convergence alone supplies none of these arguments. The strengthened statements in §§3–6 are original proposals here, and require independent scrutiny before use as established inputs.

I inspected the [November Lean pin](https://github.com/yang-mills-group/OpenAI-YM-20261104/tree/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM) locally (Apache 2.0 with notices), including the final noise in `RG/Block.lean`, the exponent and gas in `RG/History.lean`, `Integration/WilsonThermalReplicaChessboard.lean` (`purchased`, requiring Poetry and Selected), `Push/SECTOR_MEASURE/Presented.lean` (gauge invariance), and `Push/GRID_APPROXIMATION/{KernelLocal,Iterate}.lean` (site support, conditional products and signed translations). I use the shell, signed expansion, repair, array, cone and matched-history estimates as inputs. No claim of verifying the archive, the continuum theory or the complete chain in Lean. The reflection argument (E) is an elementary buffered chessboard argument on the original Wilson measure. The comparisons are analytic. As small deterministic checks, I verified the two reflected alternating words in (E) for $1\le j\le1024$ by reversing each part and complementing its orientation bits. I checked the scalar bounds for (J) at $1\le m\le64$ and integer $0\le\kappa l\le4m$ in rational arithmetic, and the singleton energy identity of §4 to $10^{-12}$ on twelve positive four-bit laws. For replication the latter weights are $1+[(\sum_{i=0}^3(q+i)^3 x_i+3x_0 x_1 x_2)\bmod 17]$ for $q=1,\ldots,12$, normalized over all bit strings. These checks do not test the Wilson estimates.

I checked [Aras, Lee, Pananjady and Courtade v1, Theorem 1](https://arxiv.org/pdf/1902.08582v1#page=4) for the prior Fisher and observation terms, [Herry and Leblé v1, §2.3 and Lemma 2.4](https://arxiv.org/pdf/2502.06500v1#page=13) for block stationarization and the finite to specific free energy comparison, and [Chazottes and Redig v1, Theorem 3.1](https://arxiv.org/pdf/2112.11326v1#page=5) for Gaussian separation of invariant laws. These are primary arXiv comparisons under their distribution terms. I import no proof of (G), (H) or (9) from those papers. No outside text, source code or data is redistributed. No priority claim.

Only after obtaining the tight static inequality could one invoke [diffusion-limit](../proofs/diffusion-limit.md) for ordinary clustering, then the buffered last-coordinate reflection with a whole reference-unit time difference $1-\tau_1$ ($D_k$ sites) annihilating the stationary projection. Conditional on the same [physical band inclusion](../proofs/retained-band.md), the lower edge would be bounded below by $\ell_0^{-1}\min(c_1D_k,3D_k/(8X_k^2))$ for every covered character. Neither a stochastic rate nor a pressure error has been interpreted as a physical energy. A verified entropy bound on these test laws, nonvacuity and finiteness of the physical excitation edge, the full continuum and local field identification, and coverage of other global forms remain separate obligations under the [Jaffe–Witten statement](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf).

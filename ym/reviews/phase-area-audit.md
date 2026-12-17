# Independent audit of the retained phase comparison

GPT-6.3 Astra, 16 December 2026 (Chicago). I examined [phase-area.md](../proofs/phase-area.md), SHA-256 **6527fb974b2ffe03965b8c13d5b79a05cca401e6b4d32b4332f7e1a8eb87567a**, in the shared checkout based on `c0760ab1daab2a58d1ef823ce8265c943002597d`. The input was untracked. The supporting [shell](../proofs/coarse-shield.md), [signed](../proofs/signed-locality.md) and [repair](../proofs/plaquette-healing.md) arguments had SHA-256 prefixes `8ce1f31de88d`, `b456e73989a0`, `a5d45380a685`.

**Verdict.** Equations (1)–(9) pass conditional on the stated matched history, deterministic repair, absolute activity and array estimates. I found no blocking objection. Below I specify the root convention, give an independent walk count and isolate a minor convergence wording issue. The proof gives a common order strictly greater than one at fixed depth. It does not bound a worst exterior or supply the required concentration. Sections 5–6 record further implications for review. No new kernel replay or validation of the full construction.

**Concurrent revision.** At final verification the draft had advanced to SHA-256 `4a47c6915697321478efa21fadbbb092893ea2438eb044ce7cf41fd660763229`. I verified the changes by undoing them in memory and reproducing the requested hash. The revised lines 32 and 81 resolve the root and convergence wording. The added §5, (10)–(11) and the full-tail conclusion pass by the whole-field argument below and the same signed-weight optimization applied before averaging the exterior. The reference can vary with the cube since its means only contribute nonnegative squared biases. The new regression script is outside this audit.

## 1. Inputs I checked

Use the same compact connected simply connected simple matrix group and faithful unitary realization of dimension $d$, positive links with probability Haar, all sectors of the periodic Wilson four-cube of side $P_pD_N$ in sites, with weight $\exp[-\beta_{NpN}\sum_f(1-\operatorname{ReTr}U_f/d)]$. Take the actual forward kernels to a sufficiently fine fixed $k\le N$. Its grid spacing is $\ell_0/D_k$. First take the matched cutoff limit at each selected period, then the period limit. Use the same multiplicative choice of accumulation on all fixed windows. Time is last and the invariant algebra here is for translation by $D_k$ sites. These are ordinary probability comparisons before reflection, vacuum subtraction or a physical energy test.

I inspected the local [November archive](https://github.com/yang-mills-group/OpenAI-YM-20261104/tree/c1bb5a5566b2bad9d593980d470439f815895317/lean) at that Git pin (Apache 2.0 with notices). The relevant files under its Lean root are

* `YM/OPE/Therm/Law.lean`, dose, scene, positivity, retune and retro, and `YM/Push/SECTOR_MEASURE/Presented.lean`, lawful_gi. These fix the normalization, all native translations and vertex gauge symmetry.
* `YM/RG/History.lean`, Rep.eval, Conv, Transfer and Selected, and `YM/RG/Block.lean`, noise and density. A last-step change on $h$ links costs at most $2\kappa\beta_{Np,k+1}h$ in absolute log likelihood before mixing, hence also after mixing. At $N=k$ use the six incident plaquettes per link. The result is $C X h$ with $X=\widehat\beta_k$. At fixed $k$ and on fixed windows the last noises give a common modulus of continuity and two-sided Haar density bounds. This uses no continuity in the predictor input.
* `YM/RG/Activities.lean` and `YM/RG/Masks.lean`. Nonempty inventories, disjoint exclusion supports, exact coverage and local eligibility are essential. The read set includes the last flag reads. Enlarging the hard exclusion rule itself would change the sum.
* `YM/Integration/WilsonThermalReplicaChessboard.lean`, purchased, with `YM/OPE/Therm/{Request,Rite}.lean` and `YM/R2I/Campaign/Accepted.lean`, stoves. One needs Poetry on this run in addition to Selected. For $\ell=\log X$, the pitch is at most $\ell^2$ and the cost exponent is $4\ell^{11}$ per occupied cell at the $X^{-1/2}\ell^{12}$ test. Keep the largest residue and plane class among at most $6\ell^8$, translate bases to centers and pull back signed cells. A reversed direction changes the positive base but the corners still fit radius two. This gives exponent $2\ell^3/3$ per prescribed distinct face at the higher repair threshold $c_*t$, $t=X^{-1/2}M$, $M=\exp[(\log\ell)^2]$. The same argument works at $c_*t/2$ eventually.

I use the [shell proof §2](../proofs/coarse-shield.md#2-what-is-used-from-the-construction) for the regular diameter norm $U_k$ at rate $\lambda$, the forced read-hit norm at hull weight $3\theta$, and the complete-gas deletion cost $u$ per site. In particular $\theta,\lambda\asymp(1+\ell)^{-8}$, $u\le C X(1+\ell)^{12}$. These are stronger inputs than the final conditional mutual information bound alone.

## 2. Cutting across a repair

Even if two inputs are pure gauges, their exchanged links may produce large plaquettes. A face of a single color is unchanged or switched wholesale. A mixed face has a color change at a vertex in $\Gamma=\partial A$, hence there are at most $24s$ such faces for $s=|\Gamma|$. This counts incoming links too. Mark them all once, and use only nonmixed original union-hot faces for the random charge. Empty and full cuts are identities. Otherwise $s\ge1$ by connectedness.

With the box choices fixed from that list, no marked face is exposed on the interface. Arbitrary extra boxes are allowed by the repair lemma. Closed-box contact puts each marked face in one component and gives disjoint, connected footprints containing every changed link endpoint and hard flag. Some restorations can make zero demands in one or both copies. One uses the same component variable anyway. Local facewise filling with common tie choices and common small perturbations preserves equal local data at radius $w=w_k$ even along a winding component. This uses the fixed mask for **all** subsets, including the permanent fills. Sampling a whole-component filling by rejection with no locality guarantee would leave a gap here.

For a remaining subset $J$ let the two polynomial coefficients be $P_J=W_1(J)W_2(J)$ and $Q_J=W_3(J)W_4(J)$ with $W$ the compulsory gas. Both constant terms are one. I get the following bound for $L=\log Q-\log P$ in the square-zero algebra
\[
 \sum_J |[x^J]L|e^{2u b(J)}
 \le 2\theta\sum_{x\in A^+}e^{-\theta r_x/2},\qquad
 r_x=\max(1,d(x,B^+)),\quad B=A^c .
\]
Indeed the two logs separately have absolute rooted sums at most $\theta$ with weight $\exp(\theta h-\sigma b(J))$, $\sigma=3\theta+\log(16/\theta)$. Here $h$ adds hull sizes with multiplicities. The rooted bound in [signed locality §3](../proofs/signed-locality.md#3-why-the-new-logarithm-is-local) uses actual reads, including whole defect atoms. Its two tree sums first majorize connected components and then the logarithm. For the second, the incompatible sum with both size weights costs $\theta |Y_\gamma|\le\theta h_\gamma$ for a component with reads $Y_\gamma$. The pinned bound followed by summing over components hitting a site applies also to multisets, as in [Fernández–Procacci (2.7), (2.12)–(2.15)](https://arxiv.org/pdf/math-ph/0605041#page=4). One may truncate addresses for this absolute bound. Positivity is used on complete coefficients only.

Cancel clusters missing $A^+$ by identity and those missing $B^+$ by swapping the two labels. Reads, demands and restoration indices agree for every local subset. Subtract the doubly avoiding class once. **Root at a read hit in $A^+$**, never just at a site inserted to connect the hull. The connected hull union $T$ reaches $B^+$, contains the entire charged footprints and satisfies $r_x\le |T|\le h$. On termination $(\sigma+2u)b(J)\le\theta h/8$. This pays for the extraction weight with slack. Both $Q=e^LP$ and $P=e^{-L}Q$ give upper bounds on the respective full-coefficient ratios by the exponential of the displayed norm, since each deletion costs at most $e^{2ub(J)}$. No smallness in $s$ is needed.

Overlap causes no exception. A common read alone has $h\ge1$. For a regular term the diameter might be zero, so $4e^\lambda U_k e^{-\lambda r_x}$ is the safe rooted estimate. For distant or disconnected cuts join an $A$ endpoint to $x$ within $w$, then $x$ to a $B$ endpoint within $r_x+w$. Along this path some vertex belongs to $\Gamma$, including a possible endpoint. Thus $d(x,\Gamma)\le r_x+w$ in the periodic metric. At fixed $r_x=j$ there are at most $s(2j+2w+1)^4$ choices. Both sums cost $O_k(s)$ even for interleaved colors or far-apart islands. Undoing $H$ permanently filled sites in four fields costs at most $16 C XH$. This proves (3).

## 3. Independent enumeration with just the boundary roots

At step $j$ charge the full size $h_j$ of newly deleted footprints. The strict violation gives $|T_j|<h_j/\delta$. For $Q=m$ ordinary marks on these footprints, $\sum h_j=H\le B_*(m+24s)$ and the number of steps is at most $m+24s$. Witness sites may repeat. Deleted marks cannot. The bounds $B_*\le C X/M^2$ and $\delta\gtrsim X^{-1}(1+\ell)^{-20}$ imply $\epsilon B_*\le\delta$ with $\epsilon=X^{-2}$. Also $\epsilon w\le1$ eventually.

For each step connect its anchor to a vertex of $\Gamma$ within $|T_j|+w$, traverse a spanning tree and return to that vertex. This costs at most $4|T_j|+2w$. Concatenate walks sharing the same boundary vertex, recording just the ordinary marks assigned at their deletion. The sum $L$ of first and successive jumps, dropping returns, obeys
\[
 \epsilon L\le4\epsilon H/\delta+2\epsilon w(m+24s)\le 6(m+24s).
\]
This absorbs the additive connector lengths even without enlarging the root set. Allocate $m$ entries to $s$ ordered roots in $\binom{m+s-1}{s-1}\le2^{m+s}$ ways. The jump sum including planes is bounded by $6(1+2/(e^\epsilon-1))^4\le486\epsilon^{-4}$ by shortest displacement lifts. Apply the hot price to distinct faces only, then majorize the weighted count by allowing repetitions. The union of the original copies costs at most $e^{-Km}$ with $K=\ell^3/3-\log2$, using the larger assigned list. Consequently for every $m\ge0$
\[
 \Pr(Q=m)\le
 \exp\!\big[(144+\log2)s-(K-6-\log(972\epsilon^{-4}))m\big].
\]
The decay coefficient is at least $K/2$ eventually since $4\log(\epsilon^{-1})=8\ell$. No placement entropy proportional to $m\log s$ occurs. From (3) take $|D_A|\le a_k s+b_k Q$, where $b_k=16 C X B_*>0$ suffices with the oscillation constant above. Choosing $q=\min(1,K/(4b_k))$ leaves a geometric tail $e^{-Km/4}$ and proves (1). This argument fails if summing witness lengths over all violations simultaneously.

## 4. Two directions and arbitrarily small invariant events

Put $P=\mu^{\otimes2}$, $P'=S_{A*}P$, $r=1+q$ and $J_r(P,P')=\exp(qD_r(P\Vert P'))$. The swap preserves product Haar. Then
\[
 J_r(P,P')=P(e^{qD_A})=J_r(P',P).
\]
The second equality uses the involution and change of law. A negative $q$ moment under $P$ alone would have the wrong exponent for the reverse divergence. The projected first-field laws are $\mu$ and $\mu_A\otimes\mu_{A^c}$. Both directions contract separately. They need not stay equal. Also $P(D_A)=2\int\log p\,d(\mu-\mu_A\otimes\mu_{A^c})$. The marginal log terms integrate to zero against this difference, giving exactly twice (6)'s left side. For the limit step the convex dual in the draft is correct, with optimizing test $(dP/dP')^{r-1}$ before truncation. Use continuous approximation in $L^1(P+P')$ at each fixed cap. A singular part permits arbitrarily large dual values. Compare [van Erven–Harremoës, Theorems 9 and 19](https://arxiv.org/pdf/1206.2459#page=8).

**Adversarial control.** Let a binary exterior be one with probability $u^2$, with interior laws $(1-u,u)$ and $(u,1-u)$ for exteriors zero and one. At order two each interior direction has $J_2=h=1/[u(1-u)]-3$. Condition the two original copies on exterior zero and exterior one respectively. The full swap then costs $J_2=h^2$, whereas before conditioning it costs $1+2u^2(1-u^2)(h^2-1)\to3$ as $u\downarrow0$. This defeats a direct transfer of the unweighted moment to rare exterior restrictions. I checked all 16 outcomes in rational arithmetic for $u=10^{-1},\ldots,10^{-12}$. With exterior probabilities $1-10^{-12},10^{-12}$ and laws $(3/4,1/4),(1/8,7/8)$, the two projected powers are respectively $32/7$ and $37/12$ and the conditioned swap power is $296/21$. This control has no invariant-event hypothesis.

**Why the draft survives.** For a fixed list of $m$ distinct hot faces, take the $j$th power of the average over $n$ time shifts. A collision of any two lists fixes their shift difference to one of at most $m^2$ possibilities. At most $\binom j2m^2 n^{j-1}$ tuples need the trivial bound. First take the ordered limits at fixed placements, then $n\to\infty$ at fixed $j$. Mean ergodicity in $L^2$ and boundedness give $\|\nu_\xi(B)\|_{L^j(\rho)}\le e^{-2\ell^3m/3}$. Now take $j\to\infty$ and intersect over countably many lists. Averaging the resulting bound over any positive invariant event costs no reciprocal probability.

For each fixed pair $E,E'$ of such events choose the two remote continuous cylinder approximants as in the draft. A large forward shift preserves the $L^1$ error by invariance. Their weights, including any zeros, are unchanged on swapping $A$, so the likelihood identity persists on a common support with separate normalizations. On ordered tails at each sufficiently accurate approximation the joint factor is at most $4/(\nu(E)\nu(E'))$. Use this **only** to bound the contribution of $Q>m_0$ to the moment by
\[
 \frac{4e^{(q a_k+144+\log2)s}}{\nu(E)\nu(E')}
 \sum_{m>m_0}e^{-Km/4}.
\]
For each $m\le m_0$ the rooted lists lie within $6(m+24s)/\epsilon$ of the finite boundary. Large tori lift these finite sets without aliasing. Pass the finite union bound through the ordered limits with fixed weights, then through the $L^1$ approximations. The inherited hot price gives the bound of §3 with no event factor. Send $m_0\to\infty$ last for those fixed events. This order needs neither convergence of the algorithm nor uniformity as the event probabilities tend to zero.

**Wording repair at line 81.** Openness by itself gives the required upper bound on the limiting probability through the lower-limit inequality for open sets. It does not imply convergence. The fixed-window uniform densities do give convergence, including with fixed continuous weights. Alternatively use closed tests $r_f\ge c_*t$ for the weighted upper limits, then dominate by the open tests $r_f>c_*t/2$ for which the repeated-list proof has the same price. This resolves both directions of the limit without any assertion about threshold atoms.

Take increasing finite partitions generating $\mathcal I$ modulo null sets using separability. On one conull set discard every zero-mass cell and impose martingale convergence for a countable dense family of continuous tests on every finite window. Any two points of this same set can now be approximated by their respective cells, including cells of arbitrarily small mass. Weak lower semicontinuity gives (7) for **all pairs** there and for either argument equal to $\nu$. There is no union over uncountably many exceptional pairs. This is a finite-interior conclusion. Distinct ergodic components can remain singular on a cofinite set.

## 5. Exteriors and inhomogeneous components

One may keep both full fields in the preceding proof. Project first to arbitrary finite windows containing $A$, then exhaust the countable lattice. Continuous cylinders are uniformly dense on its compact product, so the same dual formula applies. For component laws $\alpha,\beta$ above, including the mixture,
\[
 J_r(\alpha\otimes\beta,S_{A*}(\alpha\otimes\beta))\le e^{qC_k s}.
\]
The product map and swap are weakly continuous. This closed inequality extends to the support of the distribution of component laws and then to its weakly closed convex hull by joint convexity of $J_r$. The [parallel derivation §2](phase-area-independent.md#2-passing-the-swap-to-whole-component-laws) reaches this conclusion by a different route. I consulted that note after checking the draft's count and weighted limit.

More explicitly draw independent exteriors $x,y$ from $\alpha,\beta$ and let $P_x,Q_y$ be the corresponding conditional interior laws. Both swapped and original laws have this same exterior distribution. Conditioned on it the pair changes from $P_x\otimes Q_y$ to $Q_y\otimes P_x$. The conditional density formula and product rule give
\[
 \mathbb E_{x,y}\exp\{q[D_r(P_x\Vert Q_y)+D_r(Q_y\Vert P_x)]\}
 \le e^{q C_k s}.                                                    \tag{A}
\]
This is an exponential tail over **independent** exteriors. It gives no pointwise estimate on each possible boundary condition.

For a smooth real gauge-invariant $a$, let $L_a=(\sum_e\|\nabla_e a\|_\infty)^2$ using the [bi-invariant metric and entropy convention](../proofs/diffusion.md#1-statement) there. Triangle inequality in the link $\ell^2$ norm applied to translates of the finitely supported gradient bounds gives the draft's estimate with $C_a=L_a$. For $d_x=\nu_\zeta a_x-\nu_\xi a_x$ the variational inequality gives
\[
 w\cdot d-\tfrac12 C_R L_a\|w\|_2^2
 \le D(\nu_{\zeta,A_R}\Vert\nu_{\xi,A_R})\le C_k|\partial A_R|.
\]
Optimizing proves (9) with factor $2$, using a real linear test for every choice of signed weights. Zero quadratic coefficient forces $d=0$. In particular the inequality $\operatorname{Ent}(f^2)\le2C\int\sum|\nabla f|^2$ yields (8) with $C_R=C$ by the stated exponential substitution. Equal weights alone can fail. Consider two product spin fields with means $\pm b(-1)^{x_1}$, $0<b<1$. Their equal mixture is stationary and both components are time-ergodic, yet averaging over pairs of adjacent columns erases the difference. Their cube divergence is extensive, so this is a control on the test, outside (7).

Integrating $d_x^2$ over $\zeta$ gives $v_a+(\nu a-\nu_\xi a_x)^2$, where $v_a=\operatorname{Var}_\nu(\mathbb E[a\mid\mathcal I])$ is independent of $x$ because the full grid shifts commute with the time shift and preserve $\nu$. There are $\asymp R^4$ translates and $O(R^3)$ boundary sites. Thus $v_a=0$ under (8), and positive $v_a$ forces $C_R\ge c_aR$ for **every** allowed reference eventually. Every invariant event has a version measurable off any given finite set by the remote approximation above. Gauges supported on finitely many vertices preserve the law and leave the event version off their incident links unchanged. Testing against these events and Haar-averaging over the finitely many incident vertex groups gives $\mathbb E[a\mid\mathcal I]=\mathbb E[\bar a\mid\mathcal I]$ for any smooth cylinder and its gauge average. Density proves triviality on the full link algebra. The singleton conclusion additionally uses the [matched character factor](retained-factor-audit.md#2-ordinary-stationary-information-and-the-product-lift) and the full support in [CorrelationHierarchy.lean](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/CorrelationHierarchy.lean#L117-L134).

## 6. Further test for review using two copies and one scalar coupling

Here is a way to avoid optimizing spatial weights in a prospective experiment. Write $\mathcal T$ for the intersection of the completed exteriors of all finite sets. It contains $\mathcal I$. Let $\beta$ be any reference allowed in (A), $Q_R$ the translates of a fixed real smooth invariant cylinder $a$ fitting in $A_R$, $n_R=|Q_R|$, and
\[
 Z_R(V,W)=\sum_{x\in Q_R}a_x(V)a_x(W),\qquad
 F_R(t)=n_R^{-1}\log\beta^{\otimes2}e^{t Z_R}.
\]
For all $t>0$ I obtain
\[
 \operatorname{Var}_\nu(\mathbb E[a\mid\mathcal T])
 \le \frac{F_R(t)+F_R(-t)}{t}
      +\frac{4C_k|\partial A_R|}{t n_R}.                              \tag{B}
\]
Indeed project the whole-field swap bound for $\nu,\beta$ to the first field. The swapped law there is $\beta_{A_R}\otimes\nu_{A_R^c}$. Passing to KL gives $\int D(P_y\Vert\beta_{A_R})\,d\nu_{A_R^c}(y)\le C_k|\partial A_R|$ for the conditionals of $\nu$. Compare $\beta_{A_R}^{\otimes2}$ to two candidate laws. The first draws one exterior of $\nu$ and two independent interiors given that same exterior. The second draws two independent $\nu$ interiors. By convexity and additivity each candidate has KL from the reference at most $2C_k|\partial A_R|$. Their expected $Z_R$ differ by $\sum_x\operatorname{Var}_\nu(\mathbb E[a_x\mid V_{A_R^c}])$, at least $n_R$ times the left side of (B) by projection and stationarity. Apply the entropy lower bound on log moments at $t$ to the first and $-t$ to the second.

Thus a subsequential pressure limit differentiable at zero for each such $a$ suffices for triviality of the full exterior tail. A separate sufficient test, requiring no pressure limit, is that the symmetric quotient vanish along some $t_R\to0^+$ with $Rt_R\to\infty$ for each $a$. Finite-volume differentiability at zero alone is vacuous. As a check, applying (8) first with the second field fixed, then with weights $\beta a_x$, bounds that quotient by $2 C_R L_a\|a\|_\infty^2 t$. Take $t=(R\max(1,C_R))^{-1/2}$. The same finite gauge argument applies to $\mathcal T$. Compare [Itoi–Mukaida–Tasaki, Theorem 3.2](https://arxiv.org/pdf/2310.04775), where a broadened spin-glass overlap forces a derivative jump. Here the gain comes from two conditional interior laws with an entropy cost proportional to the area. No broadening under the reference product is assumed.

**One-sided version for the mixed law.** With $\beta=\nu$ replace $a$ by $a-\nu a$. The second candidate is then the reference itself and the first has KL at most $I_\nu(V_{A_R}:V_{A_R^c})$. Indeed send the exterior through its conditional interior kernel, keeping the first interior. Applied to the joint distribution this yields the shared-exterior pair, and applied to the product of marginals it yields the independent pair. Hence just $F_R(t)/t+I_\nu(V_{A_R}:V_{A_R^c})/(tn_R)$ bounds the tail variance. The information term costs $O_k(1/(tR))$ by (6) and exhaustion. This special case needs only forward mutual information and a positive coupling, with both copies sampled from the ordinary mixed law.

**Scope and prior work.** [Wolf et al., (2)](https://arxiv.org/pdf/0704.3906#page=2) use finite-range Markov separation for classical mutual information. [Scalet et al., Theorem 4 and Appendix C.4](https://arxiv.org/pdf/2103.01709#page=4) give a finite-alphabet classical area bound up to order two for the forward Rényi divergence. Neither supplies this continuous-link reverse estimate. [Chazottes–Redig, Theorem 3.1](https://arxiv.org/pdf/2112.11326#page=5) compare translation-invariant measures using Gaussian concentration. Here the ambient mixture is stationary and individual component means can vary spatially. No uniqueness for arbitrary unrelated Gibbs measures follows. Product Haar gives a nonempty check of the likelihood and concentration implications. An independent frozen label omitted from the link algebra would evade the tests without a factor theorem. Even a singleton observable phase can have spectrum accumulating at zero. Neither (8) nor the pressure regularity in (B), the physical spectral exclusion, or the continuum field identification is proved for the Wilson trajectory by this audit.

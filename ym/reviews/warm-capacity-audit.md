# Audit of warm-chain capacity and an ordered observation test

Independent adversarial review, GPT-6.3 Astra, 16 December 2026 (Chicago). At initial HEAD `0f6af6a358a5b0a937ce7230433748d4c6d4f8ca` I read the active charter, status, roadmap and ledger. The target was an uncommitted file. Inspected SHA-256 digests include

* [Warm capacity](warm-capacity.md) `95923dd259a35b1549ddf91dd6d69259848ed5ae0c266de05eb4b92a33cd9542`.
* [Limiting diffusion](../proofs/diffusion-limit.md) `c7e02b374690d9d9cacd17e98053854f8ce922ae4347ad8749c55d35ff66c0e5`.
* [Finite diffusion](../proofs/diffusion.md) `4fbaf94d3ff30732e90adfdd05aa3476dabc403274354cdfe01b1dc68a9deac1`.
* [Coarse shield](../proofs/coarse-shield.md) `8ce1f31de88d642a330d65914c5191965bd4d301822cfb5562ac6f3d8c296d29`.

**Disposition.** The conditional positive tests, one-step comparisons and spin counterexample pass in their stated scope. To apply them to [limiting diffusion §3](../proofs/diffusion-limit.md#3-a-restricted-static-alternative), change the event as in §2 below. In particular thinning must relax the allowed travel per mark. The single-face gradient test still requires control against arbitrary exterior tests even if it is stated only on past histories. The aggregate predictable test avoids that particular reduction. Section 5 gives a separate proposed criterion using only a posterior after earlier same-color bits. Its covariance estimate remains open. Nothing here establishes either the required Wilson capacity or invariant Poincaré inequality.

I use the target's fixed simply connected compact simple matrix group, metric, probability Haar, positive links and natural logarithms. At one sufficiently fine stop $k$, write $\mu$ for the output law and $\nu$ for the preceding law at $k+1$, including when discussing a matched limiting pair. The limiting diffusion paper calls the **output** law $\nu$. The parent is the full periodic four-cube of side $P_pD_N$, mesh $\ell_0/D_N$, at $\beta_{NpN}$. Uniform estimates concern the admitted tails, cutoff first, then period. All tests below are static, before time reflection or vacuum projection. Constants may depend on this stop and run. No claim about the spectrum of the physical time generator is obtained from the stochastic energy alone.

## 1. The list and the gradient tests

For the original connected witnesses the tours cost at most $2\sum n_i$ on the designated balls. Center-to-center motion including the first offset costs at most $8b(6c+1)L$ in the periodic nearest-neighbor metric, since there are at most $L$ centers and tile widths are at most $2b$. Thus $200(c+1)bL$ is ample. With $m>d\sum n_i$ and $\sum n_i\ge b\gamma L/16$ this gives both constants in target §1. Several distinct faces at one base cost zero extra steps. On a circle the one-coordinate sum of exponential weights is bounded by $1+2/(e^{1/H}-1)\le1+2H$. Include the six planes and remove the weights at cost $e^m$. This gives $6\cdot3^4 e H^4=486 e H^4$ per entry. Apply the probability price only to lists of distinct faces, then drop distinctness in the counting sum.

In a color of disjoint neighborhoods, form the conditional probabilities of the bits **under the tilted law**. Clipping the probability of one at $q$ gives a reference law dominating this tilted law in the sense of absolute continuity, including deterministic bits. Backward conditioning bounds the reference probability of any prescribed all-one sublist by $q^m$. The chord from $q$ to 1 bounds the binary divergence above by $(p-q)_+\log(1/q)/(1-q)$ for the clipped comparison. In (3) the histories partition the integral separately at each face. The indicator has no derivative on the current block, and may be approximated by bounded smooth functions of the other face readings alone. The same commutation holds for a single-link conditional variance off the history. This proves (5). For (6a) take the indicator of $p>q$ on each past. There is just one additive defect per list.

Deleting entries never increases travel. One color keeps at least $m/D$ entries, with allowance $DH$ per retained entry. The event that the maximum $M_j$ equals $u>0$ requires a list of exactly that length. This suffices for the exponential moment bound $1+\sum_{u\ge1}e^{-u}<2$, without assuming that a prefix of a successful list meets the travel constraint. Pointwise the supremum of the witnessed radii is at most $(D/\rho)\sum_j M_j$. The other factor $D$ in (6) comes from summing the separate entropy estimates. For the infinite grid take finite truncations and a common bound, then use monotone convergence.

The local conditional Poincaré comparison uses the ratio of maximum to minimum block density, at most $e^{CX|B_a|}$ by coarse shield (2). The mean/fluctuation split with $1+\eta=q/q_0$ gives exactly (3). Coloring by conflicts of base cubes of radius $R\ge1$ costs at most $6(4R+1)^4$ including the candidate itself. Polynomial $R$ in $X$ and $q_0=e^{-\ell^2}$ leave slack for $q=2q_0$ eventually.

**Quantifier check.** Even if one only tests $g=f1_H$ for histories $H$, summing over $H$ for a fixed arbitrary $f$ recovers (3) for $f$. For exterior $f$ the block cost vanishes. Gauge invariance does not save this approach. The conditional expectation of the invariant mark on the exterior has an invariant version by equivariance and gauge averaging. Approximate its superlevel indicator in exterior $L^2$ by smooth cylinders and average over the incident vertex groups. This forces the exterior essential bound with $q$. The strict slack $q_0<q$ is used only in the sufficient direction.

## 2. Exact adaptation to the limiting walk

Use the mark $Y=1_{\{\mathrm{chord}>c_*t_*/4\}}$, including in every prediction probability. Here $t_*=X^{-1/2}e^{(\log\ell)^2}$, $\ell=\log X$ and $\epsilon=X^{-2}$. The paid lower threshold $X^{-1/2}\ell^{12}$ is eventually smaller. Keep the disjoint padded balls, triple chain from the fixed tile, $L\ge r/(6c)$ and optional truncation $L\le l$. Define $F(a,\gamma;Y)$ for $0<a\le1$ by requiring a subset of weight at least $\gamma L$ on which each ball has $s\ge2$ and a walk starting in its center tile, inside the ball, visiting
\[
 h\ge a\epsilon b s/64,\quad h\in\mathbb N_{>0},\qquad
 \text{length}\le 8h/(a\epsilon)
\]
with distinct marked faces and their links inside the ball. Other balls need no witnesses and may have size one. The exact event is $F(1,1/5;Y)$. No end tile, activation, maximizing set, upper bound on $h$, or terminal-scale constraint is added.

A walk may finish away from its root. Going from its last site to the next center costs at most one extra radius $cs$ in tiles beyond the center estimate. Use $8b(7c+1)L$ for all connecting trips, including visits to otherwise empty centers. With $m=\sum h$ we get
\[
 m\ge \rho r,\qquad
 \rho=\frac{a\epsilon b\gamma}{384c},\qquad
 H=\frac{8+12800(c+1)/\gamma}{a\epsilon}.
\]
Indeed the walks themselves cost $8m/(a\epsilon)$ and $bL\le64m/(a\epsilon\gamma)$. These are the target constants with $d=a\epsilon/4$, allowing equality at the count threshold. Hence (2)–(6a) apply directly. Keep $b$ fixed after choosing it large at this depth, before the short-path choices of $\eta,\tau$. An increase of $b$ changes the static event, so fix the enlarged value throughout the propagation proof.

For (7) set $\gamma=1/5,\ q=e^{-\ell^2},\ D_0=96$, and use
\[
 E=F(1,\gamma;Y),\qquad
 B=F(1/2,\gamma/2;Z),\qquad
 E'=F(q/(4D_0),\gamma/4;Y).
\]
On $E\setminus B$, a collection of balls of total weight at least $\gamma L/2$ each have more than half their listed marks at low prediction probability. Keep those marks and the original walks. On $B$, fix the witnesses given the input. Among $h$ high-probability faces in each designated ball take at least $h/D_0$ vertex-disjoint ones. All vertices lie in their ball because it is a coordinate product and contains the face link bases. Disjoint balls therefore allow joint selection. The chance of fewer than $qh/(2D_0)$ successes is at most $e^{-qh/(8D_0)}$. Retaining that many successes permits the same walk since $16h/\epsilon\le 8h'/((q/(4D_0))\epsilon)$ for the new count $h'$. Losing weight $\gamma L/4$ costs at most
\[
 2^L\exp[-q\epsilon b\gamma L/(4096D_0)].
\]
This decays for a sufficiently large fixed $b$. The factor $2^L$ counts failing subfamilies of an already fixed chain. All these implications preserve the same truncation. The original connected-set version has the same exponent since $d=\epsilon/4$. The round trip keeps the chord threshold but relaxes both the count requirement and the travel allowance.

## 3. The actual fresh randomness

I checked the local Apache-2.0 November tree at [revision c1bb5a55](https://github.com/yang-mills-group/OpenAI-YM-20261104/tree/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM), especially [Block 26–131](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/RG/Block.lean#L26-L131), [Patch 38–198](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/RG/Patch.lean#L38-L198) and [History 110–134, 204–236](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/RG/History.lean#L110-L236). The formal inputs here are the selected transfer, parameter band, branch conditions and covariance of the full kernel. The [purchased array](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/Integration/WilsonThermalReplicaChessboard.lean#L61-L86) uses the [cool threshold](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/OPE/Therm/Rite.lean#L14-L16). I use the [matching and coloring argument](coarse-flags.md#1-witness-normalization-and-prior-results) for the loss from $4\ell^{11}$ to $K=2\ell^3/3$. This was a source and argument check, without kernel replay of the construction.

Given $W$, site tags are independent. Given them the individual bond tags and final noises integrate separately. The common noise normalizer and price range give a ratio at most $R=e^{4\kappa\widehat\beta_{k+1}}$ even across different prediction centers. For a block of $m$ links any posterior mixture of these product densities has ratio at most $R^m$ and lies between $R^{-m}$ and $R^m$ relative to product Haar. This uses the same noise parameter within that kernel.

Split entropy first over the site tags. The inner conditional product costs $2C_G R$ times energy by Haar comparison and tensorization. For the entropy of the conditional second moment over tags, tensorize in the site tags. Fix all other tags. The output away from the star is independent of this tag and, conditional on this tag, independent of the star. Convexity allows averaging over that outside output last. For each outside value, dropping the conditional entropy given the tag bounds the tag term by the entropy of the star mixture. The star has eight links, each link in two stars. Thus the total coefficient is $2C_G(R+2R^8)$. Conditioning on predictions alone without paying for the tags would miss the second term.

Each vertex belongs to 24 faces, giving the safe greedy divisor 96. Disjoint vertices suffice for conditional independence of outputs given $W$, even if the fine patches overlap. Low-probability lists cost $q^{m/96}$ conditionally. The high-probability list bound follows by integrating the product of the probabilities on a fixed vertex-disjoint sublist, giving at most $(e^{-K}/q)^{m/96}$ for its occurrence in $W$. The low-list exponent $\ell^2/96$ beats $4\log H+O(1)=O(\ell)$ there. For $E'$ the log travel price is $O(\ell^2)$, paid by $K$. All are ordinary or conditional probabilities before tilting. For conditional probability $\le C e^{-ar}$, the exponential moment at $ar$ times the indicator is $\le 1+C$. Entropy duality and the full tag bound above pay the two errors of (7).

For (9), use a deterministic patch footprint $S_u$, including every output that can see a changed site-tag law. Off this set the output marginals agree. Subtract the common norm of the conditional Haar mean over $S_u$ from each norm. The squared difference is at most twice the sum of the two residual squares. The replacement formula for conditional variance divides by two and the two marginal terms agree after averaging. Haar Poincaré and comparison in both directions cost $C_G R^{2m_*}$, proving the factor $2C_G l_* R^{2m_*}$. Invariance follows by changing variables with the embedded gauge transform. Neither a derivative of a selector nor conditional independence of adjacent plaquettes was used.

**Limit qualification.** On the genuine tail $N\ge k+1$, refine the chosen ordinary diagonal to get joint fixed-window limits for $W$ and convergence of the single band parameter. The preceding marginals converge in total variation on each fixed patch by the same compact smooth final-noise argument as for the output, eventually $N\ge k+2$. Thus the bounded Borel selectors are harmless. For each finite set of output links the kernel is uniformly continuous in the band parameter uniformly over input fields, by the bounded noise price and its normalization. This identifies the limiting kernel on cylinders with the same tag and noise description. Apply the arguments directly there to finite chains and cylinder tests, then increase the truncation. This avoids passing an indicator through a possible atom of $p_a(W)=q$. No uniform iteration to the parent is implied.

## 4. Falsification checks on the spin control

**Cuts and noisy labels.** Reversing the coupling on specified latent cuts multiplies each such configuration's weight by $e^{2Jm}$. The signed even-subgraph expansion is bounded above by its all-positive value on the same torus, including winding graphs. Hence the cut bound needs no choice of phase. For the tilted Haar noise, $r(U\sigma)^2=2(1-\sigma a)$, so the probability of a noise failure at radius $c_*t/32$ is at most $C X^{3/2}e^{-cXt^2}$ by a radius $X^{-1/2}$ cap. Here $Xt^2/\ell^3\to\infty$. With agreeing latent signs and both noises good, $r(U^2)\le2r(U\sigma)$ and the trace difference is at most the sum of the two errors. This even beats the quarter threshold. Among $m$ assigned causes each noise site serves at most four bonds, so $3^m e^{-2Jm/4}\le e^{-Km}$. An observed sign cut always exceeds the threshold, either by a weak endpoint or by trace difference. Only the two indicated label slots are needed.

**Sparse comparison.** After omission of the tested spin the posterior has the stated fields because the two sign normalizers agree. On a common strong-field site both one-site probabilities lie within $\alpha=e^{-X+8J}$ of the same deterministic value, also after averaging unspecified neighbors. This bounds their difference by $\alpha$. Explore only next to a disagreement, using fresh site uniforms with the disagreement interval first. If exploration stops, the remaining boundary values agree. A surviving simple path of length $j$ back to the boundary loses at most $\epsilon(j+1)+O(1)$ strong sites, since a weak site supplies its direction-one hot label except for the omitted neighborhood. The union bound $\sum_{j\ge s-O(1)}4^j\alpha^{(1-\epsilon)j-O(1)}$ decays exponentially. This controls the single-site log ratio and the force expression by smooth dependence on the mixing probability on the closed unit interval. It does not show unconditional decay of the latent signs.

**Contours and tilt.** The even dual graph admits an edge-disjoint decomposition into simple cycles even at degree-four contacts. Nesting does not invalidate the minority bound. Short cycles lift and enclose at most $j^2$ sites each, and their parity relative to one common sign recovers all internal cuts when no long cycle hits an internal bond. Winding cycles touching the square are already long. In the product expansion for (10), incompatible selections have probability zero and compatible ones pay the array price on distinct edges. At most $4n^2 4^j$ candidates of length $j$ are rooted at an oriented crossing. Since $u j^2\le j$, the exponent in (10) is at most $.001 n^2u$ eventually. At $\delta=1/4$ this and the long-cycle union bound give minority at most $.01 n^2$ with high probability. The mean loss $1-|a|$ can be made arbitrarily small, so Markov at, for example, .07 and symmetry suffice for the stated probability $1/4$.

The flipped rectangle has perimeter $3n$ and costs at most $6Jn$ in log weight. The noise and Haar factors cancel under the simultaneous sign changes. The denominator of the tilt is at least $e^{(.9H_0-6J)n}/4$, also at least one by symmetry. The failure exponent $6J-.15H_0=-9J$ is negative. Each matching site contributes at most one and a mismatch contributes at most zero, so the split at .75 forces at least $n^2/4$ signs of each kind. With $\delta=1/(10H_0)$, the exponent $H_0-.249/\delta=-1.49H_0$ still excludes the all-short explanation under the tilt. The gradient of the log test is at most $H_0/(2n)$ per site on $n^2$ sites. This verifies (11), also for the symmetrized square root by the norm inequality.

**Geometry and ergodicity.** The first dyadic $s$ with $bs>32n$ has $bs\le64n$ for large $n$. The connected witness can be filled to $4n$ bases, within the scale window. For the exact walk simply walk from a fixed corner of the square to the crossing and along the bases of $h=\lfloor\delta n\rfloor$ successive crossed bonds. This takes at most $2n+2h+O(1)$ steps. Since $\delta/\epsilon\to\infty$ as the stop is made fine, first fix such a stop. Then $h\ge\epsilon bs/64$ and the length is at most $8h/\epsilon$ for all large $n$. The one ball supplies the whole fraction at $r=\lfloor n/(4b)\rfloor$. For a nonwrapping padded ball one can take $P>1000(c+1)n$ a multiple of $b$, allowed by the stated period condition. This verifies the walk **analogue** with spin labels. The example has no gauge plaquette construction.

Cycle selection on the torus need not be local. The event of **some** such edge-simple segment through an internal crossing is local and contains the successful decompositions. For fixed $n$ its boundary is null by the one-site density bound, and the tilt is bounded and continuous. Transfer that lower bound first along any local weak limit in $P$, then send $n$ to infinity. Independence of any finite collection of distinct planes persists by testing products, as does their common law. The axis-four slices are consequently iid and their shift is mixing by cylinder approximation. This proves the claimed ergodic version even if individual planes retain both signs. In fact the ordinary gradient Poincaré test on conjugation-invariant spins fails here. The unflipped square average has variance bounded away from zero by symmetry and the .9 bound, with energy at most $1/n^2$. Thus the example cannot decide an implication assuming Poincaré. Its phase information lies in planes transverse to the shift. Adding an unobserved independent gapless sector would also escape any test of marks confined to the observed factor.

## 5. Can the ordered past replace exterior pins?

**Limitation of (6a).** For a translation-compatible order on a periodic color sublattice of the infinite grid, suppose (6a) holds on all finite restrictions, with uniform defect. Test at $f=1$. If some finite past pattern predicts a one with probability greater than $q$, repeat the same prediction on arbitrarily many translates, using just those earlier bits at each test. The expected excess grows linearly with the copies, contradicting the fixed defect. No independence is needed for this argument. A prescribed-list estimate alone allows arbitrarily good predictions. For example take independent pairs with probabilities $p^2/2,p^4,p^4$ for $11,10,01$, placing the remaining mass at $00$, for small $p>0$. Every prescribed all-one list costs at most $p$ per entry, while the second bit given a first one has probability $1/(1+2p^2)$. This attacks the deduction for a list containing both members of repeated pairs. It does not rule out a better coloring or an actual Wilson estimate.

**A different sufficient test, proposed here for review.** Color by disjoint vertices with at most 96 colors. For each finite list of one color, in a fixed order, use $Y$ for its quarter-threshold bit vector. It suffices to bound only
\[
 \operatorname{Ent}_\mu \mathbb E_\mu[f^2\mid Y]
       \le A\mathcal E_\mu(f)+B\mu f^2.                               \tag{A}
\]
Indeed the ordinary mark law already gives the exponential moment of $M_j$ by the paid list price, with $q=e^{-K}$ in the counting condition. Use this very law in the entropy inequality for the tilted mark vector. The result is (6) with the bracket replaced by $A\mathcal E_\mu(f)+(B+\log 2)\mu f^2$. No conditional prediction has to be small. The following decomposition identifies the part of (A) still unpaid by the actual last step.

Write $H$ for a history of the bits before entry $i$, $p_i(W)=K_WY_i$, $\nu_H$ for the input law given $H$, and
\[
 h_H^2(W)=K_W[f^2\mid H],\quad m_H=\nu_H h_H^2,\quad
 b_H=\nu_H p_i,\quad z_H=\nu_H(h_H^2 p_i)/m_H,\quad
 t_H=\mu(f^2Y_i\mid H)/m_H .
\]
Drop zero-mass terms. Conditional on $W$ the color bits are independent, so $\nu_H$ is just $\nu$ reweighted by the product of the observed Bernoulli likelihoods. Both outcomes of a face have strictly positive Haar mass at this depth. The four-link lower density bound gives some $d_k>0$ with $d_k\le p_i(W)\le1-d_k$, hence the same for $b_H,z_H$. This is finite energy, with no useful small upper bound assumed.

Let $D$ denote binary relative entropy. By convexity in the pair of probabilities, conditioning on $W$ under $h_H^2\nu_H/m_H$, then using the bit chain rule at each fixed $W$,
\[
 \sum_{i,H}\mu(H)m_H D(t_H\Vert z_H)
 \le \nu[\operatorname{Ent}_{K_W} f^2]
 \le 2 C_G(R+2R^8)\mathcal E_\mu(f).                                \tag{B}
\]
In detail the first probability being averaged is the next-bit probability conditional on $W,H$ under the tilt. The second is $p_i(W)$ under the untilted kernel. The weights $\mu(H)\nu_H(dW)h_H^2(W)$ are exactly $\nu(dW)K_W(f^2 1_H)$. Projection to the bits can only decrease entropy.

The left side of (A) is $\sum_{i,H}\mu(H)m_HD(t_H\Vert b_H)$. Use $2(x-y)^2\le D(x\Vert y)\le (x-y)^2/[y(1-y)]$, from convexity after subtracting the quadratic and from $\log u\le u-1$, respectively. Splitting at $z_H$, the left side of (A) is bounded by the sum of the left side of (B) and twice
\[
 \mathcal R(f)=\sum_{i,H}\mu(H)
 \frac{\operatorname{Cov}_{\nu_H}(h_H^2,p_i)^2}{m_H},                 \tag{C}
\]
all divided by $d_k(1-d_k)$. Conversely $\mathcal R(f)$ is at most the sum of the left sides of (A) and (B), by splitting at $t_H$. Thus a bound on (C) by energy plus a fixed defect is equivalent to (A) up to stop-dependent constants. The posterior must use the earlier bits under the actual joint law. Replacing $h_H$ by the unconditioned lift in this formula would lose the tilt's effect on the history.

**An input-only sufficient estimate for (C).** Suppose for nonnegative bounded invariant $g$,
\[
 |\operatorname{Cov}_{\nu_H}(g^2,p_i)|^2
 \le (\nu_H g^2)\sum_u w_{iu}\,\nu_H[\operatorname{Var}(g\mid W_{-u})],
 \qquad w_{iu}\ge0,\qquad \sup_u\sum_i w_{iu}\le C_k.               \tag{D}
\]
Weights are deterministic across histories. This hypothesis remains **open**. The per-history version can be strong, since distant indicators can test sensitivity to distant boundary conditions. The averaged (C) is enough. Here is the check that (D) would indeed suffice, even for a prefix touching the output of a resampled fine link.

For each fine link $u$, enlarge $S_u$ of (9) to $T_u$ by including all stars of the vertices of every face of this color using a link in $S_u$. Use the entire color, independently of the prefix. Then $|T_u|\le33m_*$ and each output link lies in at most $9l_*$ such sets. In fact at most two disjoint-vertex faces touch its endpoints, each using four links. Split the observations of $H$ into those faces using $S_u$ and the rest. The latter read only off $T_u$. The former are independent of the entire off-$T_u$ output at fixed $W$, by the star enlargement and independent tags. Consequently for inputs differing only at $u$, the conditional output laws **given the same history** still agree off $T_u$. This statement would need justification if one enlarged just by the four face links.

Use the common norm of the Haar mean $m_T(f)$ over $T_u$ as in (9). After the replacement bound for $h_H$ under $\nu_H$, average over $H$ **before** any comparison to Haar. This removes the support restrictions from observed bits and gives
\[
 \sum_H\mu(H)\nu_H[\operatorname{Var}(h_H\mid W_{-u})]
 \le 2\mu[(f-m_T(f))^2]
 \le 2C_G R^{2|T_u|}\sum_{e\in T_u}\mu |\nabla_e f|^2.
\]
The lift is invariant because the histories and $f$ are invariant. Inserting this bound into (D) and summing proves $\mathcal R(f)\le18 C_G C_k l_*R^{66m_*}\mathcal E_\mu(f)$. Only the last-step and counting parts of this route are verified. The unconditional array and the sparse log-ratio comparison do not themselves supply a bound on (C) in this argument.

## 6. Prior art and scope

[Bodineau and Martinelli, §4 and Proposition 6.2](https://arxiv.org/pdf/math-ph/0202013v1#page=8) use a droplet-favoring test in kinetic Ising. [Van den Berg and Maes, Theorem 1 and §4](https://ir.cwi.nl/pub/1472/1472D.pdf#page=12) develop the boundary-disagreement coupling used in the posterior check. [Cattiaux, Gentil and Guillin, §2.1](https://perso.math.univ-toulouse.fr/cattiaux/files/2013/11/cattiaux-gentil-guillin.pdf#page=3) treat capacity criteria for weak logarithmic Sobolev inequalities. The present weighted tests single out specific families of events. For the Lu–Yau entropy decomposition and the issue of covariance terms see [Hermon and Salez, introduction and §2](https://arxiv.org/pdf/1903.01410v1). Their zero-range result supplies no estimate for this posterior. The additional reductions in §5 are analytic proposals for independent checking. No external code or data were imported, and there is no priority or full formal verification claim.

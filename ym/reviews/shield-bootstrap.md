# From a retained shell to a finite block test

Independent research note, 16 December 2026. **Candidate analytic argument for adversarial review.** The Wilson input I get is an exact positive representation with local factors and rare long factors on a *pair* of retained configurations. A further one-scale estimate, (8) below, would give ordinary exponential clustering with one rate for all bounded cylinders and exponential decay of mutual information per strip length. I have no Wilson proof of (8). The estimate is stronger than a small mean over one unconditioned pair of boundaries. It averages over the realized local constraints and previously revealed common pins and uses a replicated price for exceptional patches. It retains a finite-box robustness requirement on the remaining collar.

I read the [shell proof](../proofs/coarse-shield.md) and [independent version](coarse-shield.md) at SHA-256 prefixes `8ce1f31de88d`, `b024bf05765a`, [signed locality](../proofs/signed-locality.md) at `b456e73989a0` and [repair](../proofs/plaquette-healing.md) at `a5d45380a685`. Initial HEAD was `406ad256106deb59977e536cadcb4ac7ac72dfd3`, subsequently `5fddd596c9d8a7f5c2f6949f721ad40a1c709d93`. The [single-grid implication](../proofs/retained-gap.md) examined below had hash prefix `42525ea6aa81`. I import the stated inputs from the [November formal source](https://github.com/yang-mills-group/OpenAI-YM-20261104/tree/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM), Apache 2.0 with notices, via those analyses. No fresh kernel replay or claim of priority.

## 1. Scope and idea

Use the full periodic four-cube of side $P_pD_N$ in fine sites, normalized probability Haar, Wilson action with price $1-\operatorname{ReTr}(U_f)/d_{\rm rep}$ and actual $\beta_{NpN}$, followed by the matched random blocking kernels down to fixed sufficiently fine $k$. The group is compact connected simply connected simple in the prescribed faithful unitary representation. Keep all sectors, time last, with time reflection at zero conjugating the value and inverting reversed links. Nothing here projects onto a phase or the physical vacuum. Denote the retained law by $\mu$, the spacing by $\ell_0/D_k$, and use $X,l,M,t,\theta,u,B_*,\sigma$ as in §§1–3 of the shell proof. Distances through §2 are nearest-neighbour site distances, with links assigned to their positive tails. All estimates are before removing the cutoff.

Let $Y=(V,V')$ consist of two **independent** samples from $\mu$. Write $\iota$ for global interchange. Reveal first the union $U$ of the two lists of hot faces ($r_f>c_{\rm rep}t$). This is a list of local constraints on pairs. Its law has all-subset price $K=l^3/3-\log 2$ by the shell calculation. The conditional pair law is still invariant under $\iota$. Thus even if $U$ carries slow information, for disjoint observations $A,B$ and bounded functions $f,g$ on them,
\[
 2\operatorname{Cov}_\mu(f,g)
 =\mathbb E[(f(V)-f(V'))(g(V)-g(V'))].                         \tag{1}
\]
Each odd difference has conditional mean zero given $U$. This also works after revealing any further interchange-invariant auxiliary data with invariant joint distribution. Keeping a **labelled** list of the two hot sets would spoil that argument.

The immediate difficulty is that the signed vacuum gas still couples the two sides of arbitrarily thick layers. Dropping it at one fixed radius gives an additive error at every attempted crossing. Instead I telescope its actual logarithm in the *order of restoration*, prove local oscillation bounds for the increments and randomize only small remainders. This yields exact conditional independence once all active factors have been cut.

## 2. Localizing a restoration price

For each fixed union mask make the common disjoint repair components $B_i$, of sizes $b_i\le B_* n_i$, with the prescribed common cubulation. Use the same [local Borel filling rule](../proofs/plaquette-healing.md#4-ratios-and-exceptional-sets) in each copy from its own boundary, as allowed by pointwise positivity. A component present only because of the other copy is filled too. Order components by their least vertex in a fixed total order. Define a paired function at that vertex $y$ by
\[
 \phi_y(Y)=\sum_{Z=V,V'}\left[\log W(Z^{\le i})-\log W(Z^{< i})\right],
 \qquad \phi_y=0\ \text{at all other vertices}.                   \tag{2}
\]
The superscripts give the restored components, and $W$ is the full forced vacuum sum. Each summand has magnitude at most $u b_i$. Their sum over $y$ is $\log W(V)+\log W(V')$ since $W=1$ at full repair. These increments are interchange invariant.

Put $\epsilon=X^{-2}$. Let $R_y$ be the maximum cardinality of a connected vertex set $T\ni y$ with more than $\epsilon|T|$ hot union faces based there, zero for no such set. Eventually $2 B_*\epsilon\le\theta/[8(\sigma+2u)]$, with room to spare. For $r\ge X^3$ the following estimate is useful, **even for different external union masks**,
\[
 \left|\phi_y(Y)-\phi_y(\widetilde Y)\right|\le C e^{-c\theta r}
 \quad\text{if both }R_y<r/32
 \text{ and the paired links agree in the ball of radius }r.       \tag{3}
\]
We include the outward links of the boundary vertices in that ball.

Here are details of the comparison.

* Any component meeting the radius-$r/3$ ball and reaching outside the radius-$r/2$ ball would give a violating set. Join it to $y$ by a shortest path, adding at most $r/3+1$ sites to a footprint of at least $r/6$. It contains at least $b_i/B_*$ hot faces. Thus all components meeting the smaller ball coincide, including their boundary, anchor order relative to $y$, and fillings. The extra read distance to decide the box selection is $O(t^{-1/2})\ll r$. The component anchored at $y$, if any, itself has $b_i<r/32$ by the same test. This also decides whether there is such an anchor.
* Compare one of the two summands at a time. Use one variable per earlier common component, separate variables for unmatched earlier components and **one** variable for $i$. Form the two square-zero polynomials $P,Q$ of [the swap argument](../proofs/coarse-shield.md#3-two-copies-with-a-common-exterior). For each monomial restore precisely the indicated earlier components in the backgrounds to which they belong. Its $i$ variable restores $i$ in the first background only for $P$, in the second only for $Q$. In each polynomial take the product of the two complete $W$ values. Unused later components stay filled. The empty coefficient is one. The ratio of the full coefficients gives the exponential of the difference of the two log increments in this comparison.
* The unmarked rooted bound of [signed locality, §3](../proofs/signed-locality.md#3-why-the-new-logarithm-is-local) applies. Each site meets at most two retention footprints. Restoring a variable can change just one copy, as for an unmatched variable. All demands still lie on restored atoms. In $\log P-\log Q$ every surviving cluster includes $i$ since setting its variable to zero gives identical polynomials. Every cluster wholly inside the radius-$r/4$ ball cancels by interchange of the two backgrounds. This uses matching **filled** data as well as the matched variables. Every other contributing cluster has a connected hull union $T\ni y$ with $|T|\ge r/4$, additive size $h\ge|T|$, and total retained size $b(J)\le 2 B_*\epsilon |T|$ by the two sparse events. Charges in each list use distinct faces. A common variable need be counted only once.
* The rooted coefficient bound at $y$ is $2\theta$ with weights $e^{-\sigma b(J)+\theta h}$. Undoing the defect weight and paying $e^{2u b(J)}$ for the ratios of deleted indices costs at most $e^{\theta h/8}$. As in (7) of the shell proof extract the full coefficient in **both** directions using $P=Q\exp(\log P-\log Q)$ and its reverse. The absolute logarithm is bounded by $2\theta e^{-\theta r/8}$ for each comparison. This proves (3) without a logarithm of a gas with a hole.

### A genuinely local choice of the short coefficients

Here is how to construct an interchange-invariant $F_{y,r}$ with the error of (3) on $R_y<r/32$. This avoids computing a conditional average over completions on the whole torus. At a radius covering the torus take $F_{y,r}=\phi_y$. For other radii use the following steps.

1. Keep only the earlier components meeting the radius-$r/8$ ball. On the stated sparse event they are contained within radius $r/4$, by the same shortest-path test. Compute the increment for $i$ with all other earlier components left **filled**. If no component is anchored at $y$ take zero. For comparison with (2) use the preceding proof on the identical pair of backgrounds but with the discarded earlier variables operating only on the full-list side. Clusters containing $i$ inside radius $r/8$ still cancel by exchange. Thus this modification costs $C e^{-c\theta r}$. At this step the full gas on the partially restored field is still used.
2. For each of the resulting four complete $W$ values retain only forced labels with entire read footprint inside radius $r/2$. This is a cut on the **labels**, keeping all demands. To justify it, fix one value with restoration list $J_0$ and use the unmarked polynomial $P=\sum_{J\subseteq J_0}x^J W_J$ for one copy. Define $Q$ by the cut labels on the same restored fields. Both have empty coefficient one. Every term of $L=\log Q-\log P$ after cancellation involves an omitted label. A valid omitted label has a nonempty inventory and hence hits a restored component within radius $r/4$. Its connected hull reaches outside radius $r/2$. The whole cluster has additive size $h\ge r/4$. Join its hull union to $y$ at the contact by a path of length at most $r/4$. The enlarged connected set has size between $r/4$ and $2h+1$. Thus $b(J)\le B_*\epsilon(2h+1)$ for its retention variables. As before the spare exponent covers $(\sigma+2u)b(J)$. Sum the rooted bounds over the $O(r^4)$ possible inner contacts. This gives, eventually,
\[
     \sum_{J\ne\varnothing}|[x^J]L|e^{u b(J)}
           \le C r^4\theta e^{-\theta r/8}=:z_r<1/4 .
\]
Only $P$ needs the actual positive deletion ratios. Extracting $[x^{J_0}]$ from $(e^L-1)P$ gives
\[
 \left|[x^{J_0}]Q/[x^{J_0}]P-1\right|\le e^{z_r}-1 .
\]
In particular the cut value is positive for real coefficients, and using its real part also works if one allows complex decompositions. Its log differs from the desired log by $O(z_r)$. When $J_0$ is empty both values are one. The polynomial cost is absorbed in a smaller exponential rate since $r\ge X^3$.
3. These cut sums use the union mask near $y$, the components in step 1, the component of $y$ and filled data for other reads up to radius $r/2$. The common fixed cubulation, local box selection and local filling rule give those reads within radius $r$, even for a component meeting the cut. A selection which cannot be certified within the window, a nonpositive cut value or any failed local test can be assigned output zero. Clip the resulting **paired** increment to $[-2ur,2ur]$. On the sparse event the tests above pass and clipping cannot increase the error, since $b_i<r/32$. Elsewhere the output is just a bounded local function. No check of the global sparse event is used to evaluate it.

The short coefficients may still depend on the cutoff and period through the supplied activities. The finite patch calculation uses their restrictions and absolutely summable label series. It does not assert an effective numerical algorithm for the existential source data.

## 3. A positive local representation with rare long interactions

Partition each coordinate into intervals of lengths $b$ to $2b$, where $b\ge X^3$ is a fixed integer in retained sites. Work at large enough periods. Tiles carry all paired links based there, with max distance on the periodic tile lattice. Let $r_j=2^j b$, stopping as soon as the whole torus is covered. For the regular exponents assign each term to one of its read sites and group there. The tail beyond radius $r$ is bounded by $C U_k e^{-\lambda r}$ per site by (3) of the shell proof, with an inessential one-link adjustment. Denote the paired truncation by $E_{y,r}$ and put $H_{y,j}=E_{y,r_j}+F_{y,r_j}$.

With $U$ fixed, start each telescope at the first $j_y$ with $r_{j_y}>32R_y$, or the terminal index if earlier. Then its contribution is
\[
 H_{y,j_y}+\sum_{j>j_y}(H_{y,j}-H_{y,j-1}),\qquad
 |H_{y,j}-H_{y,j-1}|\le a_j=C(1+U_k)e^{-c'\theta r_{j-1}}.        \tag{4}
\]
Choose $c'$ below the regular and forced rates in units of $\theta$. The inequalities hold on the fibre, using the smaller rate above. In particular a terminal exact value after a sparse truncation obeys the same difference bound. Although $j_y$ can be nonlocal, it is deterministic given $U$.

For each tail difference $d$ use the two nonnegative summands
\[
                         e^d=e^{-a_j}+(e^d-e^{-a_j}).              \tag{5}
\]
The second activates a factor in the radius-$r_j$ ball. Off the fibre, or on a Haar-null exceptional set, use the positive part for that second summand. This is a local definition and costs nothing on the pair law. Given $Y$, draw activations independently with probabilities $1-e^{-a_j-d}\le2a_j$. Expose their indices together with $U$, writing $\mathcal E$ for this environment. The resulting joint law remains interchange invariant. Given $\mathcal E$, the pair density factors exactly into

1. the local constraints defining the bits of $U$,
2. the initial $e^{H_{y,j_y}}$ and
3. the active factors of (5).

Inactive factors are constants. The conditional density may vanish, but conditioning on feasible pins gives the usual component factorization by direct integration. There is no unpriced conditioning on the event that no factors were active. Additional prescribed **local**, finite-valued, interchange-invariant labels of $Y$ may be exposed at the outset if their constraint factors are included throughout, including in the test below.

Call all starts $j_y>0$ and all active tails **long**. Record each as a ball of radius $s=2^j$ in units of $b$, based at its tile. A start at $j>0$ requires $R_y\ge r_j/64$. Its witnessing connected set has size $\le r_j$ except possibly at the terminal index. In that case the whole torus is within the ball. In either case count witnesses *inside* the radius-$r_j$ ball. Include an extra site layer for face reads. For disjoint such enlarged balls, specified start events cost at most
\[
                  \prod_i 2 e^{-(K/2)\epsilon r_{j_i}/64}.        \tag{6}
\]
Indeed the depth-first enumeration in [the independent calculation, (12)](coarse-shield.md#4-exposure-constants-and-short-distances) orders $n\ge\epsilon r_j/64$ distinct hot faces at total travel at most $2n/\epsilon$. The count times their probability is at most $(486e^2\epsilon^{-4}e^{-K})^n$. Across disjoint witnesses the lists are distinct jointly, so the same sum multiplies, with no independence of $U$ needed. Impose any further specified tail activations by conditioning on the fields and paying $2a_j$ each. Summing over $O(b^4)$ possible sites in a prescribed tile and the two types gives price at most $e^{-\Lambda s}$ per ball for disjoint enlarged balls. Here $\Lambda$ can be made as large as any fixed constant by taking $b$ sufficiently large at fixed $k$, since $K\epsilon b$ and $\theta b$ dominate $\log b$. This proves a joint **length** price. A volume price for the long balls would not follow.

## 4. The additional test at one scale

Fix a short interaction diameter $w$ in tiles, for example 6 for the radius-$b$ truncations and the face constraints alone. Increase it for any auxiliary local labels. Fix $a>w$ in tiles. For a tile $x$ let $Q$ be the ball of radius $a$ about $x$, $S$ its outer $w$-collar. For the test use **only** the short factors, namely $e^{H_{y,0}}$ at every site and all local constraints, taking those meeting $Q$. No active tail or mask-dependent choice of start occurs in this test. Read the constraint bits from the actual $Y$. All field inputs lie in $Q\cup S$.

For any $P\subseteq Q\setminus\{x\}$ hold the paired tiles in $P$ at $Y_P$. Hold $S$ at $v$. Integrate the product of the stated factors over $Q\setminus P$ against product Haar and normalize. Call the resulting marginal on the paired tile $x$ the kernel $L_{x,P}(v)$. Use the essential diameter over $v$ with positive normalizer, against product Haar there. An empty feasibility set can be assigned diameter one. Put
\[
 W_x(Y)=\max_{P\subseteq Q\setminus\{x\}}
       \mathop{\rm ess\,sup}_{v,v'}
       \|L_{x,P}(v)-L_{x,P}(v')\|_{\rm TV}.                       \tag{7}
\]
TV means $\sup_E|p(E)-q(E)|$. All pins including their locations are local. The maximum is finite, and measurability follows by integrating the density differences and testing rational thresholds for positive Haar measure. No exterior of the actual torus has to be simulated to evaluate these kernels once the short coefficients are given. In particular the conditional law on an arbitrary perforated infinite region is **not** a kernel in (7).

Choose $h>a+w+1$, an integer, and a fixed $d_0\ge 2(a+w)+2$. A sufficient new input for small $q$ and large $\Lambda$ is
\[
 \Pr_{\mu^2}\{ W_x(Y)>q \ \forall x\in F\}\le e^{-\Lambda|F|}
 \quad\text{for every prescribed family of tiles at mutual distance }
 >d_0.                                                           \tag{8}
\]
The constants required below depend only on $w,a,h,d_0$. The same $b$ must pay (6) and pass (8). The criterion only needs these estimates on the chosen sequence of Wilson parents. It is enough to give majorizing local bad events. There is no supremum over the values of $Y_P$ or the local constraint record in (8). The test can tolerate arbitrarily poor responses on an exceptional family. In particular it does not demand uniformity under every imposed physical boundary condition. **Within** a realized record and choice of common pins it does require robustness against the free outer collar. With no extra labels and an uninformative local mask, the $P=\varnothing$ term can still be a strong boundary test. This distinction matters.

Three ways to assess the input follow.

* **Using only the existing hot price for the exceptions.** Suppose the finite patch estimate $W_x\le q$ holds except if at least $m$ among a list of at most $n$ faces in $Q\cup S$ are hot in the union. Use faces wholly in that patch and $1\le m\le n$. For separated patches the lists are disjoint. The union bound over witness subsets gives (8) as soon as $m[K-\log(e n/m)]\ge\Lambda$. For fixed $a,w,d_0,h$ and $b$ polynomial in $X$, even $m=1$ suffices eventually. At an infrared choice of $b$ the number of faces can be enormous and one must allow many hot faces or use another estimate. The case $m=1$ at a microscopic scale has no presumed physical plausibility.
* A single replicated price can supply (8). Suppose an admitted reflection board has pitch $Q_*$ in retained sites with the entire local bad event fitting with the [blocking room](coarse-flags.md#3-localizing-the-energy-without-a-dilution-by-the-cell-volume) in the central half of each chamber. Take $d_0 b>3Q_*$. For any separated list choose a common translated board on which at least a fixed fraction $c_*$ of the centers fit with that room, by averaging the offset. Use distinct chambers and the inverse signed images of each local test. Suppose the indicator has a gauge-invariant majorant valued in $[0,1]$ whose fully disseminated expectation to the reciprocal chamber count is at most $e^{-\Lambda/c_*}$ for every allowed placement and shape. The original Wilson chessboard bound applied to two independent copies gives (8). Reflection positivity tensorizes, and the two independent blocking cones factor between chambers exactly as for a single copy. The translated board can equivalently be implemented by translating the tests on the law. No such board or price is implicit for an arbitrary $b$. The disseminated average need not equal the one-patch mean.
* One can test a **mean** response if a local comparison cost is included. Enlarge the patch by a further $w$-collar $S'$ and permit actual common pins also in $S$. Disintegrate first over the still free variables of $S$. Use any reference probability $\pi$ there, for instance normalized product Haar. For fixed $S'$ values $u$, use the short factors meeting $Q\cup S$ to compute the normalized law $\rho_u$ of the free variables in $S$, with all specified pins. For any probability $L_*$ on $x$, a sufficient bound on the distance between the resulting two $x$ marginals is
\[
  2\left(\int\|L_{x,P}(v)-L_*\|_{\rm TV}^2\,d\pi(v)\right)^{1/2}
       \mathop{\rm ess\,sup}_{u}\|d\rho_u/d\pi\|_2.              \tag{9}
\]
  Here $v$ includes the fixed $S$ pins, the essential supremum uses feasible $u$ and missing domination costs infinity. Extend $L$ arbitrarily on infeasible $v$. Conditional factorization and Cauchy–Schwarz prove (9). One can use (9) in (7) for the enlarged box, with the corresponding increase of $h,d_0$ and test support. The density cost can be prohibitive. Simply omitting it assumes the unexplored boundary still has the reference law after a history of disagreements.

## 5. Coupling and the absence of a residual

Condition on $\mathcal E$ from §3. Enlarge $A$ to full tiles. Draw $Y_A$ from its actual conditional law. Couple the two conditional pair laws given $Y_A$ and $\iota Y_A$, respectively. They are global interchanges in distribution. The goal is to make these systems **agree** at $B$. Within one system its first and second replicas need not agree anywhere. Write $D$ for an increasing set of tiles containing all revealed discrepancies, initially $A$.

For every long factor of scale $s$ put a ball of radius $4s$ about its tile. This contains the footprint, the possible witness in (6) with face margin and, for a long start, the missing short footprint. Repeat the following finite procedure.

1. Whenever such a ball has distance at most $3h+3w$ from $D$, add its whole ball to $D$, iterating to closure. One may leave these newly covered tiles unobserved. A ball already contained in $D$ requires no action.
2. Pick any as yet unobserved tile $x$ at distance in $[h,h+w]$ from $D$, in a deterministic order. If none exists, stop. Couple its two conditional marginals maximally, adding $x$ to $D$ only on disagreement. Return to step 1.

The patch $Q\cup S$ of every query lies outside $D$ and avoids every long ball. In particular each short start required for the local kernel is present. Pins already revealed in $Q$ have identical values in the two systems. Conditional on the outside of $Q$, the free interior therefore has exactly the law of (7). Previously pinned tiles in $S$ may restrict the mixture over $v$. For almost all realized pins the diameter estimate still holds, by Fubini on the product of **free** collar coordinates and pinned coordinates. More explicitly a family of kernels with essential pairwise diameter $q$ has a full-measure set of values of diameter at most $q$ by separability of $L^1$ of the tile Haar law. Restrict to typical sections of this set. There are only finitely many choices of pin subsets, masks and environments per torus. Each system's own full sample has the original marginal on averaging, so no null section can be selected with positive probability. Thus the disagreement probability is at most $q$ whenever $W_x(Y)\le q$ for the first system's eventual sample. For this inference only the actual pin subset in (7) is used and its particular diameter is known before querying $x$.

Use a fresh uniform coin indexed by the tile for the agreement decision, disagreement occurring if it is below the actual TV. Then sample from the common or residual densities. Consequently each queried discrepancy is contained in the union of the two events
\[
                  \{U_x^{\rm coin}\le q\}\quad\text{or}\quad
                  \{W_x(Y)>q\}.                                   \tag{10}
\]
The coins are iid before the experiment. They need not be independent of the resulting $Y$. This construction preserves the claimed marginals under adaptive reveal. Indeed from every joint history the continuation for either system has its specified conditional distribution by backwards induction on the number of unexposed tiles. In the induction step the chosen tile has the correct one-system marginal, and integrating its own conditional continuation recovers the previous one-system law. This also justifies using (8) on the eventual first sample, without conditioning rare events on the exploration.

At stopping every tile in the indicated band is a common pin. The unobserved regions at distance $<h$ and $>h+w$ cannot share a short factor. Each long ball is either contained in $D$ or farther than $3h+3w$ from it. The factors on the far region thus have exactly the same pinned data in the two systems. Draw that region identically by direct factorization, then complete the near regions using their own laws. No discrepancy can reach $B$ unless $D$ comes within $h+w$ of it. This is an exact stopping statement, including on the giant-ball event.

## 6. Counting without charging a large ball repeatedly

Here is one explicit, deliberately loose choice of constants. Let $H=10(h+w+d_0+2)$, and give each long ball the enlarged radius $Hs$. Give each discrepancy of (10) radius $H$ and size $s=1$. Use the tile max metric. Whenever the exploration reaches within $h+w$ of $B$ there is an overlapping chain of these enlarged balls from one tile of $A$ to one of $B$, apart from the trivial distance $\le h+w$. This follows at each addition from the distance allowed to the previous $D$, including at the last step by the remaining radius margin.

From the finite collection take disjoint closed balls greedily in decreasing size, removing all that meet each selected ball. Tripling the selected radii covers the old balls, each removed ball inside the triple of its eliminator. The original chain therefore gives a chain of triples, which can be shortened to have distinct centers. For any fixed such chain the selected **untripled** balls are disjoint. In particular the events for its three types of center have the joint bound
\[
 \Pr(\text{specified balls occur})\le
 \left(e^{-\Lambda\sum_{\rm long}s}\,
       e^{-\Lambda N_{\rm bad}}\,q^{N_{\rm coin}}\right)^{1/3}.               \tag{11}
\]
Here $N_{\rm bad}$ and $N_{\rm coin}$ count the respective types. Apply Hölder to the three groups, (6) with its stated site sum, (8) and the iid coin law. There is no independence assumption between these groups. The radius budget to reach tile distance $d$ satisfies $6H\sum s\ge d$.

For example take $q\le e^{-\Lambda}$ and choose $\Lambda$ large enough that
\[
 \sum_{s\ge1}3(13H)^4(1+s)^8e^{-(\Lambda/3-1)s}<1/2.                     \tag{12}
\]
For a prescribed starting tile the first center has at most $(6Hs_1+1)^4$ choices. A next one has at most $(6H(s_i+s_{i+1})+1)^4$ choices. Each size therefore incurs at most the polynomial in (12) and there are at most three types. Pull $e^{-d/(6H)}$ out of (11), then sum the remaining geometric series using (12). Counting all chains for this upper bound is legitimate **after** applying (11) to the disjoint ones. Counting each tile inside a rare giant ball as separately rare would be incorrect.

### Ordinary mixing and information per length

The same count **starting at any one target tile** $z$ bounds the chance of discrepancy there by $C e^{-d(z,A)/(6H)}$, without a factor for the size of $A$. Indeed read the chain of triples backwards from $z$, stopping at any hit on $A$. The last center has no prescribed position and was already summed in the chain bound. This holds in one coupling of the entire system.

Let $n_A$ be the number of tiles meeting $A$. Write $Y=(V,V')$ and $\widehat Y=(\widehat V,\widehat V')$ for the two conditional systems in §5. Given the initial pins and environment, $\widehat Y$ has the distribution of $\iota Y$. Consequently $(V_A,\widehat V_B)$ has the same unconditional law as $(V_A,V'_B)$, namely $\mu_A\mu_B$. The union bound on target tiles gives
\[
 \|\mu_{AB}-\mu_A\mu_B\|_{\rm TV}
 \le C \sum_{z\text{ meeting }B}e^{-d(z,A)/(6H)}.
\]
The same estimate with the sides interchanged follows by repeating the construction in the other direction. This implies
\[
 \boxed{\ |\operatorname{Cov}_\mu(f,g)|
 \le C\|f\|_\infty\|g\|_\infty
        \min(n_A,n_B) e^{-d/(6H)}.\ }                              \tag{13}
\]
Here $d$ is the minimum periodic max distance **in tiles** between the support sets. The swapped bound uses the same inputs with the roles reversed. This argument also controls the probability of a failure of the coupling of the entire far region. It does not use a finite-volume stochastic spectral gap.

There is a sharper entropy conclusion than one gets by multiplying the last TV estimate by a bound for the *whole* log density. Put $L=\log(p_{AB}/(p_Ap_B))$. The [finite-energy estimate](../proofs/coarse-shield.md#2-what-is-used-from-the-construction) survives marginalization and gives oscillation $\le 2 C X$ in any one observed link of $B$. By telescoping **only changed links**,
\[
 \begin{split}
 I_\mu(A:B)+D_{\rm KL}(\mu_A\mu_B\Vert\mu_{AB})
 &=\mathbb E[L(V_A,V_B)-L(V_A,\widehat V_B)]\\
 &\le C'X\sum_{e\in B} e^{-d(z(e),A)/(6H)},
 \end{split}\tag{14}
\]
where $z(e)$ is the tile of the positive tail. This comparison uses actual positive marginals even along the telescoping path. It does not require hybrid values to satisfy a prescribed mask. There is also the reversed-side bound. In particular at fixed $k$ the [two-strip test](../proofs/coarse-line.md#1-the-test) gets $I_{k,N,p}(J,s)/J\le C_k e^{-sD_k/(12Hb)}$ once the period is long enough at fixed $s$. This alone does not give the common rate at cofinally many levels required by that test.

**Quantifiers.** Fix one sufficiently fine $k$, then $a,w,h,d_0,b,\Lambda,q$ as above, independently of $N,p$. Uniform success of (8) along the matched iterated refinement suffices. Pass (13) for each fixed continuous cylinder first along $N\to\infty$ at each selected period, then along those periods to the one retained law. The environment itself need not converge. Each tile has side at most $2b$, so fixed supports separated by $n$ reference time units have $d\ge nD_k/(2b)-O_{f,g,k,b}(1)$ eventually. Translation invariance of the actual law kills the mean of a time difference. Thus on [the single-grid test, (2)](../proofs/retained-gap.md#1-the-one-remaining-dynamical-hypothesis-of-this-test) one may take $m=D_k/(12Hb)$, independent of degree and support. With **all** the other hypotheses of that argument, this gives its conditional lower bound $\min(m,D_k/(4X^2))/(2\ell_0)$ above the physical vacuum in each covered phase. Ordinary clustering is stronger than the difference test, which can tolerate a mixture of stationary means. No identification of the retained random field with the complete physical observable algebra enters (13).

## 7. Why one ordinary mean can be misleading

Fix any finite patch size and any tolerance. Consider two-dimensional periodic square Ising spins with weight
\[
         \exp\{J\sum_{i\sim j}\sigma_i\sigma_j+
                      c\,n^{-2}\sum_i\sigma_i\}
\]
on side $n$, $c>0$ fixed before taking $n\to\infty$. Independent copies on coordinate planes give a four-dimensional local example. All conditional shields at range beyond one are exact, single-spin log oscillations are bounded by $8J+2c$, and the hot list can be empty. The regular action has finite range. The vanishing field per site only selects a bias between phases.

For completeness, at zero field $\sup_{i,j}\Pr(\sigma_i\ne\sigma_j)\le\eta(J)$ uniformly for $n\ge5$, with $\eta(J)\to0$. Decompose the dual disagreement edges into edge-disjoint simple cycles by even degree. A fixed simple contractible cycle of length $l$ costs at most $e^{-2Jl}$ by flipping its inside. Those separating the two sites enclose one in a lifted disk and number at most $C(l+1)^2 4^l$, by rooting a lift within $l$ of that site. If noncontractible cycles occur, the collection of **all** such cycles is a cut mod two, since the entire disagreement set is one and the contractible cycles are cuts. Equivalently every primal loop crosses that collection evenly, giving a well-defined spin flip by crossing parity from a base site. Flipping prices any fixed such collection by $e^{-2J\sum l}$. Each of these cycles has length at least $n$. Dropping compatibility in the count gives a geometric sum in $\sum_{l\ge n} C n^2 4^l e^{-2Jl}$, uniformly small for large $J$. If the spins disagree and there are no noncontractible cycles, at least one contractible cycle separates them. This proves the estimate.

With the tilt the pair disagreement is at most $e^{2c}\eta(J)$. At zero field the mean fraction disagreeing with $\sigma_i$ is at most $\eta(J)$. Except with probability $4\eta(J)$ that fraction is below $1/4$. On this event the magnetization per site has the sign of $\sigma_i$ and magnitude at least $1/2$. Hence the tilted minority probability $p=\Pr(\sigma_i=-1)$ satisfies
\[
     e^{-2c}/2\le p\le
        (e^{-c/2}+4e^c\eta(J))/[(1/2-4\eta(J))e^{c/2}].
\]
Choose $c$ large, then $J$ sufficiently large. The probability that a specified patch of $m_0$ spins is not all plus is at most $m_0p$, arbitrarily small. The mean TV between its posterior given **any** exterior observation and its marginal is at most $2m_0p$ by comparison to the all-plus atom. Its mutual information with any exterior is at most $m_0$ times binary entropy at $p$. Yet
\[
 \operatorname{Cov}(\sigma_i,\sigma_j)
 =4p(1-p)-2\Pr(\sigma_i\ne\sigma_j)
 \ge 4p(1-p)-2e^{2c}\eta(J)>0
\]
uniformly to divergent separation in a plane. This is an obstruction to a universal small-mean claim at any *prescribed* finite scale. A static phase covariance can disappear in a time difference, so this example addresses ordinary mixing. It does not exclude thresholds involving additional information about the action. Joint typicality of the rare phase over a large array fails dramatically. An independent invisible critical spectator would likewise evade tests of just one favored local probe. The criterion (7) reads whole paired tiles. For a product field without constraints or long interactions $W_x=0$, and (8) holds identically.

**Gapless check.** For a four-dimensional periodic real Gaussian field with precision $-\Delta+n^{-2}$ on side $n$, the shell is exact by nearest-neighbour factorization. At fixed patch size and no prior pins the central conditional mean can be shifted without bound by increasing the constant boundary value. The inverse interior precision has positive entries by the killed-walk series, and the covariance is independent of the boundary. Thus (7) is one. In the infinite-volume massless limit the covariance at time $j$ is
\[
 C(j)=\int_{[-\pi,\pi]^3}\frac{d^3p}{(2\pi)^3}
       \frac{e^{-jE(p)}}{2\sinh E(p)},\qquad
 \cosh E(p)=1+\sum_{i=1}^3(1-\cos p_i).
\]
Indeed the four-dimensional Riemann sums converge by the integrable inverse-square majorant near zero (the zero mode contributes $n^{-2}$), and the time coefficient solves the one-dimensional second-order Green recurrence. Integrating $|p|\le 1/j$ gives $C(j)\ge c/j^2$. The bounded sign-sensitive probe $\sin\phi$ has covariance $e^{-C(0)}\sinh C(j)$ by the Gaussian characteristic function. Adjoining this independent component to a well-mixing field leaves that field's own probes unchanged and forces the full-tile diameter to one. This noncompact example checks the logic of the test, outside the Wilson energy hypotheses.

**A nonuniform example passing the test.** On a degree-eight nearest-neighbour lattice use bits $\eta_i$ and spins $\sigma_i$ with weight
\[
    \rho^{\sum_i\eta_i}\exp\!\left(J\sum_{i\sim j}
                   \eta_i\eta_j\sigma_i\sigma_j\right).
\]
There are no long factors. Reveal the number $\eta_i+\eta'_i$ of active bits at each site. This is a local interchange-invariant label. If it vanishes throughout a target tile, that tile is a product of free signs and deterministic inactive bits regardless of the pins or collar. For any prescribed distinct sites in the two samples, joint activation costs at most $(\rho e^{8J})^{\#\text{sites}}$ by the one-site conditional odds and iteration. Thus the exceptional tiles in (8) cost at most $2(2b)^4\rho e^{8J}$ each. Fix the patch and $J$, then take $\rho$ sufficiently small. Yet conditional on all local counts being two the two copies have ordinary Ising interactions there. With both copies active in the collar and fields pinned all plus versus all minus, the no-pin diameter approaches one as $J$ increases. This follows by the two unique fixed-boundary ground states in the finite patch. All such records have positive probability at finite parameters. Hence the price condition permits worst-case finite-patch responses that a uniform small-diameter test would forbid.

## 8. Relation to existing methods and open work

[Van den Berg and Maes, Theorem 2](https://projecteuclid.org/journals/annals-of-probability/volume-22/issue-2/Disagreement-Percolation-in-the-Study-of-Markov-Fields/10.1214/aop/1176988728.pdf#page=6) couple along disagreements for Markov fields. [Weitz](https://www.drorweitz.com/ac/pubs/unique_cond.pdf) gives finite influence criteria based on block couplings. [Galves, Garcia, Löcherbach and Orlandi](https://arxiv.org/abs/1008.2740) decompose infinite-range update rates into local rates. Here (4)–(5) decompose the *static pair density*, retaining exact local constraints. [Fröhlich, Israel, Lieb and Simon](https://www.math.caltech.edu/SimonPapers/93.pdf#page=19) give the classical chessboard method. I use these comparisons for context, with the arguments above given separately. No external code or text is imported.

The most useful independent checks would target the two different masks in (3), the exact short kernel after conditioning on $\mathcal E$, feasible sections under adaptive pins and the length count (11). The actual missing Wilson estimate is a short-box mixing test such as (8). A promising relaxation would replace the free-collar robustness by a priced local density comparison sharper than (9). The shielding, rarity and signed norms alone give no such estimate. A constant additive allowance per query, or a conditional estimate under a fictitious independently drawn exterior, would not suffice for the proof above.

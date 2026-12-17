# Signed forced gases under local healing

**Independent adversarial review, 16 December 2026.** I examined the proposed zero-activity replica argument in the task brief at checkout `0374a66b9c646ff0dc98600d4d36eea4eda7ea10`, before reading any parallel proof. This is an analytic, conditional argument. There is no kernel verification here.

**Verdict.** The mixed coefficient decays under local independent healing and a quantitative connected-set sparsity condition below. The proposed diagonal replica log works. A comparison of two single coefficients also works, even with different repairs and different defect partitions. For that comparison I use a swap at the two *original* fields before introducing two independent sets of retention variables. The ratio estimates are needed only with the full field in the denominator. No lower bound for a signed gas with artificial exclusions is used.

The qualification about geometry matters. Enlarging a graph by an arbitrary amount to make its defect fraction small gives a false statement. Section 5 gives a control. The estimates here concern densities at a fixed finite lattice level in native sites. They apply to any gauge group for which the hypotheses hold and require no positivity of individual labels. They establish neither the healing and rarity hypotheses for Wilson fields nor a physical time correlation or spectral bound.

## 1. Precise version tested

Use a finite nearest-neighbor four-dimensional torus, with graph distance $d$. The same proof works in a box with the indicated cover and path bounds. Strip off the entire unmarked regular exponential, including the scalar, before taking any ratio. Use commuting square-zero markers. Write

$$
 H_A(z)=\exp\left(\sum_\nu z^{T_\nu} F_\nu(V^A)\right)
 \sum_{b\ \mathrm{adm}(V^A)}\prod_{\alpha\in b}
 \left(K_\alpha(V^A)+\sum_\xi z^{T_{\alpha,\xi}} K_{\alpha,\xi}(V^A)\right),
 \qquad W(A)=H_A(0).
$$

Here $z^T=\prod_{j\in T}z_j$. The regular terms include masks, canonical terms and single scalar units. A unit may be placed at its source. All marked supports contain all their anchors, and all marks are nonempty. Include alternatives on labels with zero vacuum coefficient. Forced supports in each replica are disjoint and their recorded nonempty flag subsets partition the actual bad set. The original supports determine exclusions throughout. A larger read neighborhood used for bounds never changes a hard-core test.

* With index set $I$, $V^I$ is the given field. There are disjoint, nonempty $D_i$, with $m_i=|D_i|$. Each has a connected hull containing it of at most $q m_i$ sites, $q\ge1$. Connected regions allow $q=1$. Use the actual spatial cost of connecting separated pieces if necessary.
* Independent healing means **local dependence on the switches**. One sufficient realization toggles fixed replacement data inside each $D_i$ and leaves the exterior unchanged. For every $A\subseteq I$, $\mathrm{Bad}(V^A)\subseteq\bigcup_{i\in A}D_i$. Flag values inside a retained region may vary with other nearby switches. More generally the proof needs the following local read rule. Thicken each label support $X$ and each $D_i$ by a fixed maximum-norm radius $h$, writing $Y_e$ for these footprints. A label reads only switches whose footprints intersect its own. The flags on a retained region read only switches meeting its footprint in this sense. Include every dependency, also external plaquette reads, in this convention. Use a common indexed local family for all fields, encoding absence or changes in eligibility by zero values and keeping all support histories. Existence of unrelated completions for each subset alone gives no such rule.
* Assume $W(I)>0$ and
  $$
  |W(I\setminus B)|/W(I)\le \exp\left(u\sum_{i\in B}m_i\right),\qquad u\ge0.
  $$
  The stronger hypotheses in the question imply this. $W(\varnothing)=1$ by nonempty flags. No ratios of marked terms to individual vacuum labels are needed.
* Each ordinary occurrence $e$ (regular or forced, either replica, excluding switches) has cost $n_e=d_r(X_e)\ge1$, the connected cover number by maximum-norm balls of integer radius $r$. Use a common exponent $a>0$ and uniform absolute bounds $b_e^0$ on its coefficient, predicates included. Let $J_0,J_1$ bound, respectively for unmarked and marked occurrences in the two copies **combined**,
  $$
   \sup_p \sum_{e:p\in Y_e} b_e^0 e^{a n_e}.
  $$
  The vacuum bound follows from the site-hit norm with at most the halo volume factor per copy. The marked bound follows from the anchored sums with the given positive marker radii undone, including the scalar and local terms. It may be arbitrarily large. A uniform decay assertion needs uniform budgets, or the explicit prefactor below must be retained.

For the mixed coefficient set $d_*=d(o_1,o_2)$. For every connected site set $S$ containing the two anchors require
$$
  \sum_{i:D_i\subseteq S}m_i\le M_0+\rho |S|. \tag{1}
$$
For the comparison, take two fields $+$ and $-$ on the same lattice, each with its own such data and the same single anchor $o$. Let $R$ contain the changed data, so the original fields have identical flags outside $R$ and identical indexed label rules and values on every footprint disjoint from $R$. One can enlarge the changed set by the flag halo or include changed predicates explicitly. Use $d_*=d(o,R)$, and (1) for every connected $S$ containing $o$ and meeting $R$, **summing both lists** of contained regions with multiplicity. Separate bounds add. No synchronization of the two families of healed fields is imposed. An empty change set gives equality directly.

The constants below are deliberately conservative. Take common upper bounds for both backgrounds where applicable. Define
$$
\begin{aligned}
 P&=(2r+2h+1)^4, &L&=q+16(r+h+1), & b&=2(2h+1)^4,\\
 \lambda&=a/2, & \beta&=\min(1,a/2), & \varepsilon&=\beta/(6P),\\
 v&=(1+J_0/\varepsilon)^{-1}, & \eta&=(1+J_1/\varepsilon)^{-1},\\
 H&=2\log(1/v)+\beta+\log(1+b/\varepsilon), & C&=H+2u+\lambda .
\end{aligned}
$$
If $\rho\le\lambda/(2LC)$, the conclusions are
$$
\begin{aligned}
 |[z_1z_2]\log H_I(z)| &\le \tfrac12\varepsilon\eta^{-2}
               e^{C M_0-\lambda d_*/(2L)},\\
 |[z]\log H^+_{I_+}(z)-[z]\log H^-_{I_-}(z)| &\le \varepsilon\eta^{-1}
               e^{C M_0-\lambda d_*/(2L)}.
\end{aligned} \tag{2}
$$
In the second line the notation means the difference of the two linear coefficients. A common $u$ gives the displayed bound even though $u$ in place of $2u$ suffices there. The sparsity requirement is inverse linear for large $u$ at fixed support parameters. The marked budgets affect the prefactor only. Even the vacuum hit bound need only be finite here, because every selected forced occurrence consumes a flag.

## 2. Exact coefficient extraction

Introduce commuting square-zero $x_i$, so only square-free multidegrees of the proposed activity log are needed. Put
$$
 F(x,z)=\sum_{A\subseteq I}x^A H_A(z)H_A(-z),\qquad F_0(x)=F(x,0).
$$
The sign reverses both source variables, leaving a mixed alternative unchanged. Writing $c_A=[z_1z_2]\log H_A$, the mixed coefficient of the product is $2W(A)^2 c_A$ whenever $W(A)\ne0$. Its linear terms cancel for each $A$. Since $F_0(0)=1$, formal multiplication by $F_0$ gives exactly
$$
 2c_I=\sum_{B\subseteq I}\frac{W(I\setminus B)^2}{W(I)^2}
             [x^Bz_1z_2]\log F. \tag{3}
$$
Only $c_I$ must be defined for this extraction. In particular, evaluating the log at unit activities or assuming a zero-free path to those activities would introduce an unnecessary problem.

For single-source comparison a direct analogue with a shared switch may fail to cancel local contributions if the repairs differ. Instead give the two copies independent variables $x^+,x^-$. For each pair of switch sets expand $H^+_{A_+}(z)H^-_{A_-}(-z)$ into selected occurrences. Keep its constant term. For its linear term, form the intersection graph of the **selected ordinary footprints only**, in both copies together. Keep a summand precisely if the component of the marked occurrence has a footprint meeting $R$. Call the resulting activity sum $F$ again. Its constant-in-$z$ part $F_0$ is the product of the two separate vacuum activity sums.

At the full pair of fields the discarded terms sum to zero. Swap the replica of every occurrence in the marked component. Each of its recorded flags lies outside $R$ and is covered also in the opposite copy by a label meeting that site, hence in the same component. No exterior label can conflict with a swapped label, since the footprints include the original supports. The two sets of flags covered inside the component agree. All coefficients and local eligibility tests agree there, including zero-vacuum alternatives. A regular marked term also moves with the component. The swap is an involution with exactly one sign reversal. The exponential expansion with one marker has coefficient one per regular alternative. Thus the full linear coefficient is unchanged by the restriction. No cancellation at partially healed pairs was asserted.

Write $B=(B_+,B_-)$ and $x^B=(x^+)^{B_+}(x^-)^{B_-}$. The difference on the second line of (2), before absolute values, equals
$$
 \sum_B \prod_{s\in\{+,-\}}\frac{W^s(I_s\setminus B_s)}{W^s(I_s)}
                 [x^B z]\log F . \tag{4}
$$
This follows from $[z]F=F_0[z]\log F$ and the full-pair swap. Keeping the reach condition also at the other pairs is a choice of auxiliary numerator. It makes every contributing term reach the changed set. The denominator still uses the actual healed vacuum laws.

## 3. Why the logarithm is local

Use an atom for each retained switch and an atom for each indexed occurrence in either copy. A switch has cost $n_i=m_i$. For a numbered list of atoms let $M$ be its scalar weight after evaluating all occurrences at exactly its retained switches, with all other switches off. Impose hard core, flag membership and exact coverage in each replica. For (4) impose also the reach condition when a marker is present. Set repeated switches or repeated source variables to zero. Use the sign of each replica as in the product. $M(\varnothing)=1$.

Join any two positions whose $Y$ footprints intersect, even across copies. This test is **only** for dependence. $M$ factors over the connected components of this graph, also on every sublist. Indeed each occurrence sees all of its active switch neighbors there. An absent switch stays absent upon restricting to the component, so absence predicates have the same value. Each retained region sees all switches determining its flags. Every flag claimed by an occurrence must belong to a retained region meeting that occurrence. Conversely every cover of a flag in a retained region touches it. A failed test of either kind therefore persists inside a component. Any conflict or duplicate marker lies in a single component, since repeated markers have a common anchor. The component used in the reach test is constructed without switches and lies entirely inside one dependence component. This proves the factorization even for changing eligibility and for a zero weight. Freezing all labels at the original field and merely deleting the flags would generally violate the identities (3) and (4).

The activity series of $F$ is the sum over numbered lists with factor $1/k!$, scalar $M$ and the switch and marker monomials. Distinct selected occurrences have all $k!$ orderings. Forced repeats in a replica are excluded by hard core and regular repeats vanish by nilpotence. In the log the scalar for a list of length $k$ becomes
$$
 \kappa=\sum_{\pi\vdash[k]}(-1)^{|\pi|-1}(|\pi|-1)!
                          \prod_{B\in\pi}M(B).
$$
This is the formal log series grouped by ordered blocks. There is no hidden small-activity limit. Every nonzero block uses at most twice its total retained size in vacuum labels, by disjoint nonempty flags. At each square-free degree the list lengths are thus bounded. One may truncate species first and pass by absolute summability at fixed volume, using the common labeled families and no truncated density ratios.

Here is the dependency-graph estimate used with these scalar weights. If $|M(B)|\le\prod_{e\in B}b_e$ for every sublist and $G$ is the footprint graph, then
$$
 |\kappa|\le 2^{k-1}\,\mathrm{ST}(G)\prod_e b_e . \tag{5}
$$
To check it, split each block of $\pi$ into its induced connected components. For a fixed resulting connected partition $\sigma$, the multiplier of the factored product is the linear coefficient of the chromatic polynomial of $G/\sigma$. Indeed proper colorings partition the quotient vertices into independent classes, with a falling factorial of colors whose linear coefficient is the displayed Möbius factor. Its modulus is at most the number of quotient spanning trees, by deletion and contraction (loops give zero, the edgeless base is immediate). Keep parallel edges. Multiplying each such bound by the number of internal spanning trees for each connected part only increases it. Summing now counts a spanning tree of $G$ with each edge designated internal or cut. Cutting recovers $\sigma$ and the quotient and internal trees. This proves (5), with singleton tree count one, without assuming the $M$ are probabilistic moments.

## 4. Anchored absolute sum and geometric cost

Scale every marker by $\eta$ and each switch activity by $e^{-H m_i}$. In (5) bound the scaled moments by products of the following weights.
$$
 b_e=\begin{cases}
 v b_e^0 & \text{ordinary vacuum},\\
 \eta^{|T_e|} b_e^0 & \text{ordinary marked},\\
 v^{-2m_i}e^{-H m_i} & \text{switch } i .
 \end{cases}
$$
The first factor $v$ is paid for by the last line since the number of vacuum occurrences is at most $2\sum_i m_i$ in every nonzero sublist, counting selected switches only. Write $N$ for total ordinary cost and $M_D$ for total switch cost. Give ordinary atoms a further positive weight $e^{\lambda n_e}$ and denote the resulting bounds by $w_e$, with $w_i=b_i$ for switches. Each footprint has size at most $P n_e$. At any site at most $b$ different switch footprints hit, by disjointness within a background. Consequently
$$
 \sup_p \sum_{e:p\in Y_e} w_e e^{\beta n_e}\le 3\varepsilon .
$$
The three contributions use $\lambda+\beta\le a$, $vJ_0\le\varepsilon$, $\eta J_1\le\varepsilon$ and $b\exp(-H+2\log(1/v)+\beta)\le\varepsilon$.

Root (5) at the unique occurrence of the first marker. Choosing its numbered position leaves $1/(k-1)!$. Put a factor two on every tree edge. The sum of rooted trees with root type $e$, including its weight, is bounded by $w_e e^{\beta n_e}$. Indeed, at bounded height the unordered child expansion gives an exponential of twice the sum of the child bounds over intersecting types. Its exponent is at most $6\varepsilon P n_e=\beta n_e$. This follows by partitioning the remaining numbered positions among children with the factorial above, allowing repeated types. Induct on height and take the increasing limit. The sum over first-marker roots is at most $\varepsilon$ by their common anchor and the marked bound. In particular, for $T=\{1,2\}$ or the singleton as appropriate, the sum of the absolute log contributions with factors
$$
   \eta^{|T|} e^{-H M_D} e^{\lambda N}
$$
is at most $\varepsilon$, including the sum over all square-free $B$. The absolute sum here is taken **after** the connected cumulant cancellations in (5).

Each contributing tree can be realized by a connected site set $S$ containing its selected regions and both anchors, or the anchor and a site in $R$ for (4). For the latter, any nonzero partition product has a block containing the marker and witnessing the reach test. For ordinary atoms join centers in a connected cover by nearest-neighbor paths along a spanning tree of adjacent or intersecting balls. This costs at most $(8r+1)n_e$ sites. For switches use their connected hulls. For each tree edge attach its common footprint site to both cores, and attach the two distinguished sites. Each attachment costs at most $4(r+h)$ steps. With $k$ atoms there are at most $2k$ attachments and $k\le N+M_D$. Hence $|S|\le L(N+M_D)$. Only this controlled enlargement is required. By (1),
$$
 (H+2u)M_D-\lambda N
 \le -\frac{\lambda}{L}|S|+ C M_D
 \le C M_0-\frac{\lambda}{2L}|S|.
$$
The left side pays for undoing the auxiliary switch and support weights and restoring the actual ratios in (3) or (4). Use $|S|\ge d_*$ and undo the marker weights. This proves (2).

## 5. Adversarial controls and scope

* **Exact arithmetic check.** On three sites $0,1,2$ with independently removable flags, use monomers of weights $(3,4,5+s)$ for copies $s=0,1$, and adjacent dimers of weights $(-1,-2)$. Each covers its support. Include one further unmarked choice covering only site 0 with support $\{0,1\}$ and weight $1+s$ when site 1 is healed, zero otherwise. This models different local repairs. Use zero-vacuum marked monomers of weights $2,-3$ at $0,2$ and a mixed marked trimer of weight one. For (3) use copy 0 twice. For (4) retain just the first marker and set $R=\{2\}$. I enumerated disjoint exact covers and divided the numerator series by the vacuum series over all 8 subsets and all 64 pairs, respectively. With $F_0(0)=1$ this division uses $q_A=n_A-\sum_{\varnothing\ne B\subseteq A}(F_0)_B q_{A\setminus B}$. The recovered values were $61/2401$ and $1/735$. Directly the full copy 0 coefficients in order $1,z_1,z_2,z_1z_2$ are $(49,36,-33,-23)$ and copy 1 starts with $(60,44)$. The discarded linear terms did not cancel at every partially healed pair. This finite check concerns the algebra alone.
* **Arbitrary padding fails.** On a four-torus of side $4n$ flag a single coordinate ring of length $4n$ as one region, with a switch to the empty field. Use nearest-neighbor dimers on the ring, each covering both endpoints with activity $t>0$ as small as desired. The two perfect matchings give $W(I)=2t^{2n}$ and $W(\varnothing)=1$, so $u=\tfrac12\log(1/t)$ suffices. At sites $0,2n$ mark each incident edge by its activity times $+1$ for a right partner and $-1$ for a left partner. The two signs agree in each matching and reverse between matchings. The mixed log coefficient is one at distance $2n$. Doubling one edge weight near $2n$ changes the normalized single coefficient at zero by magnitude $1/3$. All activities have fixed support and small hit norm. The full torus would dilute the defect fraction to zero if arbitrary padding were allowed. A shortest connecting set containing the ring fails (1), as required. This is an abstract flag gas control.
* **Small activities do not control cancellation.** Two singleton alternatives with weights $t$ and $-t+\delta$ on one flag give $W=\delta>0$. A marked replacement of size $t$ has normalized value $t/\delta$. A lower bound for the actual densities, or a substitute, is substantive. Positive integrals or positivity of the unstripped field law alone do not supply the stated uniform ratios.
* **Scope of the comparison.** Agreement of local indexed laws at the original fields away from $R$ is essential to the swap. Arbitrary reindexing can be reconciled by a local common list with zero entries. A global change of the source normalization is a change at its anchor. A switch that changes distant data for free, uncontrolled disconnected region hulls, or norms taken separately after optimizing the label list at each field are outside this proof. The one-layer enlargement for reads does not merge hard-core supports.
* **Nonvacuity.** Independent singleton flags of activity $t$ with $0<t<1$ have the ratio bound with $u=\log(1/t)$. One such flag and sufficiently separated anchors satisfy (1) with $M_0=0$. Regular mixed terms with anchored exponentially small coefficients can be present. This example checks the hypotheses at finite volume. It supplies no control on an ensemble of fields, on phase mixing, or on the continuum generator.

## Sources and prior art

* [Continuum Yang–Mills theory, 15 November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf), §§7.1, 12, 21.3 and 22.2, especially (7.4), (12.14), (21.9), (22.7)–(22.8). I checked the cached PDF hash against the [repository pin](../sources/audit.py) and read the extracted definitions. The archive at this revision has no top-level license file. No manuscript material is redistributed here. The source supplies the conventions. Healing ratios, geometry and (2) are separate questions.
* [Féray, Méliot and Nikeghbali, arXiv:1304.2934v4, §9.3, especially (43)](https://arxiv.org/pdf/1304.2934v4#page=74) give the dependency-graph spanning-tree argument behind (5). The proof above records why factorization of scalar list weights suffices. [Fernández and Procacci, arXiv:math-ph/0605041v2](https://arxiv.org/abs/math-ph/0605041v2) treat Penrose bounds and iterated tree estimates for polymer expansions. These are prior methods, with no claim of novelty for the combinatorics.
* The diagonal replica proposal came from the review brief. The list realization, explicit budgets and the independent-switch comparison above are this review's derivations. They require separate scrutiny before use as a project theorem. No paper cited here is invoked for a Wilson infrared bound.

# Conditional information across a retained layer

Independent challenge, 16 December 2026. I examined the proposed conditional replica swap before consulting any concurrent proof. Inputs were the [signed gas lemma](../proofs/signed-locality.md) (SHA-256 prefix `b456e73989a0`), [repair](../proofs/plaquette-healing.md) (`a5d45380a685`) and [array estimate](coarse-flags.md) (`a134d9fbb149`). The checkout was at `406ad256106deb59977e536cadcb4ac7ac72dfd3`. This is an analytic review and extension, with inspection of the pinned source. No kernel replay of these new implications.

**Verdict.** The proposed estimate follows, with a smaller prefactor. Two qualifications matter. A log cluster can read a filled region whose retention variable is absent. Also an upper bound on the crossed/original ratio alone has the wrong sign for the desired entropy. Enlarge the contact sets and extract in the opposite direction too. No probability estimate for crossed fields or for hot plaquettes conditional on the shield is needed.

Use the November elected history for a compact connected simply connected group admitted by its simple-group hypotheses, in the fixed faithful unitary realization. Use the full periodic Wilson cube and forward kernels, probability Haar, time last, no gauge fixing, phase conditioning or vacuum projection. Level $k$ has period $P_p D_k$ in sites and spacing $\ell_0/D_k$. Write
\[
 X=\widehat\beta_k=\bar\beta+b_G\log D_k,\qquad l=\log X,\qquad
 M=\exp((\log l)^2),\qquad t=M/\sqrt X.
\]
Let $A,B$ be disjoint nonempty sets of link coordinates (one positive orientation per bond, with arbitrary statistical dependence), $C$ all other links, $A_0,B_0$ the endpoint sets and $d$ their minimum nearest-neighbour graph distance on the torus. Let $\Gamma$ be **any** vertex set meeting every path from $A_0$ to $B_0$, including paths of length zero. Endpoints are allowed. I obtain, in nats, for all sufficiently large $k$, all $N\ge k,p$ and all these choices,
\[
 \boxed{I(V_A:V_B\mid V_C)\le C_0 X |\Gamma|
   \exp\!\left(-c_0\frac{M^2 d}{X^2 l^5}\right).}                   \tag{1}
\]
Constants depend on the group, representation and elected history. In particular $|\Gamma|\le 2\min(|A|,|B|)$ is available by choosing all endpoints of the smaller set, and $M^2/l^5\to\infty$. Link-base or line-graph distances differ by a bounded additive constant. Non-disjoint coordinates would invalidate the question for continuous variables.

## 1. What is available on this witness

Paths below are in the [November Lean tree](https://github.com/yang-mills-group/OpenAI-YM-20261104/tree/c1bb5a5566b2bad9d593980d470439f815895317/lean) at `c1bb5a5566b2bad9d593980d470439f815895317` (Apache 2.0, with NOTICE). Compare the [informal text, (7.4)](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=45), for which I assume no redistribution license. Only the vacuum representation is used. There is no need for a marked source theorem at intervening depths.

* Take $E=$ `WilsonGraphPaperPublication.construction.{0} g hg` (`YM/Integration/WilsonGraphPaperCorrelations.lean:75–76`), $H=E.\mathrm{paths.family.path}$. The projections `E.paths.makes.wilson` and `E.receipts.way.paid.stoves` give `H.Selected` and `Poetry H.levels` on the same path. See `YM/FullVolume/Cross.lean:46`, `YM/Source/Construction.lean:45`, `YM/SignedWilsonExpansion/Public/World.lean:47`, `Warehouse/Election.lean:80–83` under the same directory, and `YM/R2I/Campaign/Accepted.lean:66,115`. The extra delay bounds in `YM/OPE/Therm/Request.lean:12–28` enter below. Selection by itself does not specify these rates. Connectedness and simple connectivity are geometric restrictions in addition to the Lie algebra test.
* By `YM/RG/History.lean` (`Conv`, `Selected`, `Transfer`, `Rep.eval`) and `YM/OPE/Therm/Law.lean:31–54`, the density $p$ of `scene H N p k` is pointwise positive and equals $\mathrm{const}\,e^{F(V)}W(V)$ with $W$ the exact forced sum, $F$ minus the channel action and the masked additive terms. The scalar and parent partition function are common. The representations and positivity hold for **every** link field, including all replacements. The inventory, support, extra tests, final flag reads, exact disjoint coverage and site budget for $K$ are explicit in `YM/RG/Activities.lean:42–129`, `Masks.lean` and `ActivityBounds.lean`. Thus $W>0$, and $W=1$ when there are no hard flags. Neither an individual signed term nor a punctured sum needs positivity.
* Changing $m$ links changes $\log p$ by at most $L X m$, $L=\max(24,8\kappa)$. At $N=k$ each link hits six faces of cost in $[0,2]$, at $\beta\le2X$. Otherwise $\widehat\beta_{k+1}=X+b_G\log(\mathrm{block}(k))\le2X$ eventually, since $\mathrm{block}(k)\le l$. In `YM/RG/Block.lean:39–74` compare the two products at fixed parent and **all** shared tags, at penalty $\kappa\beta_{Np,k+1}\le4\kappa X$. Integrate the same positive mixtures. This argument also bounds log ratios on any one conditioned fibre, including after marginalizing any remaining variables. At fixed volume all marginal and conditional log densities are bounded, using probability Haar and normalization.

Here are details of the two spatial norms needed for the proof. Take $\theta=c_* l^{-8}\le 1/16$ with fixed sufficiently small $c_*>0$. For a local term let $Y$ contain all read endpoints and the exclusion support, and $H'$ be a connected hull of size $h$ containing $Y$. With pointwise suprema, the forced atom budget is
\[
 \sup_y\sum_{e:Y_e\ni y} \|K_e\|_\infty e^{3\theta h_e}\le\theta/8.
                                                                    \tag{2}
\]
Indeed `YM/Lattice/Support.lean` uses connected unions of max-distance balls of radius $\lceil l^2\rceil$. Add the incident plaquettes for final reads, and join any diagonal tree edges by at most four unit steps. A cover of $n$ balls gives $h\le C l^8 n$. The support exponent is bounded below by its initial positive value by `Calendar.Fits.deepExp`. A site in the inspected support has an original support site in a fixed neighbourhood. Thus (2) costs at most $C e^{-M^{1/5}}$. Keep the original exclusion supports inside each copy. Use the enlarged $Y$ for the component decomposition.

For $F=\sum f_e$ there is a decomposition with
\[
 \sup_y\sum_{e:H'_e\ni y}\|f_e\|_\infty e^{\theta h_e}\le C X.       \tag{3}
\]
It would be insufficient to use only an extensive action bound. The following verifies (3) from `YM/RG/PathActions.lean` and `YM/Vac/Caps.lean`.

1. The $E$ bound is anchored, so keep half the cover exponent $a>0$ in reserve. If a hull contains $y$, its anchor is within $C l^2 n$ of $y$ by connectedness of the ball cover. Summing the residual $e^{-a n/2}$ over possible anchors costs $O(l^8)$ times the per-anchor allowance $X^{-11/10}$. Use the zero-derivative clause only on healthy supports. The mask contributes the same fixed enlargement as above.
2. Clipped direct terms have bounded support and cost $O(X l t)$ since the chord is at most two and both clip coefficients are $O(l)$. For each transported square expand the squared norm into pairs of slots with **the same selector**. The selector `kept` sees only faces within max-distance $\mathrm{relaxation}\,\log(2/t)=O(l^2)$ plus their corners. Include that whole box and both walks. On its event, a slot of length $s$ has norm at most $t e^{s/\mathrm{relaxation}}$, by `Gauge.curvature_norm` and `norm_adjoint`. Writing $w$ for path width, $1/\mathrm{relaxation}\le w/12$ and $w\ge10/l$. The hull size and number of translates hitting $y$ per pair are at most $C(l^8+s_1+s_2)$. The exponential weight on lengths and the linear multiplicity are absorbed by the remaining width, at cost $O(l^8)$, since $\sup_{s\ge0}s e^{-ws/2}=O(l)$. With row budgets $O(l)$ this costs $O(X t^2 l^{10})=o(X)$.
3. Canonical terms use the full paths with their flag layer. The same counting with `healthy_atom` gives $O(l^8[X l(t^3+t^4)+\Lambda t^2])=o(X)$, $\Lambda\le2M$ eventually. Signed channels pull back the whole stencil by graph isometries. All bounds pass through their average. The estimates justify absolute rearrangement at each finite volume.

In particular, if a replacement changes only edges internal to connected footprints of total size $b$, at most $4b$ positive links change. By (3) and the density estimate,
\[
    |\Delta\log W|\le u b,\qquad u=C_1 X.                             \tag{4}
\]
This holds for **all** pairs of subset restorations differing there. It is uniform in the number of other retained defects.

## 2. Conditional swap and the repair issue

Given $V_C=c$, draw two independent pairs from $p_c$, the conditional density on $A,B$. Denote the full fields by $V_1,V_2$ and the fields obtained by exchanging just their $A$ links by $V_3,V_4$. Put $q_c=(p_c)_A(p_c)_B$. Direct integration gives
\[
 \tfrac12\mathbb E\log\frac{p(V_1)p(V_2)}{p(V_3)p(V_4)}
 =\mathbb E_c\left[D(p_c\Vert q_c)+D(q_c\Vert p_c)\right]
 \ge I(V_A:V_B\mid V_C).                                            \tag{5}
\]
The crossed pairs separately have law $q_c$ on that fibre. The integral of $\log q_c$ is equal under $p_c,q_c$ since their marginals agree. The same $c$ in all four factors cancels its density. No independence between the two original fields after averaging $c$ is asserted.

First take $d\ge2$. No face contains both kinds of link. On every face the two crossed restrictions agree with the original pair up to permutation. Form a single list of distinct faces with chord $>c_{\rm rep}t$ in either original, using the smaller threshold of the repair lemma. The list is unchanged by crossing. Use a common fixed cubulation and select the indicated boxes and their neighbours for this union. Write $B_i$ for the site sets of the connected closed-box components, $i\in D$. These are disjoint, include all changed endpoints, and satisfy
\[
 b_i=|B_i|\le L_{\rm box} n_i,\qquad L_{\rm box}=C_2 X/M^2,                          \tag{6}
\]
where the $n_i$ count disjoint lists of hot faces based inside. This uses $R=\lceil A_{\rm rep}/\sqrt t\rceil$ and $R^4=O(t^{-2})$. The periods are at least $4D_k$, so the cubulation fits eventually. Every interface face is cool for all four fields. Solve once per component and distinct boundary value, choosing the same filling on equal boundaries. For $V_j^S$ restore precisely the original components in $S\subseteq D$ of field $j$. All hard flags belong to retained components and are independent of other restorations. Some variables may have no demands in either copy. They are harmless. Pointwise positivity makes existence of a finite set of choices sufficient, with no integration over fillings.

Define
\[
 A_{\rm ext} = A_0\cup\bigcup_{B_i\cap A_0\ne\varnothing} B_i,
 \qquad B_{\rm ext}=B_0\cup\bigcup_{B_i\cap B_0\ne\varnothing} B_i.
\]
Off $A_{\rm ext}$ the two restored pairs coincide in order on all local reads. Off $B_{\rm ext}$ they coincide in reverse order. This holds for every subset, since boundary links are prescribed and the fill depends only on that boundary. A component touching both sets can be filled differently in all four copies. Requiring a literal link swap of the fills inside such a component could create hard faces. Conversely, ignoring the fills when the corresponding variable is absent could leave uncancelled local interactions. The two enlargements avoid both errors.

## 3. Extracting a ratio with a cost per separator site

Use commuting $x_i^2=0$ and form
\[
 P=\sum_{S\subseteq D}x^S W(V_1^S)W(V_2^S),\qquad
 Q=\sum_{S\subseteq D}x^S W(V_3^S)W(V_4^S).
\]
Both have constant one. Put $b(J)=\sum_{i\in J}b_i$, $\sigma=3\theta+\log(16/\theta)$ and $v=\sigma+2u$. In $\log P-\log Q$ retain only square-free terms $c_\lambda x^{J_\lambda}$ with $J_\lambda\ne\varnothing$. For each term there is a connected hull union $U_\lambda$ with additive size $h_\lambda\ge|U_\lambda|$, including all $B_i$ for $i\in J_\lambda$. Write $Y_\lambda$ for the union of actual footprints, including retention atoms. The bound needed at each site is
\[
 a_\lambda=|c_\lambda|e^{-\sigma b(J_\lambda)+\theta h_\lambda},
 \qquad \sum_{\lambda:y\in Y_\lambda}a_\lambda\le2\theta .          \tag{7}
\]

This is the unmarked argument of [signed locality, §3](../proofs/signed-locality.md#3-why-the-new-logarithm-is-local). In each polynomial a shared defect is one atom with two lists of demands. Any forced atom with nonzero coefficient must touch a retained atom by its nonempty inventory. Each demand, exclusion and data dependency is internal to one connected overlap component. Thus no extra condition links disjoint components. At radius $e^{-\sigma b_i}$, the two copies and the defect atoms cost at most $\theta/4+\theta/16$ at each site with weight $e^{3\theta h}$. Summing rooted spanning trees uses one $\theta h$ of the exponent, and the hard-core log-cluster bound uses another. This leaves $\theta$ per polynomial at any test site with weight $e^{\theta h}$. In particular (7) is rooted at actual footprints. The bound need only hold there. Countable labels follow by absolute majorization. A defect without demands can be isolated, with the same exclusion bookkeeping.

Clusters missing $A_{\rm ext}$ cancel term by term. Those missing $B_{\rm ext}$ cancel by exchanging both copy labels, which preserves incompatibility, the shared variables and internal validity. The cancellation uses every read including fill data and inspected flags. It can be done before taking absolute values and separately at each monomial. Consequently every surviving $U_\lambda$ meets both enlarged sets. Adjoin at most two contact components to reach actual endpoints in $A_0,B_0$ (none on a side if already reached). Denote the resulting connected set by $T_\lambda$, and choose $z_\lambda\in\Gamma\cap T_\lambda$ on a connecting path. Then $|T_\lambda|\ge d+1$. These additions are needed even for a cluster with no retention variable at either contact.

Put $\delta=\theta/(8v)$ and, for each site $z$, let $R_z$ be the maximum size of any connected vertex set $T\ni z$ with
\[
             \sum_{i:B_i\subseteq T} b_i>\delta |T|,                 \tag{8}
\]
or zero if none exists. Call a term good when the sum for $T_\lambda$ is at most $\delta |T_\lambda|$. The distinct added footprints then have total size at most $\delta |T_\lambda|$, so $h_\lambda\ge (1-\delta)|T_\lambda|$. Also $b(J_\lambda)\le\delta|T_\lambda|$. Hence
\[
 |c_\lambda| e^{2u b(J_\lambda)}
 \le a_\lambda e^{-\theta h_\lambda+v b(J_\lambda)}
 \le a_\lambda e^{-\theta|T_\lambda|/2}.
\]
For any $y\in Y_\lambda$, $|T_\lambda|\ge\mathrm{dist}(y,z_\lambda)$. Summing over $z\in\Gamma$ and all such $y$ by (7), the good terms cost at most
\[
    C\theta^{-3}|\Gamma|e^{-\theta d/4}.                            \tag{9}
\]
Indeed the sum over $y$ of $e^{-\theta\mathrm{dist}(y,z)/4}$ is $O(\theta^{-4})$ uniformly by lifting shortest displacements. For a bad term, $T_\lambda$ is contained in the graph ball of radius $R_{z_\lambda}\ge d$ about its assigned site. Write $\mathcal U$ for the union of these balls over $z\in\Gamma$ with $R_z\ge d$. The sum of $a_\lambda$ over bad terms is at most $2\theta|\mathcal U|$.

The crucial distinction is between summing bad terms and paying for their defects. Write $P_D=[x^D]P$, and likewise for $Q$. From $P=\exp(\log P-\log Q)Q$ and (4),
\[
 \frac{P_D}{Q_D}\le
 \sum_{m\ge0}\frac1{m!}
 \sum_{\substack{\lambda_1,\dots,\lambda_m\\J_{\lambda_j}\ \mathrm{pairwise\ disjoint}}}
       \prod_{j=1}^m |c_{\lambda_j}|e^{2u b(J_{\lambda_j})}.          \tag{10}
\]
The leftover factor before majorizing is $Q_{D\setminus\cup_j J_{\lambda_j}}/Q_D$. In any one summand the **total** $b(J)$ for bad terms is at most $|\mathcal U|$ since the monomials are disjoint and the component site sets are disjoint. Replace those factors by $a_\lambda$ at a combined cost at most $e^{v|\mathcal U|}$. Only now drop the disjointness constraint and sum the ordinary exponential. Using (9) and reversing $P,Q$ proves
\[
 \left|\log\frac{P_D}{Q_D}\right|
 \le C\theta^{-3}|\Gamma|e^{-\theta d/4}
       +(v+2\theta)\sum_{z\in\Gamma}(2R_z+1)^4\mathbf1_{R_z\ge d}.  \tag{11}
\]
Dropping disjointness first would incur an uncontrolled exponential moment. Taking a single global failure event with the crude log ratio bound instead gives the question's quadratic loss. Neither ratio was obtained by evaluating a retention series at one.

For the regular contribution $F(V_1)+F(V_2)-F(V_3)-F(V_4)$ at full retention, a surviving hull meets both **original** endpoint sets and hence $\Gamma$. Equation (3) directly gives $4CX |\Gamma|e^{-\theta d}$. No root sum over $B$ or the torus occurs.

## 4. Exposure, constants and short distances

The separated-array result [ReplicaChessboard.purchased](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/Integration/WilsonThermalReplicaChessboard.lean#L61-L86) suffices. For one field and any specified $b$ distinct faces the probability all exceed $c_{\rm rep}t$ is at most $e^{-2l^3 b/3}$ eventually. Indeed $c_{\rm rep}M>l^{12}$ eventually. Keep a largest plane and base-residue class at the purchased odd pitch $Q_0\le l^2$. It has at least $b/(6 Q_0^4)$ entries. Translate to cell centers and pull back by the inverse signed copies. All four corners fit the radius-two window even for a reversed direction. The real indicator is invariant under conjugation and inversion. Empty cells cost one and each occupied cell costs $e^{-4l^{11}}$. See `YM/OPE/Therm/Rite.lean:14–15`, `Rarity.lean:28–43`, `Law.lean:52–54` and [the coloring argument](coarse-flags.md#1-witness-normalization-and-prior-results). The stronger energy estimate of that review is unnecessary.

For the union of hot lists under the conditional iid experiment, assign each specified face to a witnessing original field in at most $2^b$ ways. At least half are assigned to one field, whose **unconditional** marginal is the scene. The union therefore has all-subset exponent
\[
                   K=l^3/3-\log 2 .
\]
This step uses no conditional tail, product assumption or tilted law. In particular it is unaffected by the frustrated exteriors in [coarse flags, §4](coarse-flags.md#4-reverse-bound-by-fourteen-one-link-translations).

Let $\epsilon=\delta/L_{\rm box}$. If $R_z\ge r\ge1$, some violating set of size $n\ge r$ contains $b\ge\epsilon n$ distinct hot faces based there (different planes may share a base), by (6). Order the faces using a depth-first tree tour from $z$. Its successive base distances total at most $2n\le2b/\epsilon$. Summing $e^{-\epsilon\,\mathrm{dist}}$ over the next face costs at most $6(3/\epsilon)^4$. Only distinct faces enter the probability bound. Allow repetitions in counting the weighted lists. Summing only over $b$ yields
\[
 \Pr(R_z\ge r)\le
 \sum_{b\ge\max(1,\epsilon r)}
  (486 e^2\epsilon^{-4}e^{-K})^b
 \le 2 e^{-(K/2)\max(1,\epsilon r)}.                              \tag{12}
\]
Here $\epsilon\asymp M^2/(X^2 l^8)$, so $\log(486e^2\epsilon^{-4})=O(l)\le K/2$ eventually. Set $\eta=K\epsilon$. Splitting the exponent in (12) and summing the fourth moment by tails gives
\[
 \mathbb E[(2R_z+1)^4\mathbf1_{R_z\ge d}]
 \le C e^{-K/4} (1+\eta^{-4}) e^{-\eta d/8},\qquad d\ge1.
\]
For example, on each tail $R_z\ge\max(d,j)$ split off $e^{-K/4}$ and use $\max(d,j)\ge(d+j)/2$ before summing increments of the fourth power. The prefactor is bounded since $K\asymp l^3$ while $\log(1/\eta)=O(l)$. Now $v=O(X)$, $\theta^{-3}=O(l^{24})=o(X)$ and $\theta\gg \eta\asymp M^2/(X^2 l^5)$. Combining (5), (11), (12) and the regular contribution proves (1) for $d\ge2$. The same bound applies to the expected **absolute** log cross ratio up to constants in this range.

For $d<2$, remove the links $A'$ of $A$ with an endpoint within distance one of $\Gamma$. There are at most $72|\Gamma|$ of them. Every remaining $A$ link has distance at least two from $B$, since any shorter endpoint path hits $\Gamma$. By the chain rule the first cost $I(V_{A'}:V_B\mid V_C)$ is at most $LX|A'|$ by the fibre ratio bound (also valid after integrating out $A\setminus A'$). For the second cost condition additionally on $A'$ and apply the result just proved to the new full complement with the same $\Gamma$, or use zero for an empty side. Adjust the constant for $d\le1$. This step avoids assuming the original hot list controls a newly crossed plaquette meeting both kinds of link.

## 5. Scope, controls and related work

* A full complement is essential to the swap as stated. Data processing also permits dropping observations on the two sides of a **fixed** shield if the unobserved links can be allocated to the sides while preserving separation. It gives no license to discard the shield. Conditional on a collar, the expected KL cost of replacing the joint law inside and outside by the product of its conditional marginals is exactly the left side of (1). Hence the estimate is useful for conditional resampling.
* The bare $N=k$ law has zero such information at $d\ge2$ by local factorization, irrespective of its infrared properties. A symmetric low-temperature nearest-neighbour Ising state exhibits the same shield property with persistent phase correlations. A Gaussian nearest-neighbour field with mass tending to zero gives the gapless control, and adjoining an independent such field preserves exact shielding in that sector. Conversely, on independent fair signs deform the density by $1+\rho\prod_i s_i$, $0<\rho<1$. With $A,B$ single remote sites and all others conditioned, the information is $[(1+\rho)\log(1+\rho)+(1-\rho)\log(1-\rho)]/2$ at every distance. Empty defect lists and bounded single-coordinate log ratios do not replace the spatial norm.
* The reverse KL term in (5) is [Palomar and Verdú's lautum information](https://palomar.home.ece.ust.hk/papers/2008/PalomarVerdu_TransIT2008_lautum.pdf) on the conditional fibre. [Zhang and Gopalakrishnan](https://doi.org/10.1103/gbzk-v4bh) treat hidden Markov networks in a high-temperature regime. [Bertini, Cirillo and Olivieri](https://arxiv.org/abs/1110.5799) treat weak Gibbsianity of block averages in a uniqueness region. The present argument uses a signed expansion with compulsory coverage and pointwise positive complete densities. It requires no high-temperature or uniqueness hypothesis on the retained field. No priority claim.
* The extra argument above is analytic. In particular I did not find a Lean result supplying the repair theorem, the log-cluster cancellation on common fills, or (10)–(12) as a package. This review imports the reported elected history and the geometric repair lemma. It provides no uniform bound for an adversarial exterior, no unconditional strip information decay, no exchange of limits, and no conclusion about the physical time-translation gap.

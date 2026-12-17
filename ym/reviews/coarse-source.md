# Two bounded sources on one Wilson history

Independent source review, 16 December 2026. I examined [the retained lenses](coarse-information.md#3-retaining-the-actual-coarse-functions-in-the-approximation) at project revision `0374a66b9c646ff0dc98600d4d36eea4eda7ea10` and the coefficient hypotheses (1), (3) of the concurrent [signed-gas argument](../proofs/signed-locality.md), SHA-256 `b456e73989a0ba7b6d013a3a1da57b8d4bd88bdba9806a550ec9f05c547ec5b6`. This is an analytic deduction from the November source statements. I did no Lean replay or independent validation of their construction.

**Yes for the exact density and absolute value bounds.** One sufficiently fine fixed stop $k$ works for every fixed $j>k$, all $N\ge j$, all admitted periods and all pairs of level-$j$ sites with distinct level-$k$ ancestors. At $k$ the support price is $\exp(A_k d_{B_k})$, with **$A_k\ge100$ independent of $j$**. Here $d_{B_k}$ counts balls in a connected cover. Even the coefficient bound used in (3) can have a common positive hull exponent at this stop. The marker radius and the bound on the readings may deteriorate arbitrarily with $j$. These are bounds on the terms of a marked exponential and a gas with compulsory coverage. Passing through its denominator is a separate issue.

## 1. Witness and statement

I checked the [15 November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf) at `6ca21d98b4022263fd7f2a3de5b5913b8495ee02`, PDF SHA-256 `1b010c933d7fa42ac693b6f3fba27ff1a7b9e32564d811ba5f66e10c814fac24`, §§21.3–21.5, 22.1–22.2 and 33. The local text has SHA-256 `dce292cd9dfbb36ed011c7370b4129f94b9906bf753e200d273812ff3561f9e4`. I found no manuscript license in that archive. All Lean paths below start in the [4 November tree](https://github.com/yang-mills-group/OpenAI-YM-20261104/tree/c1bb5a5566b2bad9d593980d470439f815895317/lean) at `c1bb5a5566b2bad9d593980d470439f815895317`, Apache 2.0 with notices.

Fix one admitted compact simple matrix group with faithful unitary dimension $d_{\rm rep}$, the reference length $\ell_0$, time last and $\hbar=c_{\rm light}=1$. Take $E=$ `WilsonGraphPaperPublication.construction.{0} g hg`, $R=E.\mathrm{paths}$, $C=R.\mathrm{family}$ and $A=C.\mathrm{path}$. At period $P_p\ell_0$ write $a_i=1/D_i$ in reference units and $L_i=D_{i+1}/D_i$. Put $R_i=A.\mathrm{rep}\ N\ p\ i$ and $q_i=R_i.\mathrm{eval}$. The common top law is the ordinary periodic Wilson law on $(P_pD_N)^4$ sites, with probability Haar per positive link and exponent
\[
 -A.\beta(N,p,N)\sum_f(1-\operatorname{ReTr}U_f/d_{\rm rep})
\]
over one based square per unordered axis pair. Use all sectors. The actual kernel $K_i$ from $i+1$ to $i$ uses the **finer** $A.\beta(N,p,i+1)$, the shared site and bond choices and the prescribed noise. Then $q_i=K_{i*}q_{i+1}>0$ pointwise with common integral $Z_{Np}$. See `YM/RG/{Block,History}.lean`, `History.Selected`, `partition_eq` and `YM/Extra/SOURCE_HISTORIES/Offsets.lean:27–51`, `Tour.bright`. No restart at $j$, change of blocking origin, or phase conditioning is used.

For a pair of actual bounded readings $F_1,F_2$ of $V_j$, give each a commuting marker $z_s$ with $z_s^2=0$, **allowing** $z_1z_2$. Push densities with respect to product Haar. Put
\[
 X_j=q_j(1+z_1F_1)(1+z_2F_2),\qquad X_i=K_{i*}X_{i+1}.
\]
The conclusion at $k$, writing $V=V_k$, is an identity
\[
 \begin{split}
 X_k(V,z)&=e^{R_k.\mathrm{exponent}(V)} H(V,z),\\
 H(V,z)&=\exp\!\left(\sum_{T\ne\varnothing}z^T\sum_X f_{X,T}(V)\right)
 \sum_{\mathcal B\ {\rm adm}}\prod_{b\in\mathcal B}
 \left(K_b(V)+\sum_{T\ne\varnothing}z^T g_{b,T}(V)\right).
 \end{split}                                                     \tag{1}
\]
Repeated regular supports can retain separate terms. The unmarked factor contains the actual scalar, action and regular vacuum terms. Write $W=H(\cdot,0)>0$. Then $H/W=X_k/q_k$ is a version of the exact conditional moment polynomial given $V_k$. This follows by testing against functions of $V_k$ and using the original kernels coefficientwise. It is a weighted conditional expectation at every $V$ by the integral formula. In particular the two singleton log coefficients are the conditional means and the mixed log coefficient is their conditional covariance, bilinear with any conjugation included in $F_1$. The mixed moment includes products of disconnected terms. A bound on every term of that moment as if it connected both sites would be false even for two unit readings.

## 2. Which observables start at $j$

The full time-time field is grade four. In `YangMills/WilsonProof/Hierarchy.lean:13–29`, projection is `S.classTokens` and stress is `F.sector.energy`. Projection preserves grade by `YM/Euclid/Lift.lean:67` and is onto in `YangMills/CorrelationHierarchy.lean:117–125`. Choose one fixed preimage of that field in the matched table. This keeps its mixing and subtractions, including any unit component. The time-time multiplier is $-(-i)^2=+1$ by `YangMills/VacuumReconstruction.lean:35–40`. Time reflection is link reversal where required together with ordinary complex conjugation, as in `YangMills/WilsonProof/NativeSupport/IssuedRuns/FinalWilsonData.lean:14–60`. A scalar vacuum subtraction in a character is made there, or eliminated by a time or spatial difference. The two readings use the Wilson mixture. Centering in that mixture need not remove every character's ground contribution.

For fixed grade $d$ and coefficient vector $x$, write $P(o,x)=$ `Extra.Histories.primary o x`. The physical reading is $a_j^{-d}$ times its exponential entry
\[
  x_0+1_{\mathrm{Healthy}(t_j,Y_o)}
         \,S_d.\mathrm{places}\big(\mathrm{scaled}(t_j^{-1})\,\mathrm{core}(x),o\big),
                                                               \tag{2}
\]
where $S_d=C.\mathrm{localSection}\ d$, $Y_o$ is its footprint and $t_j$ is the schedule threshold. The unit is unmasked. With dimensions restored the grade-$d$ normalization gains a common $\ell_0^{-d}$. This is the lens from `YM/MergeProof/South/{Sand,Lens}.lean`, including every mask read. By `YM/Extra/SOURCE_HISTORIES/Unit.lean:26–49` and `YM/RG05Readout/Address/Lit.lean:20–38`, it has the required `Format`, zero remainder and zero forced source, and the encoded singleton density equals $q_j$ times the displayed entry.

In `Dine.lean:27–80` in that South directory the fitted coefficients of the basis lenses have sum of moduli at most $2\exp(\mathrm{columnLogs}(j))\|v\|_1$ for reference slot $v$. This controls the **input coordinates** as well as the bounded readings, uniformly in $N,p$ at fixed $j$. By linearity of (2), ordinary reality and signed covariance of the section (`YM/Source/Local.lean:127–152`), the finite combinations, real parts, conjugations and signed axis copies are themselves (2) with bounded coefficient vectors. Equivalently use `YM/MergeProof/{Ballet,Cashew}.lean`, `bow` and `audition_turn`, acting on a primary with zero remainder. A real part is half the sum with the conjugate. Split a complex token by ordinary conjugation first and restore the complex combination. Independent fits after reflection are unnecessary. Constants added to the physical reading enter as $a_j^d$ times that constant in $x_0$. Keep one choice per slot for all occurrences, fixed before sampling the field. For a difference at two locations use bilinearity and apply the two-marker result term by term.

Thus $X_j$ already has (1) with the existing vacuum gas, singleton entries $F_s$, and **zero** mixed entries. Indeed $\exp(\sum_s z_s F_s)=\prod_s(1+z_sF_s)$. Section 33, (33.3) first introduces an unmasked cylinder into an existing original-source polynomial and has to merge its complement. No complement belongs to the masked reading. The proof of grid approximation uses signed discrepancies. A bound for a discrepancy alone would not justify transferring this pure reading.

## 3. A one-source transfer at every origin

Here is a way to verify the step hypotheses without reselecting any delays. Two distinct records on the **same** $R$ are important.

* `(R.again simple).1.scrim` and `R.makes.wilson` give the multiple-source transfer and history. See `YM/FullVolume/Cross.lean:30–75`, `YM/MergeProof/{Biscuit,Badlands}.lean`, `Scrim.costs.night`, `Scrim.back` and `YM/MergeProof/Wicket.lean:17–29`. They use $R.\mathrm{doors}$.
* `E.receipts.tuition` has type `ReadoutPurchase R.b` by `YM/SignedWilsonExpansion/{Public/World.lean:43–47,Warehouse/Election.lean:76–85}`. Apply `YM/Integration/WilsonCloseCaptureSignedPrice.lean:27ff`, `purchased`. In `YM/RG05Readout/UV/Enamel.lean:23–24`, `Lacquer.currency` says **for each $d$, eventually in $i$, for all $p,N$ with $i<N$**, `SignedPrice` holds on $R.\mathrm{doors}\ N\ p\ i$. Choose $k$ beyond that tail for the finite grade list, including $d=4$. This quantifier is what permits one stop for arbitrarily large $j$. The general selected-history interface alone would not give this.

Here and below the short paths `Address/`, `Many/` and `Grants/` are under `YM/RG05Readout/`. At step $i+1\to i$, `Grants/Price.lean:31–44`, `SignedPrice.author` gives `Plot`. Take its `star` at the depth-zero letter of `YM/Integration/WilsonThermometerOwnOffsetField.lean:17–18`, which keeps grade $d$ by `Address/Snap.lean:75`. Thus `Address/Skein.lean:40–48` supplies `Pricing`, a sound door, and $\kappa_{i+1}\le1$, where $\kappa_i$ is the square root of the forced allowance. Write $c,\alpha,\beta'$ for these auxiliary prices, distinct from the running coupling. Here $c\ge1$, $\alpha=\mathrm{Doors.rate}(L_i)\ge0$, $\beta'\ge0$. Although chosen inside the period and cutoff quantifiers, $c,\beta'$ are bounded by $\mathrm{ld}(A.\mathrm{levels},i)$ alone. Indeed
\[
 2\,\mathrm{tollP}(d,K,c,\beta')\le\mathrm{ld},\qquad
 \mathrm{tollP}=(K+\#\mathrm{Letter}(d)K^3)(1+c+\beta'+Kc).
\]
The dropped term with $\mathrm{tollV}$ is nonnegative and $K\ge1$ by `Address/{Warp.lean:31–39,Groove.lean:37–40,Forum.lean:54–55}`. This uniformity is needed even for a finite string of steps.

For a coefficient at a child of zero, let $u$ be its coordinate norm and $v$ its remainder bound at the actual budget. The key [rough transfer lemma](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/RG05Readout/Address/Lit.lean#L53-L102) is quantified in grade $d$ despite its nearby comment about grade zero. It gives an output at zero with the same format, both coordinate norm and remainder bounded by $L_i^d c u+\alpha v$, and a `Ride` of cost
\[
                     (1+L_i^d c+\beta')u+(2+\alpha)v.             \tag{3}
\]
The triple in `Address/Snap.lean:23–49` is the full singleton density, exponential entry, and forced list. `Address/Rail.lean:21–29,40–49` gives the exact step with factor $L_i^d$, integrability, the correct singleton reading and a finite `Tale` for the old and new forced profiles on this same door. The extra information about profiles is needed in the joint step.

For arbitrary sites take successive actual parents $o_i$. Maintain a presentation at zero at each scale, translated to $o_i$ for its physical evaluation. In the current frame the child displacement is $b=o_{i+1}-\mathrm{embed}(o_i)$, whose parent is zero by `YM/Lattice/Subdivision.lean:93–124`. Apply `Address/Mobile.lean:25–42`, `offset`, to shift the origin presentation to $b$ before (3). The side-length hypothesis holds by `Schedule.side_four` in `YM/Lattice/Scale.lean`. Coordinates stay fixed and $v$ is multiplied by at most $\mathrm{shiftFee}(R_{i+1}.p)$, a function of scheduled order and power only. Apply (3) there. Translate the resulting **pair** by $\mathrm{embed}(o_i)$ on the fine side and $o_i$ on the coarse side. `Many/View.lean:28–35,46–77`, especially `Signpost.at_child` and `paid`, identifies the already chosen input triple at $o_{i+1}$ and the output at $o_i$ at unchanged cost. Different label permutations need only agree in the grouped forced profile. See also `YM/Integration/WilsonThermometerOwnOffsetTale.lean`. This uses the actual residue at every step. An arbitrary sub-block translation of an aligned transfer would not suffice.

Finally apply `Ride.matchPay` to the two triples with scalars $a_{i+1}^{-d},a_i^{-d}$. Since $a_i^{-d} L_i^d=a_{i+1}^{-d}$ the new transfer factor is one and the cost is multiplied by $a_{i+1}^{-d}$. Thus (3) and the remainder recurrence, starting with the bound in §2 and $v=0$, give finite deterministic upper bounds $T_i(j,k)$ for both physical slot costs, independent of $N,p$, locations and separation. No contraction or inverse normalization for a new family is needed.

## 4. Paying for the joint transfer

Use `Stock.census` of `YM/Overlay/Terminal.lean:25–29` on a two-point set, retaining **every** subset. In the notation of `YM/MergeProof/`, `Biscuit.lean:29–35` and `Badlands.lean:42–49` give multiplicities $r_i\ge1$ and a common sequence $\delta_i$ from `Scrim.costs.night`. In `Wicket.lean:17–29`, `Moonlit.days` gives `Volant` and `Duty` on the same door at each $i<N$. Write $A_i=(A.\mathrm{levels}.\mathrm{budget}\ i).\mathrm{supportExponent}$ and $B_i$ for its cover radius. By `Temper.lean:19–25,42–50`, $0<\delta_i\le1$ and $A_i,A_{i+1}\ge100$. These are schedule quantities, so one may also take $N=i+1$ to read the inequalities for any $i$. Crucially, `Duty.pre` takes any input price exponent at least $A_{i+1}-4$ and returns $A_i$.

For both markers take
\[
 w_j=\frac{1}{2(1+\max_{k\le i<j}T_i(j,k))},\qquad
 w_i=\delta_iw_{i+1}\quad(k\le i<j).
\]
These numbers are positive and independent of $N,p$ and placement. Here are the step checks for the [intermediate-level transfer theorem](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/MergeProof/South/Window.lean#L43-L71).

1. Use the physical triple's second and third parts for the functions $f_i,g_i$ of `South/Wakes.lean:33–36`. The first part agrees with `coin` by `Useful.read`. The `stocked` field follows from `Useful.normK`, the `feeds` equality from `Ride.exactStep` with factor one. For `sways` use `Ride.pays`, since $2 w_{i+1}T_i\le1$ and $w_{i+1}T_i\le1$. In particular this checks both costs in the finite family of terms witnessing the transfer. No independent choice of mixed coefficients at a new coupling has entered.
2. For `Matchup` in `Wicket.lean`, take the true parent chains. Distinct $k$ ancestors guarantee distinct sites at every intervening level, giving occupancy at most one on either side of each step. In reference units each rounding changes each coordinate by at most $(a_i-a_{i+1})/2$, by centered odd subdivision. A torus maximum-distance separation greater than $a_k$ therefore suffices, uniformly in $j$. For `runs` the entire `Repegs` condition in `Stretch.lean:31` is
\[
 w_i^{|T|}\le (\delta_iw_{i+1})^{|T|}\exp(d_{B_i}(X)/2)
\]
for mixed supports $X$ containing the indicated anchors. This holds directly. The stronger spacing in the restoration argument (22.9)–(22.13) buys back marker weights. We can afford to let them shrink at every step.
3. At $j$, take zero mixed regular and forced functions in `Served`. The singleton forced functions also vanish. The vacuum gas is compressed by summing labels of identical support and inventory, as in `BarCode.lean:8–15`, `Stow.lean` and `Accent.lean:28–46`. This is exact. By `YM/RG/Activities.lean:43–54,73–87,98–129` the nonempty inventory lies in the support, internal tests are already imposed on values, and admissibility imposes disjoint supports and exact flag coverage. Two labels of a given box cannot occur together. Absolute regrouping follows from the site bounds summed over the finite torus and the finite maximal size of a disjoint family. Drop empty boxes with zero coefficients. Thus (2) gives the required starting identity with **any** positive radii and mixed allowance one. Integrability follows from bounded readings and integrability of $q_j$.

Apply `Accent.window` at $m=k$ with $j\le N$. Its `gust` in `South/Window.lean:21–34` is precisely the iterated push in §1, including when $j<N$. Coefficient extraction commutes with the push by `Wicket.push_get`, and `South/Admit.lean:16–24`, `Served.relay`, recovers both the singleton and vacuum identities. The output is (1) at the full exponent $A_k$. Representatives are fixed functions for **all** $V$ before any alterations of the background. Each singleton chain can be fixed independently of its partner. No covariance of an arbitrary existential choice of the mixed representatives is needed.

**Original indices in (22.7).** To restore even the original vacuum indexing at $k$, retain every original vacuum label and the singleton forced lists from §3. For each box $(X,D)$ with $\varnothing\ne D\subseteq X$, put its mixed forced coefficient on the one original label `cart K (X,D)`, zero on the others. Such a $K$ exists by `Plot.cursor.keeper` at step $k+1\to k$, since $k<j\le N$. See `YM/RG05Readout/Address/Warp.lean:31–40`, `YM/Planned/ATOM_GUARDED_LAYOUT/Guards.lean:51–55` and `YM/MergeProof/Stow.lean:12–20`. This choice is injective, has precisely that support and inventory, and its extra test holds whenever the flag intersection is $D$. The mixed entry already vanishes otherwise by `Flow.permits`. No zero-vacuum slot is necessary, since a single selected label contributes its polynomial only once. Regrouping by box now gives exactly the proved identity. This restores the original singleton restrictions and vacuum dictionary with unchanged mixed price.

## 5. From the cover norm to site hits

For the actual budget at $k$ set
\[
 \widehat\beta_k=\bar\beta+b_G\log D_k,\qquad
 B_k=\left\lceil(\log\widehat\beta_k)^2\right\rceil,\qquad
 M_k=\exp((\log\log\widehat\beta_k)^2),\qquad
 \eta_k=\exp(-M_k^{1/5}).
\]
Here $b_G$ is the slope constant. These formulas and $R_k.p=A.\mathrm{levels}.\mathrm{budget}\ k$ are in `YM/RG/History.lean:68–78,130–151,200–215`. In this review $B_k$ denotes the cover radius, not the block ratio used in part of the grid argument. The cover number $d_B(X)$ of `YM/Lattice/Support.lean:52–72` is the fewest native maximum-distance balls of radius $B$ covering $X$ with connected union in the maximum-step graph. Write
\[
 \mathcal L(\mathcal E)=\sup_x\sum_{e\in\mathcal E:X_e\ni x}
        e^{A_k d_{B_k}(X_e)}\|w_e\|_\infty
\]
for the sum before weighting by marker radii, using the actual **masked** values extended by zero where necessary. Here $w_e$ denotes an atom's value, distinct from the radii $w_i$ indexed by level.

* **Mixed.** `YM/MergeProof/Accent.lean:12–46`, `YM/Ac/Tree.lean:12–13` and `YM/Push/GRID_APPROXIMATION/Nil.lean:47,77` give $\mathcal L\le w_k^{-2}$ separately for the regular and forced mixed classes. Indeed `Towed` bounds a site sum of majorants and `Loci` charges $w_k^2$ times the bound on the mixed coefficient **before** summing over supports. `Carton` requires degree at least two, so this is the only possible nonzero degree there. By `Borne.scope` both anchors belong to every contributing support. `Burns` restricts regular values to healthy supports. `Flow` enforces the nonempty exact local flag record on forced terms. This is a bound for the grouped coefficients, without any claim for arbitrary splittings of them.
* **Singles.** `Served` alone places no such bound on its distinguished singleton entries. Retain the §3 output presentations. By `YM/Source/Insertion.lean:32–71`, `Coefficient.Format` anchors all regular terms and every nonzero forced term. In `remBound` take the empty list of directions in `supBounds` (`YM/RG/Masks.lean:145,165–167`) and use zero on unhealthy fields. The forced remainder has a full-group majorant with total weighted cost at most $\sqrt{\eta_k}$ times its allocated budget. Thus even the **total** weighted remainder is bounded by its §3 budget times $a_k^{-d}$. Translating these sums preserves the price, and grouping forced entries by box can only reduce it. Place the unit on the singleton anchor. The masked canonical part uses the anchored stencil of $S_d$ by `SectionData.Sound`. Its value is bounded by linearity and `South/Dine.lens_supply` on the basis at $k$ (or subtract the already bounded unit). Its cover cost is bounded since the stencil has fixed native radius, also after wrapping. This bounds both singles uniformly in $N,p$ and the sites.
* **Vacuum.** `Activities.Valid.boundK` gives $\mathcal L\le\eta_k$ for the forced vacuum terms, also after grouping by the triangle inequality. The vacuum regular bound in `EBound` is indexed by center. The entire vacuum exponential has already been stripped in (1), so no site-hit version of that bound is required.

All these terms are measurable, gauge invariant and local including their last flag tests. Each marked class can be summed globally by charging its anchor. For instance the sum of the norms of all mixed atoms is at most
\[
 2w_k^{-2}\exp\!\left(-\frac{A_k\,d_\infty(o_{k,1},o_{k,2})}{2B_k+1}\right)
\]
in native sites, since a connected chain of $d$ balls spans at most $(2B_k+1)d$ in maximum distance. The factor relative to nearest-neighbour distance loses at most four. This estimate concerns individual mixed entries of (1), before taking the logarithm of its forced sum.

For the precise [signed-gas condition (3)](../proofs/signed-locality.md#1-precise-input), let $C_{jk}<\infty$ bound $\mathcal L$ over **all marked** atoms together. Give each atom the footprint $Y_e=\mathrm{inspected}(X_e)$ of `YM/RG/Masks.lean:30–42,85–111`. Every endpoint of every incident plaquette is within maximum distance one of $X_e$. This enlarges a site-hit supremum by at most $3^4=81$. Keep the original exclusion supports. Enlarge every ball of a minimizing cover by one. The resulting balls are individually nearest-neighbour connected, and any pair formerly adjacent in the maximum-step graph now overlaps. Their union is a connected hull containing $Y_e$ of size
\[
 h_e\le b_k d_{B_k}(X_e),\qquad b_k=(2B_k+3)^4.
\]
Take $\theta_k=1/(16b_k)$, so $3\theta_k b_k\le A_k$. Make the fixed stop sufficiently fine that $81\eta_k\le\theta_k/16$. This holds eventually since $\widehat\beta_k\to\infty$ and $\eta_k$ beats every inverse power of $B_k$. Now choose
\[
 0<r_{jk}\le\min\{1,\theta_k/[16\cdot81(1+C_{jk})]\}.
\]
Then the left side of (3) there is bounded by $81(\eta_k+r_{jk} C_{jk})\le\theta_k/8$. The same $\theta_k>0$ works for all $j>k$. It is measured per native hull site at $k$. One native step has length $\ell_0/D_k$. No uniform lower bound on $r_{jk}$ or on this hull exponent as $k$ varies is used.

## 6. What this transfers, and what remains open

Choose the finite slots, then a common fine enough placement grid $h$ and $m=$ `Stock.Tabs.chosen` as in [the approximation review, §3](coarse-information.md#3-retaining-the-actual-coarse-functions-in-the-approximation). Fix $k\ge m$ past the grade, price and smallness tails above. Take $j>k$ sufficiently large for the desired approximation and the cone condition with radius $\mathrm{stencilRadius}(C,d)+4$. The price calculation itself applies to any bounded-coordinate primary as above at $N\ge j$. Obtaining the approximating fits uses $N>j$ and the interior hypotheses in `South/Dine.lean`, lemma `dine`, eventually in the stated Wilson limits.

Let $P_{Nj}F(U_N)=\mathbb E[F(V_j)\mid U_N]$, the actual `backTo`. For separated site cones in levels $j,\ldots,N$, `YM/Push/GRID_APPROXIMATION/{KernelLocal,Many,Iterate}.lean`, `back_factors`, `backTo_cells` and `backTo_orient` give
\[
 \mu_N[(P_{Nj}F_1)(P_{Nj}F_2)]
 =\mu_N[P_{Nj}(F_1F_2)]=\mu_j[F_1F_2].
\]
Here $\mu_i=q_i\,d\mathrm{Haar}/Z_{Np}$. The lens must be translated on the $j$ grid with that translation embedded above it. The cones include every shared site tag. The fixed disjoint endpoint cells suffice there, and the bounded uniform physical cone radii suffice at large separation. Below $j$ the two-source transfer applies to the **rightmost** expectation, without any cone factorization below $j$. In particular it would be unjustified to commute the conditional expectation given $V_k$ with the pullbacks in the leftmost expression.

The approximation error for literal insertions is in the replicated Wilson root. At fixed ordered reflected endpoints use its telescoping estimate, including the four terms of a difference pair. Take the mesh limit and then the selected period limit as prescribed. Use any moving-separation bound and chord at fixed $j$ before improving the endpoint accuracy by $j\to\infty$. An additive endpoint error cannot be used as an exponentially small error at a moving separation. The argument here needs one fixed $k$ throughout the stress test. It supplies neither completeness of pullbacks of $V_k$ nor a stop uniform over unbounded grades.

**Literal fine insertions.** For comparison, `YM/Source/Insertion.lean:78–110` uses $a_N^{-d}$ times the unmasked section on the scaled inverse-terminal vector for $C.O$. At aligned embeddings from $k$ one can even bound the absolute source prices for these literal readings, for $N>k$ and separation at least $B_k^2$ native sites at $k$. Use `YM/MergeProof/Badlands.lean:52ff`, `Geyser.at`, with `Migrating`, `Drake` and `marines` in `Paddle.lean:12–24`. The calibrated entries there are `parcel`. The required input scalar budget has
\[
 \mathrm{paid}(C,d,k,N,p,v)\le a_k^{-d}e^{\mathrm{columnLogs}(k)}\|v\|_1
\]
by `YM/Next/RANK/{Insiders.lean:22,48,Matrices.lean:26–30}` and `YM/Work/D01.lean:66–71`. Thus a common positive radius at $k$ satisfies radius times this cost $\le\zeta(d,k)$ by `Scrim.grows`. The fine product is integrable by continuity and compactness at each regulator. The returned `topPitch` at $k<N$ equals $A_k$ by `ChaletS.lean:28`. The corresponding singleton prices follow from `TransferData.Based.format,cap` and the same coordinate bound. This comparison does not establish the all-origin lens statement. The separate `YM/Integration/WilsonThermometerOwnOffsetJoint.lean` starts from its own calibrated fine `raw` vector.

Literal fields can have growing fine normalization and no uniform control on exceptional backgrounds follows from these prices. Even one compulsory flag and one activity $\varepsilon+z$ give vacuum sum $\varepsilon>0$ and normalized response $1/\varepsilon$. At each fixed $j$ both actual lenses have a common finite cap $M(j)$ uniform in $N,p$ and placement. The positive kernels bound their conditional means by $M(j)$ and the conditional covariance in magnitude by $2M(j)^2$ **even there**. This is why transferring the bounded readings themselves matters.

**Prior work and scope.** The manuscript at extracted lines 12442–12647, 13672–13950 and 18437–18687 supplies the single and joint organization and grid comparison. The cited Lean tree already has the intermediate transfer, the price theorem and the off-origin tools. The deduction here joins those particular hypotheses for the pure bounded lenses and forgoes restoration of the marker weights. It gives the value identity of (22.7) with either grouped or original vacuum labels and the requested absolute bounds. It does not assert a mixed factorial-derivative norm as in (22.8), a source radius uniform in $j$, or an independent proof of the November inputs. I make no priority claim.

The removal ratio in (2) of the signed-gas argument, its geometric and probabilistic hypotheses, and decay of the retained-field contribution to total covariance require further estimates. A static phase variable can survive the latter term. Appending a decoupled gapless spectator leaves these source identities untouched and prevents a gap of the enlarged system. No claim about the physical Hamiltonian, uniqueness, or all-group continuum identification follows here.

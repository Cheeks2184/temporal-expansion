# Audit of the rare-run counterexample and joint color updates

16 December 2026, Chicago. I reviewed [the candidate](shield-poincare.md) at SHA-256 `fa6fecde40376535ef1e35f6190f617adb3c0e3b8e5d38a8b364a47e79bcf820` (29,847 bytes) on `research/yang-mills`, initial HEAD `b4d349ca18cc311406e83b151977c10a55e0a021`. Equation numbers without a letter refer to that file. I used the [shell estimate](../proofs/coarse-shield.md) `8ce1f31de88d`, [retained test](../proofs/retained-gap.md) `dab8aaa2ce45`, [pair representation](shield-bootstrap.md) `eacc36a1190c` and [sweep proof](../proofs/sweep-propagation.md) `e5afed285e27`. The latter advanced concurrently to `e2a5188c6869` with the same joint color update and norm hypothesis.

**Verdict.** The counterexample passes. The gap is uniform at rate one per whole site. The conditional information is averaged over the entire common exterior, with a bound also for reverse relative entropy. One fixed bounded continuous site reading fails exponential clustering. The implication from the additional history hypothesis in §6 also passes. No change of exponents or repair of the construction is needed.

**Additional results for separate review.** The same example even has a uniform variance inequality for arbitrary partitions into joint update blocks, and a uniform centered norm contraction for every ordered sweep with a bounded number of colors. For an allowed choice of the data patch, every fixed number of properly colored tile sweeps has unbounded $L^2\to L^4$ norm as the periods grow. Below I also show directly why the example fails the history test and why the deterministic Wilson comparison with sufficiently rare local hot faces excludes this mechanism. These extensions are my analytic arguments. I make no priority or kernel-verification claim.

## 1. Construction, constants and periodic geometry

Use the candidate's independent scales, graph units, fair product Haar, all labels visible except the length and the grading parameter, and natural logarithms. At fixed scale each site and label determines exactly one run and slot. Distinct scores are independent because a *mark coordinate* has a unique owner, even for patches sharing sites. In infinite volume the competitor union costs $O(nr^3)r^{-25/2}=o(1)$. The selected score can hit one admissible integer just above $5\sqrt{r^3\log r}+T$ at polynomial cost since $T/\sqrt{r^3}=r^{-1/16}$. Distinct slot times within a run give independent successes. Consequently for a specified run
\[
 q_*=\Pr(J=n)\ \ge\ p a^{n-1}r^{-Cn}=\exp[-r-o(r)].
 \tag{A}
\]
This also holds on tori of side $>10nr$. This large-side restriction is used only for witnesses below.

At side $\le4r$ a self-competitor kills each gate. Otherwise the offsets of a patch embed. Even when a run returns to the same slice, the slot labels differ. Periodic packing of the positive centers in the radius-$5r$ transverse ball is bounded by an absolute constant, by lifting nearest representatives. A change of all site marks moves each score by at most two. Many gate footprints can read that site. Only gates positive before or after the change matter. The continuous part of (3) costs at most $4\eta$ in log ratio per such gate, including the failure factors since $q_i\le1/2$. A crossing of zero costs at most
\[
 \frac{2}{1-p}\exp(Cr^{20/16}-r^{21/16}+4\eta)
\]
in absolute log change by turning that gate off and coupling the continuation coins. Data changes at zero gates are immaterial and at positive gates cost $O(\eta)$ per touched slot. This verifies (5) for a change of an entire site, without a factor counting labels.

The product of run densities integrates to one conditional on the marks. At one scale only finitely many factors intersect any finite set. Conditional density ratios for a set of $v$ sites have log tails bounded uniformly by $Cv\sum_{s>S}\eta_s$, by telescoping. This gives the continuous positive specification by normalization and independence over scales. The averaged cube interaction has summable single-site oscillations since each anchor occurs $R^4$ times with weight $R^{-4}$ and only $O(R^4)$ enlarged cubes meet a site. This establishes variation summability. Sup-norm summability is a separate question. On finitely many coordinates the periodic generative law eventually agrees with the infinite one on any fixed window. Cylinder density on the compact product gives the claimed weak limit.

## 2. The ordinary gap and a stronger partition bound

For a partition $\mathcal C$ of physical sites, write $K_C f=\mathbb E[f\mid X_{C^c}]$ and $D=\sum_{C\in\mathcal C}\|(I-K_C)f\|_2^2$. I obtain
\[
                      \operatorname{Var} f\le C_* D               \tag{B}
\]
with $C_*$ independent of the partition, scale and torus. These are joint conditional draws, including all marks and data in the block. A comparison of the form $\sum_{x\in C}D_x\le O(1)D_C$ would fail even for a parity function of independent bits.

**Data at fixed marks.** In a product, for each block the conditional projection is the tensor product of the corresponding projections. On a tensor subspace centered precisely in a given nonempty set of factors it is bounded in projection order by the projection in any one member alone. The subspaces reduce every projection, so summing over blocks and then subspaces transfers a common gap unchanged. This permits overlaps of physical supports.

For $T_*$ the score variance of $P_u$ is $(1-u^2/M)^{-1}\le2$. The weighted Cauchy–Schwarz step gives
\[
 |F(u)-F(0)|^2\le 2e^{u/2}\int_0^u e^{-v/2}|F'(v)|^2\,dv .
\]
Integrating the continuous part and the atom at $b$ gives a constant times $\int_0^b e^{-v}|F'(v)|^2dv$. Thus the mixing variance costs a constant times the mean within-$P_u$ variance. Independence within $P_u$ bounds this last variance by the sum of energies for **any grouping** of the signs. Forgetting $u$ increases the averaged conditional variances. Products over slots inherit the bound.

The length comparison works unchanged. For $k>j$ the telescoping weight $2^{k-1-j}\pi_k$ sums in $k$ to at most $\pi_{j+1}/(1-4a)$. The bridge law with $H$ through $j$ and $L$ afterwards has densities at most $2e^b$ and $2$ relative to $P^{(j)}$ and $P^{(j+1)}$ respectively, including $j=0$. Hence the squared mean difference costs at most $4e^b V_j+4V_{j+1}$. Multiplication by $\pi_{j+1}$ cancels the large price since $2ae^b\le2$. Zero weights form a terminal tail. Forget $J$, then take the conditional product over runs. With $F=\mathbb E[f\mid m]$, $g=f-F$ and $V=\|g\|_2^2$ this proves $V\le C D$, since keeping all marks fixed only reduces each data energy.

**Marks.** The candidate's singleton proof checks out. The first term in (7) uses the conditional law of the marks given *all* data and other marks, comparable to fair by (5). The second uses a bounded likelihood ratio and TV of order $nr^3p$ on the affected runs. Each nonempty centered run subset survives at most $O(nr^3)$ of the indicated projections. Extending its likelihood-ratio bound directly to a whole color would cost exponentially in the color size. The following argument avoids that loss.

Work at one scale and take real functions. Let $S_C$ consist of runs whose gate footprints read some mark of $C$. With $d_0=C' nr^3$, each site belongs to at most $d_0$ such run footprints and any one run lies in at most $d_0$ of the $S_C$. Repeated torus images can only reduce the counts. Write
\[
 P_C f=\mathbb E[f\mid m_{C^c},Y],\quad
 u_C=F-\mathbb E[F\mid m_{C^c}],\quad h_C=P_Cu_C,\quad
 A=\sum_C\|u_C\|_2^2 .
\]
Here $Y$ denotes all data. The marks are a product, so $\operatorname{Var}F\le A$. Also $h_C$ uses only $m_{C^c}$ and $Y_{S_C}$ since the other runs give no information about $m_C$ given the exterior marks.

Conditional on the exterior marks, generate each run by a coin independent of the marks and of the other coins. With probability $1-p$ use fair data. With probability $p$ use the residual density $(Z_z-1+p)/p$, which is nonnegative and normalized. Reveal the coins and the full site marks inside $C$ at every site read by a selected run. This suffices to simulate $Y$ using independent randomness. Each site of $C$ is revealed with probability at most $\delta=d_0p$. Conditional expectation on the revealed set keeps exactly the centered product subsets wholly included in it, each nonempty subset with probability at most $\delta$. By conditional independence given those revealed variables and the exterior marks, Jensen gives
\[
             \|h_C\|_2^2\le \delta\|u_C\|_2^2 .
\]
This is the independent random-set estimate of [Galicza and Pete, Theorem 2.8](https://arxiv.org/pdf/2010.10483v2#page=11), here applied with all exterior marks held fixed.

For each $C$,
\[
 \|u_C\|_2^2-\|h_C\|_2^2
   =\langle (I-P_C)f,u_C\rangle+\langle g,h_C\rangle .
\]
Indeed $g$ is orthogonal to the marks and $P_C$ fixes the exterior mark term. In the last pairing project $g$ onto $(m,Y_{S_C})$. At fixed $m$ the runs are independent and $g$ is centered. Each nonempty centered run subset survives in at most $d_0$ such projections, so the sum of squared projected norms is at most $d_0V$. Since $P_C$ conditions on more than $K_C$, summing gives
\[
              (1-\delta)A\le\sqrt{DA}+\sqrt{d_0V\,\delta A}.
\]
For all large starting scales $\delta\le1/2$ and $d_0\delta=d_0^2p$ is uniformly bounded. This proves (B). Take the independent product over scales. In infinite volume the same arguments apply first to finite-coordinate local functions using the product decompositions on finite subsets. Only blocks meeting the physical support have nonzero energy. Pass to local $L^2$ on the same support and, for finitely many colors, to all $L^2$ by density.

**Ordered sweep.** If there are $q$ colors, random uniform color choice has gap at least $1/(qC_*)$. For a sweep $S$ in any order, let $f_i$ be the successive orthogonal projections starting at $f_0=f$ in operator application order. Then $\|(I-K_i)f\|\le\sum_{j\le i}\|f_j-f_{j-1}\|$ in that order. Telescoping squared norms in (B) gives for centered $f$
\[
              \|Sf\|_2^2\le (1-1/(C_*q^2))\|f\|_2^2 .            \tag{C}
\]
This covers the adjoint order too. See [Gaitonde and Mossel, Theorem 3.1 and Corollary 3.1](https://arxiv.org/pdf/2410.11136v2#page=16) for comparison of sums and products of projections. The new issue here is (B) on the **color partition itself**.

## 3. Entropy, conditioning and the observation

For fixed exterior the two original draws have the joint conditional density $Q$, and either crossed draw has density $Q_AQ_B$. Marginal log terms cancel, giving exactly twice the sum of forward and reverse conditional divergences on averaging. Individual run contributions can be negative. An upper bound on their expectations suffices. For $h\le3$ the posterior mass outside $00$ has mean at most $2p$ by the tower property. The numerator bound $1/(1-u)$ and denominator floor $(1-p)^2$ give $O(r^{5/4}p)$ after splitting at $u=1/2$.

For $h\ge4$ a slot has at most one label among $A,B$. On an ordered length pair with sorted values $j\le k$, the emission and coin functions can differ only on $[j,k+1]\cap[1,n]$. The upper endpoint includes the last possible failure. Leave the pair alone if this interval misses $B$, otherwise transpose it if it misses $A$. This is an involution on the good pairs, even for ties, zeros and terminal lengths. It matches their weights exactly. On a bad pair choose adjacent opposite hits $a'<b'$ within the interval. The slots $a'<i<\min(k,b')$ are untouched, strictly above $j$, strictly below $k$ and number at least $h-2$. Their common signs force an error for one of the two means $0,\eta$. Testing a **fixed** interval in the respective original marginal, conditional on its own marks and length only, costs at most $e^{-(h-2)r/8}$ per orientation since $M\eta^2=r$. Union over $O(n^2)$ choices. Conditioning on both lengths, or treating the crossed fields as ordinary draws, would invalidate that step.

As a finite regression I enumerated the words on $\{A,B,\cdot\}$ of lengths 5 through 9 containing both letters with closest opposite hits at least four apart. For every ordered pair in $\{0,\ldots,n\}^2$ I checked the involution and per-hit coin/emission types, or the untouched interval above. This gives 404 words, 27,636 good and 9,040 bad cases, with no failure. The argument works at all lengths.

The footprint radius is at most $3(4r+r)=15r$. Charge a minimizing pair to its $A$ site, giving $d(x,B)\le(30+h)r$ also after periodic folding. There are $O(nr^3)$ run charges per site and scale. Splitting the exponential in (8) pays for the polynomial and scale sum while retaining a fixed spatial rate. For infinite $B$ and finite $A$ use as reference fair $A$ times the conditional $B$ marginal. The two $A$ normalizers cancel on crossing, so only the finite list of factors intersecting $A$ per scale remains. Conditional products over scales add both relative entropies by increasing finite-coordinate projections. None of this gives a worst-exterior bound.

At $d_s=(n-2)r$ the specified two signs belong to different slots of one run. Their contribution to the product mean is at least $\eta^2 q_*$, all other product means are nonnegative, and the centering costs at most $4\eta^2p^2$. Earlier scales have disjoint generating slices since $2(n_{s-1}-1)r_{s-1}<d_s$. The stated tail bound for later scales is valid. Thus the single uniformly convergent sum has covariance at least $4^{-s}e^{-2r}/2$ eventually. This disproves ordinary exponential clustering and uniform periodic clustering. Finite-bit cylinders of the original field individually have finite dependence range. The added visible sign gives a single-coordinate obstruction because the site channel keeps the old variables, so both likelihood ratios in the information comparison are unchanged. For (B) apply product variance to signs given the old field, then (B) to the conditional mean. Jensen over exterior signs works block by block. Discarding the original sites could destroy these conclusions.

## 4. Why contraction still allows persistent rare histories

Use large tori as in (A). Suppose each update leaves at least a fixed fraction $\xi>0$ of the signs in each slot of the specified run unchanged at deterministic positions. This is possible with the candidate's choices. For example take $V$ to be the product of intervals starting at zero with side lengths $2^{4s},2^{3s},2^{3s}$. This gives exactly $M$ points. For rectangular tiles of sides in $[b_0,2b_0]$ with fixed $b_0$ and distinct colors on adjacent tiles, each long transverse row leaves a positive fraction outside any single color. Indeed successive whole tiles along the row include at least one unrefreshed tile in every pair, and only two edge pieces need be discarded. One can take $\xi=1/4$ eventually. This condition excludes the single color refreshing everything.

Run the stationary chain and at every observation time draw an auxiliary length from its posterior independently given the visible trajectory. For a drop from $k$ to $j$ with $k-j\ge L+1$, at least $L$ consecutive slots strictly between them retain at least $\xi M$ common signs each, with conflicting means. The marginal test of §3 now gives drop probability $\le 2n^2e^{-\xi Lr/8}$ per step. Choose fixed $L$ with $\xi L/8>2$. For any fixed number $t$ of updates, $n>tL$ eventually. Starting at length $n$ and ending at zero requires such a drop. Put
\[
       u(X)=\Pr(J=n\mid X),\qquad v(X)=\Pr(J>0\mid X).
\]
For the ordered transition $P$ over these steps,
\[
 \mu[uPv]\ge q_*-2tn^2e^{-\xi Lr/8},\qquad
 \|u\|_{4/3}\le q_*^{3/4},\quad \|v\|_2\le p^{1/2}.
\]
Thus $\|P\|_{2\to4}\ge \exp(r/4-o(r))$. Even a uniform finite prefactor fails. The estimate concerns a fixed number of sweeps as well when the number of colors is bounded. The Poincaré gap (C) controls normalized $L^2$ decay and allows a rare starting event to lead to a much larger, still rare event.

### A direct failure of (10) for the original patches

This check works for any allowed $V$. Let $x_i$ be the zero-offset site of slot $i$, $1\le i\le n/2$, and take $l=r/4$. Use the deterministic list of these sites in order, updating each once. The balls of radius $l$ are disjoint. Condition the initial sample on $J=n$ for the specified run, an event of probability $q_*$. Let $T$ test whether the mean of the signs of slots $n/2+1,\ldots,n-1$ exceeds $\eta/2$. It is unaffected by the list. Under the conditioning it passes except with probability $e^{-\Omega(nr)}$. Under equilibrium, $\Pr(T,J\le i)\le e^{-\Omega(nr)}$ for all selected $i$. At any prescribed pre-update time the **unconditioned** law is equilibrium. Since $T$ is exterior to $x_i$, Markov's inequality for the posterior given the entire exterior, then division by $q_*$ and a union bound, show that with conditional probability $1-o(1)$ all full kernels give the selected signs means $\ge 3\eta/4$. Indeed $J>i$ gives mean $\eta$ and all other means are nonnegative.

For the truncated kernels let $W_i$ be the other variables within radius $l-1$. They have not been updated. Under the initial conditioning their law is the same as in the following auxiliary field $Y_i$. Start with the conditioned sample, retain all marks, all other runs and slot $i$, and replace all other slots of this run by independent fair data. The mark tilt from conditioning is at most $p a^{n-1}/q_*\le r^{Cn}$. Hence
\[
          \frac{d\mathcal L(Y_i)}{d\mu}
               \le \frac{r^{Cn}}{1-p}\,\frac{dH}{dL}(Y_{i,\mathrm{slot}}).
 \tag{D}
\]
Under $H$, the last log likelihood is a sum of $M$ terms $\log(1+\eta\sigma)$ with total mean $r/2+O(r\eta^2)$ and variance $O(r)$. It exceeds $3r/4$ with probability $O(1/r)$. Under $\mu$ the event $\Pr(J>0\mid W_i)>1/4$ costs at most $4p$. By (D) its cost under the initial conditioning is at most $O(1/r)+e^{-r/4+o(r)}$. Even after summing over $i$ this tends to zero. The corresponding truncated means are $\le\eta/4$, since even at the graded slot the bias conditioned on its parameter is at most $\eta$.

Thus all TV discrepancies exceed $\eta/5$ with conditional probability $1-o(1)$, using half the difference of the sign means. For every fixed $\alpha>0$ the left side of (10) is at least $(1-o(1))q_*$ for these pre-update readings. Its proposed upper bound $C_0^{n/2}e^{-\alpha nr/8}$ is smaller for large $r$. The same reasoning works for simultaneous static readings. The one-event estimate does not multiply.

## 5. A stronger Wilson property that excludes the example

One can separate the example from Wilson already at the [deterministic comparison (5)–(8) and the hot-face count](../proofs/coarse-shield.md#3-two-copies-with-a-common-exterior). The following statement specifies the strength of the separation. Assume at a fixed depth the following two properties, with constants independent of period.

* A local list of possible hot flags has bounded read size and fixed multiplicity per site. Any $h$ prescribed distinct flags cost $\le e^{-K_0h}$ in one field. The resulting two-field exponent $K_0/2-\log 2$ exceeds the exponential counting cost of the rooted lists below with strict slack.
* For two configurations agreeing off a singleton $A$ and a region $B$ at distance $r$ or more, the absolute crossed log density ratio is at most $C e^{-cr}$ unless the union of flags contains a rooted list of $h\ge c' r$ flags. At most $C e^{K_1h}$ lists of length $h$ need be tested, with $K_1<K_0/2-\log 2$.

In this paragraph numbers refer to the shell estimate. A violation of (5) requires $h>\epsilon |T|$ hot faces in a connected witness reaching size at least $r-O_k(1)$, anchored within a fixed enlargement of the singleton. Its depth-first list has travel at most $2h/\epsilon$. The [traversal count](../proofs/signed-locality.md#5-from-deterministic-to-mean-bounds) permits $K_1=\log(486e^2\epsilon^{-4})$, with the fixed anchor count absorbed into $C$. Here $\epsilon=X^{-2}$, $K_0=(2/3)(\log X)^3$, so the slack holds for sufficiently fine fixed $k$. In the absence of any violation no repair deletions are needed and (8) applies to the original four fields. This uses the pointwise history and local geometry, as in the [source audit](coarse-shield-audit.md#5-direct-november-input-audit). It is stronger than an expectation for conditionally independent replicas.

**Contradiction for the run law.** Couple a sample $R$ conditioned on $J=n$ to $Y_1$ as in (D), so that they agree outside the data of slots $2,\ldots,n$. Set the first zero-offset data sign to plus in $R$ and minus in $Y_1$. These are the two input configurations. Take $A=\{x_1\}$ and $B$ the later data patches. Crossing $A$ interchanges only this one sign.

Given all coordinates except that sign, in the $R$ background its conditional mean under the original density is at least $3\eta/4$ with probability tending to one, by the same test $T$ and posterior estimate above. In the $Y_1$ background it is at most $\eta/4$ with probability tending to one, by (D) and Markov applied to the posterior of $J>0$ given all other coordinates. These are statements about the original conditional kernel evaluated at the two backgrounds. Setting the sign does not affect them. Since the log odds for sign mean $z$ are $2\operatorname{arctanh} z$, the crossed log ratio is at least $\eta$ with probability tending to one.

Yet on any prescribed $m$ physical sites the marginal density of either input relative to $\mu$ is bounded by
\[
                       2r^{Cn}e^{\eta m}/(1-p).                    \tag{E}
\]
To see this, keep all marks first, paying the same mark tilt as before. The other runs have unchanged conditional laws. Each observed site reads at most one data sign of the selected run since its slot times are distinct. Their joint density relative to fair is at most $(1+\eta)^m$ even after mixing the final parameter, with an extra factor two for the set sign. Under the original law the selected run dominates $(1-p)$ times fair. Marginalizing preserves the bound.

For $h$ specified union flags, assign each to an input and retain the larger sublist. Apply (E) on at most $O(h)$ sites and sum the assignments. Even under this coupling the cost is at most
\[
          C\exp[O(n\log r)-(K_0/2-\log2-O(\eta))h].
\]
Summing the rooted lists for $h\ge c'r$ gives $o(1)$ since $n\log r=o(r)$ and the slack is fixed. This contradicts the lower bound $\eta=r^{-1/8}$ on the crossed log ratio. Thus the example cannot satisfy these two Wilson properties together. This does not rule out every abstract representation by random factors. Whether these stronger static controls and an ordinary gap suffice for Wilson remains open.

**Reflection and physical scope.** For the scalar site reading $f_s$ of the candidate, centered and with the running axis as time, the covariance $C_s(j)$ vanishes unless $r$ divides $j$ because all its generating slices lie in one residue class. It is positive at $d_s$. Under ordinary scalar reflection at zero, the two translates at $d_s/2\pm1$ would have a reflected Gram matrix with zero diagonal and positive off-diagonal. This fails at arbitrarily large buffers. The combined reading also has zeros away from multiples of the smallest scale, so its unit **limsup** root gives no obstruction to a sparse-lag **liminf** test. There is no compact simple Lie gauge structure, smooth final link noise, matched hierarchy, physical transfer or local word coverage here. The added sign retains an infinite local alphabet. The example does not decide the finite-alphabet question or disprove a mass gap.

## 6. Disposition of the proposed sufficient test and prior art

In §6 of the candidate the singleton KL is exactly the shell information when the far region is the entire remainder. On windows keep the whole near neighborhood, then project the far region by data processing. With Pinsker, choose $0<\alpha<c/3$ if the one-event price is to have exponent at least $\alpha$. Conditioning on fewer exterior variables increases the averaged variance, so the window gap also passes. Take regular conditional kernels on standard Borel spaces with common versions for equal truncated inputs. In the infinite-lattice use of the window proof one may include the full $2d$ neighborhood of $A$ and all of $B$.

The frozen and full histories are stationary marginally on every deterministic clock list. Tracing a disagreement excludes the updated site itself. Erasing between intersecting nonconsecutive balls leaves time order, both endpoints and disjoint parity classes. The radius sum is at least $d/2$. Hölder over two parities and three causes gives the exponent $\alpha/6$ before the distance split. Counting ordered tuples by Poisson factorial moments gives $T^j/j!$, including repeated centers. The remaining polynomial radius costs are summable, giving the printed $e^{-\alpha d/24+C_2T}$. The frozen endpoint paired with the initial frozen reading has exactly the static expectation. The other residual uses only the continuous-time gap. This validates (11) under the additional history hypothesis.

For the matched simply connected simple groups, actual Wilson parents, full sectors and fixed retained depth, the proposed conditional conclusion uses the parent cutoff limit at fixed period, then increasing periods, then the lag root. With time last and the whole first difference reflected, both means vanish and the lag separation is $D_k j-O_f(1)$ in link steps. Under the [whole-word hypotheses](../proofs/retained-gap.md#7-stronger-version-using-whole-words) this gives $\min(m_*D_k,3D_k/(8X^2))/\ell_0$ above the physical vacuum. Neither required dynamical estimate is established here. The separate Poisson no-refresh observation is correct even for independent nonatomic links. The fixed-sweep obstruction in §4 instead uses retained information across actual updates.

[Barbieri et al., §§2.3.1–2.3.2](https://arxiv.org/pdf/2001.03880v2#page=10) distinguish variation and norm summability on symbolic systems. The explicit cube calculation above avoids extending their representation theorem to this alphabet. [Bertini, Cancrini and Cesi, Theorem 4.1 and Lemma 4.2](https://www.numdam.org/item/AIHPB_2002__38_1_91_0.pdf#page=13) combine a gap with finite propagation for finite-range positive gas interactions. [Zhang and Gopalakrishnan, Theorem B.1](https://arxiv.org/pdf/2502.13210v1#page=14) study conditional information for high-temperature classical Gibbs laws with product channels. Those settings do not give a history price for the present law. The variance and projection precedents are cited at the steps using them in §2. I found no exact prior counterexample in this focused check.

The Galicza–Pete and Barbieri et al. v2 records carry the arXiv distribution license, Gaitonde–Mossel v2 and Zhang–Gopalakrishnan v1 carry CC BY 4.0, and the 2002 journal article retains publisher copyright. I used the November source at `c1bb5a5566b2bad9d593980d470439f815895317` (Apache 2.0 with notices) through the linked project analyses. No external code or text was imported.

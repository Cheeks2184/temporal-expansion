# Physical plaquette flags on the November matching history

Independent research note, 16 December 2026. The working ledger at intake was at `7fab6558065530edc667ea823b9b330181e78472`. This is a source-level analytic argument for review. I have not replayed the Lean dependencies or formally checked the extensions below.

**Finding.** The source already prices a sparse array of hot plaquettes. Its full-cell inequality also gives a short proof for arbitrary specified faces. Keeping the actual clipped energy of **all** interior faces and averaging the grid offset gives a much stronger bound. At every sufficiently fine fixed $k$, on the genuine blocked law, for every cutoff $N\ge k$, every admitted period $p$, and every set $S$ of distinct positive level-$k$ plaquettes, I get
\[
 \boxed{\quad e^{-C M_k^2 |S|}
 \ \le\ \Pr(S\subseteq B_k)
 \le\ \exp\!\left[-\frac{4M_k^2}{\log\widehat\beta_k}|S|\right].\quad}       \tag{1}
\]
Here $B_k$ is the set of plaquettes violating the actual hard threshold. No separation, shape or volume restriction on $S$ is needed. The lower bound even allows conditioning off a set of links meeting all of $S$. A small upper bound under such conditioning fails. In a fixed physical box the largest connected set of violations grows in lattice units, yet its physical diameter tends to zero. This controls one obstacle to a localization argument. It gives no mixing estimate on the complement.

## 1. Witness, normalization and prior results

The [November Lean source](https://github.com/yang-mills-group/OpenAI-YM-20261104/tree/c1bb5a5566b2bad9d593980d470439f815895317/lean) is pinned at `c1bb5a5566b2bad9d593980d470439f815895317` (Apache 2.0, with NOTICE). All Lean paths below are relative to its `lean/`. I checked the [informal manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf) at `6ca21d98b4022263fd7f2a3de5b5913b8495ee02`, PDF SHA-256 `1b010c933d7fa42ac693b6f3fba27ff1a7b9e32564d811ba5f66e10c814fac24`, §§7.1, 7.4, 16.1, 23.2. I found no license in that manuscript archive. The definitions and the extra schedule bounds used here come from the Lean tree.

Fix an admitted compact simple group in its faithful unitary realization of dimension $d$, time last, and reference length $\ell_0$. Set $E=$ `WilsonGraphPaperPublication.construction.{0} g hg`, $R=E.\mathrm{paths}$, $A=R.\mathrm{family.path}$. Two crucial facts on this very witness are
* `R.makes.wilson : A.Selected` from `YM/FullVolume/Cross.lean:30–55` and `YM/Source/Construction.lean:34–48`.
* `E.receipts.way.paid.stoves : OPE.Therm.Poetry A.levels` from `YM/SignedWilsonExpansion/Public/World.lean:43–47`, `YM/SignedWilsonExpansion/Warehouse/Election.lean:48–53,79–88` and `YM/R2I/Campaign/Accepted.lean:54–67,114–119`. This extra delay information matters. Arbitrary selected histories need not provide these numerical inequalities from the selection interface alone.

See `YM/Integration/WilsonGraphPaperCorrelations.lean:75–76` and `YangMills/WilsonProof/PublishedLattice.lean:11–31` for the choice and public lattice. No new shooting, field calibration, period selection or coupling matching enters the argument.

The torus has side $P_p D_j$ sites at level $j$, spacing $a_j=1/D_j$ in units $\ell_0$. The physical period is $P_p\ell_0$. Start with the ordinary periodic Wilson law at the actual $\beta_{NpN}=A.\beta(N,p,N)$, full gauge integration, probability Haar and weight $\exp[-\beta_{NpN}\sum_f s(U_f)]$, where
\[
 s(u)=1-\operatorname{ReTr}(u)/d,\qquad
 r(u)=\|u-I\|_{\rm HS}/\sqrt d=\sqrt{2s(u)}.
\]
Use one based square per unordered coordinate pair, in positive orientation. The forward step $j+1\to j$ uses $\beta_{Np,j+1}$, the common positive noise coefficient $\kappa$, and the actual shared frame and predictor tags. The law at $k$ is `YM.OPE.Therm.scene A N p k`, denoted $\mu$. Its density is the complete represented weight divided by the top partition function. See `YM/RG/History.lean:155–241`, `YM/RG/Block.lean:26–67` and `YM/OPE/Therm/Law.lean:30–69`. We use the gauge-invariant Borel events of these random links, before any phase or vacuum projection.

Suppress $k$ and put
\[
 X=\widehat\beta_k=\bar\beta+b_G\log D_k,\quad
 l=\log X,\quad M=\exp((\log l)^2),\quad g=X^{-1/2},\quad t=gM.
\]
Here $b_G>0$ is the source slope. We have $M/l^j\to\infty$ for every fixed $j$, $M=X^{o(1)}$, $t\to0$, and $X/2\le\beta=\beta_{Npk}\le2X$. Write $r_f=r(V_f)$ and $B_k=\{f:r_f>t\}$. The flag set $F$ used in the gas is the union of the four incident vertices over $f\in B_k$. Equality at the threshold is good. See `YM/Gauge/MatrixGroup.lean:116–132`, `YM/RG/Masks.lean:30–42`, `YM/RG/History.lean:70–81,204–230`.

**Existing estimates.** There is more in the Lean source than the fixed-level partition bound following Lemma 16.2 of the manuscript.

* `YM/OPE/Therm/Rite.lean`, `rare`, gives $\Pr(r_f>g l^{12})\le e^{-l^2}$. The threshold $g l^{12}$ is eventually below $t/4$. `YM/Integration/PhysicalWilsonHotAllowance.lean:80ff`, `face`, gives $\Pr(r_f>\rho t)\le \exp(-q M^{1/5})$ for each fixed $\rho>0$ and integer $q$, eventually depending on both.
* [ReplicaPressure.purchased](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/Integration/WilsonThermalReplicaPressure.lean#L128-L163) and [ReplicaChessboard.purchased](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/Integration/WilsonThermalReplicaChessboard.lean#L61-L86) give $e^{-4l^{11}}$ **per occupied cell** for arbitrary arrays of single $g l^{12}$ violations in radius-two windows on a common grid of odd pitch $Q\le l^2$. Entries equal to one cost one. This already implies $\Pr(r_f>g l^{12}\ \forall f\in S)\le e^{-(2/3)l^3|S|}$. Split by base residue modulo $Q$ and plane, keep the largest of $6Q^4$ classes and translate its bases to cell centers. Pull the face in each occupied cell back by its inverse signed copy. A reversed axis shifts the positive base by one, but all four vertices remain within the radius-two window. The threshold event is unchanged by conjugation or inversion. There is no independence assumption.
* The classical method is [Fröhlich, Israel, Lieb and Simon, §4](https://www.math.caltech.edu/SimonPapers/93.pdf#page=19). [Bhattacharjee et al. v7, Theorem 383 and Corollary 384](https://hexagonmath.org/pdf/2610.00341v7#page=212) apply it to bad unit cubes on the bare $SU(2)$ Wilson lattice, with a group extension [around p. 325](https://hexagonmath.org/pdf/2610.00341v7#page=325). Their [Figure 32](https://hexagonmath.org/pdf/2610.00341v7#page=213) gives a frustrated exterior. Their bare tests have a different normalization and block map. I found no statement in the inspected November sources of the all-subset energy moment below, its two-sided consequence (1) or the corresponding two-sided estimate for the largest cluster on this blocked law. No priority claim.

## 2. Extensive energy bound with the correct denominator

Let $b$ and $d_0$ be `clip.linear` and `clip.direct` at $k$. The strict kink condition is $0<b<d_0/16$. Define
\[
 h_f=\beta
 \begin{cases}
 d_0r_f^2/2 & r_f\le t,\\
 b t r_f & r_f>t.
 \end{cases}
\]
The coefficient jumps **down** on leaving the good set. Always $h_f\ge\beta b\min(r_f^2,t r_f)$. I claim that, with $V=(P_pD_k)^4$ the number of sites,
\[
              \mathbb E_\mu e^{\sum_f h_f}\ \le\ e^{V l^2}.             \tag{2}
\]

Indeed the signed-channel average acts on the whole principal action. The direct sum $\sum_f h_f$ is invariant under the induced permutation of positive faces, including any based shifts and reversals. All retained transported squares are nonnegative. By `YM/RG/PathActions.lean:126–138,205–230` and `YM/Vac/Caps.lean` ($\mathrm{volumeE}$, $\mathrm{healthy\_atom}$, $\mathrm{volume\_price}$), the remaining regular and canonical terms in absolute value cost at most $V\sigma$, where
\[
 \sigma=\delta+\beta A_0(t^3+t^4)+\Lambda t^2.
\]
Here $A_0$ is the stage path budget, $\Lambda$ the loop cap and $\delta$ the regular allowance. Every surviving masked atom pays one $t$ per leg. Without those powers the estimate fails.

The forced gas has absolute value at most one by `YM/SectorNext/VACUUM_NORMALIZATION/Covered.lean:179–188,245–259`. In fact the stronger bound there is
\[
 (1_{F=\varnothing}+w\,1_{F\ne\varnothing})
 \exp\{-\gamma |F|\},\qquad
 w=e^{-M^{1/5}},\qquad \gamma=\frac{\text{supportExponent}}{(2\lceil l^2\rceil+1)^4}.
\]
It charges the unique owner of a remaining flag, using the weighted site sum of absolute activities and disjoint exact coverage. A single activity may own many flags. The $w$ in this formula occurs only once, and the cover rate $\gamma$ with the funded exponent $100$ tends to zero. This estimate alone does not pay the cell entropy. The gain in (2) comes from retaining the clipped action. Individual signed gas products have no probability interpretation.

Writing $v$ for the scalar per site, the numerator after inserting the exponential in (2) is at most $\exp[V(v+\sigma)]$. For the denominator restrict every link to chord $\le g/4$. This forces every face chord $\le g\le t$, so the gas equals one. The row bound and Haar ball estimate in `YM/Vac/Shelter.lean:19–48,52–126` give the lower bound
\[
 \exp V\left[v-\sigma-\beta\,6(d_0 g^2+(A_0g)^2)/2
             -4\dim_{\mathbb R}(\mathrm{Mat})\log(16/g)\right].
\]
The complete density is positive elsewhere. The scalar cancels on this same torus. The cost per site is at most `Vac.treasury` by `YM/Vac/Treasury.lean:28–55`, at most `Vac.fiat` eventually by `treasury_stage` there, and $\le l^2$ by `Poetry.stage.price` in `YM/OPE/Therm/Request.lean:12–28`. This proves (2). The same stage receipt gives $b\ge10/l$, $10^5(J_k+1)\le l$ and $\mathrm{block}(j)\le\log\widehat\beta_j$ for every $j$.

## 3. Localizing the energy without a dilution by the cell volume

Choose $i<k$ by decreasing the level from $k$ until the first pitch $Q=D_k/D_i>l^2$. Such an $i$ exists eventually since $D_k>l^2$. The final ratio is $\mathrm{block}(i)\le l$, so $Q\le l^3$. All subdivision ratios are odd and $4\mid P_p$ by `YM/Lattice/Scale.lean:21–60`. Center cells on the $i$-grid. At every level $j\ge k$ the pitch $D_j/D_i$ is odd and the number of cells per axis $P_pD_i$ is even. The opposite reflecting seams pass through link midpoints. No power-of-two hypothesis is used.

Set $H=30(J_k+5)$ and $R_0=(Q-1)/2-H$. The sites retained in a cell are the centered max-norm window of radius $R_0$, of side $m=Q-2H$. Keep a face only if **all** corners are retained in the same cell. The strict room condition is $2(R_0+H)=Q-1<Q$. In finer native units the radius updates by
\[
 R_{j+1}=\mathrm{block}(j)\,[R_j+10(J_{j+1}+3)]\quad (R_k=R_0).
\]
The quantity $a_j(R_j+30(J_j+5))$ is nonincreasing since each block is at least three and $J_{j+1}\le J_j+1$. Thus at every intermediate output level the site windows are disjoint and inside the appropriate chambers. See `YM/Push/GRID_APPROXIMATION/Geometry.lean:50–163`.

Use [ReplicaChessboard.original](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/Integration/WilsonThermalReplicaChessboard.lean#L12-L60) with this larger radius. In brief, the joint backward conditional expectation of a product of cell functions factors because the complete intermediate **site** sets are disjoint. The likelihood sums once over each shared site tag and unused noises integrate to one. Signed copies commute with the backward integrals. The fine Wilson weight admits the link-reflection inequality by positivity of the crossing kernel proportional to $\exp[\beta_{NpN}\operatorname{ReTr}(UV^\dagger)/d]$ after fixing the seam links for gauge-invariant tests. Apply chessboard there and undo the lift for every full array. This is also the content of `Many.lean:19–54` in the grid directory and manuscript (23.9)–(23.10). No reflection positivity of the whole blocked law across arbitrary cuts has been assumed.

For each cell use the exponential of the sum of $h_f$ on its retained members of $S$, brought to the reference chamber by the inverse reflected copy. These functions are bounded Borel at fixed regulators, gauge invariant and real. Full dissemination of any one entry contains **distinct** faces, since its copies lie in disjoint chambers and each signed map is bijective on faces. Its product is bounded by $e^{\sum_f h_f}$. By (2), taking the root of order $V/Q^4$ costs at most $e^{Q^4 l^2}$ for that entry. An empty entry costs exactly one. The number of nonempty entries is at most $|S|$.

Translate $S$ by each of the $Q^4$ residues, using `YM.OPE.Therm.retune` to return to the original coordinates after each estimate. This translates the tests, leaving the actual blocking origins fixed. Each face is retained a fraction
\[
               \alpha=\frac{m^2(m-1)^2}{Q^4}=1-O(1/l)
\]
of the time, since it extends by one site in exactly two axes. Jensen's inequality over the offsets gives the all-subset moment
\[
        \boxed{\ \mathbb E_\mu\exp\left(\alpha\sum_{f\in S}h_f\right)
                   \le \exp\{l^{14}|S|\}.\ }                             \tag{3}
\]
The only cardinality cost is the additive $l^{14}$ per face in the log, negligible at the flag scale. For thresholds $u_f\ge0$, (3) bounds the log probability that all $r_f>u_f$ by
\[
             l^{14}|S|-\alpha\beta b\sum_{f\in S}\min(u_f^2,t u_f).
\]
At $u_f=t$ the cost per face before $\alpha$ is at least $5M^2/l$. This gives (1) uniformly, since $l^{15}/M^2\to0$. Even $u_f=g l^8$ gives an upper bound $e^{-4l^{15}|S|}$ eventually. This last threshold lies below the source's $g l^{12}$. Positivity of the energy, the complete-denominator comparison and retaining all faces of a cell are essential to (3).

## 4. Reverse bound by fourteen one-link translations

Fix one link $e$ and all other level-$k$ links. For $N=k$ its conditional density against probability Haar is proportional to the exponential of minus $\beta$ times six staple costs. For $N>k$, condition further on the previous field and all last-step tags. The density is then proportional to $\exp[-\kappa\beta_{Np,k+1}s(vQ_e^{-1})]$ with a fixed prediction $Q_e$. This uses the *forward* joint law. Integrating the posterior of the previous field and tags preserves every uniform conditional lower bound. By the stage bound on $\mathrm{block}(k)$,
\[
 \widehat\beta_{k+1}=X+b_G\log(\mathrm{block}(k))\le 2X
\]
eventually, so the multiplier in the second case is at most $4\kappa X$.

Choose a skew-Hermitian Lie generator $Y$ with $\operatorname{Tr}Y^*Y=d$. The simple Lie algebra is nonzero. For either normalized one-link density $w_e$ and every link value $v$,
\[
 \left|\frac{d^2}{du^2}\log w_e(v e^{uY})\right|
 \le K X,\qquad K=\max(12,4\kappa).
\]
Indeed each differentiated trace has two generators beside unitary factors, with absolute trace at most $\|Y\|_{\rm HS}^2=d$, also for inverse traversal. For a face using $e$, its *good* constraint on $v$ is one closed chord ball of radius $t$ by bi-invariance and inversion. At most six such balls must be avoided to make every prescribed incident face bad.

Write $D$ for the complement of their union. The fourteen points $v e^{\pm 3j tY}$, $1\le j\le7$, have pairwise chord distances strictly larger than $2t$ eventually, uniformly in $v$, since $r(e^{uY})/|u|\to1$ and the list is fixed. At least one opposite pair avoids all the balls. For this pair the arithmetic-geometric mean and the log second derivative bound give
\[
 \sum_{j=1}^7\sum_{\pm} (1_D w_e)(v e^{\pm3jtY})
       \ \ge\ 2w_e(v)\exp[-K X (21t)^2/2].
\]
Integrate in $v$ by right Haar invariance. The conditional success probability is at least $\frac17 e^{-441 K M^2/2}\ge e^{-C M^2}$ with $C=441K/2+\log7$. No selection of a measurable favorable pair is necessary.

Let $J$ be any deterministic set of links meeting every face of $S$. Order $J$ and assign each face to the last link of $J$ on it. Integrate constraints in reverse order. Earlier assigned constraints do not involve that link, so the previous bound and the tower property give
\[
 \Pr(S\subseteq B_k\mid V_{J^c})\ge e^{-C M^2|J|}\quad\text{a.s.}           \tag{4}
\]
One link per face, with repetitions removed, yields the lower half of (1). This also explains why taking a no-flag event for an entire physical box can be expensive.

**Counterexample to the opposite conditional estimate.** The complementary three-link paths of the six faces through one link are mutually edge-disjoint for these periods. Specify the exterior so the six centers of their good balls are distinct fixed group elements. Each path can be set independently by one of its links. For small $t$ the balls stay disjoint on an open set of exteriors, of positive probability by strict positivity of the scene density. At most one of the six faces can be good for any remaining value of $e$. Thus some face has conditional probability of being bad at least $5/6$ on a positive-measure set, by a finite union argument. Symmetry moves that assertion to any designated face. This works even after blocking, regardless of the posterior over predictors. It concerns conditioning on **links**, and makes no assertion about stochastic domination of the indicator process.

## 5. Geometry of the flags

Put $c_k=4M^2/l$. For any set of sites $U$, each site has 24 incident squares and one square accounts for at most four sites. A union bound over witness assignments in (1) gives
\[
                  \Pr(U\subseteq F)\le(24e^{-c_k/4})^{|U|}.            \tag{5}
\]
For a graph on the faces of maximum degree $\Delta\ge2$, a bad component of at least $n$ faces meeting a specified root set $W$ has probability at most
\[
                 |W|\,\Delta^{2(n-1)}e^{-c_k n}.                       \tag{6}
\]
Take a connected $n$-subset from a root and traverse a spanning tree in $2(n-1)$ steps. For shared-vertex adjacency $\Delta\le92$ suffices. Even joining faces within any fixed polynomial in $l$ lattice steps only costs $O(\log l)$ in $\log\Delta$, so this includes halos comparable to the cover radius. Such a graph measures actual nearby flags. A single long forced support is a different object.

For example, take two time planes at torus distance $0<s\le P_p/2$ in reference units. A shared-vertex path connecting them from a starting face in $W$ needs at least $n=\lceil sD_k\rceil$ distinct faces, since a shortest such path in the component has no repeats and each face spans at most one step in time. Thus (6) gives exponential decay in physical distance at fixed $k$ and fixed root count. The root factor cannot be omitted on an unbounded transverse section.

**Two-sided cluster size in a fixed box.** Take a cube of side one reference unit inside the torus and let $L_k$ be the largest cardinality of a connected set of bad faces contained there, with the shared-vertex convention. Uniformly in $N\ge k,p$, with probability tending to one as $k\to\infty$,
\[
 \left\lfloor\frac{\log D_k}{C M^2}\right\rfloor
 \ \le\ L_k\ <
 \left\lceil\frac{6\log D_k}{c_k-2\log92}\right\rceil .                \tag{7}
\]
For the upper tail use (6) with $O(D_k^4)$ possible roots. For the lower tail let $n$ be the left integer, which tends to infinity since $M^2=X^{o(1)}$ and $X=\bar\beta+b_G\log D_k$. Pack at least $cD_k^4/(n+1)$ link-disjoint straight rows of $n$ consecutive coplanar faces inside the box. For instance use $1,2$ squares running along axis one, skip a column between rows on the same line and space their second coordinates by two. Each all-bad row has conditional probability at least $D_k^{-1}$ even given the other rows, by (4). The probability all rows fail is at most $\exp[-cD_k^3/(n+1)]$. The upper tail also bounds components meeting the box if they are allowed to extend outside.

In particular the largest cardinality in (7) is $\log D_k\cdot M^{-2+o(1)}$. A vanishing physical diameter and a diverging number of consecutive bad plaquettes are compatible. The same row argument with $n=1$ gives a no-flag probability at most $\exp[-cD_k^4 e^{-CM^2}]$ in the box. It vanishes despite the vanishing expected *fraction* of bad plaquettes. These claims are uniform finite-law estimates. For fixed $k$, upper bounds for finite open bad events pass to weak limits of windows by Portmanteau. The lower bounds also pass for unconditioned finite windows because the last-step densities are bounded uniformly there at fixed $k$, so threshold boundaries have zero limiting measure. Indeed the chord-square has nonzero radial derivative on sufficiently small positive spheres in the identity chart, and a face uses a link only once. No exchange of continuum, period and level limits or conditioning on phase labels is needed.

## 6. What remains open

The source already rules out treating a singleton tail as the obstacle. The gain in (3) is a nearly full coefficient of the direct energy on any prescribed subset. The argument does not turn a forced label into a sampled polymer, compare two exterior responses on the good field, or establish conditional independence across a good region. In particular, a global replacement of the physical density by its all-good part fails the no-flag test in §5.

Even on binary variables the upper subset tail cannot ensure mixing. Choose a fair bit once for the whole lattice and, given the bit, draw independent indicators of density $e^{-c_k}$ or $e^{-c_k}/2$. Every subset has the required upper bound, while the covariance at every nonzero separation is $e^{-2c_k}/16$. A decoupled massless scalar also leaves (1)–(7) unchanged on the gauge marginal while adding arbitrarily low positive energies. These examples test the inference only.

The next needed step for the [coarse line criterion](../proofs/coarse-line.md) is to bound dependence transmitted through the good links and through interactions that reach over a good region. It would suffice to bound the information retained between its separated strips at a common physical exponential rate on cofinally many levels, including the good field. No physical Hamiltonian gap, phase uniqueness or further ultraviolet identification follows here.

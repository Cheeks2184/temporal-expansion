# Localizing conditional responses in a signed gas with compulsory coverage

**Scope.** This is a finite-volume theorem with volume-independent constants. The gas coefficients can have either sign. We need positivity and a local ratio bound only for complete vacuum weights evaluated on genuine configurations. The theorem has two conclusions. A normalized mixed source coefficient is exponentially small on sufficiently sparse backgrounds. A single normalized coefficient is exponentially insensitive to distant data on the same class. With bounded observations, a joint rare-event estimate converts both conclusions to averaged exponential bounds. Neither conclusion asserts decay of the covariance of the retained field.

The distinction matters in the [November expansion](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=250), (7.4) and (22.7). A connected bound on the regular action does not immediately bound the derivatives of a log of a *forced sum*. An arbitrarily small activity may be mandatory. This note gives an additional argument using the freedom to remove whole defects, even when a global replacement by an all-good sample has negligible probability.

## 1. Precise input

Work on a finite nearest-neighbour four-torus, with graph distance. The deterministic argument works on other finite graphs as well. Use commuting markers $z_1,z_2$, $z_i^2=0$. Write $z^T=\prod_{i\in T}z_i$. For each background $V$ consider
\[
 H(V,z)=\exp\!\left(\sum_\nu z^{T_\nu}F_\nu(V)\right)
     \sum_{\mathcal B\ {\rm admissible}}
       \prod_{\alpha\in\mathcal B}
          \left(K_\alpha(V)+\sum_\xi z^{T_{\alpha,\xi}}K_{\alpha,\xi}(V)\right),
 \qquad W(V)=H(V,0)>0.                                             \tag{1}
\]
All marker sets displayed as superscripts are nonempty. The unmarked regular exponential has already been divided out. A global singleton constant in the source exponential can be kept at its anchor. Admissible families have disjoint exclusion supports. Each forced term records a nonempty set of flags in its support, and their disjoint union must equal the actual flags. Require that its local flag record equals the actual flags on its exclusion support, inserting that predicate if necessary. Every other dependence, including a last local flag read, belongs to its declared footprint. A footprint may strictly contain the exclusion support.

There is a finite set $D$ of independently removable defects. For each $S\subset D$ let $V^S$ keep the defects in $S$ and fill the rest, $V^D=V$. Each $i\in D$ has a nonempty connected footprint $B_i$ of size $b_i$ which includes every changed site, every endpoint of a changed link, and all its flags. Retaining $i$ changes only its own data relative to the filled configuration. All flags arise in retained defects and the set belonging to each is fixed independently of the others. Any point belongs to at most two defect footprints, allowing the comparison of two different backgrounds below. Assume, for $u\ge0$,
\[
 W_S=W(V^S)>0,\quad W_\varnothing=1,\qquad
     W_{S\setminus A}/W_S\le\exp(u b(A)),\qquad
 b(A)=\sum_{i\in A} b_i,\quad A\subset S.                            \tag{2}
\]
A completely filled background has no flags, hence the normalization. This hypothesis is weaker than asking that any artificially punctured gas be positive. The local coefficients in (1) must be the same functions throughout. A choice of expansion depending nonlocally on which defects were removed would invalidate the argument.

For each coefficient atom $e$ in (1) fix a footprint $Y_e$ including its dependencies, exclusion support if any, and every marked anchor it carries. Give it a connected hull $H_e\supset Y_e$ of size $h_e$. The hull can include sites the coefficient does not read. Use the actual $Y_e$ for interactions. The following explicit smallness conditions suffice. For some $0<\theta\le1/16$ and $0<r\le1$, require
\[
 \sup_x\sum_{e:Y_e\ni x}\|w_e\|_\infty r^{|T_e|}e^{3\theta h_e}
                   \le \theta/8 .                                \tag{3}
\]
Here $w_e$ ranges over the individual regular marked, forced unmarked and forced marked coefficients, the unmarked terms having $T_e=\varnothing$. The supremum norm is over all allowed backgrounds, including the predicate. The radius $r$ can absorb any finite marked bound. Only the unmarked part requires smallness at a given $\theta$. If the original support has a connected cover by $d_M$ balls of radius $M$, a unit enlargement has a connected hull of size $\le C(1+M)^4 d_M$. An overlap test at the enlarged sites costs at most a constant in a site supremum for one added layer. Thus an exponential cover norm with rate $a$ can be used with $\theta\le a/[3C(1+M)^4]$. For a marked sum rooted at its anchor one can charge the entire weighted sum at any tested site. No bound uniform in the field normalization is required on $r^{-1}$.

For a probability interpretation let $H(V,z)/W(V)$ be the conditional moment polynomial of $(F,G)$, namely $\mathbb E[(1+z_1 F)(1+z_2 G)\mid V]$. Then
\[
 k(V)=[z_1 z_2]\log H(V,z)=\operatorname{Cov}(F,G\mid V),\qquad
 f(V)=[z_1]\log H(V,z)=\mathbb E[F\mid V].                          \tag{4}
\]
The covariance is bilinear. A conjugate can be put in the definition of $F$. The deterministic results concern these two algebraic coefficients whether or not there is a conditional model.

## 2. The identity

Introduce defect variables $x_i$, with $x^S=\prod_{i\in S}x_i$. Form the **two-copy** sum
\[
           P(x,z)=\sum_{S\subset D}x^S H(V^S,z)H(V^S,-z),\qquad
           c_A=[x^A z_1z_2]\log P.                                 \tag{5}
\]
Logs are formal at constant term one. For square-free extractions one may also set $x_i^2=0$. The single-marker coefficients in $P$ vanish. Its mixed coefficient at $x^S$ is exactly $2W_S^2 k(V^S)$. Multiplying $[z_1z_2]\log P$ by $P(x,0)$ and extracting $x^D$ gives
\[
                 2 k(V)=\sum_{A\subset D} c_A
                         \frac{W_{D\setminus A}^2}{W_D^2}.           \tag{6}
\]
Only logarithms at vanishing retention activities have to be expanded. There is no expansion of $1/W_D$, and the actual configuration is never obtained by evaluating a cluster series at $x_i=1$.

For a single source at two backgrounds $V,\widetilde V$ take a union list of defect variables, identifying common defects and letting each copy ignore the other's remaining ones. Use $P=\sum x^S H(V^S,z)\widetilde H(\widetilde V^S,-z)$ and $c_A=[x^A z]\log P$. The same multiplication gives
\[
 f(V)-\widetilde f(\widetilde V)=
           \sum_{A\subset D}c_A
           \frac{W_{D\setminus A}\widetilde W_{D\setminus A}}
                {W_D\widetilde W_D}.                               \tag{7}
\]
In this case (2) applies separately to the two sublists, so the factor is again at most $\exp(2u b(A))$.

## 3. Why the new logarithm is local

Take $\sigma=3\theta+\log(16/\theta)$ and assign $|x_i|=e^{-\sigma b_i}$, $|z_j|=r$ as **absolute coefficient weights**. The following rooted bound is useful. Each $c_A$ in (5) is a sum of terms $c_{A,\lambda}$ with a connected union of hulls containing both anchors and every $B_i$ for $i\in A$. Let $h_\lambda$ be the sum of the constituent hull sizes, counting repetitions. For the single comparison the same holds with its one anchor. Then
\[
 \sum_{A,\lambda} |c_{A,\lambda}|e^{-\sigma b(A)}
           r^q e^{\theta h_\lambda}\le\theta,\qquad
  q=2\text{ for (6)},\quad q=1\text{ for (7)}.                       \tag{8}
\]

**Proof.** In each copy expand the marked regular exponential, which just chooses subsets of its atoms modulo the square-zero markers. In a forced label choose at most one version, unmarked or marked. Regard each retained defect as an additional atom carrying $x_i$ with footprint and hull $B_i$. Decompose all chosen atoms into connected components using overlap of footprints, including overlaps between copies. This is a decomposition for estimating weights, distinct from the original exclusion rule inside each copy.

Every actual flag is now a demand at a retained atom. Each demand must be met exactly once in its own copy. That is a condition within its component because any label that meets a demand intersects the corresponding defect. A forced coefficient touching no retained atom cannot have a nonempty valid flag record. Exclusions, predicate checks and all dependences on retained data also occur within a component. Evaluate every local coefficient on the filled background with only its component's defects restored. Any other restoration leaves the data it reads unchanged. Thus component weights multiply exactly, and the only remaining exclusion between components is footprint overlap. Conversely a compatible collection of internally valid components reconstructs the term. In the comparison, a defect missing in one copy makes no demands there. The retained variables generate a gas of ordinary hard-core components. The use of nilpotent markers imposes no additional spatial interaction. Repeated markers vanish on multiplication.

Here are explicit convergence details. Let $a_e$ bound the absolute weight of one primitive atom at these radii, in either copy or the defect list. In the two copies (3) costs at most $\theta/4$ in total, and the defects cost at most $2e^{3\theta-\sigma}=\theta/8$ per site. Hence
\[
             \sup_y\sum_{e:Y_e\ni y} a_e e^{3\theta h_e}\le\theta .
\]
For all possible connected components $\gamma$ with footprint $Y_\gamma$ and additive size $h_\gamma$, let $a_\gamma$ be the product of the primitive bounds. Then
\[
       \sup_y\sum_{\gamma:Y_\gamma\ni y} a_\gamma e^{2\theta h_\gamma}
                       \le\theta.                                  \tag{9}
\]
Indeed select a root meeting $y$ and sum over spanning trees, dropping all internal restrictions for this upper bound. With elementary weights $b_e=a_e e^{2\theta h_e}$, the sums of rooted trees of bounded height are dominated by iteration from zero of
\[
             T_e=b_e\exp\Big(\sum_{f:Y_f\cap Y_e\ne\varnothing}T_f\Big).
\]
The factorials account for unordered children. Every tree on distinct atoms is counted at least once, and extra trees with repeated labels only increase the bound. Induction gives $T_e\le a_e e^{3\theta h_e}$, since $|Y_e|\le h_e$. Sum over roots. All signed weights have been majorized only after the exact component decomposition.

Apply the [Kotecký–Preiss bound](https://www.math.ucla.edu/~biskup/290k.1.24w/PDFs/Kotecky-Preiss.pdf) to activities bounded by $a_\gamma e^{\theta h_\gamma}$, with size function $\theta h_\gamma$. By (9) the sum for incompatibles is at most $\theta |Y_\gamma|\le\theta h_\gamma$. The absolute log-cluster sum touching a given site is at most $\theta$, by using a test polymer supported at that site with size $\theta$ and zero activity. Equivalently root the log expansion at a component meeting the site and apply the tree-graph inequality, then (9). Use one prescribed source anchor as this site. Each log cluster is connected by footprint overlaps and contains a connected union of the indicated hulls. Taking just the specified square-free coefficients gives (8). Bounds are absolute also for countable families by finite truncation and the same majorants. This proves (8).

## 4. Sparse configurations and local comparison

For an anchor $o$, scale $R\ge1$ and
\[
                   \delta=\frac{\theta}{8(\sigma+2u)}
\]
call a defect list sparse from $o$ above $R$ if every connected set of sites $C$ containing $o$, $|C|\ge R$, satisfies
\[
                \sum_{i:B_i\subset C} b_i\le\delta |C|.             \tag{10}
\]
These are **contained** footprints. A long thin path past the corner of a large footprint is not charged for all its sites unless they enter the connected set. The additive size in (8) includes those sites when a defect variable occurs.

If the two anchors have distance $d\ge1$ and (10) holds above $d$ from the first, then
\[
                      |k(V)|\le \frac{\theta}{2r^2} e^{-\theta d/2}.
                                                                      \tag{11}
\]
Indeed for the cluster in (8) use the union of its hulls as $C$. Its size lies between $d$ and $h_\lambda$. All footprints charged by (6) are contained in $C$. The factor to recover the actual positive ratios from the weighted sum costs at most $e^{(\sigma+2u)b(A)}\le e^{\theta h_\lambda/8}$. This leaves the claimed decay, with slack.

For (7) suppose all local coefficient rules agree and both filled backgrounds, defect locations and restoration rules coincide in the ball of radius $R$ about the source, in the following sense. For every cluster confined there the two copies read identical data on each local footprint after retaining the same common variables, and no unmatched variable has a footprint inside the ball. Then among clusters confined there, exchanging the copies negates the single-marker coefficient. Their sum vanishes for each $A$. The others have $h_\lambda\ge R$. If the two lists separately satisfy (10) above $R$ from the source then $b(A)\le2\delta h_\lambda$. Hence
\[
                  |f(V)-\widetilde f(\widetilde V)|
                     \le\frac{\theta}{r}e^{-\theta R/2}.             \tag{12}
\]
This cancellation is local on the list of clusters, before (2) is applied. It uses no lower bound on a separately truncated partition sum.

## 5. From deterministic to mean bounds

Suppose the background comes with distinguished elementary faces, called hot, such that for every list of $b$ distinct faces
\[
              \Pr(\text{all are hot})\le e^{-K b}.                   \tag{13}
\]
Assume every $B_i$ contains the base vertices of $n_i\ge1$ such faces, assigned to disjoint lists, with $b_i\le B n_i$, $B\ge1$. Put $\epsilon=\delta/B$. A failure of (10) supplies a connected set of size $l\ge R$ containing the source and at least $\epsilon l$ hot faces based there. A depth-first traversal of its spanning tree of length at most $2l$ orders $b\ge\epsilon l$ of them with total graph distance between consecutive bases, starting at the anchor, at most $2l$. For $0<\epsilon\le1$, summing $e^{-\epsilon d}$ from one base over all next faces costs at most $6(3/\epsilon)^4$ on the periodic graph. This follows by lifting shortest coordinate displacements to $\mathbb Z^4$. Thus if
\[
                  K\ge 5+\log(486\,\epsilon^{-4}),                   \tag{14}
\]
the failure probability is at most
\[
 \sum_{l\ge R}\sum_{b\ge\epsilon l}
         e^{2\epsilon l}\big(486\,\epsilon^{-4}e^{-K}\big)^b
       \le \frac{e^{-3\epsilon R}}{(1-e^{-5})(1-e^{-3\epsilon})}.
                                                                      \tag{15}
\]
Count only distinct faces before applying (13). The unrestricted sums merely majorize the number of choices. This enumeration requires logarithmic growth in $B,u,\theta^{-1}$, unlike counting arbitrary connecting animals and then paying for a very small fraction of their sites.

For $|F|,|G|\le M$ the deterministic upper bound $2M^2$ for (4) handles the exceptional event. Thus with $A_\epsilon=[(1-e^{-5})(1-e^{-3\epsilon})]^{-1}$,
\[
 \mathbb E|\operatorname{Cov}(F,G\mid V)|
   \le \theta(2r^2)^{-1}e^{-\theta d/2}
                       + 2M^2 A_\epsilon e^{-3\epsilon d}.          \tag{16}
\]
Only $M$ and $r$ depend on the normalization of the probes.

For a localized approximation to $f(V)$, resample $\widetilde V$ independently conditionally on the links in a ball of radius $4R$ about its anchor, for $R$ much larger than the fixed local size needed to define hot faces and the initial selected boxes. The two unconditional marginals have the same law. Use the [geometric replacement](plaquette-healing.md) with a fixed cubulation. Components and their fillings can be coupled identically near the anchor except when one touches the radius-$R$ ball and extends outside the radius-$2R$ ball. Such a component has $b_i\ge R$ and the union of its footprint with a shortest path to the anchor has size at most $b_i+R+1$. This violates (10) for the stated $\delta$. On the two sparse events, every component meeting the inner ball, including its neighbours needed to decide membership and its entire boundary, is identified within the observed ball. Choose identical filling seeds for matching components. Equations (12) and (15), followed by conditional Jensen, give
\[
 \mathbb E\big|f(V)-\mathbb E[f(V)\mid V|_{\mathcal B_{4R}(o)}]\big|
     \le (\theta/r)e^{-\theta R/2}+4M A_\epsilon e^{-3\epsilon R}.    \tag{17}
\]
A deterministic choice works when all identities hold everywhere. With almost-everywhere identities use the positive-volume filling kernels in [§4 of the repair proof](plaquette-healing.md#4-ratios-and-exceptional-sets). The coupled draws need not be independent of each other for (15).

It follows, for probes at distance $d$ and $R=\lfloor d/16\rfloor$ large, that
\[
 \left|\operatorname{Cov}(F,G)-
       \operatorname{Cov}\big(\mathbb E[F\mid V|_{\mathcal B_{4R}(o)}],
                              \mathbb E[G\mid V|_{\mathcal B_{4R}(o')}]\big)\right|
 \le \text{right side of (16)}+2M\,\text{right side of (17)}.          \tag{18}
\]
The local replacements preserve their means. This is the tower formula for covariance and a two-term telescoping estimate. Conditional expectations of gauge-invariant fields have gauge-invariant local versions when the joint law is gauge covariant, by averaging over the finitely many local vertex gauges. In particular (18) does not automatically become a correlation bound. The retained variables may still carry massless modes.

## 6. Limitations and checks

The [independent replica proof](../reviews/signed-replica.md) also treats different choices of fillings. Run `python3 ym/experiments/defect_replica.py` from the root for [exact rational checks](../experiments/defect_replica.py) on 16 subsets, a signed dimer control, a cut separating the anchors and an example where dropping the ratios in (6) changes the answer.

* The log expansion at the empty retained set differs from a small-coupling expansion of the full field. An array of independent forced singleton weights $h\ll1$ has $W_D=h^{|D|}$, even though each activity is small. Removing one defect costs $1/h$, illustrating exactly the loss in (2). Without local ratios or a substitute one cannot use (8) directly at the original set.
* Uniformity on the exceptional event is essential. For an unbounded sequence of cutoff-dependent literal source insertions, growth of their suprema can destroy (16)–(17). The intended application uses bounded readings of a **fixed** finer level first, before varying accuracy. Control of the marked regular and forced expansions must hold down to the same lower stop.
* No assertion here treats positivity of a constrained gas as a consequence of convergence for small retention fugacity. Nor does it assume typical fields have no defects. See [the actual hot-face analysis](../reviews/coarse-flags.md).
* For context, [Bertini, Cirillo and Olivieri](https://arxiv.org/abs/1110.6034) derive tree decay of semi-invariants from expansions of log partition functions. Their [graded expansion](https://arxiv.org/abs/1110.6028) treats regions of different quality. The present argument uses a different input, an unnormalized signed sum with compulsory coverage. The replica identities keep its true denominator and charge only defects in the connecting component. No priority claim is made.

# Conditional information through a shell of retained Wilson links

**Research result for review.** The assumptions are estimates on the actual vacuum representation and shooting schedule of the [November Wilson construction](../sources/frontier.md). No marked transfer or spectral threshold is assumed. The argument concerns a conditional probability of the retained classical field. It permits a long-range mode transported *through* the conditioning region.

## 1. Statement and scales

Fix a compact connected simply connected simple matrix group and faithful unitary representation. This includes $SU(n)$, $n\ge2$. Use the [same Wilson law and block history](../reviews/coarse-information.md#1-law-and-order-of-quantifiers), Haar probability, full periodic cube of side $P_pD_N$ in fine sites, coupling $\beta_{NpN}$ and unit of length $\ell_0$. At depth $k\le N$ let $V$ have the actual pushed law with density $p_k$ relative to probability Haar on the independent positive links. Use
\[
 X=\widehat\beta_k=\bar\beta+b_G\log D_k,\quad l=\log X,\quad
 M=e^{(\log l)^2},\quad g=X^{-1/2},\quad t=gM,\quad m_0=\lceil l^2\rceil .
\]
Distances $d$ are nearest-neighbour graph distances in **level-$k$ sites**, using the closest endpoints for links. One step has length $\ell_0/D_k$. The symbols $M$ and $m_0$ denote respectively a threshold multiplier and a cover radius.

**Proposition.** There are $k_0,C,c>0$, depending only on the fixed run and group, such that for $k\ge k_0$, all $N\ge k$, all admitted parent periods, and any partition of the positive links into $A,B,C_0$,
\[
 I(V_A:V_B\mid V_{C_0})\ \le\
 C_k \sum_{a\in A}\exp[-c\,d(a,B)/X^2] .                           \tag{1}
\]
The same bound holds with $A,B$ exchanged. One can take $C_k\le C X^{C}$ after increasing the fixed constants. Empty $A$ or $B$ gives zero. The conditioning is on the **entire complement**. For a flat separating layer, the sum charges the area, a factor of order $1+X^2$ and the exponential of minus the minimum separation times $c/X^2$. The bound treats the arbitrarily long transverse directions without a square of their area.

In particular, at fixed depth the constants in (1) do not deteriorate under finer input cutoff or larger period. The physical rate appearing in this conditional comparison is $cD_k/(X^2\ell_0)$. It diverges as $k\to\infty$. Interpreting this rate as a lower bound on a particle mass would be an error. For example a nearest-neighbour critical spin law has *zero* conditional information across a separating layer.

## 2. What is used from the construction

Paths in this section refer to the [pinned Lean tree](https://github.com/yang-mills-group/OpenAI-YM-20261104/tree/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM). This is a mathematical source audit, without claiming full kernel replay. For another blocking scheme the following conditions must be checked anew.

**Positive finite energy.** At fixed period and mesh, $p_k>0$. If $V,V'$ differ on $h$ links, then
\[
                |\log p_k(V')-\log p_k(V)|\le C X h.                \tag{2}
\]
Indeed the [last noise](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/RG/Block.lean#L40-L73) multiplies translates of $e^{-\kappa\beta_{Np,k+1}\mathrm{price}}/Z$ with $0\le\mathrm{price}\le2$. Its ratio is bounded before any average over predictions or input links. The whole average is positive, and $\beta_{Np,k+1}\le 2\widehat\beta_{k+1}\le 4 X$ eventually by the schedule. If $N=k$, each link meets six elementary plaquettes and the same bound follows directly. We may use the positive version of the density, with the almost-everywhere precautions below.

**Vacuum decomposition.** Write $p_k(V)=\mathrm{const}\ e^{E(V)}W(V)$ using [History](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/RG/History.lean#L155-L233). $W$ is the forced sum in (1) of [signed locality](signed-locality.md), with no sources, hard flags at the vertices of all faces $r_p>t$, $r_p=\sqrt{2\,\mathrm{price}(V_p)}$. Its mandatory nonempty inventories, disjoint supports and eligibility condition are in [Activities](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/RG/Activities.lean#L37-L137). [Masks](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/RG/Masks.lean#L85-L104) permits a one-plaquette enlargement for the final flag reads. Because the [cover](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/Lattice/Support.lean#L50-L74) has connected union in the max metric, the read set has a nearest-neighbour connected hull of size at most $C(1+m_0)^4$ times the cover number. Connect adjacent corner contacts by at most four unit steps. Its diameter obeys the same bound. The support exponent is bounded below by a positive constant by monotonicity. Thus choose
\[
                 \theta=c_0(1+l)^{-8}\le1/16
\]
with $c_0>0$ sufficiently small, fixed in the run. The weighted hit sum in (3) of that proof is at most $C e^{-M^{1/5}}\le\theta/8$ for large $k$. This uses the original hit norm and the constant number of translates in a one-plaquette read enlargement. No connected hull is used to enlarge the **exclusion rule**.

**Regular exponent.** Up to the constant, $E$ is a sum of scalar functions $e_i$ with footprints $Y_i$. For some $c_1>0$ it satisfies
\[
 \sup_x\sum_{i:Y_i\ni x}
    e^{\lambda\,{\rm diam}(Y_i)}\|e_i\|_\infty\le U_k,\qquad
 \lambda=c_1(1+l)^{-8},\qquad U_k\le C X(1+l)^{12}.                 \tag{3}
\]
Here and below the particular powers used for logarithmic overhead are loose. To verify (3), use the stage prices in [Offstage](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/OPE/Therm/Request.lean#L11-L35), the calendar in [History](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/RG/History.lean#L63-L110) and the [actual path sums](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/RG/PathActions.lean#L25-L235).

* The direct clipped terms are local and bounded by $C X l$ per site. The relaxed test of a row at $x$ only needs plaquettes within max distance $\mathrm{relaxation}\log(2/t)=O((1+l)^2)$, since all chords are at most two.
* Expand the row square into pairs of walks of combined length $n$ including the plaquette legs. Each transport slot has norm at most two. The exponential sum of the absolute coefficient products, with exponent at least $10/l$ in $n$, is at most $C l^2$ per face before the factor $\beta\le 2X$. A translated pair and its selector can read a given site for at most $C[(1+l)^8+(1+n)^4]$ placements per shape. Its diameter is at most $C((1+l)^2+n)$. Keeping half of the length exponent pays for both the polynomial in $n$ and the desired $\lambda$ weight. All channel averages preserve the bound.
* Cubic, quartic and loop terms have the analogous complete paths with a one-plaquette enlargement. The coefficient budgets are $O(l)$ before $\beta$ for the cubic and quartic, and at most $2M$ without $\beta$ for the loop. Each slot costs at most two. This is within (3), as $M=X^{o(1)}$.
* The regular remainder has an anchored, exponentially cover-weighted bound $g^{11/5}$. Pass to a site sum by summing over anchors. For a hit from distance $d$, a connected cover requires at least $(d-C)/(C(1+m_0))$ balls. Half the positive exponent then gives a summable tail costing $O((1+m_0)^4)$ in four dimensions. The other half pays for the diameter weight and the final flag reads. The order-zero bound is taken on the good domain, and the masked term is zero elsewhere.

It follows from (2)–(3) that (2) of [signed locality](signed-locality.md#1-precise-input) holds with $u=C X(1+l)^{12}$ for any repairs changing only links with endpoints inside the selected footprints. Count at most four positive links per site. The comparison applies to a complete gas at each field, never to a sum with a hole in its coverage.

**Hot faces.** Use the constant $c_*$ playing the role of $c$ in the [repair lemma](plaquette-healing.md). At large $k$, $g l^{12}< c_*t$. For every prescribed set of $b$ distinct plaquettes, the event that all have $r_p>c_*t$ has probability at most $e^{-(2/3)l^3b}$. Indeed [the paid chessboard](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/Integration/WilsonThermalReplicaChessboard.lean#L61-L86) bounds the joint price by $e^{-4l^{11}}$ per occupied cell on a grid of pitch at most $l^2$. Keep the largest class of bases modulo that pitch and orientation plane, losing at most $6 l^8$ in the count. The [source derivation](../reviews/coarse-flags.md#1-witness-normalization-and-prior-results) and [separate audit](../reviews/plaquette-audit.md#1-short-route-to-the-required-tail) check the geometry and the matching of the law. We use only this weaker estimate.

## 3. Two copies with a common exterior

Write $q$ for the density of $(V_A,V_B)$ conditional on $V_{C_0}$, with marginals $q_A,q_B$. In two independent draws given that exterior denote the full fields by $V_1=(a,b,c')$, $V_2=(a',b',c')$. Form $V_3=(a',b,c')$, $V_4=(a,b',c')$. Put
\[
              D=\log\frac{p_k(V_1)p_k(V_2)}{p_k(V_3)p_k(V_4)} .
\]
The conditional expectation of $D$ is
\[
      2\{D_{\rm KL}(q\Vert q_A q_B)+D_{\rm KL}(q_A q_B\Vert q)\}.    \tag{4}
\]
Indeed, the two crossed pairs have product marginal law conditionally, and the marginal log terms cancel. All densities are positive and bounded above and below at fixed cutoff and finite period. It suffices to estimate $\mathbb E|D|$.

For now suppose $A,B$ well separated. Make one common box mask by applying the [repair procedure](plaquette-healing.md) to the **union** of hot faces of $V_1,V_2$. The crossed fields have exactly the same union, since a plaquette does not touch both $A,B$. Each component has a connected footprint $B_i$ of $b_i$ sites consisting of the closed boxes, disjoint from the others. It is assigned $n_i\ge1$ distinct hot faces with $b_i\le B_* n_i$, $B_*=C R^4$, $R=\lceil A_*/\sqrt t\rceil$ the geometric box size. The four restrictions on its interface are all sufficiently good. Components present only in one copy can still be filled in every copy. For each background and every subset of components we have positive densities at the partially filled fields and local ratio cost $u$ per site as in §2.

Use the local rule in [§4 of the repair](plaquette-healing.md#4-ratios-and-exceptional-sets), with the same mask and any tie choices and small left perturbations coupled between all four fillings. A link's filled value reads only a neighbourhood of radius $w=C R$, even in a large component. When comparing a configuration indexed by a subset $S$ use the same $S$ in all four copies. Off the $w$-neighbourhood $A^+$ of the endpoints of $A$, the pairs $(1,2)$ and $(3,4)$ agree in order. Off the analogous $B^+$ they agree in reverse order. Enlarge $w$ by a few steps so the statement holds on both endpoints and the flag neighbourhoods. The masks are **fixed when $S$ changes**. Membership in a component can be nonlocal. Only dependence on the original links given that common mask is at issue. The positive representations hold pointwise on the selected history. If using almost-everywhere versions, for each fixed pattern and subset apply the absolute continuity argument in the repair proof to each field separately, then take a finite union.

Assume $d(A,B)>4w+4$. For $x\in A^+$ put $r_x=d(x,B^+)\ge1$. We first make the argument deterministic on configurations satisfying
\[
      \sum_{i:B_i\subset T} b_i \le \delta |T|
 \quad\text{for every connected }T\ni x,\quad |T|\ge r_x,\quad
       \delta=\theta/[8(\sigma+2u)],\quad \sigma=3\theta+\log(16/\theta).
                                                                    \tag{5}
\]
Only **retained** components will need to satisfy (5). We remove the others in §4.

Let $D_0$ index the components still retained, and set $W_j(S)=W(V_j^S)$ for $S\subset D_0$, leaving all previously removed components filled. Form two polynomials
\[
 P=\sum_{S\subset D_0} x^S W_1(S)W_2(S),\qquad
 Q=\sum_{S\subset D_0} x^S W_3(S)W_4(S).
\]
Here the $x_i$ are commuting square-zero variables, unrelated to a rooting site $x$. Both constant terms equal one. Put $L_*=\log Q-\log P$. Use [the rooted absolute estimate](signed-locality.md#3-why-the-new-logarithm-is-local) **with no markers**. The same proof through (9) there gives a sum at most $\theta$ for all log clusters touching any prescribed site, with weights $e^{-\sigma b(S)}e^{\theta h}$, $h$ the sum of connected hull sizes.

Every surviving contribution to $L_*$ must touch **both** $A^+$ and $B^+$. In a cluster avoiding $A^+$, identify copies in order. One avoiding $B^+$ permits exchange. Local readings coincide for each subset of the participating defect variables. Full defect footprints are included, so coverage of every local demand is preserved. Overlaps, intersection graphs and log coefficients are unchanged. This cancels even repeated hard-core components. Equivalently perform the cancellation for the two avoiding classes by inclusion-exclusion, using identity on their intersection. Root a remaining cluster at any $x\in A^+$ that it meets. Its connected union contains the footprints paid by $x^S$ and reaches $B^+$. Hence $h\ge r_x$ and $b(S)\le\delta h$. The constant term of $L_*$ vanishes. The weighted absolute sum satisfies
\[
 \mathcal L=\sum_{S\ne\varnothing}|[x^S]L_*|e^{2u b(S)}
        \le 2\theta\sum_{x\in A^+} e^{-\theta r_x/2}.               \tag{6}
\]
Use the deliberate slack in (5) to pay the factor $e^{(\sigma+2u)b(S)}$ out of $e^{\theta h}$.

Now extract $x^{D_0}$ from $Q=e^{L_*}P$. The coefficient of the full set in $P$ is strictly positive. Relative to that coefficient, the cost of deleting any subset $S$ from its index is at most $e^{2u b(S)}$ by (2) of the signed estimate. The weighted absolute coefficient norm with this weight is submultiplicative. Thus
\[
 \frac{[x^{D_0}]Q}{[x^{D_0}]P}\le e^{\mathcal L},\qquad
 \frac{[x^{D_0}]P}{[x^{D_0}]Q}\le e^{\mathcal L}.                  \tag{7}
\]
The second inequality uses the same local ratios in the crossed pair and $P=e^{-L_*}Q$. This two-sided step permits large transverse area. We never require $\mathcal L<1$.

For the four regular exponents on these partly repaired fields, every summand avoiding either neighbourhood cancels by the same local identity or exchange. Equation (3) bounds the absolute remainder by $4 U_k\sum_{x\in A^+}e^{-\lambda r_x}$. The scalar cancels exactly. Equations (6)–(7) therefore bound the absolute log ratio of the four partly repaired densities by
\[
           \sum_{x\in A^+}\{2\theta e^{-\theta r_x/2}
                                      +4 U_k e^{-\lambda r_x}\}.    \tag{8}
\]

## 4. Remove only the defects that threaten a crossing

For every $x\in A^+$ and every connected witness $T$ violating (5), remove **all** components wholly contained in that $T$. Use the union of these removal lists across all witnesses and anchors. The remaining list satisfies (5), since any new violation was already a violation before removal and would have lost every contributing component. No shape or conditional probability of a repaired field is needed.

The pair $V_1,V_2$ need not be independent unconditionally. Each has the original marginal law. For any prescribed $b$ hot faces of the union, assign each to one of the two copies. At least $b/2$ must occur in one copy. By the union bound and §2 the joint price is at most $e^{-K b}$ with $K=l^3/3-\log 2$. Put $\epsilon=X^{-2}$. For all sufficiently large $k$,
\[
   \epsilon\le\delta/B_*,\qquad
   K\ge 5+\log(486\epsilon^{-4}).
\]
Indeed $B_*\le C X/M^2$, $\delta\ge c/[X(1+l)^{20}]$ and $M$ grows faster than every power of $l$. By [the traversal estimate](signed-locality.md#5-from-deterministic-to-mean-bounds), for each $x$ and each integer $j\ge r_x$ the probability of a violation of size $j$ rooted at $x$ is at most $e^{-3\epsilon j}/(1-e^{-5})$.

For fixed $x,j$ the union of **all** components charged by such witnesses lies in the ball of radius $j$ about $x$. They are disjoint and their total size is at most $(2j+1)^4$. This controls the cost without summing over the shapes of the witnesses. With $H$ the total number of sites in removed components, we have
\[
 \mathbb E H\le \frac1{1-e^{-5}}\sum_{x\in A^+}
          \sum_{j\ge r_x}(2j+1)^4e^{-3\epsilon j}
       \le C\epsilon^{-5}\sum_{x\in A^+}e^{-2\epsilon r_x}.        \tag{9}
\]
By (2) the absolute change of the original log ratio $D$ is at most $C X H$. Combine (4), (8), (9). Each $x$ is within $w$ of some endpoint of $a\in A$ and $r_x\ge d(a,B)-2w$. Each $a$ has $O((1+w)^4)$ possible sites. Since $w=O(X^{1/4})$ and $\min(\theta/2,\lambda)\gg\epsilon$, this gives (1) with polynomial prefactor. It also bounds the *averaged reverse* divergence in (4) under the same separation condition.

For arbitrary disjoint sets first move the links $A_{\rm near}$ of $A$ within $4w+4$ of $B$ into the conditioning set for the remaining comparison. The chain rule charges $I(V_{A_{\rm near}}:V_B\mid V_{C_0})$ separately. Inequality (2) implies that the log density of these links given everything else has oscillation at most $C X |A_{\rm near}|$. Comparing that conditional law to product Haar and averaging bounds this first cost by $C X |A_{\rm near}|$. The conditioning set for the second term is again the entire complement. The near cost fits (1) because $\epsilon w$ is bounded. This proves the claim.

## 5. Meaning and limits

For any finite region $A$ and radius $h$, let $S_h$ be all other links near $A$ within distance $h$ and $B$ the remainder. Equation (1) bounds the expected relative entropy of the local conditional law given $S_h,B$ from the law given $S_h$ alone by $C_k|A|e^{-c h/X^2}$. At fixed $k$ the same statement holds in any infinite-volume weak accumulation law. First keep only finitely many variables from $B$ by data processing. For those finite coordinates the final kernel has the [equicontinuous two-sided density bounds](coarse-line.md#5-what-can-already-be-bounded-on-this-law), so each conditional information passes to the limit by its four marginal entropy formula. Then exhaust $B$ and use continuity from below of relative entropy for increasing coordinate algebras, or bounded martingale convergence of the finite conditional densities of $A$. This does not interchange the fixed-level and ultraviolet limits.

For comparison, classical finite-range actions give a Markov property by direct factorization, and absolutely summable exponentially local log potentials admit the calculation of (3) without a forced gas. The issue here is the logarithm of a mandatory signed sum at the actual retained field. [Bertini, Cirillo and Olivieri](https://arxiv.org/abs/1110.5799) study weak Gibbsianity of block transforms under different mixing and scale hypotheses. The use of shared conditioning data in (4) is essential. An unconditional product of samples, or an estimate with $C_0$ replaced by only part of the separating region, has no such cancellation. In particular (1) does not supply the [two-strip decay criterion](coarse-line.md#1-the-test). The remaining infrared problem is transmission by the shell itself.

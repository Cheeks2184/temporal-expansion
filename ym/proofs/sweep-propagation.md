# Spatial propagation through rare long factors during tile resampling

**Conditional theorem.** Exponential correlation decay follows on the actual retained law from a hypercontractivity estimate for a fixed number of color sweeps. The [independent derivation](../reviews/shield-sweeps.md) and [integrated audit](../reviews/sweep-propagation-audit.md) support the implication. The estimate on sweeps is **open**. The point of the argument is to handle the long interactions of the retained field without a truncation error per unit time. In particular the proof cannot treat snapshots of a stationary process as independent.

## 1. Finite law and an unproved inequality

Take a compact simply connected simple group in the fixed faithful representation, normalized Haar measure, periodic Wilson law on $(P_p D_N)^4$ at the matched $\beta_{NpN}$ and the actual kernels up to the fixed level $k$ as in [the shell estimate](coarse-shield.md). Write $\mu$ for this retained marginal. Use the exact symmetric positive representation of **two** copies in [§§1–3 of the block calculation](../reviews/shield-bootstrap.md) and [its audit](../reviews/shield-bootstrap-audit.md). Choose $k$ sufficiently fine once. Use tiles of sides between $b$ and $2b$ retained sites, with $b$ sufficiently large at this $k$. Quantitative requirements on $b$ below are independent of any hypothesized time of hypercontractivity. Work first on finite tori, eventually large for the chosen parameters.

Distances are periodic maximum distances between tile indices. A tile carries all links based there. Let $w$ be a fixed upper bound on the tile diameter of the short factors, including the constraints defining the union of the hot masks. Color the tiles with $l\le(2w+1)^4$ colors so distinct tiles of the same color have distance $>w$. Greedy coloring works for every period. Pad by empty colors if needed. Use the **single-field** conditional expectation
\[
               K_i f=\mathbb E_\mu[f\mid V_{S_i^c}],
\]
where $S_i$ is one color. This is one *joint* heat-bath update of the color, with no independent resampling assumption inside it. Each $K_i$ is an orthogonal projection and a contraction in every $L^p$, $1\le p\le\infty$. List the colors periodically.

A sufficient input is one integer $s_0\ge1$ with
\[
   \boxed{\ \|K_1 K_2\cdots K_{s_0 l} f\|_4\le\|f\|_2\ }
                    \quad\text{for all real } f\in L^2(\mu).       \tag{1}
\]
The rightmost operator acts first on a function. As a transition this product resamples the first color first. Require (1) on the selected ordered tails, uniformly in parent cutoff $N$ and period $P_p$, with the same $s_0$ and $l$. All constants can depend on the run, $k,b,l,s_0$. A defective inequality with prefactor above one alone does not give the contraction used below.

**Consequence.** There exist $C<\infty,\gamma>0$ independent of torus and cutoff such that for bounded readings on tile sets $A,B$,
\[
 |\operatorname{Cov}_\mu(f,g)|\le C\|f\|_\infty\|g\|_\infty
                   (1+\min(|A|,|B|))e^{-\gamma d(A,B)} .           \tag{2}
\]
No upper bound on $s_0$ as a function of depth is needed. The physical conclusion uses one successful fixed $k$, not simultaneous success along all depths.

## 2. One update can be coupled using preliminary samples

For clarity, conditional on all exterior links of a color in **each** of two fields, sample their interiors independently from their respective ordinary conditionals. Denote the preliminary fields by $(Z,Z')$. At the first operation below the exteriors will be identical, even for continuous variables. Expose the union of the two hot masks and the long-factor activation indices by the rule in [the positive representation](../reviews/shield-bootstrap.md#3-a-positive-local-representation-with-rare-long-interactions). Conditional on this record, the pair law in the interiors factors over components of the hypergraph on $S_i$ joining two tiles if a common factor reads them. Include all short starts actually present, the mask constraints, all long starts and the active tails. For each component include the neighbouring exterior tiles read by its factors when testing for exterior disagreement. Inactive tails are constants once the record is given.

**A version issue.** The identity is needed on the diagonal of the two exterior spaces. Use the identity of densities before conditioning, with the Borel choice in the block calculation. For each pair of full fields first multiply their original positive densities, then generate the deterministic union mask and independent activations. Fixing the two exteriors changes this unnormalized density by a constant depending only on them. The representation uses pointwise vacuum identities, the local truncations and (4)–(5) of the block calculation on the feasible mask. The resulting factorization holds for these fixed exteriors. If using almost everywhere representatives instead, one must check the diagonal separately. Zero-normalizer records are not drawn. The original single-copy conditional kernels are given by normalized positive densities.

Use the declared read sets of the factors. Retain only the activation bits, integrating out the uniforms used to sample them. Conditional on an exact uniform, inactivity can itself constrain both ends of the supposedly absent interaction. See the [two-sign counterexample](../reviews/sweep-propagation-audit.md#1-which-law-is-conditioned).

Call a component touched if some factor reading it reads a **differing** exterior tile. On every untouched component the conditional joint density is invariant under interchanging the two interior values on the component. Indeed each affected factor is invariant under simultaneous interchange on all its arguments, and all exterior arguments there are equal. Hence the two component marginals coincide. The interiors can be recoupled by using the first preliminary value in both copies on each untouched component and keeping the original pair on the touched components. Conditional independence of components ensures the correct **entire** marginal in either copy. This operation does not need to preserve the realized union mask on the recoupled pair.

This is a coupling of two ordinary transitions for every incoming pair. The next state of each chain has the correct transition even given the full past of both chains. Discrepancies are confined to old exterior discrepancies and the components they touch. A long reach will be charged to the **preliminary** fields and fresh activation coins.

## 3. One-step causes with a one-copy price

Here and below the only properties of the positive representation that enter are the factorization and the following bounds. Denote $X=X_k$, $\epsilon=X^{-2}$. Each long factor has a center tile $y$ and a dyadic size $s=2^j$ with $j\ge1$. Its read set lies in the ball of radius $c s$ in tile coordinates, with a fixed $c>w+10$ enlarged if needed. Two reasons suffice for the presence of that factor.

* A long start requires a connected set in the corresponding site ball, containing its original root, of size $n$ between $bs/64$ and $bs$ with more than $\epsilon n$ hot union faces based there. The terminal case with a larger witness is allowed if the ball covers the torus. One of $Z,Z'$ supplies more than $\epsilon n/2$ of them. Enlarge the tile ball to include the faces.
* An activated tail requires one of the fresh independent uniform coins for that tile and scale to fall below the deterministic bound $2a_j$ of the positive representation. Draw coins even for unused indices.

For any prescribed **disjoint** collection of these enlarged balls and one fixed type of witness (single-field or coins), the probability under one stationary field, or under the independent coins, that each ball has such a witness is at most $\exp(-\Lambda\sum s)$, with $\Lambda$ arbitrarily large by first taking $k$ sufficiently fine and then $b$ sufficiently large. For a field this follows from the [all-subset hot price](coarse-shield.md#2-what-is-used-from-the-construction) and the [travel count](../reviews/shield-bootstrap.md#3-a-positive-local-representation-with-rare-long-interactions) with $\epsilon/2$. In detail, $h$ prescribed hot faces cost at most $e^{-Kh}$ with $K\ge(2/3)(\log X)^3$. A depth-first traversal from a fixed root reaches $h>\epsilon n/2$ distinct faces with total travel at most $2n$. Counting positions by increments and summing over travel lengths gives at most $(C\epsilon^{-4})^h$ choices. This also follows by weighting each increment by $e^{-\epsilon d}$, whose sum on a four-torus is at most $C\epsilon^{-4}$, and paying $e^{4h}$. Sum over $h\ge\epsilon bs/128$ and $O(b^4)$ roots per tile. Disjoint balls give distinct faces, so the same bound multiplies. For coins use $O(b^4)$ indices and $a_j\le C_k e^{-c_k bs}$. There is no conditional rarity assertion for a prescribed exterior.

**Reach.** Trace a new differing tile back to any one differing exterior tile touching its component. A short factor contains at most one updated tile. Thus, apart from a step of length $\le w$, there is a chain of the enlarged long balls joining these two tiles. Enlarge $c$ in advance to include this possible final short step. The same conclusion holds for two tiles of the same updated component. Persistence at an old exterior site costs zero distance.

Given a finite chain, select disjoint balls greedily by decreasing radius. Each omitted ball is covered by a triple of a selected one it meets. There is then a simple chain of intersecting triples of the disjoint balls from the first endpoint $x$ to the second. If its length in sizes is $L=\sum_i s_i$, the displacement is at most $6cL$. The number of simple chains of this kind starting at $x$ with a given $L$ is at most $A^L$ for a fixed $A$ independent of $b,k$ and the torus. There are at most $2^L$ ordered compositions. The first center has $O_c(s_1^4)$ choices and each next one $O_c((s_i+s_{i+1})^4)$, bounded in product by another constant to the power $L$. Counting all such lists only enlarges the count. The joint prices above are used exclusively for disjoint untripled balls.

A chain is witnessed by the first preliminary field, the second, or a coin at each member. At least one of these three types accounts for size at least $L/3$. For fixed $x,r$ define $E_{x,r}$ on **one** field by existence of a candidate chain with $L\ge r/(6c)$ and single-field witnesses on a subset of total size $\ge L/3$. Ignore the other balls' witnesses. Define $E^0_{x,r}$ for the coins in the same way. For $r\le w$ use the whole probability spaces. A step of displacement at least $r$ as above from $x$ requires
\[
     E_{x,r}(Z)\quad\text{or}\quad E_{x,r}(Z')
                   \quad\text{or}\quad E^0_{x,r}(\text{coins}).
                                                                    \tag{3}
\]
The definition is unoriented, so $x$ may be either endpoint. In **one** stationary field, or fresh coins, the event has probability
\[
        \le p_r=\min(1,C_0 e^{-\kappa r}),\qquad \kappa>0.          \tag{4}
\]
Indeed sum $(2A)^L e^{-\Lambda L/3}$ over possible $L$, choosing $b$ to make the geometric ratio below one. This sums all internal paths **before** the loss of exponent in the next section. Thus slow hypercontractivity does not require redesigning the tiling. This argument gives an actual one-step bound without (1), including when the two exterior configurations are correlated but each has its true stationary marginal.

## 4. Time dependence and the preliminary samples

Two consequences of (1) will be used. Center a real bounded $f$ and expand the fourth power of the left side applied to $1+t f$, comparing with $(1+t^2\|f\|_2^2)^2$ at order $t^2$. The product sends constants to constants and preserves integrals. Its norm on the mean-zero space is therefore $\le 1/\sqrt3$ by density. So is that of the reversed product by adjunction. A segment of length at least $h=(s_0+1)l$ in the forward cyclic order contains a full aligned product, hence maps $L^2$ to $L^4$ contractively by ordinary Markov contraction on both sides.

Let $X_i$ be the stationary trajectory of just one of the two recoupled chains in forward cyclic order. For prescribed times spaced by at least $h$, and nonnegative bounded functions $u_i$, successive conditioning from the last time backwards and Hölder give
\[
             \mathbb E\prod_i u_i(X_i)\le\prod_i\|u_i\|_4 .
\]
At each step multiplication by $u_i$ maps $L^4$ to $L^2$ with norm at most $\|u_i\|_4$. Splitting arbitrary times into $h$ residue classes and using Hölder first therefore gives
\[
             \mathbb E\prod_i u_i(X_i)\le\prod_i\|u_i\|_{4h}.       \tag{5}
\]
The forward order is the order in which the evaluation of $K_1\cdots K_t f$ runs. Both marginals follow their own specified transition given the joint past.

Suppose that prescribed events $A_i$ must hold on the **first preliminary samples** $Z_i$ at some of the update times. Just before update $i$ let $p_i(X_{i-1})=K_i1_{A_i}(X_{i-1})$ be their conditional probabilities. These are fixed functions of that chain's state. Use the value zero for the ratio $1_{A_i}(Z_i)/p_i(X_{i-1})$ when its denominator vanishes. The product of the ratios has expectation at most one by successive conditioning on the full past. Thus
\[
 \Pr\{\forall i:\ Z_i\in A_i\}
 \le \left(\mathbb E\prod_i p_i(X_{i-1})\right)^{1/2}
 \le \prod_i\mu(A_i)^{1/(8h)} .                                  \tag{6}
\]
The first inequality uses Cauchy–Schwarz and $1_{A_i}^2=1_{A_i}$, the second uses (5), $0\le p_i\le1$ and stationarity. In particular the preliminary samples have **not** been assumed to form the chain. The same proof works for the other copy. Preallocate independent coins for the updates. For a prescribed sequence of steps of lengths $r_i$ from prescribed tiles, expand (3), applying Hölder across the three types and using (4) and (6) on each type's selected times. The probability is at most
\[
                        3^t\prod_{i=1}^t p_{r_i}^{1/(24h)}.        \tag{7}
\]
One extra initial step drawn from a conditionally independent pair with the same exterior and stationary marginals is permitted. Even if its samples determine the initial states, use Cauchy–Schwarz between its event and the rest. Allowing this step, a uniform bound is $3^{t+1}\prod_{i=0}^t p_{r_i}^{1/(48h)}$.

## 5. Starting a discrepancy when a whole color is resampled

A generic update changes tiles everywhere, even far from the support of $g$. The following use of interchange symmetry is necessary. Center $f$, with at most a factor two cost in supremum. Fix an integer horizon $t$ and write $f_{t+1}=f$, $f_i=K_i\cdots K_t f$. Then
\[
 \langle f,g\rangle
       =\langle f_1,g\rangle+
              \sum_{i=1}^t\langle (1-K_i) f_{i+1},g\rangle.       \tag{8}
\]
All pairings here are ordinary real $L^2(\mu)$ pairings. The leading term is bounded by $\|f\|_2\|g\|_2\,3^{-\lfloor t/(s_0l)\rfloor/2}$. For an insertion in the sum draw a common exterior from $\mu$ and two independent interiors conditioned on it, giving full fields $X,Y$. Expose their symmetric record. Interchange the values of the two fields on the union of the updated components meeting $B$, obtaining $X',Y'$. The involution preserves their conditional pair law since their exteriors agree, and the choice of components is fixed by the record. It interchanges $g(X),g(Y)$. Therefore
\[
 \begin{split}
 \langle(1-K_i) f_{i+1},g\rangle
 &=\mathbb E f_{i+1}(X)(g(X)-g(Y))\\
 &=\tfrac12\mathbb E[(f_{i+1}(X)-f_{i+1}(X'))(g(X)-g(Y))].
 \end{split}                                                     \tag{9}
\]
For a complex covariance split into real and imaginary components.

Start the §2 coupling from $X,X'$, both with stationary marginal, and run the suffix $i+1,\ldots,t$ in forward order. A difference on $A$ at the end has a path from some tile of $B$, with the first step within a single component in (9), and one step per subsequent update, including holds. If there is no difference the two final $f$ values coincide. Bound (9) by $2\|f\|_\infty\|g\|_\infty$ times the probability of such a path.

For a path of $m=t-i+1$ steps the probability bound from §4 at fixed endpoints is at most
\[
               C_1^m \exp[-\rho\sum_j r_j],
       \quad C_1=3C_0^{1/(48h)},\qquad \rho=\kappa/(48h),
\]
where $C_0\ge1$. Allocate half the exponent to total displacement and sum each new endpoint with
\[
     L=C_1\sum_{z\in\mathbb Z^4}e^{-\rho\|z\|_\infty/2}<\infty .
\]
On a torus choose one shortest representative for each displacement. The result is at most $|B|L^m e^{-\rho d(A,B)/2}$. No fixed-volume approximation to the temporal path law is involved. Choose $t=\lfloor\rho d(A,B)/(4\log(2L))\rfloor$. Since $L\ge 3$, $\sum_{m=1}^t L^m\le2L^t$. Equation (8) gives (2), for example with
\[
 \gamma=\min\left\{\frac{\rho}{4},
              \frac{\rho\log 3}{8s_0l\log(2L)}\right\}.
\]
Enlarge $C$ for rounding and repeat with the two supports exchanged. The uniformity of the rate does not require an upper bound on either support size.

## 6. What this would imply, and what it would not

At every fixed displacement $n$ in reference units, pass to the limit in (2) on fixed continuous cylinders, first in $N$ and then along the matched selected periods. For large enough periods $d\ge nD_k/(2b)-O_{f,g,k,b}(1)$. The time differences of a retained polynomial have zero ordinary mean by translation invariance and remain bounded on their finite footprints. Thus the common liminf test in [the one-grid result](retained-gap.md) holds with $m=\gamma D_k/(2b)$. Under the [whole-word hypotheses](retained-band.md), the physical edge in each covered phase is at least
\[
                  \frac{\min(m,g_k)}{\ell_0},
                 \qquad g_k=3D_k/(8X_k^2).
\]
The only time parameter in the last transfer is the physical displacement. Sweep iterations have no interpretation as physical time.

The use of (1) is separable. Uniform strict contraction on centered $L^2$ after a fixed number of sweeps handles the first term of (8). The other use is (6) **only for the rare one-copy events**. A bound on their preliminary probabilities along arbitrary prescribed paths by $C_2^t\exp(-c_2\sum_i r_i)$, for any $c_2>0$, suffices in place of (6). It is enough to prove this for each one of the two preliminary trajectories separately, on each prescribed subset of times. Ordinary $L^2$ contraction alone gives no such product estimate by this argument.

**Gauge restriction.** As observed in the [independent proof](../reviews/shield-sweeps.md), (1) need only hold on the full invariant subspace. Indeed each vertex gauge transformation preserves the exterior sigma algebra and $\mu$, hence commutes with its orthogonal projection $K_i$. In (6) the prescribed events use only the scalar plaquette tests and deterministic geometry. Their conditional probabilities, powers and all products in the backward iteration of (5) are invariant. No covariance of the repair rule is needed. For the residual of (8) take invariant probes. This suffices already for the spectral application. To obtain (2) in full, at distances greater than two the endpoint vertex sets of the two probes are disjoint. Integrate over the independent Haar gauges there. The integral of the product is the product of the two averages, supported on the same link sets with the same caps. For distance at most two use the trivial estimate and enlarge the constant.

**Controls.** Product fields have a full refresh in one sweep. The bound holds there. For finite-range positive models with separated colors, no long factors are needed and a centered $L^2$ contraction alone suffices by deterministic finite propagation. In contrast, the stationary kernel $P=(1-\delta)I+\delta\Pi$ on a diffuse probability space, $\Pi$ the constant expectation, has a centered gap $\delta$ for $0<\delta<1$. A set of mass $p$ persists through $t$ transitions with probability at least $p(1-\delta)^t$, incompatible with a universal upper bound $C^t p^{ct}$ for arbitrarily small $p$ and fixed large $t$. This tests the temporal inference only. It is not a counterexample for the Wilson color updates.

**Context.** Compare [Caputo and Parisi](https://arxiv.org/abs/2004.10574) on spatial mixing and block factorization, [Galves et al.](https://arxiv.org/abs/1008.2740) on positive local decompositions, and [Gandolfi](https://arxiv.org/abs/1804.04247) on two-copy connections. The present implication uses a paired environment that can be discarded after one step. Establishing (1), or both weaker inputs in the preceding paragraph, for the stated retained fields is an open dynamical problem. The argument makes no priority claim.

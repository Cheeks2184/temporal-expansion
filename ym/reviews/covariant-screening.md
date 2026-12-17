# Screening of an auxiliary covariant Green kernel

16 December 2026. Statement-first independent research and challenge, with the charter and ledger at `4c0803ebd59d530b501e8a9992b5e69d0a7ab743`. I worked from the proposed statement without reading a new proof draft. This is an original analytic argument for review. No formal replay, numerical inference or priority claim.

**Verdict.** Yes, in operator norm, for every Wilson Gibbs state in the question and for every fixed retained depth on the specified history. The bound holds even with the norm **inside** the walk-time sum. The proof uses a local estimate on several holonomies followed by contractions of a scalar walk across disjoint slabs. It requires no gauge choice, independence of plaquettes, uniqueness of phase, or large-plaquette estimate. At each fixed finite coupling the same infinite-volume auxiliary operator almost surely has spectral bottom zero.

## 1. Statement and conventions

Fix a connected compact simple Lie group of positive dimension, a fixed faithful unitary action representation $\sigma$ of dimension $d_0$, and any continuous finite-dimensional unitary probe $\rho$ on $V$ with $V^G=0$. Assume $d=\dim_{\mathbb C}V>0$ since the zero-dimensional case is vacuous. Faithfulness of the probe and simple connectivity of the group are unnecessary. On positive links use probability Haar, reverse links by inversion, and Wilson face cost $s(g)=1-\operatorname{ReTr}\sigma(g)/d_0$, one face per positive coordinate pair and base site. For bare fields take any DLR law at $\beta=X\ge2$, with density given the exterior proportional to $e^{-X\sum s}$ over incident faces. Fixed-coupling local weak limits of periodic Wilson laws have this specification by continuity of each finite conditional kernel. Section 2 gives the other allowed law.

In **lattice sites** use $r=|x-y|_\infty$. The action on site functions is $D_i f(x)=\rho(U_i(x)) f(x+e_i)-f(x)$ and $L_U=\sum_{i=1}^4D_i^*D_i$. On a box $B$ use Dirichlet compression (zero continuation, diagonal 8), or set $B=\mathbb Z^4$. Write
\[
 P_U=I-L_U/16,\qquad
 G_U(x,y)=\tfrac1{16}\sum_{n\ge0} P_U^n(x,y),\qquad
 H_U(x,y)=\tfrac1{16}\sum_{n\ge0}\|P_U^n(x,y)\|.
\]
The free lazy walk $P$ holds with probability $1/2$ and moves to each neighbor with probability $1/16$. Unitarity gives $\|P_U^n(x,y)\|\le P^n(x,y)$ and hence absolute convergence by transience. This is the same Green kernel as for the ordinary walk, by expanding the holds and summing the scalar coefficients. The finite inverse is literal. In infinite volume this series specifies the zero-energy kernel without assuming a bounded inverse. Under gauge transformations the endpoints transform unitarily, so all the norms are gauge invariant.

**Claim.** For $1\le q<\infty$ set
\[
 S_q=\sqrt X+\left(\frac{q}{\log(2+q/X^2)}\right)^{1/4}.
\]
Then
\[
 \left\|H_U(x,y)\right\|_{L^q(\mu)}
   \le \frac{C}{(1+r)^2}\exp(-c r/S_q).                         \tag{1}
\]
Constants depend only on the fixed group, representations, and for the retained version the fixed kernel and schedule bounds. They are uniform in $q,X$, box, phase of the Wilson specification, period, parent and retained depth. In particular $S_q\le C\sqrt X$ for $1\le q\le X^2$, and $\|G_U\|\le H_U$. All norms on the fixed fiber are equivalent. The bound also covers $\int_0^\infty\|e^{-t L_U}(x,y)\|\,dt$ by the Poisson expansion and therefore all resolvent kernels with positive real mass squared. Walk time $t$ has no relation to the fourth coordinate or to physical time.

## 2. Which retained laws and limits

Use the [same selected history and order of limits](coarse-information.md#1-law-and-order-of-quantifiers), conditional on the matched construction, for each group admitted by it. In the [November Lean source](https://github.com/yang-mills-group/OpenAI-YM-20261104/tree/c1bb5a5566b2bad9d593980d470439f815895317/lean) at `c1bb5a5566b2bad9d593980d470439f815895317` (Apache 2.0 with notices), I checked these interfaces in the pinned checkout.

* [History.lean, lines 55–102](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/RG/History.lean#L55-L102) gives a fixed calendar kernel and $X=\widehat\beta_k=\bar\beta+b\log D_k$, $b>0$. [Lines 204–240](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/RG/History.lean#L204-L240) supply the band, actual step, start and partition equality. [Scale.lean, lines 108–123](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/Lattice/Scale.lean#L108-L123) gives $\log(D_{k+1}/D_k)=o(\log D_k)$ by `Gentle`. Thus $\widehat\beta_{k+1}/X\to1$, with finite supremum over all levels. Take $X\ge2$ as in the question. Constants also work down to $X\ge1$.
* [Law.lean, lines 31–67](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/OPE/Therm/Law.lean#L31-L67) identifies the normalized `scene` measure and forward push. For $N=k$ the actual action has bare coefficient at most $2X$. For $N>k$, [Block.lean, lines 39–74](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/RG/Block.lean#L39-L74) gives the following product conditional on the finer input and **all** site and bond tags. For each distinct positive output link $e$ its density is
\[
         Z_\lambda^{-1}\exp[-\lambda s(v_e Q_e^{-1})],
         \qquad \lambda=\kappa A.\beta(N,p,k+1)\le 2\kappa\widehat\beta_{k+1}\le C X.
\]
Here $\kappa$ is the fixed positive penalty. Predictors $Q_e$ can have arbitrary dependence. Tags at shared sites are drawn only once. No Wilson action at the retained level is substituted for this mixture.

First consider a killed box embedded without identifications of its sites or internal links in the retained torus. The estimate is uniform even conditionally on the predictors in the product case, or on all links external to the internal edge set in either case. Conditioning the mixture on observed exterior links only changes the mixing law. At fixed $k$ and fixed box take a weak accumulation as $N\to\infty$ for each selected period, then as $p_j\to\infty$. The estimate passes directly since box kernels and $H_U$ are bounded continuous functions of finitely many links, by uniform scalar tail domination. Every consistently chosen ordered accumulation works. Finally exhaust $\mathbb Z^4$ by killed boxes. Each finite walk length stabilizes and the same summable free bound applies for fixed endpoints. There is no inversion of a periodic massless Laplacian, no use of windings as fresh samples and no interchange of the two Wilson limits. Equivalently the predictions, bounded parameter and links admit joint subsequential limits on fixed windows, with the same conditional product by continuity of integration against each finite product kernel. This last observation also permits conditioning on the tail of the retained links, by conditional independence given the predictors and parameter. It requires no convergence of any frame selector. In a translation-invariant limit the invariant sigma field for time shifts lies in the completed tail. Indeed shift cylinder approximations of an invariant event beyond each finite set without changing the approximation error. Thus (1) holds also in almost every such component, with the same constants. This alone gives no identification of a particular physical character.

## 3. A uniform small-ball estimate for common fixed directions

At $z$ use $m>2d$ distinct loops. Walk $j$ steps in direction 1, traverse the positive $(2,3)$ square and retrace the stem, $1\le j\le m$. Pad at $z$ with holds to common even length $h=2m+4$. The initial direction-2 link of each square occurs positively once and in none of the other loops. Let $H_j$ denote these based group holonomies and put
\[
        T_U v=((\rho(H_j)-I)v)_{j=1}^m,\qquad
        a_z=\inf_{\|v\|=1}\|T_Uv\|_{\max}.
\]
The holonomies can share a maximal torus, and an individual adjoint holonomy always has fixed vectors. We need the following estimate for $0<u\le1$,
\[
 \Pr\{a_z\le u/\sqrt X\mid \text{all links except the }m
       \text{ marked links}\}\le C_m u^{m-2d}.                    \tag{2}
\]
For a killed box we need (2) only when the loops lie entirely in the box.

**Smoothing a conditional law.** Give the Lie algebra an invariant Euclidean metric. Set $t=X^{-1/2}$ and independently left multiply each marked link by $\exp(t Z_j)$, with $Z_j$ uniform on a small fixed centered Lie ball. For the conditional density $f$ in these $m$ links, and $g=(\exp(tZ_j))_j$,
\[
                 f(w)\le C_m\,\mathbb E_Z f(gw).
\]
Indeed the second derivative of $\log f((\exp(stZ_j))_j w)$ in $-1\le s\le1$ is bounded below by $-C_m X t^2$. Only finitely many smooth incident faces occur, or the translated single-link factors of §2. Apply the midpoint inequality, arithmetic-geometric mean and symmetry in $Z$. The first derivative may be large. The density inequality survives arbitrary mixtures by linearity. Integrating over an event against Haar and changing variables shows that its conditional probability is at most $C_m$ times the supremum over starting configurations of its probability **after random perturbation**.

**A fixed vector.** For any fixed unit $v$, any $A,B\in G$, and such a $Z$,
\[
       \Pr_Z\{\|\rho(A\exp(t Z)B)v-v\|\le u t\}\le C u.
\]
For unit $w$, $\max_{|Y|=1}\|d\rho(Y)w\|$ has strictly positive minimum by compactness, connectedness and $V^G=0$. Choose a maximizing direction at $w=\rho(B)v$ and project the output to the real unit direction of its derivative at zero. Throughout a sufficiently small ball that component has derivative at least $c t$ along $Y$, uniformly by smoothness of the exponential and compactness. Slicing this ball by parallel lines proves the assertion. Independence of perturbations gives $(Cu)^m$ for all loops at a prescribed unit vector.

**An unknown vector.** A Euclidean net of spacing $ut$ would lose a power of $X$. For fixed starting links write $T=T_U$ and use the norm
\[
        \|w\|_* = \|w\|+t^{-1}\|Tw\|_{\max}.
\]
Every perturbation gives $\|T'-T\|\le C t$. A possible witness $\|v\|=1$, $\|T'v\|_{\max}\le ut$ must therefore belong to the deterministic set $\{\|v\|=1,\ \|v\|_*\le C'\}$. A maximal $u$-separated subset in this norm has at most $(C''/u)^{2d}$ points, by volumes of disjoint balls in the same norm. Its centers are unit vectors and $\|T'(v-w)\|_{\max}\le C t\|v-w\|_*$. Apply the fixed-vector estimate at the centers and the preceding density comparison to obtain (2). This covers reducible probes, including direct sums with repeated weights.

## 4. Loss at returns and the scale of a slab

Let $R\ge\sqrt X$ be a large integer. Call $z$ bad if all its loops are internal and $a_z\le\delta/R$, with a fixed small $\delta>0$. All other sites, including those outside a killed box, are good. Embed the killed kernels by zero. Set $K=P^h$. There is $b_0>0$ such that
\[
       \|P_U^h(z,w)\|\le
       K(z,w)\big(1-b_0 R^{-2}\mathbf 1_{z=w,\ z\ {\rm good}}\big).      \tag{3}
\]
Off diagonal use the triangle inequality. The diagonal block is positive semidefinite as $h$ is even. On each unit vector the deficit from the scalar return equals the sum over surviving return paths of their probabilities times half the squared displacement of the vector by the holonomy, plus the full weight of missing paths. Each chosen loop has probability at least $16^{-h}$. One missing loop already suffices, and otherwise a good site has a witnessing loop for each unit vector. This proves (3) uniformly after taking the supremum of the quadratic form. The loop giving the loss may depend on the vector.

We give the moment argument since it also avoids assumptions on the number of distinct sites visited. Let $B_R(z)$ be a max-norm ball. For any fixed small $\eta>0$, choose $\delta$ sufficiently small. Then
\[
 \Pr\{\#\{\text{bad sites in }B_R(z)\}>\eta R^4\mid
                 \text{links outside }B_{R+2h}(z)\}
       \le \exp[-c_1 R^4\log(2+R/\sqrt X)].                       \tag{4}
\]
Here and below one can condition on any subset of the indicated exterior links. Indeed from such a set of bad sites greedily select $\ge c(\eta,h)R^4$ sites separated by more than $2h$. Their marked links are disjoint and no other selected loop reads them. For each prescribed selection apply (2) successively by conditional expectation, with $u=\delta\sqrt X/R$. The union bound costs at most $2^{(2R+1)^4}$. Small fixed $\delta$ absorbs this cost and gives (4). This argument uses only conditional bounds at distinct marks, even for interacting Wilson links.

Use the free walk $Y$ with transition $K$. Its jumps are bounded by $h$, and
\[
 \sup_w P^n(z,w)\le C(1+n)^{-2},\qquad
 P^n(z,w)\le C(1+n)^{-2}\exp[-c|z-w|_\infty^2/(1+n)].
\]
For the first estimate integrate the $n$th power of $1/2+\sum_i\cos(\xi_i)/8$ over the Fourier torus, using its unique quadratic maximum and nonnegativity. For the second split the walk into two halves. In at least one half a coordinate travels half the distance, so use the bounded-increment exponential tail on that half and the supremum estimate on the other. In particular the free Green kernel is bounded by $C(1+r)^{-2}$.

Fix a signed coordinate pointing from $x$ to $y$ with displacement $r$, and place successive thresholds at distances $8jR$ along it, beginning with $j=0$ at $x$. At a first entrance into a threshold the overshoot is at most $h$. Consider the walk starting there at $z$, with $\tau$ the first entrance into the next half-space. Use the factors in (3) only at times before $\tau$ with start site in $B_R(z)$, discarding all other losses. Denote the expected product up to this entrance by $s_j(z)$, or put zero weight on paths missing the entrance. It depends on links only within $B_{R+2h}(z)$.

On the complement of the event in (4) there is a uniform $\theta<1$ with $s_j(z)\le\theta$. To see this take $n=\lfloor\alpha R^2\rfloor$ with fixed small $\alpha>0$. By the maximal inequality for the centered walk, its probability of leaving $B_R(z)$ by time $2n$ is at most $C_h\alpha\le1/4$. For $n\le i<2n$ its probability of being at a bad site in the ball is at most $C_h n^{-2}\eta R^4\le1/4$ by choosing $\eta$ small after $\alpha$. Thus with probability at least $1/2$ at each such $i$ it has stayed in the ball through $i$ and its current site is good. The next step holds with fixed probability $K(0,0)>0$. These returns are before $\tau$. Their count $M\le n$ has expectation at least $n K(0,0)/2$. By the chord bound
\[
      1-(1-b_0/R^2)^M\ \ge\ (M/n)\big[1-(1-b_0/R^2)^n\big]
\]
there is a fixed mean loss. No conditioning on a future exit location and no independence of successive visits are used.

Take $R=\lceil A S_q\rceil$. With $A$ large, $R\ge 10h$ and $R^4\log(2+R/\sqrt X)\ge C_* q$ for any required fixed $C_*$. For the latter compare $q/X^2$ with 1, then use $\log(2+(v/\log(2+v))^{1/4})\gtrsim\log(2+v)$ for $v\ge1$. It follows from (4) that
\[
  \big(\mathbb E[s_j(z)^q\mid\mathcal F_{\rm outside}]\big)^{1/q}
       \le \theta+\exp[-c_1 R^4\log(2+R/\sqrt X)/q]\le \theta'<1,      \tag{5}
\]
where the conditioning is on links outside the slab of half-width $3R$ about threshold $j$. Each allowed $z$ has its entire enlarged ball in that slab. In a killed box use only its internal edges, assigning them to slabs by base coordinate. Distinct slabs read disjoint sets.

## 5. Composition and the pointwise prefactor

Write $A_j(z,w)$ for the weighted first-entrance kernel just described, retaining the landing point at the next threshold. It is nonnegative and its row sum is $s_j(z)$. The entrance law $\nu_j=\delta_x A_0\cdots A_{j-1}$ reads only previous slabs, even if some walks wander back or far transversely. This is why losses outside the selected ball were dropped. Given the exterior of slab $j$, conditional Minkowski and (5) give
\[
       \left\|\sum_z \nu_j(z)s_j(z)\right\|_{q\mid\rm outside}
          \le\theta'\sum_z \nu_j(z).
\]
The sums are over countably many possible landing sites, by monotone truncation. Taking moments and iterating bounds the $L^q$ norm of the total mass reaching threshold $J$ by $(\theta')^J$. There is no supremum of a random row over an infinite plane.

Take $J=\lfloor r/(16R)\rfloor$. For $J=0$ the free bound suffices. Otherwise write each walk length as $h l+i$, $0\le i<h$. Use (3) for the first $l$ block steps and the free walk for the last $i$ steps. A path ending at $y$ must have reached threshold $J$ by the last block point because the remainder travels at most $h$. Retain just the chosen losses before this entrance. From a landing site $w$ at threshold $J$ the remaining displacement is at least $r/2-h$. By the strong Markov property, summing all remaining block lengths and all remainders costs at most
\[
        \tfrac1{16}\sum_{l'\ge0}\sum_{0\le i<h}P^{hl'+i}(w,y)
             \le C(1+r)^{-2}.
\]
All these majorants are positive. Consequently $H_U(x,y)\le C(1+r)^{-2}\sum_w \nu_J(w)$. This proves (1). For the first moment alone one can bypass (4) by using (2) to bound the conditional mean number of good returns directly on the free walk in each slab.

## 6. Sharpness checks and obstacles to stronger interpretations

**Free channel and the auxiliary spectrum.** The free Green kernel is also $\ge c(1+r)^{-2}$. For example Fourier inversion at $\xi/\sqrt n$ gives the Gaussian limit of $n^2 P^n(x,y)$ uniformly on bounded rescaled displacements, by the same Gaussian majorant as in §4. Sum $r^2\le n\le2r^2$ for large $r$. Thus an invariant vector would disprove (1). The ordinary expected matrix at distinct sites can vanish by gauge averaging even when the norm does not.

For a fixed source $y$, (1) implies almost surely $\sum_x e^{c'|x-y|_\infty/\sqrt X}H_U(x,y)<\infty$ for sufficiently small $c'>0$, simultaneously for the countable set of sources. Telescoping gives $L_U G_U(\cdot,y)=\delta_y I$, and the column is in $\ell^2$. The $\ell^2$ kernel of $L_U$ is trivial since a parallel section has constant norm. Nevertheless on $\mathbb Z^4$ its infimum of spectrum is zero almost surely. Indeed every prescribed cube of side $l$ has conditional probability at least $\exp[-C l^4(X+\log(2+l))]$ of all internal links within $1/l$ of the identity. For the bare law use bounded face costs and Haar small-ball volume, for the retained law use the same estimate on the final product conditionally on predictors. These lower bounds hold also given the exterior and survive the ordered limits. Infinitely many disjoint attempts give success almost surely at every integer $l$, without any ergodic assumption. A scalar Dirichlet bump of scale $l$ times a fixed unit vector then has Rayleigh quotient $O(l^{-2})$ by the triangle inequality for the covariant difference. This also rules out a uniform positive bottom after exclusion of actual zero eigenvectors.

**High moments.** The logarithm in the large-$q$ scale of (1) has a check at each fixed $X$. Put $x=0$, $y=r e_1$. The total free walk weight of paths exiting $B_{Ar}(0)$ before the endpoint is bounded by $C((A-1)r)^{-2}$ by first exit. The weight of lengths above $M r^2$ is $O(1/(M r^2))$. Choose fixed $A,M$ large so their combined contribution is less than one eighth of the free Green kernel, using the same $1/16$ convention. If all internal links have distance at most $\epsilon/r^2$ from the identity, every remaining path product differs from identity by at most $C M\epsilon$ by telescoping. Hence $\|G_U(0,y)\|\ge c r^{-2}$ for small fixed $\epsilon$, regardless of exterior links. The event has probability at least $\exp[-C r^4(X+\log(2+r))]$ by the preceding finite-energy estimate. Taking $q\asymp r^4\log r$ at fixed $X$ proves that the scale $(q/\log q)^{1/4}$ cannot be replaced by a little-oh of itself in a bound with fixed prefactor and rate constants. In particular no deterministic bound of the proposed exponential form holds simultaneously for all pairs almost surely. For each $r$ infinitely many disjoint attempts almost surely produce such cubes arbitrarily far away.

**Dependence on $X$ under only the noise assumption.** For an independent product of final noises with every predictor the identity and $\lambda=X$, the order $\sqrt X$ is necessary even for $q=1$. This is a control for the proof method, with no assertion about typical predictors in the matched law. Indeed the single-link density is inversion symmetric, and $\mathbb E d_G(U,I)^2\le C/X$ by the nondegenerate minimum of the faithful action cost, local Haar volume and compactness. Here $d_G$ denotes bi-invariant Riemannian distance. For a deterministic walk with unoriented traversal counts $n_e$, replacing each link in turn by identity changes the expected transport in total norm by at most
\[
                       (C/X)\sum_e n_e^2.
\]
Condition on the other links, take a shortest exponential parameter for $U_e$, and average the Taylor expansions at opposite signs, legal by inversion symmetry. The second derivative of the product along that geodesic is bounded by $C n_e^2 d_G(U_e,I)^2$ including reverse traversals. This accounts for repeated edges.

For the lazy walk $S$ starting at 0, $\sum_e n_e^2$ is bounded by a constant times the sum of squares of site local times through $n$. Thus
\[
 \mathbb E_0[\mathbf 1_{S_n=y}\sum_e n_e^2]
 \le C\sum_{j=0}^n(n+1-j)P^j(0,0)P^{n-j}(0,y)\le C/(1+n).
\]
Use pairs of times separated by $j$ and split at $n/2$. By the Gaussian bounds, lengths outside $[\varepsilon r^2,M r^2]$ contribute arbitrarily little compared to $r^{-2}$ for small fixed $\varepsilon$ and large fixed $M$. Inside that interval the expected transport error summed over lengths is $O_{\varepsilon,M}(1/X)$. Choose $r=\lfloor c_0\sqrt X\rfloor$ with $c_0>0$ sufficiently small. Comparing the expected Green matrix to the free kernel times identity yields $\mathbb E\|G_U(0,y)\|\ge c r^{-2}$ as $X\to\infty$. Independent random vertex gauges preserve the norm if gauge invariance of this control is desired. This argument supplies no matching lower bound at increasing $X$ for the actual Wilson or retained ensemble.

## 7. Prior work and physical scope

* [Brydges, Fröhlich and Seiler, Annals of Physics 121 (1979)](https://www.sciencedirect.com/science/article/pii/0003491679900988) treat diamagnetic inequalities and mass generation in lattice gauge theory, among other questions. I checked the published abstract for that context only. [Kassel and Lévy, §3, especially Corollary 3.2 and Definition 3.3](https://arxiv.org/pdf/1607.05201#page=26) give covariant Feynman–Kac and Green sections for bundles on graphs. The path expansion here is elementary.
* [Kosygina, Mountford and Zerner, Theorem 1](https://arxiv.org/pdf/0903.4928#page=4) obtain the sharp weak-potential square-root asymptotics for annealed and quenched Lyapunov exponents of a scalar lattice problem with i.i.d. nonnegative potential. [David, Gloria and Mayboroda, Theorem 3](https://arxiv.org/pdf/2307.11182#page=3) give annealed Green estimates for a continuum scalar problem with independent random potential. Neither independence nor a preexisting scalar killing term was assumed here. [Greensite et al.](https://arxiv.org/abs/hep-lat/0504008) numerically study low covariant Laplacian eigenmodes in Yang–Mills backgrounds. These comparisons establish no priority for (1).

The law being sampled is a pure gauge law. No matter determinant is inserted, and no observable algebra is proved complete by this estimate. In the matched units the upper length in (1) at fixed moment is $O(\ell_0\sqrt{\widehat\beta_k}/D_k)$, tending to zero as the retained mesh shrinks. This is a bound on an auxiliary charged probe. No time reflection, vacuum projection, reconstructed translation semigroup or positive physical threshold entered. Estimate (1) leaves open the correlations of the predictors. For instance, a common random bit can choose identity predictors everywhere or a fixed nonflat pattern everywhere, followed by independent noise as in §2. Far-separated disjoint copies of a plaquette with distinct predicted traces retain nondecaying covariance at sufficiently large $X$ by concentration of each noise near identity. Random vertex gauges preserve that example for invariant readings. A decoupled massless neutral field would also leave all the bounds unchanged. These examples test the proposed inference from the estimate alone. Neither is asserted to be a pure Yang–Mills counterexample. A physical conclusion still needs control of the gauge-invariant sector in the same theory and its transfer to the physical generator.

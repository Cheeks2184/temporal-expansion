# A surface bound on changing the retained phase

**Mathematical result conditional on the history estimates.** The actual finite retained laws have an exponential moment bound on the cost of exchanging two interiors. This is a consequence of the November history and the local repair and signed expansion estimates. No stochastic or physical spectral gap, pure-phase assumption, or mixing bound enters. It applies at a fixed sufficiently fine depth for compact connected simply connected simple groups in the given realization.

The bound implies zero specific relative entropy between time components of the limiting law, even for components which are spatially inhomogeneous. Consequently a finite logarithmic Sobolev constant in just one component in a specified conull set would force the entire retained law to be time-ergodic. This is an additional necessary consequence of the proposed route to the mass gap. A mixture with more than one component could still have a gap above the vacuum in each of its physical phases.

## 1. Swap and surface cost

Use the setup, law $\mu=p\,dV$, constants $X,\ell=\log X,\epsilon=X^{-2}$, normalized Haar measure, scales and ordered limits of [the shell comparison](coarse-shield.md). All distances here are in retained sites. Let $A$ be any set of positive links on the retained torus and $\partial A$ the vertices incident to links in both $A$ and $A^c$, including incoming links. Write $S_A$ for exchange of $A$ between two fields $v,v'$, leaving both exteriors fixed. Define
\[
 D_A(v,v')=\log\frac{p(v)p(v')}{p((S_A(v,v'))_1)p((S_A(v,v'))_2)} .
\]
There are constants $q_k>0,C_k<\infty$ independent of parent cutoff, period and $A$ such that
\[
           \mathbb E_{\mu\otimes\mu}\exp(q_k|D_A|)
                     \le \exp(C_k|\partial A|).                     \tag{1}
\]
Use both laws on the same torus at the actual coupling. Empty and full sets have $D_A=0$. Take both colors nonempty below.

**Deterministic cut.** Very large hot regions can be created by the exchange. Mark all faces hot in either **original** field and also every plaquette meeting both colors regardless of its value. There are at most $C|\partial A|$ plaquettes of the second kind, since a boundary turn lies at a shared vertex. These marks cover all hot faces of the four fields. Make the same mask from the marked bases in every field, selecting the corresponding boxes and neighbors as in [the geometric lemma](plaquette-healing.md). Extra selected boxes do not alter that proof. All untouched interface plaquettes are good. In particular the same local filling rule applies, with common conventions, in all four fields.

The mask consists of disjoint connected footprints $B_i$ of sizes $b_i\le B_* n_i$, where $n_i$ counts distinct assigned marks based in the footprint and $B_*\le C X/M^2$. Fill some whole footprints permanently, at cost at most $C X H$ in the log ratio for $H$ filled sites, using the one-link oscillation of $\log p$. We give the selection and the price of $H$ below. All remaining footprints use the common restoration variables of [the deterministic comparison](coarse-shield.md#3-two-copies-with-a-common-exterior).

Take the fixed enlargement $w_k$ there and write $A^+,B^+$ for the enlarged endpoint sets of $A,A^c$. For $x\in A^+$ put $r_x=\max(1,d(x,B^+))$. Select the permanently filled footprints by the following deletion algorithm. In each step take any $x\in A^+$ and connected $T\ni x$ of size at least $r_x$ with
\[
             \sum_{i\ \mathrm{still\ present}:\ B_i\subset T} b_i
                              >\delta |T|,\qquad
          \delta=\theta/[8(\sigma+2u)] .                           \tag{2}
\]
Use the notation and deletion cost $u$ of the shell proof. Delete all the counted footprints. Fix a deterministic order to break ties. Stop when none qualify. Every step deletes a nonempty family. **Charge its marks only once**, even if later witnesses cross the same set of sites.

After deletion the unmarked rooted comparison applies. In more detail, at each restoration subset the four partially filled fields agree in order outside $A^+$ and in reverse order outside $B^+$. This follows from the local dependence of filled links with the *mask fixed*. Compare the two paired compulsory sums by the log of their square-zero restoration polynomials. Each surviving cluster hits both enlarged sets by the two cancellations. Root at an actual read hit in $A^+$, not just a connector in the hull. Its connected union has at least $r_x$ sites, including when $x$ is also in $B^+$. The paid footprints in it satisfy the complement of (2). The same coefficient extraction in both directions as [equations (6)–(8)](coarse-shield.md#3-two-copies-with-a-common-exterior) therefore gives
\[
                |D_A|\le C_k\left(H+\sum_{x\in A^+}e^{-c_k r_x}\right)
                       \le C'_k(H+|\partial A|).                   \tag{3}
\]
For the regular exponent a support meeting both sets can have diameter zero when they overlap, so include a factor $e^\lambda$ for $r_x=1$. There is no separation prerequisite for the two cluster cancellations. The role of separation in the original comparison was to avoid new marks and to get smallness at each root. For the last inequality every $x$ belongs to a ball of radius $r_x+2w_k+O(1)$ around some vertex of $\partial A$. Indeed join the nearest endpoints of opposite colors through $x$ and a shortest path to $B^+$. The number of sites at given $r_x$ is bounded by $C_k(1+r_x)^4|\partial A|$.

## 2. Exponential tail for the greedy deletion

Call the marks from crossing plaquettes artificial, even if also hot before exchange. Let $s=|\partial A|$, and $Q$ count all **other** assigned marks on deleted footprints. Then
\[
             H\le B_*(Q+C s),\qquad
       \sum_{\text{steps }j}|T_j|\le H/\delta .                    \tag{4}
\]
The first bound counts marks globally without repetition. The second counts full witness sizes, **with** repetitions, by strict violation at the instant of deletion. The sum would not be controlled this way for simultaneous deletion over every possible witness.

Each $T_j$ comes within a path of length at most $C|T_j|+C w_k$ of a boundary site, since it contains $x$ and $|T_j|\ge r_x$. To avoid a large multiplicative constant $w_k$ in a small-witness count, one may use as roots **all sites within $C(w_k+1)$ of the boundary**. There are at most $C_k s$ of them. Then a connector to a root has length at most $C|T_j|$ with a numerical $C$. A traversal from that root through $T_j$ and back reaches all its assigned marks with length at most $C'|T_j|$. Concatenate the walks using the same root. For $Q=m$ at least $C s$ with $C$ fixed sufficiently large, (4) bounds the combined length by
\[
                     C'' B_* m/\delta\le C'' m/\epsilon .
\]
For $m<Cs$ a bound $C''(m+Cs)/\epsilon$ suffices. Here $\epsilon B_*\le\delta$ as $k$ is sufficiently fine. The lists of nonartificial faces on these walks are distinct globally. Deleting some already traversed faces from a recorded list cannot increase the total length.

For $m$ prescribed distinct ordinary marks the two original fields pay at most $e^{-K m}$, $K=\ell^3/3-\log 2$, by assigning the marks to members and taking the larger list, as in [the array argument](coarse-shield.md#4-remove-only-the-defects-that-threaten-a-crossing). To count possible lists, distribute $m$ entries among at most $C_k s$ ordered roots in at most $2^{m+C_k s}$ ways. Sum the weighted increments $e^{-\epsilon d_1}$ from each root and between successive entries there, ignoring the return, to get at most $(486\epsilon^{-4})^m$ including the plane choices. Pay $e^{C''m}$ to drop the weights for $m\ge Cs$. Thus for all sufficiently large $k$
\[
                \Pr(Q=m)\le \exp(C_k s-K m/2),\qquad m\ge Cs.       \tag{5}
\]
In this comparison $K/2$ dominates $4\log(\epsilon^{-1})+O(1)$ with numerical constants. Neither the number of roots nor the number of torus sites multiplies $m$ in the exponent. Combining (3)–(5) proves (1), taking $q_k$ small enough to pay for $C'_k B_*$ and absorbing fixed factors in $C_k s$ for $s\ge1$.

The argument works equally for $A$ or its complement. In particular the symmetrized information obeys
\[
     D(\mu\Vert\mu_A\otimes\mu_{A^c})+
     D(\mu_A\otimes\mu_{A^c}\Vert\mu)\le C_k|\partial A|.           \tag{6}
\]
Indeed the expectation of $D_A$ is twice this sum and Jensen applies to (1). More generally the two product copies and their exchanged law have Rényi divergences of order $1+q_k$ at most $C_k|\partial A|$ in both directions by the involution and (1). Discarding the second copy gives the same conclusion for the two laws in (6). Here $D_{1+q}(P\Vert Q)=q^{-1}\log\int(dP/dQ)^q\,dP$.

## 3. Comparison between components, with no inverse probability loss

Let $\nu$ be the actual limiting retained probability on the infinite grid, with the [matched ordered limits](retained-band.md#1-inputs-and-spaces). It is stationary under all grid translations. Disintegrate over the invariant sigma algebra $\mathcal I$ of translation by **one reference unit of time**, namely $D_k$ sites. Write $\nu=\int\nu_\xi\,d\rho(\xi)$. No cluster or spatial stationarity condition on individual $\nu_\xi$ is imposed. Work with the full ordinary link law. For **every pair** of components on a common conull set, and every finite $A$,
\[
           D_{1+q_k}(\nu_{\xi,A}\Vert\nu_{\zeta,A})
                            \le C_k|\partial A| .                  \tag{7}
\]
The proof will also give this inequality for either argument replaced by $\nu$. Constants can change at a given depth and the order can be reduced. Projection and limits used below follow, for example, from the dual representation of $\int (dP/dQ)^r\,dQ$ as the supremum over nonnegative bounded continuous $f$ of $r P(f)-(r-1)Q(f^{r/(r-1)})$, $r>1$. This follows by pointwise convex duality, truncation and continuous approximation. It includes the singular case. In particular these divergences contract under restriction and are lower semicontinuous on fixed compact windows.

First take arbitrary invariant events $E,E'$ of positive probability and write $\nu^E$ for conditioning. The hot price on each finite list of distinct faces is inherited **with the same exponent**. In fact for the event $B$ that the list of $m$ faces is hot, in the limiting law
\[
       \int \nu_\xi(B)^j\,d\rho(\xi)\le e^{-(2/3)\ell^3 m j}
                               \quad (j=1,2,\ldots).
\]
To see this expand the $j$-th power of a long average of time translates of $1_B$. For fixed $j$ the proportion of placements with overlapping lists tends to zero. Each remaining joint list pays the displayed price on sufficiently large tori and hence in the limit. These fixed-window probabilities converge by uniform convergence of their Haar densities. Openness alone would give the required upper bound on the limiting probability without implying convergence. The mean ergodic theorem and boundedness give the inequality. Taking arbitrarily high moments and the countable set of lists proves the assertion. It holds for $\nu^E$ as well as $\nu^{E'}$.

Approximate $1_E,1_{E'}$ in ordinary $L^1(\nu)$ by continuous cylinder weights $a_n,a'_n$ in $[0,1]$ depending only on links outside $A$. Indeed by invariance an approximating cylinder may be translated arbitrarily far forward. At the finite cutoff reweight the two independent copies separately by these functions, normalizing each, and keep $n$ fixed through the ordered limits. Exchange of $A$ leaves the weights unchanged. Hence the swap log likelihood is still $D_A$ on the weighted support. For large $n$ and on the corresponding ordered tails the weighted probabilities are bounded by a finite multiple of the original probabilities depending on $E,E'$ only.

For precision, (5) survives in the iterated upper limit with **no such multiple**. At fixed $m,A$ the event $Q=m$ implies one of a finite number of ordinary hot lists, by (4) and the rooted walks with total length at most $C''(m+Cs)/\epsilon$. On large tori they all lie in a fixed neighborhood of the boundary, using the infinite-grid metric after lifting. We need only this implication, not convergence of the mask or of the selected lists. For each candidate list pass the weighted probabilities first to $\nu$ with the fixed weights, then to $\nu^E,\nu^{E'}$ by $L^1$ convergence. Their full list bounds give exactly the count in (5). For the tail $m>m_0$ use (5) times the finite multiple, before removing either limit. Its contribution to the exponential moment tends to zero as $m_0\to\infty$ if $q_k$ was chosen with strict slack. Thus (1) holds for the upper limit of the weighted moments with constant independent of both events. Projection to the first interior and lower semicontinuity now give (7) for $\nu^E_A,\nu^{E'}_A$, since the exchanged interior has exactly the second law.

Finally take increasing finite partitions generating $\mathcal I$ modulo null sets. Such a sequence exists by separability of the underlying probability algebra. On a conull set the conditional window laws given the partition cells converge weakly to the component laws, simultaneously for all finite windows by martingale convergence on countable dense lists. Use arbitrary pairs of cells, also allowing the whole space. Lower semicontinuity proves (7) on the product of this common conull set with itself. No conditional distribution on a specified exceptional null event is used.

## 4. A test on one possibly inhomogeneous component

Suppose a single $\xi$ from that conull set satisfies the following Gaussian concentration inequality on an unbounded sequence of link cubes of radii $R$ centered at the origin. Assume, for invariant smooth real readings $f$ there,
\[
 \log\nu_\xi e^{f-\nu_\xi f}\le
          \tfrac12 C_R\left\|\sum_e|\nabla_e f|^2\right\|_\infty,
                   \qquad C_R=o(R).                               \tag{8}
\]
Then $\nu$ itself is ergodic for integer time translations. In particular an ordinary logarithmic Sobolev inequality on that component with one finite constant implies this conclusion. Indeed substituting $e^{s f/2}$ and integrating the resulting differential inequality for $s^{-1}\log\nu_\xi e^{s f}$ gives (8) with the same fixed constant.

Fix a smooth invariant local $a$. Let $Q$ be the set of translations $x$ of its footprint inside the large cube, and $a_x$ the translated function. For real weights $w_x$,
\[
 \left\|\sum_e\left|\nabla_e\sum_{x\in Q}w_x a_x\right|^2\right\|_\infty
              \le C_a\sum_{x\in Q} w_x^2 .
\]
Each link appears in boundedly many translates. Compare $\nu_{\zeta}$ to $\nu_\xi$ on this cube using the relative entropy variational bound, (7), (8) and an arbitrary real multiple of that weighted sum. Optimizing the multiple and the weights gives
\[
      \sum_{x\in Q}|\nu_\zeta(a_x)-\nu_\xi(a_x)|^2
                    \le C'_{k,a} C_R R^3 .                         \tag{9}
\]
The left side may involve a fully position-dependent pattern. Integrate in $\zeta$ and bound below by the sum of the variances over components of $\nu_\zeta(a_x)$. These variances all equal $\|\mathbb E_\nu(a\mid\mathcal I)-\nu a\|_2^2$, since each translation is a measure-preserving map commuting with the projection onto $\mathcal I$. Now $|Q|$ grows as $R^4$, so this variance vanishes.

This also proves triviality for the full link algebra. For any smooth cylinder its conditional expectation on $\mathcal I$ is the same as that of its vertex gauge average. Indeed the conditional expectation is unchanged by every gauge acting at finitely many vertices, since it can be approximated by translated-time averages with vanishing fraction of terms meeting those vertices. Equivalently test against remote invariant-event approximants. The law is gauge invariant and the average over the finitely many incident vertices is a smooth invariant cylinder. Density now gives triviality of $\mathcal I$. With [the character factor](../reviews/retained-factor-audit.md#2-ordinary-stationary-information-and-the-product-lift) and full support, the observable character space of this matching is a singleton. There is no implication here for unrelated refinements.

**Quantitative obstruction.** Conversely, if $\mathcal I$ is nontrivial, one fixed $a$ has positive variance of its component means. For every component in the specified conull set the best Gaussian constant on a large cube then grows at least linearly with its radius, by (9). The same lower bound applies to the corresponding invariant logarithmic Sobolev constants. In both directions the surface estimate is essential. Mixtures of independent product laws with different biases have excellent concentration in their individual components, while their pairwise relative entropy is extensive.

## 5. The full exterior

The [independent derivation](../reviews/phase-area-independent.md#2-passing-the-swap-to-whole-component-laws) and the [adversarial review](../reviews/phase-area-audit.md#5-exteriors-and-inhomogeneous-components) both give a stronger version. Let $\mathscr K$ be the weakly closed convex hull of the support of the law of the component measures. For $\alpha,\beta\in\mathscr K$ and **finite** $A$, one has
\[
 D_{1+q_k}(\alpha\otimes\beta\Vert S_{A*}(\alpha\otimes\beta))
                         \le C_k|\partial A|.                      \tag{10}
\]
Indeed in §3 retain any additional finite sets from both exteriors before taking the two limits. The same dual formula applies on the whole product by uniform density of continuous cylinders. Lower semicontinuity and weak continuity of the product and finite swap extend the common conull bound to the support. Convexity of the exponential of $q_k$ times the divergence in the **pair of laws** follows from the dual formula. It gives the assertion on mixtures, then use weak closure. This argument gives both directions by involution. For independent exteriors of the two laws it bounds the exponential moment of $q_k$ times the sum of both conditional Rényi divergences of their interiors, by disintegration and the product rule. It does not bound the price of a prescribed exceptional boundary.

Let $\mathcal T$ be the intersection of the completed exterior sigma fields of all finite windows. In (10) set $\alpha=\nu$ and project to the first field. The projected swapped law is $\beta_A\otimes\nu_{A^c}$. Passing to relative entropy and conditioning gives
\[
 \int D(\nu(\cdot\mid y)_{A}\Vert\beta_A)\,d\nu_{A^c}(y)
                   \le C_k|\partial A|.                            \tag{11}
\]
If any $\beta\in\mathscr K$ satisfies (8), apply the signed-weight estimate separately to each conditional law in (11) before integrating. This bounds the sum over $x\in Q$ of squared $L^2$ errors of the conditional means from $\beta(a_x)$ by the same right side as (9). Projecting each difference onto $\mathcal T$ bounds that sum below by $|Q|\operatorname{Var}_\nu(\mathbb E_\nu[a\mid\mathcal T])$, since shifts preserve the tail and the law. Thus the **entire exterior tail** is trivial, by the same finite-gauge averaging and density. The proof even allows the reference to vary in $\mathscr K$ with $R$ under the common sublinear bound. Time invariants are tail measurable by remote approximation, so $\mathscr K=\{\nu\}$ follows. A nontrivial tail forces at least linear growth of the best constants in the same sense.

## 6. Relation to known entropy bounds

[Wolf, Verstraete, Hastings and Cirac](https://arxiv.org/abs/0704.3906) treat mutual information area laws including classical finite-range Gibbs systems. [Chazottes and Redig](https://arxiv.org/abs/2112.11326) derive separation in relative entropy density from Gaussian concentration for translation-invariant states. In the retained law the interaction reach is unbounded. The use of the deterministic four-field comparison, the greedy travel bound, the positive-order likelihood moment for all cuts and the component argument specify what is required here. Neither quasilocality with a uniformly summable interaction nor spatial invariance in each time component is assumed. No priority claim or Lean replay. The surface estimate alone supplies neither (8) nor a mass.

**Checks.** The [statement-first proof](../reviews/phase-area-independent.md) and [integrated audit](../reviews/phase-area-audit.md) accept (1)–(9). The latter prompted the convergence clarification in §3. Run `python3 -B ym/experiments/area_exchange.py` for [exact finite regressions](../experiments/area_exchange.py) of the exchange normalization, tilted marginals and weighted optimization. These do not test the infinite-volume or Wilson-specific estimates.

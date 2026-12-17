# Rare low modes in an exponentially screened covariant Green function

**Analytic theorem, independently reviewed.** Use the [vertex Laplacian and link hypotheses](covariant-green.md) on $\mathbb Z^4$, with a nonzero unitary probe of dimension $d$ having no invariant vectors. Use any stationary Wilson Gibbs state at $X=\beta\ge2$ with faithful Wilson action, or a stationary retained limit at fixed sufficiently fine depth with $X=\widehat\beta_k$. Write
\[
  N_X(s)=d^{-1}\mathbb E\operatorname{tr}\,1_{[0,s]}(L_U)(0,0).
\]
This is the cumulative expected spectral measure at one site, normalized to one. Ergodicity is unnecessary. There are fixed $c_0\in(0,1)$ and $c,C>0$ such that for $0<Xs\le c_0$,
\[
 \begin{array}{ll}
 \text{both laws:} & c s^{-2}\log(1/(Xs))\le -\log N_X(s)
                   \le C s^{-2}(X+\log(1/s)),\\[2mm]
 \text{bare Wilson:} & -\log N_X(s)\le C s^{-2}\log(1/(Xs)).
 \end{array}                                                       \tag{1}
\]
The constants depend on the fixed group, action, probe and density bounds. The first inequality is uniform even at the level of the expected local spectral measure of a nonstationary Gibbs state. Section 3 gives the sharper bare lower probability on prescribed interior boxes even with arbitrary exterior links for the simply connected groups. The sharper second line extends to the **ordinary matched retained limits** of the specified connected compact simple groups, conditional on the pinned history. See §5 for the distinct input.

For either law and any fixed $X$, almost surely the lowest Dirichlet eigenvalue in $[-R,R]^4$ is of order
\[
                      \sqrt{\log\log R/\log R}\quad(R\to\infty).     \tag{2}
\]
In particular there is no spectral gap for this auxiliary operator. The zero eigenspace itself is trivial since a parallel section has constant norm. There is no inference here about the physical time generator.

## 1. Local upper bound for low spectral weight

Let $Q$ be a cube of $n=\lfloor b/\sqrt s\rfloor$ vertices per side, with Neumann form counting only internal edges. The parameter $b>0$ is sufficiently small and then $c_0$ sufficiently small for $n$ to be large. Write $V=n^4$. If a unit section $u$ has form at most $2s$, the scalar function $f=|u|$ has at most that energy by the reverse triangle inequality. The product path Poincaré inequality gives
\[
             \sum_Q(f-\bar f)^2\le Cn^2s\le C b^2.
\]
For example the one-dimensional estimate follows by summing squared telescoping differences over all pairs and the product estimate by variance decomposition. Hence $V\bar f^2\ge1-C b^2$ and at least three quarters of the vertices have $|u(z)|\ge 1/(2\sqrt V)$.

At every site at fixed distance from the boundary use the loops defining $B_z$ in [the return argument](covariant-green.md#1-a-small-probability-of-a-nearly-fixed-direction). Transport $u$ around each loop and telescope. Bounded lengths and bounded overlap give
\[
                     \sum_{z\ {\rm inside}} B_z |u(z)|^2\le C s .
\]
At least a fixed fraction of all sites must therefore have $B_z\le C_1s$ for a fixed $C_1$. Pack at least $cV$ of them with disjoint loop neighborhoods. For each prescribed packing the conditional small-ball estimate (3) of that argument gives probability at most $[C(Xs)^\alpha]^{cV}$ with $\alpha>0$. Condition successively on the complements of the private edges. There are at most $2^V$ choices. Taking $c_0$ small gives
\[
        \Pr(\lambda_{\min}^{\rm Neu}(Q)\le 2s)
                        \le\exp[-c s^{-2}\log(1/(Xs))].              \tag{3}
\]
One can condition on all edges outside $Q$ here. For retained limits the integrated form against continuous nonnegative exterior tests passes by finite-window convergence, using open enlargements of the small-ball events and then decreasing the threshold. The same extension to measurable exterior tests follows by measure domination and cylinder approximation.

For a direct pointwise estimate put $A=s^{-2}\log(1/(Xs))$, $h=\lceil\eta A/s\rceil$ with $0<\eta<\min(1,c)$ for the constant in (3), and $P=1-L_U/16$. This positive contraction has range one. The diagonal of $P^h$ is unchanged by Dirichlet restriction to a cube containing the ball of radius $h+1$ about the site. Enlarge it by at most $2n$ in each direction to tile it by the preceding cubes. Unless one tile fails (3), the restricted Laplacian has bottom at least $2s$ by dropping nonnegative edges. Thus at the given site the expected normalized trace of the low projection is at most
\[
          (1-s/16)^{-h}\left[(1-2s/16)^h+C(h+2n)^4e^{-c A}\right].
\]
The weight on the second term costs at most $e^{c A/2}$ for small $c_0$. Both terms are at most $C e^{-c' A}$ since $\log(h+2n)=O(\log(1/s))=o(A)$ uniformly. This proves the first bound in (1).

## 2. A favorable box, including the cost of the orbit

Put $m=\lceil B/\sqrt s\rceil$ for a sufficiently large fixed $B$. Call a configuration favorable if on the internal links of $Q_m=[-m,m]^4$ it agrees up to distance $\delta\sqrt s$ per link with a pure gauge field, in any bi-invariant Riemannian metric, with $\delta>0$ small and fixed. Multiply a parallel unit section of that pure gauge by the normalized first scalar Dirichlet mode on $Q_m$ and extend by zero. Its Rayleigh quotient is at most $C/m^2+C\delta^2 s\le s/2$ by the product sine formula and smoothness of the representation. Thus
\[
               \sum_{x\in Q_m} \operatorname{tr}
                        1_{[0,s]}(L_U)(x,x)\ge 1/2                  \tag{4}
\]
on that event by the spectral theorem. The vector may depend on the sample. Taking expectations costs only $2d|Q_m|$ in the stationary lower bound for $N_X(s)$.

Each law has a conditional density on any $a$ links bounded below by $e^{-CXa}$ relative to product probability Haar. For Wilson use bounded incidence and cost, and for the last independent noises use the pointwise lower bound on each shifted kernel before taking a mixture. This cylinder inequality persists on local limits. Forcing all internal links to the specified radius about identity therefore costs at most $C m^4(X+\log(1/s))$ in negative log probability, even given the entire exterior. This gives the first, coarser upper bound for $-\log N_X(s)$.

For the improved bare probability we will need a deterministic extension estimate. Given **any** configuration $U$ on $Q_{2m}$ there is another $W$ with the same tangential boundary, identity on $Q_m$ and
\[
                         E(W;Q_{2m})\le C E(U;Q_{2m}).              \tag{5}
\]
The constant is geometric. Choose $z$ uniformly in $Q_{\lfloor m/2\rfloor}$ and send each vertex $x$ to the nearest lattice point to
\[
             F_z(x)=z+\theta(x)(x-z),\qquad
             \theta(x)=\max(0, |x|_\infty/m-1).
\]
Use a fixed rounding rule. The map before rounding is uniformly Lipschitz on $Q_{2m}$. Pull the links back along shortest coordinate paths between the rounded images, reversing paths on reversed edges. This is identity transport on the core and preserves each prescribed boundary edge. The loop image of a face at $x$ stays within a fixed distance of $F_z(x)$ and has bounded length. Swap adjacent steps in distinct coordinate directions and cancel inverse steps. These moves use a bounded number of faces in the coordinate hull of the path, all in $Q_{2m}$. Bi-invariance and Cauchy–Schwarz bound the new face energy by a constant times the sum of old face energies within this fixed neighborhood.

For each old face the expected number of times it is charged is bounded. For $\theta(x)\le1/2$, the probability of landing within that neighborhood of a specified point is at most $C m^{-4}$, since $1-\theta(x)\ge1/2$. For $\theta(x),\theta(x')\ge1/2$ the map has a uniformly Lipschitz inverse on its image. Indeed take $r=|x|_\infty\ge r'=|x'|_\infty$ and the signed coordinate attaining $r$. In this coordinate the difference is at least
\[
          \theta(x')(r-r')+(\theta(x)-\theta(x'))(r-|z|_\infty)
                         \ge m(\theta(x)-\theta(x'))/2.
\]
Subtract $(\theta(x)-\theta(x'))(x-z)$ from the vector difference and divide by $\theta(x')$ to recover $x-x'$. This proves the inverse bound and hence bounded multiplicity even after rounding. Sum the two charges and choose a realization to prove (5). No homotopy assumption entered.

## 3. Removing the bare $\log X$ loss

First let the bare Gibbs state be stationary. The mean total energy per site is at most $C/X$ for any connected group with faithful action. For a direct argument, condition on the tangential boundary of a much larger cube of side $l$. Its minimum action is at most $Cl^3$ by setting all free links to identity. The [forest integration bounds (2)–(3)](wilson-moments.md#1-uniform-comparison-up-to-a-factor-of-two) use no simple connectivity and give mean action at most $C(l^3+l^4/X)$. Divide by the number of interior base sites and let $l\to\infty$ at this fixed $X$. Positivity and stationarity prove the assertion, including for mixtures.

With probability at least $1/2$ the boundary of $Q_{2m}$ therefore admits some filling of action at most $Cm^4/X$, by Markov applied to the actual filling. This event depends only on the boundary (the minimum of a continuous function on a compact product is continuous in the boundary). By (5) there is such a filling, with changed constant, flat on the core. Fix such a boundary and use the interior axial forest of the same integration argument with $l=4m$, leaving $h=4l(l-1)^3-(l-1)^4$ Haar links. After this gauge choice the reference filling is pure gauge on the core. Requiring each of the $h$ links to lie within $\delta\sqrt s$ of its reference value makes the configuration favorable. It costs at most $C m^4$ in Gibbs exponent since the perturbed action is at most $C(m^4/X+h s)$ by the triangle inequality on each face. The numerator is at least $e^{-C m^4}(c s^{g/2})^h$, $g=\dim G$, and the conditional partition function is at most $(C X^{-g/2})^h$. The same powers cancel. Integrating over the good boundaries gives
\[
           \Pr(\text{favorable on }Q_m)
                      \ge\exp[-C m^4\log(1/(Xs))].                  \tag{6}
\]
Together with (4) this proves the sharper lower probability in (1).

For simply connected groups (6) applies also conditionally on any exterior of $Q_{4m}$, without stationarity. The [central moment bound](wilson-moments.md) in subboxes of radius $m$ centered at each face base of $Q_{2m}$ gives conditional mean face energy at most $C(m^{-4}+1/X)\le C'/X$. The same good-boundary argument works by conditioning a second time on the exterior of $Q_{2m}$. Here (4) bounds the expected local spectral weight **summed** over the core. We have not divided by volume to claim a lower estimate at each specified site of a nonstationary law.

## 4. Extreme eigenvalues and the gap question

Write $\lambda_R$ for the first Dirichlet eigenvalue on $Q_R$. Tile a slightly enlarged box by the $n$-cubes of §1 and extend by zero. Conversely pack disjoint $Q_{4m}$ inside $Q_R$ and try the favorable event in each. The conditional lower bound can be applied at every trial regardless of previous failures. When $R\ge10m$ this yields
\[
 \Pr(\lambda_R\le s)\le C R^4 e^{-c A},\qquad
 \Pr(\lambda_R>s)\le
 \exp[-c(R/m)^4 e^{-C A_*}],\qquad
 A_*=s^{-2}(X+\log(1/s)).                                         \tag{7}
\]
For simply connected bare Wilson fields one can replace $A_*$ by $A=s^{-2}\log(1/(Xs))$, uniformly even with arbitrary tangential boundary on a containing cube. The upper bound for $\Pr(\lambda_R\le s)$ in a finite cube uses only interior loops within each tile. If the tiling protrudes past prescribed links, partition each interval instead into pieces with $n$ through $2n$ vertices and take $b$ small accordingly. The tile proof then has unchanged constants. The second estimate uses only inscribed boxes. No independence between trials is required.

At fixed $X$ insert $s=D\sqrt{\log\log R/\log R}$. Both $A$ and $A_*$ are asymptotic to $(\log R)/(2D^2)$. The two error bounds are summable along dyadic $R$, using a sufficiently small fixed $D$ for the first and a sufficiently large one for the second. Borel–Cantelli and domain monotonicity give (2) in each infinite field. Compactly supported sections are a form core since $L_U$ is bounded. This proves the almost sure zero bottom, jointly with the [exponential Green kernel estimate](covariant-green.md).

The length, energy and density here refer to the sampled four-dimensional **elliptic** operator. An exponentially small density is still positive, and this mechanism neither removes nor establishes any state of the reconstructed color-singlet theory. In particular even exact knowledge of (1) would not be a criterion for the Clay spectral condition.

**Comparisons.** Low spectral tails for random magnetic fields have precedents including [Ueki's Gaussian-field work](https://www.math.h.kyoto-u.ac.jp/users/ueki/gwgrm1.pdf) and the references there. The box tests are variants of ordinary Neumann and Dirichlet bracketing. Here the inputs are correlated nonabelian link laws, uniform private-edge anti-concentration and a Wilson-specific lower probability. The [adversarial audit](../reviews/covariant-tail-audit.md) checks (1)–(7). Its additional conclusions about the essential spectrum and a specified site require separate scrutiny. No priority claim or machine certification.

## 5. What transfers to the retained law

The proof in [the parallel investigation, §§4–7](../reviews/covariant-tail.md#4-a-uniform-coercivity-fact-for-the-matched-quadratic-action) gives the favorable-box cost $C m^4\log(1/(Xs))$ on the ordinary retained law for $0<Xs\le c_0$. It uses the quadratic matching identity for curvatures, a common repair outside the changed box, and the **full** signed density ratio. The [quadratic and local integral audit](../reviews/covariant-retained-audit.md) and [quotient audit](../reviews/covariant-quotient-audit.md) verify those arguments with constants depending on the group, faithful action and run. The possible finite central quotient requires a flux correction. Its polynomial cost in cluster size suffices in this probability comparison. No exponential localization on the quotient follows from that observation.

Fix the retained depth $k$ and $s$ before taking the parent and period limits, and use the same closed favorable-box event, with sides and tolerance rescaled by fixed constants for (4). Translation invariance gives the sharper two-parameter lower bound for $N_X(s)$. This step does **not** give the same probability conditional on arbitrary exterior links. In particular keep the original retained $A_*$ in (7). No independent uniformity assertion for a postselected character, a different retained action or a different order of limits is used here.

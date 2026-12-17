# One limiting state suffices for the stochastic test

**Conditional result.** Consider the actual retained link laws of the [short diffusion argument](diffusion.md#1-statement), at one fixed sufficiently fine stop $k$ for a compact connected simply connected simple group. Work in the same faithful realization with probability Haar on the positive links, bi-invariant metric, full periodic Wilson inputs at $\beta_{NpN}$ and mesh $\ell_0/D_N$, and all sparse estimates used there. Let $\nu$ be the ordinary probability law on the infinite retained grid from the [same ordered limits](retained-band.md#1-inputs-and-spaces). Assume either

* the invariant cylinder inequality
  \[
    \operatorname{Ent}_\nu f^2\le 2C\mathcal E_\nu(f),\qquad
    \mathcal E_\nu(f)=\nu\sum_e|\nabla_e f|^2                       \tag{1}
  \]
  with one finite $C>0$ for all smooth real gauge-invariant cylinders, or
* the weaker-looking pair of tests (4)–(5) below.

Then bounded cylinders in $\nu$ satisfy exponential clustering (8). Under the [full band inclusion](retained-band.md#4-physical-words-enter-in-norm) this gives a physical gap at least
\[
           \ell_0^{-1}\min\{c_1D_k,3D_k/(8X_k^2)\}
\]
in every covered character. No functional inequality on the finite tori, their pinned laws or the finer grids is assumed. **Both candidate inputs remain open.** All rates below can depend on $k$, its data and the test constants.

The main steps are strong local approximation by diffusions of the **marginal** densities and a bound on the time spent in rare sets. The first holds without (1). The second needs a form bound just on specified rare configurations, alongside Poincaré. The spatial argument uses the genuine short paths on the tori. There is no assignment of a mass to a stochastic eigenvalue.

## 1. Local diffusion comparison

Write $\mu_i$ for finite retained laws converging on all fixed windows to $\nu$, with periods tending to infinity. We may use an ordinary sequence here. At fixed $k$ there is a countable determining list of continuous cylinder tests. Realize its first $i$ values to accuracy $1/i$ on an admitted torus of side at least $i$, by first choosing the period from the selected refinement, then the parent within its chosen accumulation. The argument estimates correlations of $\nu$ itself. No convergence on that sequence of running field insertions, no exchange of the two construction limits and no change of the limiting law is needed.

Use $P_{i,t}$ for the reversible diffusion of $\log p_i$ on the full torus. On a fixed set $W$ of links let $Q^t_{i,W}$ be the diffusion with generator $\sum_{e\in W}(\Delta_e+\nabla_e\log p_{i,W}\cdot\nabla_e)$, using the density of the **marginal** on $W$. Likewise use $Q^t_{\nu,W}$. At each fixed $W$ the densities converge in every finite $C^j$ and are bounded away from zero. The final independent link noises conditional on the preceding predictions are translates of fixed smooth positive kernels in a compact parameter band. Their products on $W$ have uniform bounds of all fixed orders. Use compactness and uniqueness of the fixed marginal limit. In particular $\|\nabla_e\log p_i\|_\infty$ is bounded by $C_k$ per link on every full torus, by [the derivative argument](diffusion.md#2-local-force-and-a-change-of-one-link). At fixed $W$, $Q^t_{i,W}f\to Q^t_{\nu,W} f$ uniformly for smooth $f$ on bounded time intervals. For example the variation-of-constants formula applied to $Q^t_{\nu,W}f$ bounds the difference by time times the uniform drift difference times the maximum gradient of that fixed smooth solution.

Fix a smooth cylinder $f$ and $T<\infty$. For $W=W_R$ the links based in the radius-$R$ cube about the origin containing its support well inside, write $\Pi_{i,W}$ for conditional expectation there. There are $A_{T,f},a_T>0$ independent of $i,R$ such that, for $R$ large enough and each torus large enough for $R$,
\[
 \sup_{0\le t\le T}
       \|(1-\Pi_{i,W})P_{i,t}f\|_{L^2(\mu_i)}^2\le A_{T,f} e^{-a_T R}. \tag{2}
\]
Indeed sample two stationary starts independently conditional on their common window. Couple their actual paths over at most $m=1+\lceil T/\tau\rceil$ short steps by [the paired density and record](diffusion.md#3-a-positive-two-path-density-at-short-time). The last interval can be shorter since the bounds use only an upper duration. Each start stays stationary marginally. Trace a final discrepancy affecting $f$ **backwards**. To reach an initial disagreement outside $W$ requires a step of at least $r=\lfloor R/(4bm)\rfloor$ tiles for large $R$, with $b$ the tile size parameter there. Before the first such step backwards, the origin is within $mr$ tiles of the support. The one-step crossing estimate [there, (8)](diffusion.md#4-pricing-the-path-components) works from either end because the component is undirected. Union bound over at most $m|\operatorname{supp}f|(2mr+1)^4$ time and tile choices. This uses only stationary one-time bounds, including when paths are later replaced. Conditional variance is half the mean squared difference of the two conditional means. Jensen and the sup norm of $f$ prove (2).

Let $u=P_{i,t}f$, $v=\Pi_{i,W}u$, $w=Q^t_{i,W}f$. Differentiate the marginal conditional integral for $e\in W$:
\[
 \nabla_e v=\Pi_{i,W}\nabla_e u+R_e,\qquad
 R_e=\Pi_{i,W}[(u-v)\nabla_e\log p_i].
\]
For a smooth test $h$ on $W$, integration by parts on the full torus gives
\[
 \langle\partial_t(v-w),h\rangle
       =-\langle\nabla(v-w),\nabla h\rangle+\langle R,\nabla h\rangle
\]
in the marginal law. Test with $v-w$, which starts at zero. By $2ab\le a^2+b^2$,
\[
 \sup_{0\le t\le T}\|v-w\|_2^2
   \le\int_0^T\|R\|_2^2\,dt\le C_k^2 |W| T A_{T,f} e^{-a_T R}.
\]
Orthogonality and the fixed-window limit yield
\[
 \limsup_{i\to\infty}\sup_{0\le t\le T}
 \|P_{i,t} f-Q^t_{\nu,W_R} f\|_{L^2(\mu_i)}^2
      \le (1+C_k^2|W_R|T) A_{T,f}e^{-a_T R}.                         \tag{3}
\]
The scale of time in this approximation is fixed before sending $R$ to infinity. There is no estimate uniform in $T$ here.

## 2. Transfer of occupation integrals

For clarity, (3) defines a strongly continuous self-adjoint Markov semigroup $P_t$ on $L^2(\nu)$ without assuming uniqueness for a formal infinite generator. For two fixed radii compare both functions on the same torus by (3), then take $i\to\infty$. This shows the $Q^t_{\nu,W_R}f$ are Cauchy in $L^2(\nu)$ as $R\to\infty$, uniformly on compact time intervals. Define their limit on smooth cylinders and extend by contraction. Symmetry, preservation of constants, positivity and strong continuity follow by approximation. One may use the following precise convergence rule.

Call $f_i$ convergent to $f$ in this rule if for each $\varepsilon>0$ one smooth cylinder approximates $f$ in $L^2(\nu)$ and $f_i$ in limiting upper $L^2(\mu_i)$ error, both within $\varepsilon$. Then inner products converge by Cauchy–Schwarz. Fixed bounded Borel cylinders are convergent by the fixed-window density bounds. Multiplication by such a cylinder preserves the rule, by first approximating the varying function by a fixed smooth cylinder. Both $P_{i,t}f_i\to P_t f$ and $Q^t_{\nu,W_R}f\to P_t f$ for fixed cylinder inputs in their respective norms follow by (3), the triangle inequality and contraction, extending the first assertion to convergent arrays. Apply it twice to get the semigroup identity. This does not invoke an equality between minimal and maximal closed gradient forms.

In particular all stationary expectations of finite products of fixed bounded cylinder readings at prescribed times have the same limit for the full tori and the marginal diffusions in growing cubes. Iterate the multiplication and contraction rules. The conclusion also holds for
\[
 \mathbb E\exp\!\left(\sum_{j=1}^m
               \int_{t_{j-1}}^{t_j} V_j(Z_s)\,ds\right)
\]
for fixed times and bounded real cylinder potentials. Expand the exponential, use Fubini and dominated convergence at each order, then the absolutely summable exponential majorant. Thus it suffices to bound these expectations for the marginal diffusions. In the following applications only a finite initial set of tile locations and potential supports is involved at this step.

## 3. A restricted static alternative

In this section $t_*=M/\sqrt X$ is the small-field threshold scale, unrelated to diffusion time. Use [the same sparse construction and tile count](diffusion.md#4-pricing-the-path-components), increasing the base length $b$ and decreasing $\eta,\tau$ there with fixed slack. Tile the infinite site grid by cubes of side $b$, using tile indices in $\mathbb Z^4$, and use maximum distance on tiles. A ball of size $s=2^j$, $j\ge0$, is a padded ball of radius $cs$ tiles with the constant $c$ of that count, large enough for all reads. A tripled ball has three times that radius.

Here is the static event $E_{x,r}$ at tile $x$ and integer $r\ge1$. It is defined on **one ordinary configuration**.

* Choose finitely many pairwise disjoint balls whose triples form a chain from $x$, meaning the first triple contains $x$ and successive triples intersect. Require total size $L=\sum s\ge r/(6c)$. Choose a subset of total size at least $L/5$.
* Only balls in the designated subset must have $s\ge2$ and carry a witness. All other balls are unrestricted, including $s=1$. In each designated ball, starting in its center tile there must be a nearest-neighbor site walk of length at most $8h/\epsilon$ visiting the bases of $h\ge\epsilon b s/64$ distinct plaquettes with chord $>c_*t_*/4$, for some integer $h\ge1$. Use only faces in the ball with their links, one orientation per plane. Several faces can share a base. The walk may use any sites in the ball. Here $\epsilon=X^{-2}$ as before.
* Take the union over these choices. Write $E^{(l)}_{x,r}$ for the finite-window version with $L\le l$. The events increase to $E_{x,r}$. For $r=0$ use the whole space.

There are at most $A_0^L$ chains including subsets, using disjoint untripled balls and the count in the short-step proof. For fixed disjoint balls the walk prices multiply as upper bounds, since all the specified faces are distinct. The bound $e^{-Kh}$, $K=(2/3)(\log X)^3$, applies also at this smaller threshold by increasing the minimum $k$ once. The traversal count costs at most $(C'\epsilon^{-4})^h$ per root. Thus (7) of that proof applies to this cause with any needed fixed $\Lambda$ by taking $b$ large, and choose $\Lambda/5>\log(2A_0)$. The same choices give
$\nu(E_{x,r})\le p_r=\min(1,C_0 e^{-\kappa r})$, $\kappa>0$, $C_0\ge1$, and likewise on the tori with their own tilings. All these statements concern probabilities, **not** the following energy test.

The two sufficient hypotheses on $\nu$ are, for every smooth real gauge-invariant cylinder,
\[
 \operatorname{Var}_\nu(f)\le C_P\mathcal E_\nu(f),\qquad C_P>0,        \tag{4}
\]
\[
 r\,\nu(f^2 1_{E_{x,r}})\le A_1\mathcal E_\nu(f)+B_1\nu(f^2)
              \quad\text{for all }x,r,\qquad A_1>0,\ B_1\ge0.         \tag{5}
\]
These constants must be finite at the one stop. By stationarity only one tile origin needs to be tested. It is equivalent in (5) to test all finite truncations with the same constants. These events do not involve an arbitrary observable or its spectrum. In particular (5) says that a unit test with substantial $L^2$ weight on such a chain must pay gradient energy at least linear in the required length, up to an additive constant.

To check the first alternative, linearize (1) about one to obtain (4) with $C_P=C$. For $\nu f^2=1$, Jensen applied to the log under $f^2\nu$ gives
\[
    \kappa r\,\nu(f^2 1_E)\le \operatorname{Ent}_\nu f^2+
                   \log\nu \exp(\kappa r\,1_E)
        \le 2C\mathcal E_\nu(f)+\log(1+C_0).
\]
Thus (1) suffices for (5). No converse is asserted.

**Integrated cost.** Fix $\lambda>0$ with $\lambda A_1\le1$. For any finite set of time intervals with potentials $V_j=\lambda r_j1_{E^{(l)}_{x_j,r_j}}$ (or zero), take a marginal cube containing all their footprints. Tests there lift to cylinders with the same energy, so (5) gives
\[
     \langle g,(\mathscr L_{\nu,W}+V_j)g\rangle
                      \le\lambda B_1\|g\|_2^2
\]
on the invariant subspace, where $\mathscr L_{\nu,W}$ generates $Q^t_{\nu,W}$. The finite marginal density is smooth, strictly positive and gauge invariant. Smooth invariant tests form a core for the gradient form by smoothing and gauge averaging. Bounded real invariant potentials preserve this subspace. By the spectral theorem the perturbed semigroups have invariant norm at most $e^{t\lambda B_1}$. The ordered product paired between constants is the stationary exponential expectation in §2, by the bounded-perturbation series and the Markov property. In particular on the actual tori the **limit** of that expectation is at most $e^{\lambda B_1\sum_j(t_j-t_{j-1})}$ for the nonzero intervals. This argument never assumes a uniform perturbed norm on the tori.

## 4. Costs along moving paths

Use the same stationary two-path couplings, motion records and eligible factorizations as [in the finite proof](diffusion.md#3-a-positive-two-path-density-at-short-time). Tile the tori by intervals of length $b$ except for possible leftover length in one interval per direction, far from the origin, keeping all lengths between $b$ and $2b$. On any fixed collection of tiles the geometry is eventually the infinite one. Before recoupling, drive the two conditional paths using fresh independent Brownian drivers and independent activation uniforms at each time step.

We use five causes for a necessary chain, splitting the two copies' contributions according to persistence. In an initial factor at long scale $s>1$ some connected set of $n\ge bs/16$ bases has more than $\epsilon n$ faces that were warm at a start or incident to a marked moving link. **First** assign any face with a marked incident link to a copy where some such link moved by more than $\eta$. For all remaining faces choose a copy in which it was warm at the start. In this latter case its chord in that copy stays above $c_*t_*/4$ throughout the whole step if $4\eta<c_*t_*/4$ in chord units. This remains true **after recoupling**. Indeed all incident links were unmarked in both paths. Any replaced link has the same starting value in both copies, and neither displacement exceeds $\eta$. This check permits a plaquette crossing several path components.

One of these four classes contains $h>\epsilon n/4$ faces. Their bases admit a traversal of length at most $2n<8h/\epsilon$ in the padded ball by the connected witness. For the two persistent classes use the first and second **actual recoupled trajectories**. For the two moving classes use the necessary independent Brownian flags of [diffusion §4](diffusion.md#4-pricing-the-path-components), with displacement threshold $\eta/2$ from the identity in the driver comparison. A kept scale-zero term needs only a moving link. The fifth class uses the preallocated uniform at a split factor, at most $2a_j$.

As in that proof a component reaching distance $r$ from $x$ yields a chain of disjoint balls with intersecting triples as in §3. Assign each selected ball one of the five causes. On a subset of total size at least $L/5$ the cause is the same. Thus one crossing implies either

* $E_{x,r}$ at **every** time during that interval in one of the two recoupled fields, with a common witnessing chain, or
* a chain event on just the fresh drivers of one copy or the activation uniforms.

Each cause separately has probability at most $p_r$ (for a persistent event use just the start). For motion lists use the bound $4^h q^{h/6}$ of the finite proof. Counts and choices for the independent causes are as in §3 with smaller $\eta$ and then $\tau$. They also give the uniform bound $C_3 e^{-\kappa' l}$ on a witness of total size $L>l$ at a specified origin, by summing $A_0^L e^{-\Lambda L/5}$. In particular, for prescribed fixed origins, lengths and finitely many successive time steps one can first restrict to $L\le l$, take the torus limit, and finally send $l$ to infinity. This also removes wrapping terminal witnesses.

For specified intervals in one recoupled copy and prescribed persistent causes with $L\le l$, the sum of the integrals of the potentials in §3 on that trajectory equals $\lambda\tau\sum_j r_j$ on the joint event. Each copy separately follows the correct stationary process because the whole recoupled step has the correct marginal law given the joint past. The exponential estimate of §3 therefore bounds the upper limiting probability by
\[
       \exp\!\left[\lambda\tau B_1 n-\lambda\tau\sum_{j=1}^n r_j\right]    \tag{6}
\]
for those $n$ intervals, without any constraint on gaps between them. Remove the cutoff $l$ as above. For each driver or coin class the bound is $C_0^n e^{-\kappa\sum_j r_j}$ by independence across steps before conditioning. There is no independence assumption between trajectory and driver events.

Expand the choices of cause, use Hölder with exponent five across the classes, and bound a possible extra first common-start insertion by Cauchy–Schwarz against the unconditional suffix, just as in (10) of the finite proof. For the first step it suffices to use the price $5p_r$ from its preliminary data. Its exchanged outputs are separately stationary. This gives the following upper limiting bound on any prescribed list of $m$ crossings including that step:
\[
 C_2^m e^{-\rho\sum r_j},\qquad
 \rho=\tfrac1{10}\min(\lambda\tau,\kappa),\qquad
 C_2=5\max(1,C_0,e^{\lambda\tau B_1}).                              \tag{7}
\]
For length zero simply omit the test. Taking the physical separation large has not yet entered.

## 5. Ordinary and physical decay

Repeat [the insertion (11)](diffusion.md#6-the-insertion-and-the-physical-rate) on each finite torus for two bounded invariant cylinder readings $f,g$ on $A,B$ and fixed $J$. At fixed $m=1+2j\le2J$, trace a discrepancy from $B$. Before a first step of length at least $l$ all possible origins are within $ml$ tiles of $B$. The cost of any such step is at most $5m|B|(2ml+1)^4 p_l$ by the one-time bound. Thus for the shorter paths take the limit on a finite list of fixed tiles, then let $l$ increase. This justifies summing (7) over the infinite lattice. Put
\[
 \mathcal B=C_2\sum_{z\in\mathbb Z^4} e^{-\rho\|z\|_\infty/2}.
\]
If $d_*$ is the minimum tile distance from $B$ to $A$, the sum for a single insertion is bounded by $2|B|\mathcal B^m e^{-\rho d_*/2}$ in sup norm units, by the triangle inequality for the sum of step lengths.

The centered residual passes to $\langle P_{2J\tau}(f-\nu f),g\rangle_\nu$ by §2. It costs at most $e^{-2J\tau/C_P}$ in the same units. Indeed (4) holds on every marginal, so differentiation of its centered norm squared gives this estimate there, and the estimate passes by (3). Now take $J=\lfloor\rho d_* /(8\log(2\mathcal B))\rfloor$. Sum the geometric series and use $d_*\ge d(A,B)/(2b)-1$, where $d$ is the minimum maximum-coordinate distance of link bases. Symmetry, separate gauge averages for vertex-disjoint sets and the trivial bound at short distance give
\[
 |\operatorname{Cov}_\nu(f,g)|\le C_1(1+\min(|A|,|B|))
           e^{-c_1 d(A,B)}\|f\|_\infty\|g\|_\infty,\quad
 c_1=\frac1{2b}\min\!\left(\frac{\rho}{4},
                   \frac{\tau\rho}{4C_P\log(2\mathcal B)}\right)>0       \tag{8}
\]
also for non-invariant bounded cylinders. For a buffered invariant polynomial $f$, apply (8) to $\Theta(f-\tau_1 f)$ and $\tau_n(f-\tau_1 f)$, with $\tau_n$ translation through $n$ reference units in the **Euclidean** time direction. Their covariance is the reflected moment of $x^n(1-x)^2$ on $0\le x\le1$. Its bound $C_{f,k}e^{-c_1 nD_k}$ excludes any weight on $(e^{-c_1D_k},1)$ by positivity. Density and the [retained band inclusion](retained-band.md) give the assertion. The existence of finite nonzero excitation energies and the full Yang–Mills identification remain separate obligations.

## 6. Scope

By the [surface estimate](phase-area.md#4-a-test-on-one-possibly-inhomogeneous-component), (1) in a positive-measure family of time components, even with separate finite constants, would force $\nu$ to have just one such component and hence itself obey (1). The argument also works for one component on a common conull set fixed to have the comparison simultaneously and, in the ergodic case, to consist only of $\nu$. No such simplification is assumed for (4)–(5). In particular a bound on probabilities in $\nu$ tests (5) only at $f=1$. Tilting by $f^2$ is the remaining difficulty.

[Legoll and Lelièvre](https://arxiv.org/abs/0906.4865) study effective dynamics using conditional expectations. Here the combination of the sparse path price and the marginal score identity gives the local approximation without an equilibration bound on the exterior. Compare the [independent conditional-process proof](../reviews/diffusion-ergodic.md), which handles the domain of a limiting gradient form by a different method, and the [finite-torus norm argument](../reviews/phase-area-independent.md#5-a-finite-torus-route-from-the-limiting-inequality-to-the-spectral-test). The integrated occupation argument develops the hypothesis in a separate direction. These are analytic arguments without a kernel replay or claim of priority.

**Review.** The [adversarial audit](../reviews/diffusion-limit-audit.md) accepts (2)–(8). The subset convention in §3 now states explicitly which balls need walks. For the separate area comparison in §7 of the [conditional-process proof](../reviews/diffusion-ergodic.md), use the [read-site bound](../reviews/phase-area-independent.md#1-a-deterministic-comparison-with-a-random-upper-bound) when a connecting hull alone hits the separator. The short-time approximation here does not invoke that comparison.

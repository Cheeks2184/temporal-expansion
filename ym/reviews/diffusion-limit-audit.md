# Adversarial audit of the one-state diffusion test

Independent mathematical review by GPT-6.3 Astra, 16 December 2026 (Chicago). Checkout HEAD at inspection `c0760ab1daab2a58d1ef823ce8265c943002597d`. The working texts, including the uncommitted target, are identified by SHA-256.

| Text | Digest |
| --- | --- |
| [Diffusion limit](../proofs/diffusion-limit.md) | `5ff5a469148fc1984e1b70b40a61fb88c5c8d74d24a59155f9495f41e2c93fd4` |
| [Short paths](../proofs/diffusion.md) | `4fbaf94d3ff30732e90adfdd05aa3476dabc403274354cdfe01b1dc68a9deac1` |
| [Retained band](../proofs/retained-band.md) | `4aac2a5142b3338574ec25944e50d462867fe6cda1f1b1d1c8e94a765398773f` |
| [Shell estimate](../proofs/coarse-shield.md) | `8ce1f31de88d642a330d65914c5191965bd4d301822cfb5562ac6f3d8c296d29` |
| [Phase area](../proofs/phase-area.md) | `4a47c6915697321478efa21fadbbb092893ea2438eb044ce7cf41fd660763229` |

**Verdict.** I accept the conditional implication (2)–(8) with the subset reading of the chain definition made explicit below. I found no need for a functional inequality uniform over the full tori. The essential uniform finite-law inputs are the short-path locality estimates and the last-noise bounds. Weak convergence of stationary laws alone would be insufficient. The physical conclusion additionally needs the matched whole-word band theorem. Sections 5–6 below give further arguments for separate review. No verification of the static hypothesis on the Wilson law, full construction audit, priority claim or kernel replay is implied.

I use the setting of the two diffusion texts throughout. Fix the faithful unitary realization of a compact connected simply connected simple group, normalized product Haar on positive links and the stated bi-invariant metric. The finite laws are the actual images at one sufficiently fine fixed $k$ of the periodic Wilson laws at $\beta_{NpN}$ with spacing $\ell_0/D_N$. The retained spacing is $\ell_0/D_k$. Use the same parent accumulation at each period and subsequent period refinement as in the band theorem. Diffusion time has generator $\sum_e(\Delta_e+\nabla_e\log p\cdot\nabla_e)$ with nonpositive Laplacian. Its clock is unrelated to Euclidean time.

## 1. Can the exterior leave a hidden dynamical variable?

**Objection.** The projection of the full Markov process to a window is generally non-Markov. Even very smooth convergence of the static marginals need not give the desired local dynamics. The remote-pair example in §6 shows the issue.

**Resolution of (2).** Countably many continuous tests suffice on the fixed countable grid, by compactness and separability on finite footprints. For any finite prefix, realize all the period-limit values simultaneously to half the desired precision on a sufficiently large selected period, then the inner values to the remaining precision on an admitted parent there. The same ordered accumulation can thus be sampled on windows. This construction makes no assertion about running word insertions on the diagonal sequence.

For $W=W_R$, couple two starts conditionally independently given their common $W$ values. Each unconditional start has law $\mu_i$. Use the [short-path record](../proofs/diffusion.md#3-a-positive-two-path-density-at-short-time) and copy on components of agreement at each step. Each full marginal path given the starts has its correct law. Thus for $u=P_{i,t}f$ and the two coupled endpoints $Z_t,Z_t'$,
\[
 \|(1-\Pi_{i,W})u\|_2^2
 =\tfrac12\mathbb E|u(Z_0)-u(Z'_0)|^2
 \le 2\|f\|_\infty^2\Pr(Z_t,Z_t'\text{ differ on the support of } f).
\]
For $0<t\le T$ use at most $m=1+\lceil T/\tau\rceil$ pieces. The shorter last piece has the same upper motion and activation prices. For fixed support well inside $W$, reaching its exterior on a large torus takes more than $R/(4b)$ tile units for large $R$, since tile widths are at most $2b$. Trace the discrepancy backwards up to the first jump of at least $r=\lfloor R/(4bm)\rfloor$ tiles. Its origin lies within $mr$ tiles of the support. Use the **unconditional** one-step estimate at every candidate time and origin. Components are undirected, so this needs no reversibility of the joint coupling or conditioning on future steps. The polynomial count $m|\operatorname{supp} f|(2mr+1)^4$ times $3p_r$ is exponentially small in $R$ at fixed $T$. Time zero gives zero directly. This proves (2), also for bounded measurable cylinder inputs.

**Resolution of (3).** The last link noises give uniform positive lower and finite upper bounds on every fixed marginal, with derivatives of each fixed order, by differentiating a mixture of products of translates on that footprint. The diagonal sequence may take $N>k$. Compactness with one extra derivative identifies all fixed-window $C^j$ limits. There is no volume-independent lower bound required on the full density. The uniform full score bound is per link.

Write $v=\Pi u$, $w=Q^t_{i,W}f$, $z=v-w$. In a fixed invariant frame the derivative of the conditional normalizer subtracts $v\Pi\nabla_e\log p_i$. Consequently
\[
 R_e=\nabla_e v-\Pi\nabla_e u=\Pi[(u-v)\nabla_e\log p_i],
 \qquad
 \|R\|_2^2\le C_k^2|W|\|u-v\|_2^2 .
\]
Full integration by parts against a window test removes the exterior derivatives. Testing with $z$ gives
\[
 \tfrac12\partial_t\|z\|_2^2=-\|\nabla z\|_2^2+
   \langle R,\nabla z\rangle\le \tfrac12\|R\|_2^2.
\]
There is no unknown gradient of $u-v$ in this error. Use $z(0)=0$ and $u-v\perp z$. At fixed $R$, drift convergence and Duhamel's formula give uniform convergence of $w$ to $Q^t_{\nu,W}f$ for the fixed smooth datum on $[0,T]$. The difference tends to zero in norm **before** squaring the limiting bound, so the coefficient in (3) needs no extra two. The factor $|W|=O(R^4)$ is harmless at fixed $T$.

## 2. What exactly passes to the stationary occupation integral?

At fixed $R,R'$ the squared distance between the two limiting marginal solutions is an integral on a fixed union of windows. Compute it first under $\mu_i$, then pass to $\nu$. The triangle inequality with (3) gives the sum of the two square-root errors uniformly on compact times. This proves the Cauchy claim. The contraction extension is strongly continuous by the uniform approximation and continuity of each marginal solution. Symmetry, positivity and constants pass on dense tests, using positive approximants for positive data.

For the varying-space argument, if a common smooth cylinder $h$ approximates a convergent pair $f_i,f$, the errors after applying the respective contractions are bounded by the same initial errors. For $h$ itself take $Q^t_{\nu,W_R}h$ as the next common smooth approximant. This proves convergence on arrays and hence $P_tP_s=P_{t+s}$ by the finite semigroup law and uniqueness in the approximation rule. Inner products pass by Cauchy–Schwarz and fixed-window convergence. A fixed bounded Borel multiplier times $h$ can be approximated in product Haar $L^2$ on its enlarged footprint, uniformly for large $i$ by the density bounds. No continuity-set assumption is needed. For growing marginal processes apply exactly the same contraction argument to inputs in $L^2(\nu_{W_R})$ converging after lifting to $L^2(\nu)$. Every intermediate output lies in its own window once the fixed multipliers fit.

Thus for either sequence the limit of a prescribed finite product of readings is obtained by nesting multiplications and the same limiting $P_t$ between constants. For fixed bounded cylinder potentials on finitely many disjoint time intervals, the absolute contribution at order $d$ in the exponential is bounded by
\[
 \frac{1}{d!}\left(\sum_j |I_j|\|V_j\|_\infty\right)^d.
\]
Integrate the fixed-time products after sorting the times, then sum. This gives equality of the two limiting stationary exponential expectations. The bounds need hold only at fixed list, durations and truncations. No infinite-dimensional path process, identification of a maximal form, uniform perturbed norm on $\mu_i$ or uniform convergence as durations grow has been used.

**Energy test.** Each invariant smooth function of the marginal links is an invariant cylinder on the full grid, with identical Dirichlet sum. Gauge transformations at all incident vertices act on the window, including those at its boundary. The metric and marginal density are invariant. Smooth approximation followed by averaging over this finite product of compact groups gives the invariant form core. Apply the real inequality to real and imaginary parts. For $V=\lambda r1_{E^{(l)}_{x,r}}$, (5) gives
\[
 \langle g,(\mathscr L_{\nu,W}+V)g\rangle
 \le -(1-\lambda A_1)\mathcal E_{\nu,W}(g)+\lambda B_1\|g\|_2^2 .
\]
The sign allows $\lambda A_1=1$. Every multiplier is invariant. Starting and ending at one, use bounded perturbation and the Markov property on each interval, then multiply the invariant norm bounds. Gaps use contraction only. The preceding limit transfers **this scalar bound** to the actual finite paths in the limit. Linearizing (1) at one yields $C_P=C$, and entropy duality at $\kappa r1_E$ gives $A_1=2C/\kappa$, $B_1=\log(1+C_0)/\kappa$. Testing only at one does not give the form estimate.

## 3. Chain geometry, motion and partial replacement

**Clarify the quantifiers at lines 76–78.** Read “each chosen ball” as “each ball in the designated subset.” Only that subset must have $s\ge2$ and carry a walk. Other chain balls can have $s=1$ and require no witnesses at all. Requiring the walk throughout the chain would break the five-way pigeonhole step. Walks use nearest-neighbor site edges and one plaquette orientation per plane. They may revisit sites and list several distinct planes at one base. The triple chain only needs to start at $x$ and have $L\ge r/(6c)$ for the upper event. Imposing that the actual selected factors activate in this one-copy test would spoil the argument.

For a crossing at distance $r>0$, cover its sequence of overlapping read balls by greedily selecting disjoint balls in decreasing order of size. Each discarded ball lies inside a selected triple. Consecutive original intersections give adjacent or identical covering triples, so loop erasure leaves a simple triple chain. Summing triple diameters gives $6cL\ge r$. This also works in the periodic metric. At fixed $L$ the first center has $O_c(s_1^4)$ choices and later ones $O_c((s_i+s_{i+1})^4)$. With compositions and subsets the count is at most $A_0^L$. All possible reads at $L\le l$ fit within $O_c(l)$ tiles of $x$, and eventually miss the seam.

A long kept factor has $n\ge bs/16$ from failure at the preceding radius. The maximizing connected set fits the read window by $n<bs/8$ off the terminal scale. At the terminal scale the window covers the torus. Count incident motion **first**, assigning each such face to one moving copy. Every remaining warm face has four incident links unmarked in both paths. For a warm start in copy $a$, a replaced link has the same starting value as the corresponding link in copy $a$, and the replacement path remains within $\eta$ of it. Unreplaced links obey the same displacement bound. Bi-invariance and the triangle inequality therefore give, at every time of the step,
\[
 \operatorname{chord}(V_p)> c_*t_*/2-4\eta>c_*t_*/4 .
\]
There is no need for the face to be contained in a single agreement component. Nor must the new joint record be the old one. If a marked link were admitted to the persistent class this reasoning would fail.

Of the four face classes some class has $h>\epsilon n/4\ge\epsilon b s/64$. Traverse a spanning tree from the root, costing $<2n<8h/\epsilon$ steps. For disjoint padded balls the lists are globally distinct. A static list costs $e^{-Kh}$ using the lower threshold at sufficiently large $k$. For the driver class, assigning one incident link per face costs at most $4^h q^{h/6}$ since a link serves at most six faces. These are preliminary Brownian flags, even if the associated actual path is later discarded. The weighted displacement sum costs at most $(C'\epsilon^{-4})^h$ per root, paying $e^{8h}$ to remove the weights. It counts ordered lists, so there is no enumeration of all connected sets. After the $O(b^4)$ root count, $K/2>\log(C'\epsilon^{-4})+1$ gives the stated long-witness bound. Fixed $k$, then $b$, then smaller $\eta$ and $\tau$ can pay any required fixed $\Lambda$ as in [the finite estimates](../proofs/diffusion.md#4-pricing-the-path-components). Scale-zero motion and activations use their respective independent upper flags.

Assign the five causes **after** extracting the simple chain. One subset has weight $\ge L/5$. The per-cause union bound is $\sum_{L\ge r/(6c)} A_0^L e^{-\Lambda L/5}$, allowing enlarged common $C_0$ and smaller $\kappa$. The same sum over $L>l$ controls witness truncation uniformly, including wrapping witnesses whose $n$ could greatly exceed their radius. The persistence statement uses the same chain throughout an interval. It implies full occupation of the static event regardless of whether the stationary process is Markov after conditioning on that chain.

## 4. The constants, the order of limits and physical time

Fix the origins, integer lengths, time indices and cause assignment. At fixed $l$ use the occupation estimate on each actual recoupled trajectory separately. Conditional on the joint past the next full marginal path law depends only on its own start, by the conditional product and exchange symmetry of the short-path record. Thus the unconstrained marginal trajectory is stationary. On the specified persistent intervals its integrated potential equals $\lambda\tau\sum_j r_j$. Exponential Markov and the scalar estimate in §2 give (6) for the limiting upper probability. First take $i\to\infty$, then $l\to\infty$ using the one-time witness tail. There is no product claim under conditioning on the other path or on previous crossings.

The other three causes have unconditional bounds $C_0^n e^{-\kappa\sum_j r_j}$ on their own prescribed time sets by fresh flags. Hölder with exponent five and a sum over at most $5^{m-1}$ suffix assignments give rate $\min(\lambda\tau,\kappa)/5$. For the separate insertion use $5p_{r_1}$ and Cauchy–Schwarz with the unconditional suffix. Both exchanged starts are marginally stationary. I recover (7), including the safe choices $\rho=\min(\lambda\tau,\kappa)/10$ and $C_2=5\max(1,C_0,e^{\lambda\tau B_1})$. Holds of length zero are free.

For the insertion itself the crossed expectation is $\langle P_\tau v,P_\tau g\rangle$. Swapping all components touching $B$ reverses the sign of $g(X)-g(Y)$ and preserves the paired law, yielding the factor $1/2$ in [short paths (11)](../proofs/diffusion.md#6-the-insertion-and-the-physical-rate). Centering cancels in the final difference, so the insertion costs at most twice the reach probability in original sup norms.

**Pointwise versus uniform.** Fix both supports and $J$ first. At fixed $m=1+2j$, cut off jumps of length $\ge H$. Before the first such jump only $m|B|(2mH+1)^4$ origins and times are possible. Their total upper cost is at most that count times $5p_H$, uniformly on large tori. For the remaining finite lists take $i\to\infty$ and remove the witness cutoff as above, then let $H\to\infty$. This avoids interchanging a limsup and an infinite sum of uncontrolled errors. Splitting the exponential into displacement and summable halves gives $2|B|\mathcal B^m e^{-\rho d_*/2}$ per insertion. The path endpoint count is in tiles, with internal links already covered by the crossing bound.

On growing marginal windows, (4) implies centered $L^2$ contraction by $e^{-t/C_P}$ on invariants. Transfer at fixed $2J\tau$ by §2. For unit caps the residual costs $e^{-2J\tau/C_P}$. With the stated floor, $\mathcal B^{2J}\le e^{\rho d_*/4}$, the sum costs at most $4|B|e^{-\rho d_*/4}$ and the residual is bounded by
\[
 e^{2\tau/C_P}\exp[-\tau\rho d_* /(4C_P\log(2\mathcal B))].
\]
This proves (8) with its displayed $c_1$ using $d_*\ge d/(2b)-1$. The constants are independent of the chosen finite readings, even though convergence to these bounds was only needed for each fixed pair. Use symmetry for the smaller support and finite real-imaginary splitting. Separate gauge averages preserve the covariance for disjoint endpoint sets. A shared endpoint implies $d\le1$ and an increased prefactor suffices.

For the physical consequence use invariant polynomials with both link endpoints in the positive buffer, time last, reflection at zero including conjugation and orientation reversal. Translation by one means $D_k$ sites, of duration $\ell_0$. The difference $f-\tau_1 f$ has zero ordinary mean. Its reflected pairing at integer lag $n$ is
\[
 \int_{[0,1]} x^n(1-x)^2\,d\mu_{[f]}^{T_k}(x)
 \le C_{f,k}e^{-c_1D_k n}.
\]
Positive mass on a compact interval inside $(e^{-c_1D_k},1)$ contradicts this for large $n$. Polynomial density and boundedness of the projection remove the entire open interval. The factor at one removes every stationary vector. [Band inclusion (9)](../proofs/retained-band.md#5-one-missing-spectral-neighborhood-would-suffice) then excludes
$0<E_{\rm phys}<\min(c_1D_k,3D_k/(8X_k^2))/\ell_0$ in every covered character, allowing equality at the edge. Extension to exceptional characters uses continuity, full support and total words. An invisible extra massless sector would break the inclusion or totality. Nonempty finite excitations, vacuum assumptions and identification of the continuum theory remain separate inputs.

Even (4) alone forces ergodicity of this ordinary law under the integer time shift. For a smooth invariant cylinder average $m$ translates spaced by a fixed integer beyond its time span. The variance is at most $C_P\mathcal E_\nu(f)/m$ by disjoint links. Its projection onto the invariant functions of the unit shift is unchanged. For a general cylinder that projection equals the projection of its gauge average, since shift-invariant tests are approximable by cylinders translated beyond any given finite set of vertices. Density concludes the claim. This obstructs a distinguishable phase mixture but does not by itself exclude continuous spectral weight near one. The separate assertion about starting in one component in §6 of the target uses the [surface comparison](../proofs/phase-area.md#4-a-test-on-one-possibly-inhomogeneous-component). I did not assume that comparison to prove (2)–(8).

## 5. Two improvements for independent checking

### A support-restricted Rayleigh test suffices

Retain (4). In place of (5) assume only that for some $a>0$, $d\ge0$, uniformly in $x,r,l$,
\[
 \mathcal E_\nu(u)\ \ge\ (ar-d)\nu(u^2)
 \quad\text{for smooth real invariant cylinders with }
 \operatorname{supp}u\subset E^{(l)}_{x,r}.                         \tag{A}
\]
The test cylinder may read arbitrarily many additional links. Its closed support must lie inside the open event on the joint footprint. Condition (5) implies (A) with $a=1/A_1$, $d=B_1/A_1$. No reverse implication for the identical events is needed.

There is strict slack in persistence. Put $t_0=c_*t_*/4$ and choose $t_0<t_1<c_*t_*/2-4\eta$. At fixed $x,r,l$, let $K$ be the same truncated event with all designated chords required to be $\ge t_1$. It is a compact subset of $E^{(l)}_{x,r}$ on a finite footprint, since the candidate lists are finite. Each persistent witness stays in $K$ throughout its step. Take smooth invariant $0\le\theta\le\pi/2$ equal to $\pi/2$ on a neighborhood of $K$ and supported inside $E^{(l)}_{x,r}$. For example use smooth switches of squared chords with transition strictly between $t_0^2$ and $t_1^2$, products for conjunctions and one minus a product of complements for unions. Set $s=\sin\theta$, $c=\cos\theta$, $h=(ar-d)_+$ and $\Gamma(\theta)=\sum_e|\nabla_e\theta|^2$. On each marginal including the footprint, the product rule gives
\[
 \mathcal E(sg)+\mathcal E(cg)
 =\mathcal E(g)+\nu(g^2\Gamma(\theta)).
\]
Apply (A) to $sg$ and discard the nonnegative second energy. The **signed bounded cylinder potential**
\[
 V=h s^2-\Gamma(\theta)
\]
obeys $\nu(Vg^2)\le\mathcal E(g)$ and equals $h$ on $K$. It is invariant because the gauge action is isometric. The invariant perturbed semigroup is contractive. Use zero in all gaps. By §2 the limiting stationary exponential moment on the full tori is at most one. On the specified persistent intervals the exponential is at least $\exp[\tau\sum_j(ar_j-d)]$. This proves the analogue of (6) with $\lambda=a$ and $\lambda B_1=d$. A large negative transition term is harmless. Its bound may depend on the entire fixed list and on $l$, since the large-witness tail is paid **in probability**, after applying the fixed-list estimate. No limit of unbounded killing potentials or regularity of an absorbing boundary is needed.

Thus the missing estimate can be posed as linear growth of a Dirichlet Rayleigh quotient on the open chain events, plus ordinary invariant Poincaré. Testing dyadic $r$ suffices because rounding each demand down to a power of two enlarges the event and loses at most a factor two in $a$. Mere exponential rarity and a Poincaré bound do not generally yield (A), as §6 illustrates.

### The insertion can be included in the two paths

In [the common-start insertion](../proofs/diffusion.md#6-the-insertion-and-the-physical-rate) retain the **whole** first preliminary path ending at $X$ and the first path after component exchange ending at $X'$. Each has the correct law from the common start, since exchange preserves the joint path law after integration over the record. Append the suffix couplings from $X,X'$. The two resulting trajectories are individually stationary. They can be heavily dependent. All persistent insertion faces were warm at the common start and unmarked in both paths. They therefore persist on **both** of these trajectories, including across partial exchange. Prices for driver and coin events are still taken from the fresh independent arrays used before exchange. This removes the separate Cauchy–Schwarz loss.

Take the union of the three fresh-randomness upper events at each time. Its cost is at most $3C_0 e^{-\kappa r}$, independently across prescribed steps. There remain three causes for the time assignment, with rates $u=\lambda\tau$, $u$, $\kappa$. Define
\[
 \rho'=(2/u+1/\kappa)^{-1},\qquad
 C_2'=2e^{\rho' B_1}+(3C_0)^{\rho'/\kappa}.
\]
For each assignment apply Hölder with reciprocal exponents $\rho'/u,\rho'/u,\rho'/\kappa$. Each length is charged $\rho' r$. Summing the prefactors over the assignments gives $(C_2')^m$. Hence (7) also holds with this pair of constants, and one can recompute $\mathcal B,c_1$ with them. Under (A) use $u=a\tau$ and $B_1=d/a$. This refinement does not price any actual activated factor as an independent event.

## 6. Three controls on the logical scope

**Smooth window convergence can miss local path behavior.** On a ring with an even number of sites, join each site to its antipode. Give the resulting disjoint pairs of circle spins independent laws, with density $p(x,y)=1+\delta\cos x\cos y$ against probability Haar and $0<\delta<1$. Every fixed window is exactly product Haar eventually. All single-coordinate log derivatives of fixed order are uniformly bounded. Nevertheless for the symmetric gradient generator $L$ of a pair and $f(x)=\cos x$,
\[
 \left.\frac{d^2}{dt^2}\langle f,e^{tL}f\rangle\right|_{0}
 =\|Lf\|_2^2
 =\|f''\|_2^2+\|f'\partial_x\log p\|_2^2>\|f''\|_2^2.
\]
The cross term vanishes by the conditional mean of the score. The product marginal diffusion gives only the first term. The pair process is independent of the period, so even the short-time stationary two-point functions disagree in the limit. For a window omitting the antipode, the initial time derivative of the projection error is $f'\partial_x\log p$, which has positive norm independent of window size. The variance of the time integral differs as well, by integrating the covariance against $2(T-t)$ on $[0,T]$. This violates (2) and lacks the deterministic sparse comparison.

**The limiting inequality need not hold uniformly in the approximants.** Here is a smooth gauge-invariant control. On even four-tori of side $L\ge6$, let $H$ be product $SU(2)$ Haar and let $z_x$ be the half real trace of the $(1,2)$ plaquette at $x$. For $\sigma\in\{0,1\}^2$ take the $n=L^4/4$ bases with $(x_1,x_2)\equiv\sigma\bmod 2$. The plaquettes in each such class are link-disjoint. Put
\[
 dQ_\sigma=\prod_{x\in\sigma}(1+\delta z_x)\,dH,\qquad
 \mu_L=(1-w)H+\tfrac w4\sum_\sigma Q_\sigma,
 \qquad w=e^{-\sqrt n},\quad 0<\delta<1.
\]
The mixture is translation invariant. Each link affects at most one factor per class, giving fixed-order log derivative bounds by mixture comparison. Its limit is product Haar with finite cylinder log-Sobolev constant. Write $m_\sigma=n^{-1}\sum_{x\in\sigma}z_x$ and $b_0=\delta H(z_x^2)>0$. Take a smooth $[0,1]$-valued switch $\phi$ zero below $b_0/3$ and one above $2b_0/3$. Test
$F=1-\prod_\sigma(1-\phi(m_\sigma))$.
Under $H$ all means are below $b_0/3$ except with probability $O(e^{-c n})$. Under $Q_\sigma$ its own mean exceeds $2b_0/3$ except with the same order of error. These are exponential Markov bounds on sums of independent bounded variables within one class, with means zero and $b_0$ respectively. On the good sets $F$ is constant zero or one and its gradient vanishes. Globally $\Gamma(F)\le C/n$ by bounded derivatives and disjointness within classes. Thus $\operatorname{Var}_{\mu_L} F\gtrsim w$ but $\mathcal E_{\mu_L}(F)\le C e^{-c n}/n$. No uniform invariant Poincaré or log-Sobolev constant follows. The control has no matched Wilson history or requisite sparse estimates.

**Poincaré and probability alone do not give the supported test.** For $d\pi=e^{-x}dx$ on $[0,\infty)$ with gradient energy, $\operatorname{Var}_\pi f\le4\pi(|f'|^2)$. Indeed integrate $(f-f(0))^2 e^{-x}$ by parts on $[0,R]$, drop the nonpositive upper boundary term and apply Cauchy–Schwarz before sending $R\to\infty$. Yet $E_r=(r,\infty)$ costs $e^{-r}$ and any translate $u_r(x)=u(x-r)$ of a fixed nonzero smooth bump in $(0,1)$ has the same Rayleigh quotient, since numerator and denominator both scale by $e^{-r}$. This tests the abstract implication only. It does not rule out a new argument using the actual Wilson chain geometry.

## 7. Prior work and boundaries of the check

* [Legoll and Lelièvre, Proposition 3.1, v1](https://arxiv.org/pdf/0906.4865v1#page=14) compare projected and effective dynamics under hypotheses including a uniform logarithmic Sobolev inequality on conditional fibers. The estimate here uses short-path localization to pay for projection onto growing windows on bounded time intervals.
* [Cattiaux and Guillin, Theorem 1.1 and discussion of Wu's bound, 1 September 2008 text](https://perso.math.univ-toulouse.fr/cattiaux/files/2013/11/Adfunc140906.pdf#page=2) give the variational norm argument for bounded Feynman–Kac perturbations. Here each marginal estimate follows directly by the spectral theorem on the invariant subspace and multiplication of the interval bounds.
* [Shen, Zhu and Zhu, Corollary 1.6 and §4, v1](https://arxiv.org/pdf/2204.12737v1#page=7) derive spatial covariance decay in the strong-coupling local lattice model. That result does not supply a fixed-depth inequality for these retained laws.
* Project antecedents include [the finite-path audit](diffusion-audit.md), [the frozen-exterior approach](diffusion-ergodic.md) and [the direct finite-array argument](phase-area-independent.md#5-a-finite-torus-route-from-the-limiting-inequality-to-the-spectral-test). The present audit uses the target's marginal comparison, with a separate check of persistence and of the two truncations. The references are comparisons, with no external source code or datasets imported.

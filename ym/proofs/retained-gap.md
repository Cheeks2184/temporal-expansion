# A spectral test on a single retained Wilson lattice

**Conditional reduction for review.** A positive rate for a countable family of fixed local tests in one retained law suffices. All constants multiplying that exponential can depend on the individual test. No decay assumption at any finer retained level, no uniform gap on finite tori and no uniqueness of the selected observable phase are required. The common rate itself is open.

## 1. The one remaining dynamical hypothesis of this test

Use the [matched November construction and fixed length unit](window.md#1-regulated-question-and-units), including the full [stress and coverage hypotheses](stress.md). Assume the [intermediate source history](../reviews/coarse-source.md) and the vacuum estimates in [§2 of the shell calculation](coarse-shield.md#2-what-is-used-from-the-construction). These are mathematical readings of the pinned source, outside the [partial Lean replay](../sources/replay.md). We use a compact connected **simply connected** simple group in a fixed faithful unitary representation. The restriction enters the repair, not the spectral calculation.

Run the original Wilson law on side $P_pD_N$ with inverse coupling $\beta_{NpN}$, spacing $\ell_0/D_N$, normalized product Haar, all sectors. Keep the full random links $V_k$ at **one** sufficiently fine stop $k$ on its actual blocking path. Its spacing is $\ell_0/D_k$. Write $X=\bar\beta+b_G\log D_k$, as in the [vacuum calculation](coarse-shield.md). First take weak accumulation at this stop as $N\to\infty$ for each fixed selected $p$. Then take a further weak accumulation on all fixed windows along the chosen increasing periods. Denote the resulting law on the infinite level-$k$ lattice by $\nu$. These extractions exist by compactness on countable products, identifying fixed windows inside large periods. They must refine the sequence giving the specified continuum correlations. Higher fixed levels may be extracted along the same refinements whenever necessary. A measurement on an independently tuned bare lattice of spacing $\ell_0/D_k$ would have a different law.

Take time last. In coordinates measured in $\ell_0$, let $\tau_n$ move a reading forward by $n$ units, i.e. $nD_k$ sites. Let $\Theta$ reflect in time zero, reverse directed links as required and conjugate the value. Set $\partial=1-\tau_1$. For bounded local functions define
\[
 B_{fg}(n)=\nu[(\Theta\partial f)(\tau_n\partial g)].
                                                                    \tag{1}
\]
Thus $B_{ff}$ is the forward second difference of the reflected correlation of $f$. This eliminates constants, including a mixture of different stationary means. It is essential to reflect the **whole** first difference.

On each finite box of radius $r=0,1,\ldots$ in reference units about zero, take the gauge averages of all rational complex polynomials in matrix entries and their conjugates on the links inside it. Use any fixed enumeration. Include each radius separately. The following is the hypothesis.
\[
 \boxed{\quad\exists m>0\quad\forall f\text{ in this list},\qquad
       \liminf_{n\to\infty} |B_{ff}(n)|^{1/n}\le e^{-m}.\quad}       \tag{2}
\]
Translations are integer here. Different probes may succeed at different integers. The list is specified on $\nu$, without access to the fine fields.

**Conclusion.** Given the hypotheses, in every covered character phase the physical edge above the vacuum obeys
\[
 \Delta_{\rm phys}\ \ge\ \frac{1}{2\ell_0}
                   \min\!\left\{m,\frac{D_k}{4X^2}\right\}.          \tag{3}
\]
The second rate grows without bound with the chosen stop. It measures localization of the conditional stress response. It does **not** establish (2). The factor $1/2$ comes only from converting a local energy-density threshold to a full physical threshold.

## 2. Removing all probe-dependent prefactors

Write $u_r=r+2$. Choose $k$ large enough that the [random inputs used above this level](coarse-line.md#3-reading-a-derivative-of-a-whole-word) add less than one reference unit to the temporal extent of any window. This is the sum of the successive fixed-step collars, independent of the number of links in the window. Conditional on the top field, readings on opposite sides of a strict gap between the enlarged windows have independent randomizations. Shared tags *within* either window stay shared. Their conditional means are bounded functions of the corresponding fine links and intertwine translation and reflection. These statements concern the actual joint law with the top field.

Consequently $B_{ff}(2u_r+d)$ is nonnegative and log convex in integer $d\ge0$. To see this, shift $\partial f$ forward by $u_r$ and pull it back by conditional expectation. It is strictly inside a fixed positive-time slab. Use the [positive fine transfer](log-period.md) across the two free arcs. At finite cutoff the reflected numerator is a sum of squared matrix elements times two nonnegative eigenvalue powers, affine in $d$ in their exponents. Hölder gives the chord up to any fixed later time once the period accommodates both slabs. For a fixed polynomial all terms in each chord pass to $\nu$ by the specified weak limits. No reflection positivity across a blocked link touching the reflection plane is being postulated.

For $0<d<D$, bound the middle term by the values at $2u_r$ and $2u_r+D$ with powers $1-d/D$ and $d/D$. Along the success sequence in (2) this yields
\[
       0\le B_{ff}(2u_r+d)\le 4\|f\|_{L^2(\nu)}^2 e^{-md}.           \tag{4}
\]
At $d=0$ this is ordinary Cauchy–Schwarz. A vanishing endpoint gives the same conclusion directly. Gauge averaging is contractive by invariance. Faithfulness separates points, so Stone–Weierstrass and density of continuous functions extend (4) to every gauge-invariant $L^2$ function on that box. All norms in (4) belong to the retained probability law.

For supports of radii $r,l$, apply reflected Cauchy–Schwarz to $\tau_{u_r}\partial f$ and $\tau_{u_l+d}\partial g$. For polynomials this again follows at finite cutoff from the common positive-time slab and passes to the limit. Use (4) at $0,2d$, then extend by density. For $n<u_r+u_l$ just use ordinary Cauchy–Schwarz. Together these give
\[
   |B_{fg}(n)|\le4\|f\|_2\|g\|_2
                   e^{-m(n-u_r-u_l)_+},\qquad n\ge0.               \tag{5}
\]
This uniformity in the sizes of the two boxes will pay for localization. A pointwise assertion with an uncontrolled prefactor and no positive transfer would not justify (5).

## 3. What the finer fields can hide

Let $L=L_{j,N,p}$ be one of the bounded energy-density readings on $V_j$, centered at the spacetime origin in coordinates, **without** subtracting its mean. Use the [grade-four token and its fitted coefficients](../reviews/coarse-source.md#2-which-observables-start-at-j), including the scalar and the $a_j^{-4}$ normalization in reference units. Choose $j>k$ as large as needed, then hold it fixed. There is a bound $|L|\le M_j$ on the relevant tail of parents and periods. It may grow without restriction as $j\to\infty$. The same fit is used at every occurrence, with the prescribed action of reflection. In this section $\mathbb E$ refers to the whole joint blocking law at finite cutoff.

Put $V=V_k$, $h=\mathbb E[L\mid V]$ and $h_r=\mathbb E[L\mid V\text{ in the radius-}r\text{ box}]$. Use symmetric boxes including only links with both endpoints in the box. They contain the nearest-neighbour balls of the corresponding site radii, up to an inessential one-link border. Define
\[
                   \gamma=\frac{D_k}{2X^2}.
\]
For the selected history the inputs above give, with $C_{jk}<\infty$ independent of $N,p,r,n$,
\[
 \begin{split}
 \mathbb E\left|\operatorname{Cov}(\Theta L,\tau_n L\mid V)\right|
                   &\le C_{jk}e^{-\gamma n},\\
 \mathbb E|h-h_r| &\le C_{jk}e^{-\gamma r}.                       \tag{6}
 \end{split}
\]
Only fixed windows eventually inside the large period are needed. The first formula uses bilinear covariance, with conjugation already included in $\Theta$. Conditional means commute with the simultaneous symmetries by invariance of the joint kernels. Conditional expectations over a smaller box are gauge invariant there.

Here is the input matching for (6).

* Push the density multiplied by $(1+z_1\Theta L)(1+z_2\tau_n L)$ from $j$ down to $k$ in the square-zero marker ring. [The marked source analysis](../reviews/coarse-source.md#4-paying-for-the-joint-transfer) uses distinct ancestors for separated placements, retaining singleton formats and shrinking the marker radius through finitely many steps. The unmarked gas must be the same history on **all** replacement backgrounds. The result is a moment polynomial conditional on the whole of $V$, after division by its vacuum value. Products of conditional means have not been substituted for joint moments. For a single source the same presentation works for any background and its resampling.
* The [site budgets](../reviews/coarse-source.md#5-from-the-cover-norm-to-site-hits) give (3) of [signed locality](signed-locality.md) with $\theta=c(1+\log X)^{-8}$ and some positive marker radius depending on $j,k$. Decreasing $c$ if necessary and increasing the minimum $k$ are allowed once, **before** $j$ varies. Only the vacuum and the fixed grade determine how fine that stop must be.
* Apply [box repair](plaquette-healing.md) with threshold $X^{-1/2}M$, $M=\exp((\log\log X)^2)$. The local positive ratio price $u\le C X(1+\log X)^{12}$ and all-subset hot exponent $K\ge(2/3)(\log X)^3$ are exactly the [unmarked estimates](coarse-shield.md#2-what-is-used-from-the-construction). With $\sigma=3\theta+\log(16/\theta)$ and $\delta=\theta/[8(\sigma+2u)]$, one hot face is charged at most $C X/M^2$ sites. For sufficiently large $k$ we may therefore use $\epsilon=X^{-2}$ in the traversal bound, since $\epsilon C X/M^2\le\delta$ and $5+\log(486\epsilon^{-4})\le K$.
* Equations (16) and (17) of [the signed estimate](signed-locality.md#5-from-deterministic-to-mean-bounds) now apply. The anchor distance is $nD_k$ in sites for aligned integer placements. Bounded offsets can be absorbed into the constant. Use $R=\lfloor(rD_k-2)/4\rfloor$ for localization. Replacing the observed ball by a containing box costs at most a factor two by conditional Jensen. Since $\theta/2\ge3\epsilon$ eventually, both bounds imply (6) with slack. Increase $C_{jk}$ at the finitely many short distances by boundedness. The price of exceptional events is paid using the **bounded lens**, never a cutoff-dependent bound on the literal fine insertion.

There is a useful compactness point. The functions $h_r$ need not be fixed as $N,p$ vary. On any fixed box their ratios of integrals have uniformly continuous versions, with a common modulus at fixed $k,j,r$. Indeed the final conditional link noises have positive densities whose log oscillation between outputs $v,v'$ is at most
\[
             C X\sum_{e\ {\rm in\ box}}\|v_e-v'_e\|.
\]
This follows before integration from the bounded matrix derivative of the translated price. The other outputs integrate out. Condition the earlier realizations, including $L$ and the last prediction tags, using that positive likelihood. A change of output with log bound $a$ changes the normalized posterior density by a factor in $[e^{-2a},e^{2a}]$, changing the mean by at most $M_j(e^{2a}-1)$. Compactness and uniform boundedness permit simultaneous uniform extraction for every fixed $r$, first at each $p$, then along the periods. This does not require convergence of the fitted coefficients. The extracted functions are continuous and use the **same** $\nu$ as (2). In statements about upper limits, do the extraction along refinements realizing the upper limit in question.

## 4. Summing local contributions before improving accuracy

Use $q_0=h_0$ and $q_r=h_r-h_{r-1}$ for $r\ge1$, both for the finite functions and for their extracted versions. Equations (6) and $|h_r|\le M_j$ imply
\[
                       \|q_r\|_2\le C'_{jk}e^{-\gamma r/2}.          \tag{7}
\]
Indeed the $L^1$ bound for an increment is the sum of two localization errors, and its absolute value is at most $2M_j$. For the extracted versions, (7) passes by uniform convergence and finite-window weak limits.

For any fixed $n\ge2$ expand the pair of first differences into four terms. The conditional covariance part is $O_{jk}(e^{-\gamma n})$ since the three separations are $n,n+1,n+2$. The rest is $(\Theta\partial h)(\tau_n\partial h)$ in expectation. Replacing both $h$ by $h_R$ costs $O_{jk}(e^{-\gamma R})$ by (6), with no growth in period. At this fixed $n,R$ pass to the prescribed limits using the extraction above. Apply (5) to the increments and let $R$ tend to infinity. For $\mu=\min(m,\gamma/2)$,
\[
 \begin{split}
 \limsup_{p}\limsup_N
   \big|\mathbb E[(\Theta\partial L)(\tau_n\partial L)]\big|
 &\le C''_{jk}\left(
 e^{-\gamma n}+
 \sum_{a,b\ge0} e^{-\gamma(a+b)/2}e^{-m(n-a-b-4)_+}\right)\\
 &\le C'''_{jk,m}(1+n)^2 e^{-\mu n}.                              \tag{8}
 \end{split}
\]
Both upper limits are **on the refinements defining $\nu$**. To see the last inequality, group $a+b=l$. There are $l+1$ terms. Up to $n-4$ each costs at most $e^{-\mu(n-4)}$, and beyond that value there is a geometric tail with a linear prefactor. Increasing the constant covers $n<4$. Summation avoids demanding a rate in (2) uniform in growing windows. In particular a very poor approximation to the stress by one fixed window does not leave a constant residual in (8).

## 5. Transfer to one local charge density and then to every phase

Put $W$ at spatial zero and time one, the grade-four token projecting to the full uncentered temporal energy density. Use the lattice and Wick convention in the [source audit](../reviews/coarse-source.md#2-which-observables-start-at-j). Define
\[
 C(t)=C_W(t)-2C_W(t+1)+C_W(t+2).
\]
Here $C_W$ is the unselected continuum reflected pairing. This expression uses distinct spacetime points throughout, including $t=0$. It is the phase average of the positive Laplace transforms for $(1-e^{-H_\chi})v_\chi(W)$, with $H_\chi$ in coordinate units.

Fix a positive integer $t$ and tolerance $\eta>0$. By [bounded grid approximation](../reviews/coarse-information.md#3-retaining-the-actual-coarse-functions-in-the-approximation) choose a common higher fixed $j>k$ and a fitted $L$ so that the analogous regulated pairing $A(t')$ for $\partial\tau_1 L$ agrees with the literal regulated difference to within $\eta$ at $t'=0,t$, eventually in period and then cutoff. Split the tolerance between the four terms. The data for the two endpoints are fixed before any later separation $s$ is sent to infinity. Only the fixed resolution of these placements enters the initial lower threshold on $k$. In particular the unit time grid and the minimum separation two between the negative and positive slots work for every $t$. The fit may be indexed by $N,p$ with the stated common bound at fixed $j$. Use disjoint enlarged read cones **above $j$** to pull each pairing back exactly to the fine Wilson transfer. The two marks below $j$ were handled by (6), with no independence assumption there.

For an integer $s>t$, the positive chord of this fine transfer gives
\[
              0\le A(t)\le A(0)^{1-t/s} A(s)^{t/s}.
\]
At $s$, (8) applies with $n=s+2$. The literal endpoints at $0,t$ have the same limits under every further extraction. Hence
\[
 C(t)\le\eta+(C(0)+\eta)^{1-t/s}
       \big[C'''_{jk,m}(3+s)^2e^{-\mu(s+2)}\big]^{t/s}.             \tag{9}
\]
Let $s\to\infty$ first, keeping $j,\eta,t$ fixed. Only now improve $\eta$. We obtain $C(t)\le C(0)e^{-\mu t}$ for every integer $t>0$. No fine-field error has been multiplied by an exponentially growing factor.

In each character phase the weight multiplier $(1-e^{-E})^2$ is strictly positive for $E>0$. The [phase argument](coarse-line.md#4-passing-to-the-physical-space) uses continuity of bounded continuous energy cutoffs supported strictly inside $(0,\mu)$ and full support of the character measure. Positive spectral weight anywhere in this interval in any phase would violate the last bound for large $t$. The [single stress-channel theorem](stress.md) now gives (3) by locality, translation generation and coverage of the physical space. The separate excited-weight argument in the [bounded-window note](window.md) ensures a finite edge. No assertion about a stochastic evolution generator is involved.

## 6. A test at a single time step

On the same $\nu$, (2) with $m>0$ is equivalent to the following inequality for $q=e^{-m}<1$:
\[
       \nu[(\Theta\partial a)(\tau_1\partial a)]
                 \le q\,\nu[(\Theta\partial a)(\partial a)]         \tag{10}
\]
for every gauge-invariant cylinder polynomial supported at times at least two, with arbitrary finite spatial support. Both sides are real and nonnegative. The right side involves its **reflected** norm. An ordinary variance there would test a different inequality.

Indeed any such $a$ is the translate by $u_r$ of a function on a radius-$r$ box for large $r$. The chord starting at $2u_r$ bounds the next value by $q$ times the initial one, retaining the actual endpoint in place of the large upper bound in (4). Extend the polynomial test by density. Conversely take $a=\tau_{u_r+j} f$ for $j=0,1,\ldots$. This bounds the ratio from every even offset to its successor. Log convexity bounds each intervening adjacent ratio by the next even one. If a term vanishes, the chord with any later finite endpoint gives zero at every subsequent offset. Iteration implies (2).

Thus one need not check a continuum family of couplings, distances or phase centerings in the last dynamical inequality. Its difficulty is uniform coercivity as the polynomial degree and support grow without limit. A single bounded window, an arbitrarily high finite degree cutoff, or even strict inequality separately for every test with positive denominator would not suffice. As a scalar control take a direct sum of one-dimensional positive transfers with ratios $e^{-1/j}$ on their nonstationary spaces. Every finite linear combination has a positive exponential rate, while the supremum in (10) is one. In another direction a completely independent fine massless sector would evade (2) at the retained grid. Equations (6) and the stress implementation exclude precisely that shortcut for this implication.

The propagation of spectral information by Euclidean reflection has classical roots in [Osterwalder and Schrader](https://doi.org/10.1007/BF01645738) and [Lüscher's lattice transfer construction](https://doi.org/10.1007/BF01614090). The extra issue here is the passage **from a noisy intermediate marginal back to physical low energies**. Neither (2) nor (10) follows from short-range conditional information. The untouched task is an infrared inequality for the actual infinite-volume retained law.

## 7. Stronger version using whole words

The [independent projection proof](../reviews/retained-completeness.md#5-the-november-inputs-and-whole-words) and its [separate source audit](../reviews/whole-word-audit.md) supply a second route. **With the quadratic transfer of the published all-order history**, the same test (2) or (10) gives
\[
              \Delta_{\rm phys}\ \ge\
             \frac{1}{\ell_0}\min\{m,3D_k/(8X^2)\}.                 \tag{11}
\]
This version uses cyclicity directly and bypasses the stress commutator argument. It still requires a common $m>0$ in one law. Here is how the stronger input changes the proof.

1. Use a total family of time-ordered point words at fixed nested grid points, with heights in $(1,2)$. This interval suffices by the [point-vector argument](window.md#2-why-the-point-words-see-the-physical-space) and uniqueness of analytic continuation in the successive positive time gaps. Choose $k$ from the vacuum and **one auxiliary** all-order ticket as detailed in [the matching audit](../reviews/whole-word-audit.md#1-matching-the-run-and-the-order-of-choices). The required $\Psi_i$ path evaluates pointwise to the elected density and has its own valid decomposition, coefficient prices and unmarked vacuum. Use that decomposition throughout a comparison. Do not mix individual labels of different presentations. The stop can be fixed before choosing the physical word, its length or grades. The grids needed for its bounded fit are chosen above it.
2. At fixed word and accuracy, choose the common higher $j$ and form the actual product of the fitted bounded readings. Cones above $j$ are disjoint for distinct slots when $j$ is sufficiently large. Expand the scalar terms of the product. Each nonconstant summand is a smooth function times the health indicator of the **union of its active stencils**. The union may be disconnected. A path joining them belongs in a cover cost, never in this indicator. Use one marker for a whole summand, choosing one of its active sites as root, and a second marker for the other word's summand. Retain the mixed coefficient. The order of differentiation in the markers is two even when the number of fields in a word is large.
3. The derivative bill is finite at **each** anchor in the fixed stencil at $j$ by bounded coefficients and the direction bounds on its bounding box. The price of a connected cover inside a word can be absorbed by reducing its initial marker radius. This cost is independent of the translation separating the two words. The [quadratic transfer](../reviews/whole-word-audit.md#3-what-is-transported) allows the radii to shrink at every step down to $k$, keeping connected-cover exponent 100. This gives the marked site estimate at the same $\theta_k$ for all fixed words. Apply signed locality separately to the finitely many terms and add by bilinearity. Constants have zero conditional covariance. Enlarging the observed box by a fixed amount accommodates all roots, parent-rounding offsets and the bounded fit footprint. The single-source comparisons use the same presentation on resampling.
4. With $K$ as in §3 and $\epsilon=X^{-2}$ the native rate in (16)–(17) of signed locality is at least $3/X^2$. Thus (6) holds with $\gamma=3D_k/(4X^2)$, since localization observes four times the native radius parameter. All fixed offsets or integer parts change only the prefactor. Apply §§4–5 to the entire word in $(1,2)$, moving its time origin by one unit when defining $L$. The same three lag differences occur. Equivalently extract all fixed-lag pairing limits for this bounded substitute, apply the [formal endpoint implication](../formal/MassGap/Retained.lean) and then use the analytic phase argument. Below $\min(m,\gamma/2)$ the positive spectral projection kills each word in **every** phase. Totality gives (11).

**Review and limits.** The [integrated review](../reviews/retained-integrated.md) and [source check](../reviews/coarse-source-audit.md) cover the grade-four proof separately. Its analytic requirements are narrower in the transfer of marked products. The [kernel replay](../sources/replay.md#one-retained-grid) covers only the abstract scalar steps. Even (11) gives no estimate on the right side of (10) for Wilson dynamics.

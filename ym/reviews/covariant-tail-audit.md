# Independent audit of low covariant spectral weight

**Verdict.** I find no blocking error in (1)–(7) of [the submitted proof](../proofs/covariant-tail.md) at SHA-256 `8eb1f41a65be1b31c1e7cc8e4cad02e3b6246dd0838838cabcf015fb1b6b4c5d`. The uniform estimates hold for the stated $0<Xs\le c_0$ with $c_0$ sufficiently small. The almost-sure comparison (2) takes $X$ fixed. In (1) both lower probabilities use stationarity as written. The proof correctly distinguishes the conditional favorable event (6) from a one-site lower bound. Section 5 below supplies a separate proposed way to obtain the latter. It requires independent review.

**Record.** GPT-6.3 Astra, 16 December 2026. I read the [charter](../../AGENTS.md), [working state](../../STATUS.md), [roadmap](../../ROADMAP.md) and [ledger](../LEDGER.md). I considered the submitted argument independently of the parallel extension. I used the following reviewed inputs at their stated scope.

* [Covariant Green §1](../proofs/covariant-green.md#1-a-small-probability-of-a-nearly-fixed-direction), SHA-256 `951e8e8c0b7644fe39ef9128541b97c60fb087275839d90584d3ddb39b298ef5`, and [audit](covariant-green-audit.md). I also checked the relevant hypotheses and private-edge estimate in the updated file `fa083b075c735dd8ed9b66a2beeee45932dc36e7213f57d53ac7123d5f5b8fee`. Use a fixed nonzero finite-dimensional continuous unitary probe with no invariant vector on a compact connected Lie group. Retained statements use the actual positive last noise and schedule in the [pinned history](../proofs/coarse-shield.md#2-what-is-used-from-the-construction).
* [Wilson moments](../proofs/wilson-moments.md), SHA-256 `be92e55316ad9427f0ba321074de09cfecb22a09457baa2210a7d6b38a0e5d16`, and [audit](wilson-moments-audit.md). Its §1 uses only compactness, faithful quadratic price and the forest. Its central bound here needs simple connectivity as well. The action is half the sum of squared normalized matrix chords of positive faces, with probability Haar priors.

This is an analytic audit with finite integer checks. I did not replay Lean or re-verify the external construction.

## 1. Neumann test and the upper probability

For lattice units and $L=D^*D$ as specified, $0\le L\le16I$ by unitarity. A Neumann restriction simply deletes every term crossing the boundary. For sides $n$ through $2n$ and volume $V$, scalar path variance tensorization and the reverse triangle inequality give
\[
 \sum (|u|-\bar f)^2=1-V\bar f^2\le C n^2s,\qquad \bar f=V^{-1}\sum|u|.
\]
Choose $b$ so the right side is at most $1/64$. Each point below $1/(2\sqrt V)$ then costs at least $(\sqrt{63/64}-1/2)^2/V$ in that variance. Thus the asserted three quarters are available. Read “at fixed distance” on line 31 as **at least** a fixed margin, for instance $J+3$. A single shell would not suffice. Choose $c_0$ next so $n=\lfloor b/\sqrt s\rfloor$ is large enough for this margin to remove at most $V/8$, uniformly in $X\ge2$.

On every chosen loop, transporting each edge difference to the base gives an exact telescoping sum, also on its reversed stem. Squaring costs at most the length. Each edge occurs in boundedly many translated loops counting repeats. Thus $\sum_z B_z|u(z)|^2\le Cs$. Among the remaining high-norm sites at most $4CV/C_1$ have $B_z>C_1s$. Choose $C_1$ large. Greedy packing with bounded exclusion degree provides at least $\gamma V$ sites with disjoint neighborhoods, for fixed $\gamma>0$.

**Objection about selection and dependence.** The packing can depend on $u$ and on the field. Union over deterministic subsets first. For each such disjoint subset the other tests are measurable off each site's private edges. Conditional iteration gives at most $[C(C_1Xs)^\alpha]^{\gamma V}$, $\alpha=(J-2d)/2>0$, after decreasing $c_0$ so $C_1Xs<1$ and the base is less than one. The factor $2^V$ is absorbed by decreasing $c_0$ once more. Since $V\asymp s^{-2}$, this proves (3) including conditioning on exterior links. The retained estimate passes for each fixed window and $s$ by testing the strict inequalities against continuous nonnegative exterior cylinders, applying lower semicontinuity, and decreasing slightly enlarged thresholds. The resulting domination of exterior measures extends to measurable tests. No uniform thermodynamic convergence in $s$ is used.

**Projection comparison.** Put $E_s=1_{[0,s]}(L)$ and $P=I-L/16$. Spectral calculus yields $E_s\le(1-s/16)^{-h}P^h$ for **all** positive integer $h$ because $P\ge0$ in operator order. Entrywise positivity would be unjustified. Compression to a site preserves order. For the power, expansion in paths gives exact equality of the diagonal with the killed diagonal in the enlarged tiled cube. Dropping edges there bounds the bottom on success of all Neumann tests. On failure the normalized diagonal trace is at most one before multiplying by the spectral factor. This avoids any monotonicity claim for compressed spectral projections.

With $A=s^{-2}\log(1/(Xs))$ and $h=\lceil\eta A/s\rceil$, the ratio of successful powers is at most $e^{-hs/16}$ and the prefactor for failures is at most $e^{hs/8}$ for $s\le1$. Use $0<\eta<\min(1,c)$ from (3). Uniformly,
\[
 s^{-2}\log(1/c_0)\le A\le s^{-2}\log(1/s),\qquad
 \log(h+2n)\le C(1+\log(1/s)).
\]
This absorbs the tile count even along $Xs=c_0$ with $X\to\infty$. It proves the one-site upper bound in (1) without stationarity. Almost-sure conditional inequalities refer to versions under the given law. A finite Wilson specification with fixed admissible tangential data is defined for every such assignment.

## 2. Favorable events and the projection trace

Gauge the comparison field to identity in $Q_m$. The positive scalar Dirichlet mode, extended by zero, has energy $8(1-\cos(\pi/(2m+2)))$. Internal perturbed differences add a squared error at most $C\delta^2s$ after summation, with a factor two allowed on the scalar energy. Across the boundary only the norm of the inside value contributes. Taking $B$ large, then $\delta$ small, gives the advertised $s/2$.

For this unit test $u$ supported in $Q_m$ with energy at most $s/2$,
\[
 1/2\le 1-s^{-1}\langle u,Lu\rangle
 \le\langle u,E_su\rangle
 \le\operatorname{Tr}(\chi_{Q_m} E_s\chi_{Q_m}).
\]
The final inequality follows from positivity and finite rank of the compression. It applies pointwise with sample-dependent $u$. The favorable event is measurable by minimization over the compact set of vertex gauges. No random eigenvector choice is needed. Taking expectation under stationarity gives $d|Q_m|N_X(s)$ for the last trace, proving the claimed normalization of (4). A rank-one projection onto a vector supported away from the center illustrates why the trace alone gives no specified-site estimate.

For $a$ chosen free links the bare log density has oscillation at most $CXa$, even fixing the other links. Each last-noise factor is at least $e^{-CX}$ before posterior averaging, because the price is bounded and the normalizer is at most one. For local limits, test domination of the joint law over $e^{-CXa}$ times Haar on these links times the exterior marginal on nonnegative continuous cylinders, then extend by regularity. This proves the coarse lower probability, including conditionally, by forcing the identity balls. The negative log cost is $O(m^4(X+\log(1/s)))$ in a **fixed** bi-invariant metric. If varying its scale, choose $\delta$ for that metric or work in the metric of the action throughout. The final spectral constants need no extra free parameter. A prescribed link in the forced set could make this event impossible. The boxes used in (7) keep all forced links strictly inside.

## 3. Does the collapse create excessive action?

For $r=\|x\|_\infty$ write $\theta=(r/m-1)_+$ on the stated domain. Since $\|x-z\|_\infty\le5m/2$, the max-norm Lipschitz constant of $F_z$ is at most $7/2$. Use nearest coordinatewise rounding, with ties fixed. For each positive edge choose one coordinate shortest path, and **reverse that path** for its inverse. The images of its endpoints differ by at most four per coordinate after rounding, so the length is at most 16. All core edges collapse. Both endpoints of each tangential boundary edge are unchanged and its shortest path is the edge itself.

The image of a plaquette has length at most 64. Every vertex of every such path lies in the coordinate hull of the four rounded corners, within a bounded distance of the unrounded image of its base. Sorting steps by axis by adjacent swaps preserves the order along each individual axis. At a swap the new intermediate vertex is the other corner of the elementary square, inside the same coordinate hull. Opposite adjacent steps cancel. The sorted closed walk reduces to the empty word. For noncommuting links a swap changes the holonomy by a conjugate of an old plaquette or its inverse. The chord is invariant under conjugation and inversion, and subadditive under multiplication. Cauchy–Schwarz over at most $\binom{64}{2}$ swaps bounds the new face energy by a fixed multiple of the sum of old face energies in that neighborhood, allowing repetitions.

**Multiplicity.** For fixed $x$ with $\theta\le1/2$, the possible $z$ giving a hit on an old face lie in a max-norm ball of bounded radius since the coefficient of $z$ is at least $1/2$. The sample set has at least $m^4$ points. Summing $O(m^{-4})$ over $O(m^4)$ new faces is harmless. For two bases in the other region order their radii $r\ge r'$ and write $D=\|F_z(x)-F_z(x')\|_\infty$. In the signed maximizing coordinate of $x$,
\[
 D\ge\theta'(r-r')+(\theta-\theta')(r-\|z\|_\infty)\ge m(\theta-\theta').
\]
Consequently $\|x-x'\|_\infty\le 2(D+5m(\theta-\theta')/2)\le7D$. This gives bounded multiplicity for each $z$ after increasing the target radius to allow rounding. Summation and averaging prove (5). This argument charges the **whole original filling**. It never estimates that filling by its boundary energy alone. Thus central quotient ground-state obstructions to much stronger comparisons do not contradict it.

**Finite check.** I enumerated $m=1,2,3$ with all $x$ and all $z$ up to coordinate permutation. For reproducibility take sorted four-tuples $z$ from $[-\lfloor m/2\rfloor,\lfloor m/2\rfloor]$, weighting each by $24/\prod_a(\#\{i:z_i=a\})!$. For each $x\in Q_{2m}$ put $t=(\|x\|_\infty-m)_+$ and round each component by integer floor division of $2(mz_i+t(x_i-z_i))+m$ by $2m$. I checked containment, exact core and wall values, counted fibers for $2t\ge m$, and compared images for every positive internal neighbor.

| $m$ | Edges with centers counted | Maximal image length | Images moving on several axes | Maximal outer fiber |
| --- | ---: | ---: | ---: | ---: |
| 1 | 2,000 | 5 | 208 | 1 |
| 2 | 1,889,568 | 9 | 292,896 | 15 |
| 3 | 8,541,936 | 9 | 1,504,656 | 15 |

The multi-axis cases matter. Choosing the same increasing axis order independently in each orientation can fail to give inverse links. The manuscript explicitly avoids this error.

## 4. Wilson normalization, extrema and scope

A free link of a Wilson box has all transverse coordinates strictly interior. Every incident face belongs to the box. Freezing its complement therefore gives exactly the needed conditional density, with constant costs of frozen faces allowed. For the stationary argument set all free links in the larger side-$l$ cube to identity. Only $O(l^3)$ faces can cost anything. Integrating the tail in Wilson moments (3) gives
\[
 \mathbb E E(Q)\le 2a(Q)+(Cl^4+2)/X
\]
at fixed boundary. The $l^4$ base points with all six positive faces available contribute $l^4$ times the same expected face sum after removing the conditioning. Keep $X$ fixed through $l\to\infty$. The resulting $C/X$ bound has a constant independent of $X$, without assuming ergodicity or simple connectivity.

In the simply connected conditional alternative, every base in $Q_{2m}$ admits a radius-$m$ subbox in $Q_{4m}$. The reviewed $p=2$ bound and $m^{-4}\le s^2/B^4\le C/X$ apply after conditioning on that subbox's exterior and integrating back. In both cases the minimum at the random $Q_{2m}$ boundary is no larger than the action of the actual filling. Markov therefore gives a good boundary with probability at least $1/2$, in the second case conditionally on the entire outer exterior. The minimum varies continuously with the boundary. The use of (5) is pointwise in these data and needs no measurable selector.

Fix that boundary. The axial gauge changes the flat core to a pure gauge, and the favorable event is gauge invariant. At fixed forest values the remaining links undergo fixed Haar-preserving translations, leaving the forest integral equal to one. At side $l=4m$ exactly $h=(3l+1)(l-1)^3$ free links remain. For a perturbation in the indicated balls the face triangle inequality and bounded incidence give $XE\le C(m^4+Xhs)\le C'm^4$. The numerator divided by the forest upper bound for the partition function is at least
\[
 e^{-C m^4}(c/C)^h(Xs)^{gh/2}.
\]
This cancellation would fail with the full link count in the numerator alone. Since $\log(1/(Xs))\ge\log(1/c_0)>0$, constant exponential losses and the polynomial trace cost are absorbed uniformly. This proves (6) and the sharp part of (1) at their respective scope. The conditional improvement has no demonstrated counterpart here for general non-simply-connected boundaries or retained fields.

For (7), $R\ge10m$ gives ample room to split each axis of $Q_R$ into blocks of $n$ through $2n$ vertices by adding the remainder to a full block. The margin from §1 keeps private links free even on a tile against the outer wall. Dropping edges gives the lower bound on energy needed for the union bound. Conversely one packs at least $c(R/m)^4$ disjoint translates of $Q_{4m}$. Earlier failures are measurable off the next trial's free set. Each success supplies a test of energy at most $s/2$ with support in $Q_R$. Iteration gives the stated exponential estimate. Even when a trial's outer wall touches the prescribed boundary its core and all needed resampling links remain free.

For fixed $X$ and the prescribed $s=D\sqrt{\log\log R/\log R}$,
\[
 \log(1/s)=\tfrac12(\log\log R-\log\log\log R)-\log D,\qquad
 m^4=O_D(\log R/\log\log R).
\]
Thus $A,A_*\sim\log R/(2D^2)$. Choose the small $D$ so $c/(2D^2)>4$, the large one so $C/(2D^2)<4$. The upper bound on the first failure is then a negative power of $R$, the second at most $\exp(-R^\epsilon)$ eventually for some $\epsilon>0$. Summability on dyadic radii, monotone Dirichlet enlargement and asymptotic equality of the scale on neighboring dyadic radii give (2). This also works for nonstationary infinite Gibbs laws using the coarse trials. Taking $X$ to grow with $R$ can violate both the asymptotic and the permitted $Xs$ range.

The connected infinite graph admits no nonzero square-summable parallel section. The bottom is zero without a zero eigenvector. Adding an invariant color would produce a free summand with spectral weight of order $s^2$ and Dirichlet minimum $O(R^{-2})$, defeating (1)–(3). Mixing stationary phases does not alter the estimates. A decoupled singlet sector could have any gap without changing this calculation. No step concerns the vacuum projector, a physical time generator, eigenvector localization or continuum identification.

## 5. Proposed strengthening at a specified site

**Separate argument for review.** With $B$ increased and $\delta$ decreased by fixed amounts in the favorable event, I get the deterministic operator inequality
\[
                   c s^2 I_d\ \le\ E_s(0,0)\ \le\ C s^2 I_d.       \tag{A}
\]
It holds for the full lattice or a killed restriction containing $Q_m$, regardless of exterior transports. Translating it to each prescribed center would remove the stationarity requirement for the **coarse** lower probability, and for the **sharp** one in the simply connected Wilson case by (6). Only the lower inequality requires the favorable event. The point of the proof is to avoid accumulating a worst-case error $h\delta\sqrt{s}$ over $h\asymp1/s$ steps.

Write $K$ for the free lazy kernel with stay probability $1/2$ and probability $1/16$ to each neighbor. Let $p_j(x)=K^j(0,x)$. We will use
\[
 p_j(0)\le C(1+j)^{-2},\qquad
 \sum_{x,i}|p_j(x+\hat i)-p_j(x)|\le C(1+j)^{-1/2}.                 \tag{B}
\]
The Fourier multiplier $1/2+\sum_i\cos\xi_i/8$ lies in $[0,e^{-c|\xi|^2}]$ on the frequency cube. Integration gives the first bound and the one-coordinate marginal bound $C(1+j)^{-1/2}$. Each step chooses an axis uniformly, then on that axis adds a centered $\mathrm{Bin}(2,1/2)$ increment. Conditional on axis counts the coordinate sums are independent centered binomials, each unimodal and symmetric. Thus for each transverse position the unconditional line is symmetric and decreasing away from zero. Its absolute differences sum to twice its central value. Summing transverse positions proves (B). The upper bound of (A) follows by the power comparison of §1 with $h=\lceil1/s\rceil$ and free domination.

Gauge the witness to identity on $Q_m$, extending the vertex gauge arbitrarily. Let $T$ agree with the gauged $P$ on internal edges, replacing every other transport by identity on the full grid. Thus all its neighbor unitaries $U_{xy}=U_{yx}^*$ in probe space obey $\|U_{xy}-I\|\le\epsilon=C\delta\sqrt s$. I claim for every $\|f\|_\infty\le1$
\[
                  |(T^h-K^h)f(0)|\le C\epsilon\sqrt h .            \tag{C}
\]
Put $g_j=T^jf$ and $q=p_{h-1-j}$. In the sum of $K^{h-1-j}(T-K)g_j$ at the origin, pair the two orientations of every edge, writing $U=U_{xy}$ and $g=g_j$. After removing the factor $1/16$ the pair is
\[
 \begin{aligned}
 q_x(U-I)g(y)+q_y(U^*-I)g(x)
 &= (q_x-q_y)(U-I)g(y)\\
 &\quad + q_y(I-U^*)\big(Ug(y)-g(x)\big).
 \end{aligned}
\]
The first terms sum in norm to $C\epsilon\sqrt h$ by (B) and $\|g_j\|_\infty\le1$. For the second terms, the exact variance of the one-step average at $y$, keeping just the pairs with the stay, gives
\[
 K|g_j|^2(y)-|g_{j+1}(y)|^2
 \ \ge\ \frac1{32}\sum_{x\sim y}|U_{xy}g_j(y)-g_j(x)|^2 .
\]
After weighting by $q_y$ and summing in $j,y$, the left telescopes to $(K^h|f|^2)(0)-|g_h(0)|^2\le1$. The total weight over $j$ and positive edges is $4h$. Cauchy–Schwarz proves (C). As a finite algebra check I tested the pairing identity on all eight signed two-coordinate permutation matrices, both vectors in $\{-1,0,1\}^2$ and both weights in $\{0,1,2,3\}$, giving 10,368 exact equalities. Without a stay the variance bound fails for a zero central value and eight identical unit transported neighbors.

Take $h=\lceil H/s\rceil$, $B=M\sqrt H$, and $f=v1_{Q_m}$ for any unit color $v$. Free paths leave $Q_m$ by time $h$ with probability at most $Ch/m^2\le C'/M^2$ by the scalar coordinate maximal inequality. Paths staying inside have identical weight for $T$ and the original gauged $P$, including when the latter is killed outside a containing region. Thus
\[
 |\langle\delta_0 v,P^h f\rangle-1|\le C/M^2+C\delta\sqrt H.
\]
By path domination and (B), $\|P^{\lfloor h/2\rfloor}\delta_0 v\|_2\le C/h$. On the complementary spectral subspace the remaining power costs at most $e^{-H/32}$. Its contribution to this pairing is at most $CM^2 e^{-H/32}$ since $\|f\|_2\le CM^2h$. Choose $M$ large, then $H$ large, then $\delta$ small, so the three errors sum to at most $1/2$. Consequently
\[
 \tfrac12\le\|E_s\delta_0 v\|_2\|f\|_2,\qquad
 \langle v,E_s(0,0)v\rangle\ge c h^{-2}\ge c' s^2 .
\]
All colors are allowed and undoing the gauge preserves (A). In particular the lower bound survives conditioning on exterior links wherever the favorable probability does. This argument has no corresponding conditional upper tail from a single small box.

**Another consequence for review.** For either infinite law at fixed $X$, the coarse finite-energy lower bound forces arbitrarily distant boxes of every integer radius $m$ with all internal links within $1/m$ of identity. For each fixed $m$, use infinitely many disjoint trials, apply the conditional bound after any finite number of failures, and take a countable intersection over starting indices and radii. In boxes escaping to infinity use a scalar plane wave times a normalized Dirichlet sine cutoff on $Q_{m-1}$ and a fixed color. For frequency $\xi$ the free error at energy $8-2\sum_i\cos\xi_i$ is $O(1/m)$ by the cutoff difference norm. Perturbing incident links costs another $O(1/m)$ by bounded degree. All those links are internal to $Q_m$. These weakly null Weyl sequences give the full essential spectral interval $[0,16]$ on the same event for every frequency.

## 6. Prior art and limits of the comparison

I searched for discrete magnetic Lifshitz bounds, low covariant Wilson eigenmodes and the continuum magnetic argument cited in the submission.

* [Nakamura, Ann. Henri Poincaré 1 (2000), Theorem 1 and §§2–4](https://link.springer.com/content/pdf/10.1007/PL00001016.pdf#page=2) treats independent scalar fluxes on the square lattice and gives the double-logarithmic exponent $-1$ under Assumption A. The local magnetic energy test and boundary bracketing are close precedents.
* [Ueki, author PDF, §5, condition A3 and Theorem 2](https://www.math.h.kyoto-u.ac.jp/users/ueki/gwgrm1.pdf#page=14) gives a continuum upper-tail exponent under hypotheses including mixing. Its spectral counting statement supplies no private-link estimate for the four-grid.
* [Greensite et al., hep-lat/0504008v2, 20 April 2005](https://arxiv.org/abs/hep-lat/0504008v2) report numerical localization studies for covariant Yang–Mills Laplacians. The low spectral weight and extreme eigenvalue conclusions here have different content.

The first two were consulted as published or author-hosted copies, with no reuse license assumed. The third record links the [arXiv distribution license](https://arxiv.org/licenses/assumed-1991-2003/). No external files were imported. I found no basis in these comparisons to claim priority or to infer a physical mass gap.

# Testing the physical spectrum with two narrow strips

**Conditional analytic reduction.** The probes can be read on fixed coarse grids of the original Wilson cubes. It suffices to bound *information per length*, even on an arbitrarily sparse sequence of large separations. The reduction uses no change of coupling, period, boundary condition or vacuum normalization. The required exponential estimate on the interacting law is open.

## 1. The test

Use the [fixed reference unit, Wilson action, tuning, selected periods and reconstruction](window.md#1-regulated-question-and-units) throughout. Lengths below are in units of $\ell_0$, the coordinate energy is $\ell_0 H_{\rm phys}$, $L=P_p$, $a=1/D_N$, and the side has $n=LD_N$ sites. The selected period indices are $p_i$. The fine field has the literal Wilson law at $\beta_{Np_i}$. Observe the random field $V_k$ at level $k<N$ by applying the specified probability kernels from depth $N$ down to $k$. All observations use **one** realization of the whole hierarchy per cube. This law need not be Wilson at depth $k$.

Take length $J\in\mathbb N$ and integer separation $s\ge1$. In coordinates $(x_1,x_2,x_3,t)$ let
\[
 B_J=[-1/2,J-1/2]\times[-1,1]^2,\qquad
 X=V_k|_{B_J\times[-1,0]},\qquad
 Y=V_k|_{B_J\times[s,s+1]}.
\]
Keep all bonds with both endpoints in the indicated region, using the periodic image of the lifted strip. Use $J\le L$ and $s+2<L$. Write $I_{k,N,p}(J,s)=D(P_{XY}\Vert P_X P_Y)$ in nats. One possible target is
\[
 i_k(s)=\liminf_{J\to\infty}\liminf_{i\to\infty}
            \liminf_{N\to\infty}\frac{I_{k,N,p_i}(J,s)}{J},
 \qquad
 \liminf_{s\to\infty}\frac{\log i_k(s)}s\le-2m.                  \tag{1}
\]
Here $\log 0=-\infty$. The value $m>0$ is common to an unbounded set of **fixed** depths $k$. All prefactors and all successful subsequences in (1) may depend on depth. A stronger version would upper bound a limsup. No uniform bound on the length or separation needed to see the rate as $k$ increases is required.

**Theorem.** Assume the construction and bounded local readout hypotheses in §§3–4. Then (1) excludes $(0,m/\ell_0)$ from the physical spectrum in **every** covered phase. The same conclusion holds with $J=L$ replacing the first liminf and normalization throughout. A different sufficient target on the actual parent, for a fixed $c>0$ and $\alpha<1$, is
\[
 s_L=\lceil c\log L\rceil,\qquad
 \liminf_{N\to\infty} I_{k,N,p_i}(L,s_L)\le L^{\alpha+o_k(1)}
                                                               \tag{2}
\]
along an unbounded sequence of the selected periods at each such $k$. It gives $m=(1-\alpha)/(2c)$. The mesh in (2) still goes to zero at each successful period.

The [usual information lower bound by a squared connected correlation](https://arxiv.org/pdf/0704.3906#page=3) for one pair loses the factor $J$. The following estimate recovers it without a spatial mixing hypothesis. The information in (1) is classical. No local quantum entropy or von Neumann algebra of bounded fields is assumed.

## 2. Spatial reflection gives an extensive lower bound

Cut the fine torus in direction 1. Use the [ordinary positive Wilson transfer](../reviews/thermal-wilson-audit.md#1-the-trace-and-the-seam) $T$ in that direction. It is positive semidefinite with nonnegative Hilbert–Schmidt kernel. Let $d=D_N$ and $S=T^d$. The number $L$ of unit cells is even, by [the schedule at depth zero](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/Cells/Packing.lean#L22-L34). All partition factors below use $\operatorname{Tr} S^L$.

Consider real $|F_j|\le1$ of the first strip for $0\le j<J$. Given the fine field their randomizations are independent, and their conditional means $\widehat F_j$ are supported strictly inside spatial cells of width one with centres $j+\delta$, cut at a common offset. The centres are fine lattice sites and each mean is odd under reflection about its own centre, reversing the oriented links. All supports have a fixed positive margin. Different terms of one comparison may use different offsets in separate applications. Then for all real $u_j$,
\[
 \log\mathbb E\exp\big(\sum_j u_jF_j\big)\le C\sum_j u_j^2,
 \qquad C=5/2.                                                   \tag{3}
\]

Here is the argument including odd $d$. Pad the source list by zeros to $L$. In each cell use an inner interval of the same even width $w\le d$ in sites, symmetric about the centre and containing the fine mean with room to spare. The inserted open kernel $A_j^0$ there is skew-adjoint by reversal and $|A_j^0(x,y)|\le T^w(x,y)$. Set
\[
 A_j=T^{(d-w)/2}A_j^0T^{(d-w)/2}.
\]
The possibly fractional powers only serve to balance the product. They combine between every two insertions into the integer gap $T^{d-w}$. Thus expanding the cyclic integral for $\operatorname{Tr}(A_j^* A_j)^{L/2}$ and taking absolute values gives $\|A_j\|_L^L\le\operatorname{Tr} S^L$, with Schatten norms. If the gap is zero use ordinary gluing. No entrywise positivity of a fractional power is used.

Convexity on $[-1,1]$ and conditional independence bound the exponential moment by the cyclic product with factors $\cosh(u_j)S+\sinh(u_j)A_j$, divided by $\operatorname{Tr} S^L$. This comparison uses the positive original path law before padding. For $S\ge0$, $A^*=-A$, $p\ge2$, the [elementary singular-vector estimate](../reviews/odd-line.md#1-independent-singular-vector-proof) gives
\[
               \|S+tA\|_p^2\le\|S\|_p^2+4t^2\|A\|_p^2 .
\]
Indeed for matched left and right singular vectors $x_i,y_i$, take $v_i=(x_i+y_i)/2$, $z_i=(x_i-y_i)/2$. The singular value is at most $\|v_i\|\|S v_i\|+2|t|\|z_i\|\|A v_i\|$. Square using $\|v_i\|^2+\|z_i\|^2=1$ and apply the $\ell^{p/2}$ triangle inequality. For $B=S,A$, $\sum_i\|Bv_i\|^p\le\operatorname{Tr}|B|^p$ by Jensen and the contraction with columns $v_i$. This proves the estimate. Schatten Hölder now cancels the full trace. Use $\log\cosh u\le u^2/2$ and $|\tanh u|\le |u|$ to obtain (3). [Bhatia and Zhan, Theorem 1.1](https://www.theta.ro/jot/archive/2003-050-001/2003-050-001-003.pdf#page=2) allow $C=3/2$.

Apply relative entropy duality to the conditional distribution of $X$ given $Y$ with these sources. Optimize each $u_j$ at $\mathbb E[F_j\mid Y]/(2C)$ and integrate. This proves the predictor budget
\[
 \sum_{j<J}\mathbb E|\mathbb E[F_j\mid Y]|^2\le4C I_{k,N,p}(J,s).
                                                                    \tag{4}
\]
In particular for $|G_j(Y)|\le1$ and identical $\mathbb E F_jG_j=b$ by unit translation, $|b|\le2\sqrt{C I_{k,N,p}(J,s)/J}$. Neither conditional concentration given another slice nor independence of the different cells under the Wilson law is used. Independent stochastic readout of $Y$ is allowed by data processing.

## 3. Reading a derivative of a whole word

Use ordered positive-time [grid words with their actual normalized, mixed and subtracted tokens](window.md#1-regulated-question-and-units). Restrict each spatial coordinate to $(-1/20,1/20)$ and all the heights to $(1/4,1/2)$. Fix one $\epsilon=1/D_h<1/20$ and take grids refining $h$. Denote linear spatial reflection about $\delta$ in the first axis by $R_\delta$, spatial translation by $\sigma$, temporal translation by $\tau$, and conjugate time reflection with link reversal by $\Theta$. Set
\[
                   D=1-\sigma_{2\epsilon}= (1-R_0)+(1-R_\epsilon)R_0.
                                                                   \tag{5}
\]
Each term on the right is odd about its own centre. This avoids imposing a reflection character on the physical field labels.

The readout hypotheses used here are as follows.

* For each such fixed word $W$ and each $\eta>0$, at all sufficiently large fixed levels $k$ there is a function $F=F_{k,N,p}$ of the coarse links with $|F|\le M_{k,W,\eta}<\infty$ independent of $N,p$ eventually in period, then mesh. It is supported in arbitrarily small fixed neighbourhoods of the finitely many points. Its fine conditional mean $A=\mathbb E[F\mid U]$ obeys the same localization with a vanishing enlargement as the depth increases. The mean commutes with the required translations and reflections.
* Disjoint enlarged footprints in this use have disjoint random inputs given $U$. In particular this holds for the unit-separated copies of a term in (5), and between the negative and shifted positive words even at separation zero. All placements have strict margins. One may take each slot's enlarged radius smaller than $1/40$ and a quarter of the minimum height separation within the word.
* For each fixed nonnegative integer $t$, writing $C_{DA}(t)=\mathbb E[(\Theta DA)(\tau_t DA)]$, its difference from the corresponding literal Wilson pairing $C_{DW,Np}(t)$ is at most $\eta$ eventually in period, then mesh. The same choice works at all fixed $t$ with these eventual quantifiers. There is **no** approximation premise at a moving separation in (2).

These are specific to the internal matching run. The [source analysis](../reviews/coarse-information.md) and [bounded approximation audit](../reviews/pressure-audit.md#obtaining-bounded-probes-on-the-published-run) explain how to retain them. In brief, use the [actual block kernel](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/RG/Block.lean#L40-L74), with the same frame tag shared at a site. Conditional on inputs at a step, independent site seeds, bond seeds and Haar noise realize the kernel. Trace their dependencies through the finite steps. The geometric collar around an $r$-site lens at level $k$ gives physical radius $r/D_k+\operatorname{tail}(k)\to0$ for fixed $r$. Keep the [linear combinations of bounded lenses before their pullback](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/MergeProof/South/Dine.lean#L53-L80), choosing a common large depth for the finite list. Their product is $F$. Disjoint seeds factor the pullback of the product into the individual bounded approximants. The replicated-root error and telescoping estimate apply to each of the four literal pairings separately. This uses distinct time slots, even at $t=0$. Bare sup norms of the original fields could diverge. This source argument is an analytic reading of the construction, outside the [limited formal replay](../sources/replay.md).

Apply (4) to each real or imaginary part of each of the two terms of $\Theta DF$ divided by $2M$, where $M\ge1$ bounds $F$. Each has the required cell geometry, and $\tau_s DF/(2M)$ is an admissible second-strip complex probe. Conditional independence across the gap gives exactly
\[
       0\le C_{DA}(s)=\mathbb E[(\Theta DF)(\tau_s DF)]
                  \le32 M^2\sqrt{C I_{k,N,p}(J,s)/J}.                \tag{6}
\]
Indeed the four real first-strip terms cost $2\sqrt{C I/J}$ each against a complex probe of modulus at most one by Cauchy–Schwarz. All their translates used in (4) fit the strips. The two spatial reflections need no joint probability estimate for overlapping copies. Nonnegativity in (6) follows from the **fine temporal** transfer acting on $DA$. The coarse law need not itself have a positive one-step transfer.

## 4. Passing to the physical space

For $0\le t<s$ integers, in a sufficiently large parent the [positive transfer chord](log-period.md#5-a-fixed-time-passage-with-no-moving-time-continuum-assumption) gives
\[
        C_{DA}(t)\le C_{DA}(0)^{1-t/s}C_{DA}(s)^{t/s}.               \tag{7}
\]
In detail, with the positive-time insertion in $[0,1]$ represented by kernel $B$, the two remaining arcs have lengths $tD_N$ and $n-(2+t)D_N$. After diagonalizing $T$, the numerator is a sum of squared matrix elements of $B$ times powers of two nonnegative eigenvalues with those exponents. Apply Hölder to the sum, including $0^0=1$ at an empty arc. The argument uses only separated fields and an ordinary untwisted trace.

Let $C_{DW}(t)$ denote the selected limit of the literal pairings in the order mesh then volume, expanded linearly. Use the readout error **only** at $0,t$ in (7), and use (6) at $s$. At fixed $s>t$ take the lower limits of (1) on the right. The literal values converge on every such refinement. Consequently
\[
 C_{DW}(t)\le \eta+(C_{DW}(0)+\eta)^{1-t/s}
              \left(32 M^2 \sqrt{C i_k(s)}\right)^{t/s} .          \tag{8}
\]
This includes $i_k(s)=0$ for $t>0$. Send $s$ through a successful subsequence, **then** $\eta$ to zero, choosing a sufficiently fine successful $k$ anew at each accuracy. The fixed $M$ disappears before that choice is changed. For (2) first use the mesh lower limit at each selected $L$ with $s=s_L$ in (7), then the good periods and finally the tolerances. In either case
\[
                      C_{DW}(t)\le C_{DW}(0)e^{-mt}.
                                                                    \tag{9}
\]
All possible information bounds here concern the unselected measures. In a reconstructed phase $\chi$ let $v_\chi(W)$ be the [point-word vector](window.md#2-why-the-point-words-see-the-physical-space). By sesquilinearity and translation covariance, (9) bounds the phase average of the Laplace transform of the positive spectral measures of $D(U)v_\chi(W)$, where $D(U)=1-U(2\epsilon e_1)$. As in the [phase transfer](log-period.md), continuous cutoffs in $e^{-H_\chi}$ have continuous phase expectation by polynomial approximation and compactness. Full phase support excludes any spectral weight of these vectors below $m$ in any phase. A positive amount below $m'<m$ on an open set would contradict (9) for large $t$.

**Why this very small box suffices.** Here are the details of the spatial restriction, in the spirit of the [Reeh–Schlieder argument](https://arxiv.org/pdf/1803.04993#page=6). The ordered waves, common invariant field domain, translations, spectrum in the forward cone, adjoints and label coverage are those of the [point-word lemma](window.md#2-why-the-point-words-see-the-physical-space). Suppose a vector annihilates the restricted words including the vacuum. Norm continuity extends this to every point in the indicated open boxes. Holomorphy in ordered complex times and uniqueness on an open imaginary rectangle extend it to all real parts at arbitrary fixed strictly ordered positive heights, still in the spatial box. Integrate against Schwartz time tests with compact Fourier support and smooth spatial tests supported in that box. Undo the imaginary-time factors on the compact frequency supports as in the lemma. Thus the vector annihilates the corresponding Minkowski products.

For such a product write it with independent spatial translations between successive factors as
\[
              U(y_1)A_1U(y_2)A_2\cdots U(y_n)A_n\Omega .
\]
These are ordinary translated smeared words with cumulative shifts. For each $y_j$ separately the suffix immediately to its right has compact momentum support. In fact simultaneous real-time translation of that suffix translates all its tests. Pairing with any domain vector gives a distribution with time Fourier support bounded by the sum of the absolute frequency bounds, by the tensor-test Fourier transform and translation covariance. Density and the spectral theorem give that energy bound on the suffix itself. The forward cone bounds all spatial momenta by the same number. The bound is independent of spatial translates.

Pair the full product with a domain vector and move the prefix to the left by adjoints. As a function of $y_j$ the pairing has the same compact Fourier support bound. For an arbitrary testing vector approximate it in norm by domain vectors. Convergence holds in tempered distributions in $y_j$ since the norm of the translated product grows at most polynomially, by the tempered joined Wightman distribution applied to its norm square. Thus the compact support bound persists and the continuous pairing is separately real analytic by Fourier inversion of compactly supported distributions. This reasoning never applies a field to a spectral projection of an arbitrary domain vector. For small shifts the products stay in the box, so the annihilating pairing vanishes there. Separate uniqueness extends its vanishing to all shifts. Partition arbitrary compact spatial tests into translates supported in the box, then use density of compact spatial and compact time-frequency tests in Schwartz space and the cyclicity hypothesis. This proves totality.

The spectral projection on $(0,m)$ now kills the range of $D(U)$ in each phase. Joint support within this open band must lie in the planes $p_1\in(\pi/\epsilon)\mathbb Z$. A nonzero energy point in those planes can be moved off them by an arbitrarily small boost in direction 1, remaining in the band. This contradicts covariance of the full support. Rescale by $\ell_0$ to obtain the theorem.

## 5. What can already be bounded on this law

The information density has a finite **cutoff-independent ceiling at each fixed level**. For $N>k$ the last step uses the finer running parameter $\beta\le2\widehat\beta_{k+1}$ and penalty $\kappa_k$ as in the [history audit](../reviews/coarse-information.md#1-law-and-order-of-quantifiers). For $b$ observed first-strip links, condition on the full system of predictions in the last step. Their final noises are independent translates of densities proportional to $e^{-\beta\kappa_k \,\mathrm{price}}$ against probability Haar. Since $0\le\mathrm{price}\le2$, the joint density of these links is at most $e^{4 b\widehat\beta_{k+1}\kappa_k}$. Disjoint final noises give a Markov chain between the strips through the predictions. Data processing, then comparison to product Haar instead of the optimizing marginal, give
\[
 \frac{I_{k,N,p}(J,s)}J
 \le \frac{4 b\widehat\beta_{k+1}\kappa_k}J,\qquad
 b\le4(JD_k+1)(2D_k+1)^2(D_k+1).
\]
The same bound uses the supremum of the penalty at fixed level if needed. This removes the mesh divergence of a raw microscopic count. It gives **no decay in $s$**. At fixed $k,J,s$ one may compute information in any weak cluster law along the specified iterated refinements for an upper test on the liminf. Mixtures of products of the final translated noises have a common positive lower bound and uniform modulus of continuity in this fixed dimension. Hence weak convergence implies uniform density convergence and KL convergence. Lower semicontinuity alone would have the wrong direction.

It even suffices to retain one independent randomized bit per cell on the first side, with conditional mean any of the real first-strip probes in (6), and one on the second side for a real or imaginary part of the corresponding test. In each separate experiment the auxiliary coins are independent. The paired means and the proof of (3) survive. Use a common good refinement for the finitely many experiments in (6), for example by bounding their **sum** of mutual informations. This version can ignore information in variables extraneous to the field probes. There is no implication from a single fixed-depth test without a coverage theorem. The [one-step loss example](../reviews/coarse-information.md#6-why-a-single-level-needs-more) is a reason to investigate this carefully.

The square root loss is real for the finite information argument. Take independent stationary symmetric two-state chains along time, two per unit spatial cell, with one-step eigenvalues $1,\rho$ for $0<\rho<1$. Reverse the spatial cell by interchanging the two copies. The bounded odd difference of signs divided by two has lag-$s$ covariance $\rho^s/2$. The two full rows of $J$ such pairs share
\[
 J\{(1+\rho^s)\log(1+\rho^s)+(1-\rho^s)\log(1-\rho^s)\}
       \sim J\rho^{2s}
\]
nats. The spatial cell transfer is rank one. This is a check of (4) with infinite time, outside the relativistic application. The [finite regression](../experiments/odd_line.py) also tests noncommuting insertions.

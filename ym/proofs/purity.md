# A one-direction entropy test for the physical gap

**Conditional analytic result.** At one bare coupling write $Z$ for the unnormalized Wilson integral on rectangular periodic lattices. All link Haar measures have mass one. Define
\[
 P(n)=\frac{Z(2n,2n,2n,2n)}{Z(n,2n,2n,2n)^2},\qquad F(n)=-\log P(n).
 \tag{1}
\]
For each sufficiently large period in the [fixed November construction](window.md#1-regulated-question-and-units), suppose that at arbitrarily fine meshes there exists an integer $n$ tending to infinity with
\[
            a_N n\le \ell+o(1),\qquad P(n)\ge S,\qquad
            S>S_* \in (0.94230552358627,0.94230552358628).
 \tag{2}
\]
Here $\ell>0$ is a common physical length. Precisely, for each sufficiently large $p_j$ one may take a subsequence $N\to\infty$ depending on $j$, with the limsup of $a_N n$ at most $\ell$. It suffices to use a subsequence also in $j$. Both boxes in (1) must use the actual $\beta_{Np_j}$ of the original cube of side $L=P_{p_j}D_N$ in lattice units. No point on that trajectory may be retuned for this comparison.

**Conclusion.** In **every** reconstructed phase the physical Hamiltonian has no spectrum in $(0,\gamma(S)/\ell)$ for a positive $\gamma(S)$. Sufficient lower bounds for $\gamma$ are

| $S$ | .943 | .95 | .96 | .98 | .99 |
| --- | ---: | ---: | ---: | ---: | ---: |
| $\gamma$ | .0318 | .1888 | .3731 | .8285 | 1.2344 |

The seed (2) for the actual four-dimensional trajectory is **open**. The test is sufficient. It controls even excited transfer states that might decouple from local fields. A top-level degeneracy across sectors can prevent (2) without preventing gaps in the individual sectors. No scale is fitted to the answer. As in [the word criterion](window.md), the existence of any nonvacuum states and the Yang–Mills identification involve separate hypotheses.

## 1. Scope and prior work

Use a permutation-invariant positive array on integer rectangles with an ordinary trace representation in every direction,
\[
               Z(t,A)=\sum_i\lambda_i(A)^t,\qquad
               \lambda_0\ge\lambda_1\ge\cdots\ge0
\]
at fixed transverse lengths $A$. One spectrum per $A$ works for all integer $t\ge2$. Infinite sums are finite at each such $t$. For a Wilson plaquette, the exponential of a positive multiple of the real part of a character has a nonnegative character expansion by tensor products and conjugation. Thus the link convolution is positive. The spatial plaquette half-weights sandwich the tensor product, and the temporal links implement gauge averaging, an orthogonal projection commuting with that transfer. Integration of a trace of powers recovers the ordinary periodic integral. The compact slice and continuous kernel give Hilbert–Schmidt transfer. Rotation works in all four directions. Keep the whole gauge-invariant transfer space, including flux sectors. See [Lüscher](https://doi.org/10.1007/BF01614090), [Osterwalder–Seiler](https://doi.org/10.1016/0003-4916(78)90039-8) and the [transfer review](../reviews/lattice-frontier.md). A constant proportional to volume in $\log Z$ cancels exactly. An arbitrary normalization of each torus need not cancel.

The method builds on the Haldane purity bootstrap and [Grover, §III](https://arxiv.org/pdf/2611.07400v1#page=4). His sufficient total purity $Q=Z(2n,2n,2n,2n)/Z(n,n,n,n)^{16}\ge449/450$ implies $P(n)\ge Q$ by changing one side at a time. [Ospina](https://rstation.ai/problems/yang_mills/papers/4) reports improved total-purity recurrences and freezing of spatial sides. [Bhattacharjee et al., §§10–12](https://www.preprints.org/frontend/manuscript/5d32494805c6a439438e12fb9593307a/download_pub#page=69) use the **same one-direction ratio** (1) at a stricter threshold. Their [fractional-step code](https://github.com/anaxia-research/4Y-M/blob/8cbd1a565f86f4d5f52b4b38c86d199abf7a4db7/YangMills/FractionalSteps.lean) also uses elongation. The point here is to control the infinitesimal entropy cost at intermediate rectangles using the binary extremum, and to get an explicit physical rate with singular insertions using only fixed-configuration continuum limits. The threshold is for this argument. No optimality among possible tests is claimed.

## 2. A binary bound at intermediate rectangles

Let $f=\log Z$, $p_i=\lambda_i^t/Z(t,A)$, $D_r(p)=-\log\sum_i p_i^r$, $H(p)=-\sum_i p_i\log p_i$. Write $p^{[2]}_i=p_i^2/\sum_j p_j^2$. For $1\le r\le2$ with $rt$ integral,
\[
                   f(rt,A)=r f(t,A)-D_r(p).
 \tag{3}
\]
If $C=\sum p_i^2>1/2$, take $0\le x<1$ with $b(x)=(1,x)/(1+x)$ of purity $C$. Then
\[
 E(x)=-\log C=2\log(1+x)-\log(1+x^2),\qquad
 x=\frac{1-\sqrt{2C-1}}{1+\sqrt{2C-1}}.
\]
For $1<r\le2$ we have
\[
 D_r(p)\ge D_r(b(x)),\qquad
 D_r(p^{[2]})\le (r-1)H(b(x^2)).
 \tag{4}
\]
This is related to [Sakai and Iwata, Theorems 1–2](https://arxiv.org/pdf/1605.00019#page=22). Here is a proof also for countable spectra. The point mass is immediate. For $u=\max p_i$, $u\ge C$ and $C\le u^2+(1-u)^2$ give $u\ge1/(1+x)$. Write $z=(C-u^2)/(1-u)$. Jensen applied to the other entries sampled with probability proportional to their size bounds $\sum p_i^s$ above for $1<s<2$ and below for $s>2$ by
\[
                    u^s+(1-u)z^{s-1}.
\]
Its derivative in $u$ at fixed $C$, divided by $z^{s-1}$, equals
$s v^{s-1}+s-2-2(s-1)v$, $v=u/z\ge1$. The expression vanishes at 1 and its derivative in $v$ has sign $s-2$ on $[1,\infty)$. Moving to $u=1/(1+x)$ gives the upper and lower extrema at $b(x)$. Take $s=r$ and $s=2r$, using Jensen on the binary squared probabilities for the second inequality in (4). No entropy of a possibly infinite tail at order one is required.

## 3. An integer growth comparison

Let $r\in(1,2]$ with $rn$ an integer. For $j=0,1,2,3$ let $A_j$ be the three transverse sides consisting of $j$ copies of $2rn$ and $3-j$ copies of $2n$. Write
\[
 F_j=2f(n,A_j)-f(2n,A_j)=D_2(p_j),\quad
 q_j=p_j^{[2]},\quad F_0=F(n)
\]
for the corresponding time probabilities. For $j<3$ apply (3) in a remaining transverse side of length $2n$. At the longer time length the weights in that side equal $q_j$ by permutation symmetry. The cost in the shorter-time box enters with a minus sign. Hence
\[
 F_{j+1}\le r F_j+D_r(q_j).                                    \tag{5}
\]
To bound $F(rn)$, enlarge the time direction of the short box first, followed by its three transverse directions. Discard the three latter nonpositive terms in twice its log partition function. In the full box change all four sides in turn, using permutation symmetry. This yields
\[
 F(rn)\le r^4 F(n)-2r^3D_r(p_0)+\sum_{j=0}^3 r^{3-j}D_r(q_j). \tag{6}
\]

Take $r=1+1/n$. Fix $\eta=1/1000$, $F_*=-\log S$. For $\eta\le F(n)\le F_*$, uniformly in the array, (4) and (5) give $F_j\le F(n)+O(1/n)$ for $n$ large, since the binary entropy is at most $\log 2$. On an enlarged compact subinterval of $(0,\log2)$ the function $E(x)\mapsto H(b(x^2))$ has bounded derivative and is increasing. Thus this upper bound suffices even if some $F_j$ drops below $\eta$. Taylor expansion of **binary** $D_r$ in the order $r$ now gives
\[
 F(n+1)\le F(n)+\frac{\Psi(F(n))}n+O(n^{-2}),\qquad
 \Psi(E(x))=4E(x)-2H(b(x))+4H(b(x^2)).
 \tag{7}
\]
Only auxiliary functions of real variables were differentiated. Every actual box has integral sides.

For $0<x<.04$ the sign is negative exactly when
\[
 -\log x>T(x)=
 \frac{3(1+x)\log(1+x)/x}{1-4x(1+x)/(1+x^2)} .
\]
Indeed $\Psi=6\log(1+x)+2\log x\,[x/(1+x)-4x^2/(1+x^2)]$. The numerator of $T$ increases by $\log(1+x)<x$, its denominator decreases and remains positive, and $E$ increases. Define $S_*=e^{-E(x_*)}$ by the unique crossing in this range. The [interval calculation](../experiments/purity_threshold.py) brackets it as in (2).

For $S>S_*$ the right side of (7) decreases $F$ until it reaches $F\le\eta$. More precisely, at some integer $n_b\ge n$,
\[
 F(n_b)\le\eta,\qquad
 \log(n_b/n)\le U(S)+o(1),\qquad
 U(S)=\int_\eta^{\max(\eta,F_*)}\frac{dF}{-\Psi(F)}. \tag{8}
\]
If $F(n)\le\eta$ take $n_b=n$. Otherwise use the increasing primitive of $1/(-\Psi)$ vanishing at $\eta$. On $[\eta,F_*]$ the drift is separated from zero. While both endpoints remain above $\eta$, Taylor expansion at the upper bound in (7) decreases that primitive by at least $1/n-O(n^{-2})$. Summation forces an exit in finite time by divergence of the harmonic series and proves (8), with the final step costing $O(1/n)$. All constants depend only on the chosen threshold.

## 4. From the small defect to every large even cube

For $F_j\le .01$,
\[
 1-\sum_i q_{j,i}^2
   =2 e^{2F_j}\sum_{i<k}(p_{j,i}p_{j,k})^2
   \le (e^{F_j}-1)^2/2,\qquad D_2(q_j)\le F_j^2. \tag{9}
\]
For the last bound use $e^y-1\le y/(1-y)$ and $-\log(1-z)\le z/(1-z)$. Thus (5) with any allowed $r\le2$ gives $F_j\le 2.01^j F(n)<9F(n)$ for $1\le j\le3$ if $0<F(n)\le\eta$. Zero stays zero. At $r=2$, $F(2n)=D_2(q_3)$ so
\[
                 F(2^i n_b)\le 81^{-1}(81/1000)^{2^i}.
 \tag{10}
\]
With actual spatial side $L\ge2n_b$ even, choose $h=2^i n_b\le L/2<2h$ and apply (5) starting at $h$ with $r=L/(2h)$. The case $r=1$ needs no change. For the time transfer on spatial side $L$, set $\rho_i=\lambda_i/\lambda_0$. Since $\max p_{3,i}\ge e^{-F_3}$, the top is simple and
\[
 \sum_{i>0}\rho_i^h\le e^{F_3}-1\le18 F(h)
          \le (18/81)\exp[-h\log(1000/81)/n_b].
\]
In particular, with $d=\log(1000/81)/n_b$,
\[
                \rho_1\le e^{-d},\qquad
                \delta_L=\sum_{i>0}\rho_i^L\le e^{-Ld}. \tag{11}
\]
The latter follows by raising the positive sum to $L/h\ge1$. An empty excitation sum is allowed. By (8), $\liminf n d\ge\gamma(S)=\log(1000/81)e^{-U(S)}$. In (2), $L\ge 2n_b$ eventually for large fixed $p_j$ by (8) and $a_NL=\ell_0P_{p_j}\to\infty$ in the outer limit.

**Reproduction.** Run `uv run --no-project --with python-flint==0.9.0 python ym/experiments/purity_threshold.py` from the repository root. To bound $U$ above for the table, decrease the lower $F$ endpoint to $E(1/2000)<\eta$. In $w=-\log x$ with the orientation reversed the integrand is
\[
      \frac{1-x}{1-4x-3x^2}\frac1{w-T(x)} .
\]
Both positive factors decrease in $w$, so the left endpoint sum over 4096 equal intervals is rigorous with outward arithmetic. The script also checks the quoted rates. This certifies constants in an implication. It takes no lattice data.

## 5. The thermal trace with singular local fields

This passage uses [the transfer review, Steps B–C](../reviews/lattice-frontier.md) with a fixed-separation estimate that removes any additional bound at a moving fraction of the period. It also works directly from (11) with $\liminf d/a_N\ge\mu>0$ in the inner limit for each sufficiently large $p_j$. Here $\mu=\gamma(S)/\ell$.

Take **uncentered** ordered words as in [the word criterion, §§1–2](window.md). Use time in physical units in this section. Their lattice representatives include all prescribed mixing, additive terms and renormalization factors. Work with the normalized one-step transfer $T$ of eigenvalues $\rho_i$, and $Z'=\operatorname{Tr}T^L=1+\delta_L$. Enclose the positive word in the interior of a fixed physical slab, of width $w$ lattice steps after rounding. Denote the transfer kernel for the reflected slab by $A$, divided by the $w$th power of the largest original eigenvalue. This kernel is the integral over the internal links with spatial boundary half-weights. At fixed cutoff the insertion is continuous on a compact configuration space, gauge invariant and supported by a fixed finite stencil per token by [WilsonRegularity](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/CorrelationHierarchy.lean#L11-L22). The kernel is bounded at this cutoff. Exchanging boundary arguments and conjugating the kernel gives the unreflected slab $A^*$ by [WilsonData](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/LatticeFields.lean#L50-L68), eventually for the chosen finite labels. Use mirrored rounded nodes and integer translations so these relations are exact. Boundary stencils do not touch the cuts for fine meshes.

Set $X_k=A T^k A^*$, $C_L(k)=\operatorname{Tr}(X_k T^{L-2w-k})/Z'$. For positive integer gaps $k_0\le k$, $u>0$, $k+u<L-2w$ and $s=L/2-2w-k>0$,
\[
 C_L(k)-C_L(k+u)
 \le e^{-d(k-k_0)} C_L(k_0)
     +\sqrt{\delta_L\operatorname{Tr}(X_k T^s X_k T^s)}/Z'. \tag{12}
\]
Indeed each summand before subtraction has weight $\rho_i^{L-2w-k}\rho_j^k|A_{ij}|^2/Z'$. The term $i=j=0$ cancels. For $i=0,j>0$ drop the subtraction and compare at $k_0$ by (11). For $i>0$ drop the subtraction and apply Cauchy–Schwarz to
$\sum_{i>0}\rho_i^{L/2}\rho_i^s(X_k)_{ii}$. All terms of the squared matrix-element sum in the four-slab trace are nonnegative.

For any integer $0<b\le s$,
\[
 \operatorname{Tr}(X_k T^s X_k T^s)
 \le\operatorname{Tr}(X_k T^b X_k T^{2s-b}).                   \tag{13}
\]
Pair the $(i,j)$ and $(j,i)$ terms with common squared modulus by self-adjointness and apply arithmetic–geometric mean. Choose $a_Nb$ tending to a fixed positive length, as for $a_N k_0,a_Nk,a_Nu$ tending to $t_0,t,v$. Divided by $Z'$, the right side is now an ordinary separated moment of **four slabs contained in a bounded physical interval**, separated successively by $k,b,k$. It is bounded in the ordered limits at fixed $t_0,t,v$ by [fixedPeriod](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/FiniteVolume.lean#L33-L43), allowing any sufficiently close nodes, and then the period limit. The actual side is divisible by four by [the trajectory](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/CutoffTrajectory.lean#L30-L40). These estimates require neither uniform convergence over separations of order the period nor bounds on the bare supremum norms independent of the mesh.

Apply (11)–(13) first along the mesh subsequence at fixed period, then send the period to infinity. The remainder vanishes since $\limsup_N\delta_L\le\exp(-\mu\ell_0P_{p_j})$. The unselected limit satisfies
\[
 C_W(t)-C_W(t+v)\le e^{-\mu(t-t_0)}C_W(t_0).
\]
By the [word pairing and totality proof](window.md#2-why-the-point-words-see-the-physical-space), the left side is the average over phases of the integral of $e^{-tE}(1-e^{-vE})$ against a finite positive physical energy measure. Only now send $t\to\infty$. Every compact interval inside $(0,\mu)$ has zero average weight. For each continuous nonnegative bump inside the interval its phase integral is continuous, by uniform polynomial approximation in $e^{-\ell_0 E}$ and the uniformly bounded total mass at fixed word. Full support removes the exceptional phases, separately for each word. Density proves the conclusion on the entire physical Hilbert space.

## 6. What would decide this route?

The target concerns an order-one **difference** of free energies, with all extensive terms canceled. A leading slope for $\beta$, even a leading density for $\log Z$, or fixed-point convergence of separated local correlations has not provided this difference. A sufficient next estimate would give a common upper bound below $-\log S_*$ for the log defect of (1) at some bounded physical length on the tuned subsequences. A bound at fixed strong coupling would be a useful control. It would still require a separate transfer to the weak-coupling trajectory.

[Independent statement-first review](../reviews/purity-short-axis.md) proves the .943 implication by a different induction, with the explicit lattice size $n\ge10^4$, rate $.01/n$, and arbitrary transverse targets at least $2n$. It recovers the fixed-separation passage and gives counterexamples for positive weighted measures in place of ordinary traces. The [integrated review](../reviews/purity-integrated.md) independently confirms the threshold and all five rates. The script now distinguishes the extended integral from the exit cost and the comparison drift from an actual lattice derivative. The review also derives a stronger necessary consequence of this test. Centering each word by its torus mean and applying (13) to the centered word forces the variance of its phase means to vanish. Since the hierarchy separates observable phases, the chosen refinement would have one such phase. This does not imply uniqueness across refinements.

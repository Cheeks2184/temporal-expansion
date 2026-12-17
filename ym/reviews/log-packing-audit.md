# Adversarial audit of three-direction logarithmic packing

16 December 2026 · GPT-6.3 Astra, extra-high effort · analytic review of supplied proofs. The files were uncommitted at inspection. The revisions examined are identified by SHA-256.

* [Three-direction argument](../proofs/log-packing.md) — `e1876cbc4997a6c7e92d67a6a48c913b15f96b12b111ceeb1443df0623cd984f`
* [Base criterion](../proofs/log-period.md) — `e8ec8f2bbb10250072dddc3472555a6c7bfbe337197e8efd7ec42218883cfd99`

**Verdict.** The conditional implication (2) and the iterated lower bound (3) pass. I find no loss in the factor three, including at $\alpha=0$. One clarification matters for the weakest allowed subsequence hypothesis. The upper limits of **bounded substitutes** in §3 must be taken along the meshes and periods satisfying (1). The full ordered limits are used for **literal words**. No estimate on omitted meshes is needed or follows for an arbitrary substitute. I give a shorter proof of the nondivisible case below.

I assume the fixed group, full periodic Wilson law, common coupling $\beta_{Np}$, transfer normalized by its top eigenvalue, and reconstruction hypotheses of the base criterion. In particular $X_b=\log\operatorname{Tr}[(T_{\rm raw}/\lambda_0)^b]$, $a=1/D_N$, $L=P_p$, $n=L/a$, $b=\lceil c\log L/a\rceil$ in sites for fixed $c>0$. The edge is for physical time in a reconstructed phase, with $\ell_0$ fixed before taking limits. I checked the finite inequalities and their use in the stated continuum implication. I did no kernel replay or independent reconstruction of the November theory. The actual Wilson upper bound and Yang–Mills identification remain open.

## Repetition and rounding

For fixed $0\le\alpha<1$, $L^\alpha\le k\le L^\alpha+2$, $D=L/k$ and $\log D=(1-\alpha)\log L+O(1)$. Thus $ba=o(D)$ even at jumps of the even rounding. Write $n=kh+r$ with $0\le r<k$. Each cell has length $ah\in(D-a,D]$. A central grid with order $D$ sites spaced one physical unit apart fits with the fixed support margins. Reflect the grid and insertion together in the even cells. The map $x\mapsto h-x$ in local site coordinates preserves the lattice even for odd $h$. The leftover interval only increases the separation across the seam.

At any fixed admissible lattice gap $u$, let $B$ be the first-axis transfer of the **paired** insertion averaged over an odd cell. Reflection with conjugation commutes with time reflection and with transverse translation. Thus the next average is $B^*$. Independence is used before deletion, for positions only. Cyclic integration gives $\operatorname{Tr}BT^{n-h}=Z_n C_A(u)$ and $\operatorname{Tr}(BB^*)^{k/2}T^r$ for the unnormalized repeated average.

Here is a direct check avoiding infinite-dimensional interpolation. In a $T$ eigenbasis with eigenvalues $\lambda_i$, scalar Hölder and $n-h=n(1-1/k)+r/k$ give
\[
 |\operatorname{Tr}BT^{n-h}|^k
 \le Z_n^{k-1}\sum_i\lambda_i^r|B_{ii}|^k
 \le Z_n^{k-1}\operatorname{Tr}(BB^*)^{k/2}T^r .
\]
The last step uses $|B_{ii}|^2\le (BB^*)_{ii}$ and scalar Jensen on the spectral measure of $BB^*$ in the $i$th vector. At $r=0$ use weight one even on the kernel. Domination by a finite multiple of the continuous kernel of $T^h$ makes $B$ Hilbert–Schmidt, so the last trace is finite also then. Division by $Z_n^k$ proves (4) for variable even $k$, without a remainder cost or a parity assumption on $n$.

## Collisions and the Gram norm

* **Deletion.** Each connected component with $v\ge2$ vertices contributes $v-1\ge v/2$ forest edges. A rooted forest with $l=\lceil\epsilon k/2\rceil$ edges can be specified by its $l$ children and their parents. Exposing each child after its parent costs at most $(2H+2)/(\lfloor L/4\rfloor+1)$, including ties. For large $D$ the resulting bound is
  \[
  \pi^{1/k}\le 2^{1+1/k}(C e^{-\sqrt{\log D}})^{\epsilon/2}\longrightarrow0 .
  \]
  This also covers $k=2$. Mere convergence of $\pi$ to zero would be inadequate for growing $k$.
* **Mixed rows.** In direction $j$ a large-distance unmarked column center is at least $d_{ij}$ from every row center and at least $H$ from every other column center. Since $d_{ij}\le H$, fixed support margins and padding $d_{ij}/16$ fit disjointly once a fixed threshold is exceeded. All remaining insertions in each complementary interval form one bounded function, allowing coincidences within the row, across row and column, and within marked clusters. The small-distance factors can be absorbed at constant cost per insertion. There is room for one free $T^b$ between cells or outside the occupied transverse arc since $H=o(D)$ and $ba=o(D)$.
* **Sixth difference.** With $q=1/a$, after absorbing the other two directions into an insertion $V$, the isolated operator up to orientation is
  \[
  T^l\sum_{v=0}^6(-1)^v {6\choose v}T^{vq}V T^{(6-v)q}T^{l'}.
  \]
  Left and right multiplication commute with each other. Replacing both copies of $T^q$ by $1-T^q$ leaves this even difference unchanged. Each side with $v>0$ costs at most $(32v/(e d_{ij}))^v$ by the spectral bound, and power zero costs at most one. Thus no factor of $1/a$ survives. The reversed shift uses the other end of the same stencil. All $2k$ sup bounds, binomial sums and threshold losses fit in $C^k$ for the fixed family. Taking the trace costs just $Z_b/Z_n$ in each separate direction.
* **Row sum.** The geometric mean leaves a power two in each unmarked coordinate and a single $Z_b/Z_n$. For any row, a capped kernel is bounded by $(1+H)^{-2}$ plus the sum of the uncapped kernels over possible row neighbors. Each such kernel has bounded sum on a unit grid, uniformly in offset. Transversely this gives $O(k/L)$ even for repeated row coordinates. In the first direction only the same cell contributes within $H$, giving $O(1/D)$. Also $H^{-2}=o(D^{-1})$. Fix the two mark sets, bound the nonnegative sum by dropping their defining restrictions, **then** factor the original product law. Conditional independence given the marks would be false. The at most $4^k$ choices and at least $(3-2\epsilon)k$ factors give (8) by the absolute row sum and Hermiticity.

## Rate and limits

For $W=n-2w$, $\delta=2b/W$, zero out deleted members of the synthesis family while keeping divisor $J$. For each eigenpair the sum of squared matrix elements divided by $Z_n$ is at most $JM^{2k}/Z_n$, and its product with $\lambda_j^W$ is at most $\|G\|$ by testing the adjoint synthesis map on one matrix unit. Interpolation leaves powers $b,W-b$ after multiplication by $\lambda_i^b\lambda_j^b$. Summing and inserting (8) gives
\[
 Q(b)^{1/k}\le C^{1-\delta}M^{2\delta}
 D^{-(3-2\epsilon)(1-\delta)}
 Z_b^{(3-\delta)/k} Z_n^{-1/k}.
\]
All powers of $J$ cancel exactly. Since $X_b/k=O(1)$, $Z_n\ge1$, $\delta=O(\log L/L)$ and $ab=c\log L+O(a)$, the limsup of $\log(Q(b)^{1/k})/(ab)$ is at most $-\mu$ with $\mu=3(1-\alpha)/c$. No bound on $k\delta\log J$ is required.

Write $\overline C(t)$ for the iterated limsup of $C_A(t/a)$ **on the good refinement**. Interpolate the nonnegative retained spectral sum from zero to $b$. Repetition at fixed integer $s>0$ costs an additive $M^2\pi^{1/k}$ after the root, hence $\overline C(s)\le M^2 e^{-\mu s}$. That additive estimate alone would fail to preserve the exponent at $b$. The second chord gives, for $0<t<s$ integers,
\[
 \overline C(t)\le \overline C(0)^{1-t/s}M^{2t/s}e^{-\mu t}.
\]
Send $s\to\infty$ with the same bounded family, including the case $\overline C(0)=0$. Only the pairings at $0,t$ need approximation. The difference polynomial has coefficient $\ell^1$ norm $2^{18}$, so error $\eta/2^{36}$ per translated word pairing suffices for total error $\eta$. The [bounded approximation](pressure-audit.md#obtaining-bounded-probes-on-the-published-run) applies term by term at distinct signed heights. The same substitute is translated and reflected throughout. The full literal limits persist on every such refinement, giving $C_*(t)\le\eta+(C_*(0)+\eta)e^{-\mu t}$ before $\eta\downarrow0$.

Continuity of integer moments including zero gives continuity of cutoffs in $e^{-H_\chi}$ by uniform polynomial approximation. Full support and positivity exclude subthreshold weight of each differenced vector in every phase. By [word totality](../proofs/window.md#2-why-the-point-words-see-the-physical-space) any remaining joint support in $0<E<\mu$ lies on the union of the three momentum combs. At such a point the spatial derivative with respect to boosts is $\pm E I_3$, so some arbitrarily small boost misses all three combs while remaining in the open band. This contradicts covariance of the full support. Spatial differences annihilate any translation-invariant phase label, so multiple phases remain possible. A spatially constant soft oscillator would evade them without boosts, and a decoupled gapless sector could evade incomplete probes. Vacuum uniqueness **within** each phase and nonempty excited spectrum use the separate reconstruction inputs. No finite-torus gap or phase selection follows here.

## Contrapositive and prior art

If $cd<3$ and the iterated liminf in (3) were smaller than $1-cd/3$, fix one $\alpha$ strictly between them. Infinitely many selected periods then have inner liminf below $\alpha$. At each, arbitrarily fine meshes satisfy $1+X_b<L^\alpha$ with common constant one. The same literal hierarchy would have edge at least $3(1-\alpha)/(c\ell_0)>d/\ell_0$ in the specified phase, a contradiction. For $cd\ge3$ nonnegativity suffices. At $d=0$ this yields exponent at least one, without asserting a positive linear coefficient. A polynomial upper bound on $Z_b$ permits every fixed $\alpha>0$ below one and hence the supremum rate. No uniformity as $\alpha\downarrow0$ is needed.

[Fröhlich and Lieb, IHES/P/78/199, §II.B, Theorem 2.2](https://repo-archives.ihes.fr/FONDS_IHES/I_Prepublications/FROHLICH/1978-1980/P_78_199/P_78_199_web.pdf#page=37) give the classical even-block chessboard estimate. [Sutter, Berta and Tomamichel, CMP 352 (2017)](https://doi.org/10.1007/s00220-016-2778-5) discuss the trace interpolation used by the base proof. [Grover, v1](https://arxiv.org/abs/2611.07400v1) treats rotated purities and near degeneracy. Both latter works are CC BY 4.0. The [Ospina-operated AI note, v1, §5](https://rstation.ai/problems/yang_mills/papers/4) studies a conditional converse for purity certificates. I found no matching three-coordinate deletion and fixed-time argument in these comparisons. No priority claim or reliance on the latter note is intended. I assume no reuse license for the IHES scan or the AI note.

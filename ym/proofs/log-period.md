# A physical gap test allowing many low transfer states

**Conditional analytic theorem.** The [base audit](../reviews/log-period-audit.md) verifies both rates. An [independent proof](../reviews/log-period-independent.md) uses mutual information. The [three-direction extension](log-packing.md) strengthens both conclusions. The estimate to test here is a bound on an entire thermal trace at an inverse temperature growing only logarithmically in the physical side of the box. The proof uses rotations of the *same Wilson cube*, spatial finite differences of bounded probes, and a lower bound obtained by repeating a two-probe insertion. It does not isolate the top state. It allows the thermal state count to diverge. The needed estimate on the actual Yang–Mills trajectory is open.

## 1. Common normalization and two sufficient estimates

Take one group and the [November run and phase decomposition](window.md#1-regulated-question-and-units), in its fixed reference length unit $\ell_0$. Use $L=P_p$ for the physical side in these units, $a=1/D_N$ for the mesh, and $n=L/a$ for the integer side in sites. Use the original prescribed coupling $\beta_{Np}$ everywhere. Let $T$ denote the positive semidefinite one-step Wilson transfer **divided by its largest eigenvalue**, on the full raw spatial link space, with the gauge projector in its kernel. It has operator norm one. Any axis gives the same spectrum on the cube. Put
\[
 Z_s=\operatorname{Tr}T^s,\qquad X_s=\log Z_s,\qquad
 b=\lceil c\,a^{-1}\log L\rceil,\qquad c>0.                          \tag{1}
\]
Subscripts on $Z,X$ count steps. Thus $b a=c\log L+O(a)$. The additive bulk normalization cancels. The ordinary partition ratio in the same spatial volume obeys
\[
 X_b\le \log\left[Z_b^2/Z_{2b}\right]\le 2 X_b                         \tag{2}
\]
by monotonicity and $Z_{2b}\ge1$. It can be measured or bounded without the largest eigenvalue. The time period in these auxiliary traces is the only change in the lattice. Neither the action nor the time unit is reset.

For the remainder of the proof restrict every bounded-substitute estimate to the meshes and periods witnessing the hypothesis. The literal point-word limits still have their original values on this refinement. Assume one of these upper bounds on arbitrarily fine meshes at each of an unbounded subsequence of the selected physical periods, with constants common to them. Equivalently, use the corresponding ordered upper bound on the inner limit inferior, absorbing an arbitrarily small enlargement. Assume also the bounded word approximation, totality and covariance specified in §5. Then the spectrum on the physical vacuum complement of **each covered phase** has lower bound as follows.

| Input | Lower bound in units of $1/\ell_0$ |
| --- | --- |
| $X_b=O(L^\alpha)$, $0\le\alpha<1$ | $(1-\alpha)/c$ |
| $X_b\le(\kappa+o(1))\log L$, $0\le\kappa<1$ | $(3-3\kappa)/c$ |

For instance a bound $X_b\le C L^3 e^{-m b a}$ at $c=3/m$ gives the full rate $m$. This requires finite-size control at that moving temperature. An exponential bound on the limiting pressure taken at each fixed temperature separately does not directly give the input. At $X_b=O(1)$ there is no smallness requirement on the constant.

## 2. A finite-cube bound from the Gram matrix

In this section let $A_\gamma$ be any finite family of bounded insertions in time slabs of common width $w$ in steps, with all link endpoints in the slab, and $w a$ bounded. Include endpoint half weights as in the [Wilson transfer](../reviews/lattice-frontier.md) and use the same transfer normalization per step. The operator $B_\gamma$ between slice Hilbert spaces obeys
\[
 |B_\gamma(x,y)|\le\|A_\gamma\|_\infty T^w(x,y),\qquad
 \|B_\gamma\|\le\|A_\gamma\|_\infty.
\]
This follows by absolute values under the positive path integral, then by the contraction bound on $T^w$. Translation leaves the normalization unchanged, and reflection with conjugation gives the adjoint. These facts hold on **every** axis. We use only interior insertions below.

Write $J$ for the number of labels, $M$ for a common supremum bound, and $W=n-2w>2b$. Define
\[
 C_\gamma(u)= Z_n^{-1}\operatorname{Tr}
 (B_\gamma^* T^u B_\gamma T^{W-u}),\qquad
 G_{\gamma\eta}= Z_n^{-1}\operatorname{Tr}(B_\gamma^* B_\eta T^W).
\]
For integer $0\le u\le W$, $C_\gamma(u)$ is the periodic reflected correlation of the insertion with gap $u$. It is nonnegative and log-convex by the spectral sum with nonnegative coefficients and Hölder. At zero steps use the identity, including on the kernel. The matrix $G$ is the Hilbert–Schmidt Gram matrix of $B_\gamma T^{W/2}/\sqrt{Z_n}$.

Set $\delta=2b/W$. We claim
\[
 \frac1J\sum_\gamma C_\gamma(b)
 \ \le\ J^{-1+\delta}\|G\|^{1-\delta}
                (M^2/Z_n)^\delta Z_b^2.                             \tag{3}
\]
Indeed take an eigenbasis of $T$ with eigenvalues $\lambda_i\in[0,1]$. For every pair $i,j$,
\[
 D_{ij}=Z_n^{-1}\sum_\gamma |(B_\gamma)_{ij}|^2\le JM^2/Z_n,\qquad
 \lambda_j^W D_{ij}\le\|G\|.
\]
The second bound is Bessel's inequality for the synthesis operator applied in dual form to a unit matrix element. Interpolate the two estimates with weights $\delta,1-\delta$. Multiplication by $\lambda_i^b\lambda_j^b$ restores exactly $\lambda_i^b\lambda_j^{W-b}D_{ij}$. Summing proves (3). This step counts pairs even when one energy is close to the other far above the finite-volume ground state. No approximation of the periodic trace by a ground vector has been made.

**Formal scope.** The [Lean proof](../formal/MassGap/Thermal.lean) uses the largest absolute Gram row sum as an upper bound on $\|G\|$, as in the applications below. Normalize the Hilbert–Schmidt vectors by an additional $1/\sqrt{J}$ and the coefficients $D_{ij}$ by an additional $1/J$. For details and explicit hypotheses see [the replay record](../sources/replay.md).

## 3. Packing a line of differences and repeating a correlation

Take an arbitrary local insertion $F$ with fixed upper bounds on physical support diameter and sup norm, allowing the actual function to depend on the mesh and period. Use integer spatial translations in physical units, so a step of length one is exactly $a^{-1}$ links. Write $A=(1-\tau_1)F$ with $\tau_1$ that translation along the first spatial axis. Enclose $A$ in the positive-time slab used in §2, and let $C_A(u)$ denote its reflected correlation. Constants $C$ below can depend on the fixed bounds for $F$ and the slab, but not on $a,L,k$ or the tuned coupling.

Choose an even integer $k\ge2$ with $L/k\gg 1+b a$ (it is enough that their ratio tends to infinity). Divide the first spatial direction into $k$ consecutive cells of $d=\lfloor n/k\rfloor$ steps and one leftover gap of $r=n-kd$ steps. In the middle half of each cell place one copy of $A$. In the odd cells allow $j_0\asymp L/k$ possible positions spaced one physical unit apart in that direction. In even cells use their reflected positions and the spatially reflected, conjugated function. Choose all positions independently. The other spatial coordinates stay fixed. Products in these $J=j_0^k$ configurations are $A_\gamma$ of §2. Thus $M\le C^k$.

**Lower bound by repetition.** For fixed $u=b$ consider the paired insertion with the two time-reflected copies in a single odd cell. Average its spatial transfer operator over the $j_0$ positions and call it $D$. Along the first spatial axis the even cells have average $D^*$, since the space reflection with conjugation commutes with the time reflection with conjugation. Products of the averages implement independent choices. The same-cube identities are
\[
 \operatorname{Tr}D T^{n-d}=Z_n C_A(b),\qquad
 \frac1J\sum_\gamma C_\gamma(b)
     =Z_n^{-1}\operatorname{Tr}(D D^*)^{k/2} T^r
     \ \ge\ C_A(b)^k .                                              \tag{4}
\]
For a direct proof from [the packing audit](../reviews/log-packing-audit.md), apply scalar Hölder in the $T$ eigenbasis using $n-d=n(1-1/k)+r/k$. Then
\[
 |\operatorname{Tr} D T^{n-d}|^k
   \le Z_n^{k-1} \sum_i\lambda_i^r |D_{ii}|^k
   \le Z_n^{k-1}\operatorname{Tr}(DD^*)^{k/2}T^r .
\]
The last inequality uses $|D_{ii}|^2\le (DD^*)_{ii}$ and scalar Jensen on the spectral measure of $DD^*$ in each basis vector. For $r=0$ include the kernel with weight one. The traces exist since $D$ is Hilbert–Schmidt by domination. This replaces the original interpolation proof and requires no divisibility or even side length.

**Upper bound by spatial differences.** We have
\[
          |G_{\gamma\eta}|
       \le (Z_b/Z_n)\, C^k\prod_{\ell=1}^k
                         (1+|\gamma_\ell-\eta_\ell|)^{-2},
       \qquad \|G\|\le (Z_b/Z_n) C_1^k .                            \tag{5}
\]
Here the component labels are successive integers. To prove this, evaluate the mixed reflected correlation along the first spatial axis. In each cell write $s=|\gamma_\ell-\eta_\ell|$ in length units. At bounded $s$ enclose both insertions in a single slab, using the absolute bound from §2. At large $s$ enclose them separately, with a free buffer on each side of each original insertion of at least $s/16$ in physical units, allowing for its diameter and unit shift. These intervals fit for all sufficiently large $s$, since the centers are in the middle half of a cell. Keep a gap of at least $b$ steps free in the trace between cells, possible by the choice of $k$.

For one isolated difference let $B$ be the original insertion along this spatial transfer direction. Inside its padded interval the difference operator, up to orientation and sign, has the form
\[
 T^l B T^{l'+a^{-1}}-T^{l+a^{-1}}B T^{l'} .
\]
Both $l,l'$ are at least $s/(32a)$. Insert and subtract $T^l B T^{l'}$. For $v,h>0$ the spectral theorem gives
$\|T^v(1-T^h)\|\le \sup_{x\ge0}hxe^{-vx}=h/(e v)$.
Thus each of the two isolated differences has norm at most $C/s$. Multiply the cell bounds in operator norm and the reserved $T^b$ in trace norm. This proves the pointwise inequality, and summing rows proves the other, since $\sum_{j\in\mathbb Z}(1+|j|)^{-2}<\infty$. The argument differentiates no kernel, requires no commutation of insertions with transfer, and the preceding norm estimate costs no power of the mesh.

Combining (3)–(5) and $Z_n\ge1$ gives
\[
               C_A(b)\le C (L/k)^{-1+\delta}
                                      \exp(3 X_b/k).                  \tag{6}
\]
Take the next even integer at least $\max(2,L^\alpha)$ in the first case of §1. Since $\delta=O((\log L)/L)$, the right side is $L^{-1+\alpha+o(1)}$. In particular no constant raised to the $k$th power survives the $k$th root as a growing factor.

## 4. Packing the three directions when the trace grows slowly

Use $A=\prod_{i=1}^3(1-\tau_i)^2 F$ instead, with translations by one physical unit on each axis. Place **one** copy at a time at each integer vector in a spatial cube of side $L/4$, giving $J\asymp L^3$ labels with identical $C_\gamma=C_A$. For two labels at sup distance $s$ use a direction attaining the distance. The other two differences on each probe still have bounded norm and support. In the chosen direction the padded second difference has norm $O(s^{-2})$ at large $s$. For example factor the translation difference into the commuting left-minus-right multiplications by $T^{a^{-1}}$ on the insertion. Expanding their square as the square of the difference of the two corresponding multiplications by $1-T^{a^{-1}}$ makes each term bounded by $C/s^2$ using $\|T^v(1-T^h)^j\|\le (jh/(ev))^j$ for $j=1,2$. There are two separated probes and an unused gap of at least $b$ steps. Thus
\[
 |G_{\gamma\eta}|\le (Z_b/Z_n) C(1+s)^{-4}.
\]
The sum converges in three dimensions. By (3),
\[
             C_A(b)\le C L^{-3+3\delta}\exp(3 X_b).                   \tag{7}
\]
This proves the required moving-time estimate in the second case.

## 5. A fixed-time passage with no moving-time continuum assumption

Let $\mu$ be either of the two claimed rates in reference units. Equations (6) and (7), respectively, give $C_A(b)\le\exp\{-(\mu-o(1))b a\}$ for each family of bounded probes. For fixed nonnegative integers $t$ with $t/a<b$, log-convexity gives
\[
 C_A(t/a)\le C_A(0)^{1-t/(a b)} C_A(b)^{t/(a b)}.                   \tag{8}
\]
The same raw cube is used for all gaps. The factor $C_A(0)$ is bounded by the squared sup norm of $A$ by the probability law. Thus the upper bound in (8) differs from $C_A(0)e^{-\mu t}$ by at most $o(1)$ in the upward direction, uniformly in its possible bounded values, including zero. No order of limits between $t$ and $L$ was exchanged.

Use the [bounded approximation on the specific internal run](../reviews/pressure-audit.md#obtaining-bounded-probes-on-the-published-run). More precisely, for every strictly ordered word at positive grid heights, and each tolerance, it must supply one bounded insertion with uniformly bounded physical support inside the time margins. Its relevant reflected pairings, including the listed spatial shifts and fixed temporal translations, must differ from the actual renormalized word pairings by at most that tolerance eventually in period and then mesh. For the finite sums of shifts here one applies the separated-cell product estimate to each pairing separately, using the same translated and reflected slot substitutes. Positive and negative heights separate the cells even at $t=0$. The integer spatial shifts and time translations preserve the grid. No bounded approximation of a product of a growing number of singular fields is used. Only the substitute is repeated in §3, with its own finite norm at the chosen accuracy. If one works with a different reconstruction this approximation is a separate hypothesis.

Apply (8) first at fixed tolerance, then take the prescribed limits at fixed $t$ for the actual words, then send tolerance to zero. Denote the spatial difference polynomial in §3 or §4 by $D$, the unit spatial translations on each reconstructed Hilbert space by $U$, and the word vector by $v_\chi$. For mixed translated pairs use the [sesquilinear point-word argument](../reviews/log-period-audit.md#actual-substitutes-and-the-physical-hilbert-spaces), retaining distinct point vectors before continuation. The result in the mixture of phases is
\[
 \int\langle D(U)v_\chi,e^{-tH_\chi}D(U)v_\chi\rangle\,d\nu(\chi)
   \le e^{-\mu t}\int \|D(U)v_\chi\|^2\,d\nu(\chi).                 \tag{9}
\]
For each fixed $t$ the integrand is continuous in the phase and nonnegative. If some phase gave its vector positive spectral weight below any $\mu'<\mu$, a continuous nonnegative spectral cutoff supported below a number $\mu''$ between $\mu'$ and $\mu$ could detect it. Its expectation is continuous by uniform polynomial approximation in $e^{-H_\chi}$, since the squared norms are bounded over the compact phase space. Full phase support would give a positive coefficient multiplying $e^{-\mu'' t}$ as a lower bound in (9), impossible as integer $t$ tends to infinity. Thus in each phase $1_{[0,\mu)}(H_\chi)D(U)v_\chi=0$ for every grid word.

Finally use [totality of the ordered words](window.md) and joint translation covariance in the reconstructed phase. The joint spectral support at energies in $(0,\mu)$ must lie in the zero set of $D$, namely the plane family $p_1\in 2\pi\mathbb Z$ in §3 or the union of the three such families in §4. This is impossible for a nonempty Lorentz-invariant spectral support within the forward cone restricted to this open energy band. For any point with $0<p^0<\mu$ the differential of the spatial momentum under infinitesimal boosts is $\pm p^0 I_3$. Arbitrarily small boosts can avoid all the planes and stay in the band. The full support is invariant, and the band by itself need not be. The unique vacuum and nontrivial positive spectrum enter as in the [original reduction](window.md). This proves the asserted gap, conditional on the inputs of §1.

## 6. Interpretation

At a fixed cutoff this argument uses the same reflection positivity behind [the small-purity test](purity.md#1-scope-and-prior-work), with a different limiting hypothesis. The log-period criterion can allow numerous states whose splittings vanish in the limit, without a premise about the sign of their local matrix elements or the selection of a single phase. A bound for an untuned auxiliary model, at fixed lattice spacing alone, or on the thermodynamic pressure with no finite-size error at logarithmic times does not establish either hypothesis. The arguments above give no evidence that either bound holds at the physical scales of Yang–Mills.

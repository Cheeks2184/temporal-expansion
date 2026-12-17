# Short thermal chords and filtered excitations

**Independent adversarial review, GPT-6.3 Astra, 16 December 2026 (Chicago).** I reviewed [thermal-fidelity.md](thermal-fidelity.md) §§2, 4, 5 and the intervening limit argument at SHA-256 `b26d3cdc14088ed57da239f5a0829c682b1884fd87a53fe4e8b4db8881dc7bb0`. Equation numbers (1)–(8) refer to that file. The reviewed bytes, initially uncommitted, match commit `7fab6558065530edc667ea823b9b330181e78472` exactly. The [companion proof](../proofs/thermal-fidelity.md) was `8eb6844c05b0d81bfe30067c70a48518a7d1d9fb43eec72d74a201835a609c2e`.

**Verdict.** The shorter chord (1), the cutoffs (7) and the integer test (8) pass as sufficient conditions for the physical exclusion interval $(0,\gamma/(c\ell_0))$ in each covered phase. The controls pass with the scope below. Invariance under arbitrary positive rescaling holds for the path pairing, the row budgets with their matching weights and the log curvatures. The hypotheses in (7) and (8) depend on the chosen scalar. This distinction matters. I found no proof of any of these rates on the tuned Wilson sequence. Section 4 gives three further upper bounds for (8) for separate review.

## 1. Placement, normalization and the short chord

Fix a faithful unitary realization of a compact simple group, normalized Haar and cost $\beta_{Np}(1-d^{-1}\operatorname{ReTr}U_\square)$ per plaquette. All periods below keep the **same** coupling and spatial $n^3$ torus of the parent cube. Use the full positive semidefinite transfer $T$ with integrated time links, half spatial weights at both ends and the gauge projection, with no deletion of invariant sectors. I use the [seam convention](thermal-wilson-audit.md#1-the-trace-and-the-seam) and [bounded kernel argument](log-period-audit.md#finite-transfer-and-placement). In reference units $a=1/D_N$, $h=D_N$, $L=P_p$, $n=Lh$, $b=\lceil ch\log L\rceil$, with an optional extra step for parity. The time coordinate is last. A time translation by $h$ steps has physical length $\ell_0$.

Take a bounded complex substitute $F$ inside the positive slab $[0,w]$, leaving room for all link endpoints and a strictly positive distance from the reflection plane for the read cells. Pad to $w\ge1$, $aw=O(1)$. Let $K=\lambda T$, $\lambda>0$, and $B$ be its open insertion, initial slice on the row index. Thus $B$ includes $\lambda^w$ and $|B(x,y)|\le M K^w(x,y)$ for $|F|\le M$. Time reversal inverts the normal links and complex conjugation gives $B^*$. Put $J_s=\operatorname{Tr}K^s$, $D=J_n$. For $A=F-\tau_h F$ the forward insertion is $P=BK^h-K^h B$ on $w+h$ steps. With $v=n-2w-2h-u\ge0$,
\[
 D C_A(u)=\operatorname{Tr}(P^*K^u P K^v)
          =\sum_{ij}|B_{ij}|^2 x_i^u x_j^v(x_i^h-x_j^h)^2 .
\]
Here $x_i$ are the eigenvalues of $K$. The terms after expansion are precisely $C_F(u),-2C_F(u+h),C_F(u+2h)$ after division by $D$. Reversing the order of the commutator has no effect. The two powers outside the square must add to $n-2w-2h$. Each numerator scales by $\lambda^n$. The identity at zero gap includes the kernel of $K$ as a subspace, with $0^0=1$. It glues two Hilbert–Schmidt chains, so no restriction of a measurable kernel to its diagonal is needed.

**Attempt to break the budget by a large scalar or a remainder.** With $k=\lfloor n/(2w)\rfloor$, $r=n-2kw$ and $\theta=1-1/k$, use $R_i=\sum_j|B_{ij}|^2$. Jensen for the spectral probability measure of $BB^*$ in the unit basis vector gives $R_i^k\le ((BB^*)^k)_{ii}$. The cyclic integral of $\operatorname{Tr}K^r(BB^*)^k$ is absolutely bounded by $M^{2k}J_n$ by replacing each kernel by its nonnegative majorant. For $r=0$ omit the identity and pair Hilbert–Schmidt factors. The same works for columns $S_i$. Therefore
\[
 D^{-1}\sum_i x_i^{r/k}d_i^\theta R_i
 \le D^{-1}\Big(\sum x_i^r R_i^k\Big)^{1/k}
                     \Big(\sum d_i\Big)^\theta
 \le M^2\Big(\sum d_i/D\Big)^\theta .
\]
This is valid for every summable $d_i\ge0$ and eventual $k\ge2$. Dropping $r$ before applying the kernel estimate could leave an unbounded factor $J_{n-r}/J_n$.

**Attempt to break (5) above one.** Specialize now to $\lambda=(\operatorname{Tr}T^b/\operatorname{Tr}T^n)^{1/(n-b)}$, so $J_b=J_n$. For $\delta=(n-b)/2$, $d(x)=x^b(1-x^\delta)^2$, we have $\sum d(x_i)/D=2(1-e^{-Y_0/2})$. The log trace is convex by Hölder. For fixed right endpoint the midpoint defect decreases as the left endpoint increases, and for fixed left endpoint it increases as the right endpoint increases, by ordered secants. Hence the parity increase is safe and $Y_0\le Y$ before it.

At $u=b$ both outside exponents are at least $b$ eventually since $2b+2w+2h\le n$. For $0<m=\min(x_i,x_j)\le z=\max(x_i,x_j)$ the worst weight is
\[
 m^b z^{n-2w-b}(1-(m/z)^h)^2 .
\]
If $z\le1$, this is at most $d(m)$ since $\delta\ge h$. For $m\le1$, $d(m)\le m^r$ and hence $d(m)\le m^{r/k}d(m)^\theta$. If $z>1$, split $1-(m/z)^\delta=(1-z^{-\delta})+z^{-\delta}(1-m^\delta)$ and discard the negative part of the second summand. Squaring costs a factor two. The first term before this factor is bounded by
$z^{n-2w}(1-z^{-\delta})^2\le z^{r/k}d(z)^\theta$
using $n\theta+r/k=n-2w$. The other is bounded by $m^b z^{-2w}(1-m^\delta)_+^2$ and the preceding small-$m$ bound applies. A zero eigenvalue kills the weight at $b$. Summing over both marginals gives
\[
 0\le C_A(b)\le 4M^2[2(1-e^{-Y_0/2})]^\theta\le4M^2Y_0^\theta .
\]
Thus the $x_i>1$ and $r>0$ cases work together. No control of the entire joint slab law at separation $b$ follows from this calculation.

## 2. Spectral cuts and actual reconstruction

For (7), revert to a general scalar and partition **ordered pairs** on each cube. The partition stays fixed when drawing a chord in $u$.

* If $z>1$, the weight at every admissible $u$ is bounded by $z^{n-2w}$. Charge the larger eigenvalue using $d(x)=x^n1_{x>1}$. The row and column bounds give $2M^2V^\theta=o(1)$ at fixed times.
* If $z\le1$ and $m\le e^{-a\eta}$, the weight at $b$ is at most $m^b\le m^{r/k}(m^b)^\theta$. Charge the smaller eigenvalue with the indicated cutoff, costing $2M^2 U_\eta^\theta$. At zero use the entire $C_A(0)$. Hölder on these pairs alone at $u=th$, $s=th/b$, bounds their sum after normalization by $C_A(0)^{1-s}(2M^2 U_\eta^\theta)^s$. Terms present only at the zero endpoint can be kept there.
* Otherwise $m/z>e^{-a\eta}$, so the square costs $(1-e^{-\eta})^2(x_i^{2h}+x_j^{2h})$. Adding both powers restores $C_F(th)+C_F(th+2h)\le2M^2$ as an upper bound on the remaining positive sum before this small factor.

The order is essential. First take the mesh limit on successful meshes at each fixed selected period, then the unbounded selected periods, using upper limits for substitutes. The errors in the exponents must be uniform on those meshes for each fixed $\eta$. At fixed integer $t>0$, $s\to0$, $\theta\to1$, $s\log L\to t/c$ and $v^{1-s}\to v$ uniformly on $[0,4M^2]$. The middle class therefore costs at most $e^{-\gamma t/c}\limsup C_A(0)$. Send $\eta\downarrow0$ with the cap fixed, then remove the approximation error. Taking the chord across the slow class too would lose the rate. For (1) use the full chord from §1 directly.

**Scalar check for (8).** Write $F_p(b)=\sum_i x_i^b(1-x_i^h)^{2p}$, where the filter order $p$ here is distinct from the period index. Require both $F_p(b)/J_n\le L^{-\gamma+o(1)}$ and $J_{2n}/J_n\le L^{o(1)}$ at the same normalization with $1\le p=o(\log L)$. At $v=\sqrt{\log L}+\log^+(J_{2n}/J_n)$ rescale to $x'_i=e^{-v/n}x_i$. The new probability of $x'_i>1$ equals $\sum_{x_i>e^{v/n}}x_i^n/J_n\le e^{-v}J_{2n}/J_n$. On $x'_i\le e^{-a\eta}$ we have $x_i^h\le e^{-\eta+v/L}\le e^{-\eta/2}$ eventually. Consequently
\[
 U'_\eta\le e^{v(1-b/n)}(1-e^{-\eta/2})^{-2p} F_p(b)/J_n .
\]
Both losses are subpower. For a scalar determined by positive partition data one can always take $\lambda=(\operatorname{Tr}T^n/\operatorname{Tr}T^{2n})^{1/n}$, making $J_{2n}=J_n$. This fixes the long-period ratio only. Dropping the ratio condition altogether is unsound. At fixed regulator $n>b+2ph$, sending $\lambda\to\infty$ makes $F_p(b)/J_n$ arbitrarily small for **any** nonzero transfer. Conversely shrinking $\lambda$ can ruin the filter even on a single static state.

**Which physical space is controlled.** I checked the local [November source](https://github.com/yang-mills-group/OpenAI-YM-20261104/tree/c1bb5a5566b2bad9d593980d470439f815895317/lean) at `c1bb5a5566b2bad9d593980d470439f815895317` (Apache 2.0 with notices). The following uses declarations and the [published-run approximation argument](pressure-audit.md#obtaining-bounded-probes-on-the-published-run). I did no new replay of that construction.

1. Start with ordered positive-height words on common nested grids. The bounded replacement is an extra input on a specified run. `YM/MergeProof/South/FinalG.lean` (inTime), `YM/Next/UV_STRESS/Atom.lean` (Origin.honest) and `YM/Push/GRID_APPROXIMATION/Telescope.lean` (tariff) give the relevant single-cell and injective multi-cell statements. Split ordinary real and imaginary parts, use conjugate reflection with the prescribed star token and translate the very same bounded function. Refine the common grid inside each strict time margin. Each of the four terms at each fixed endpoint has distinct cell centers, including at zero gap. A slot of $F$ may coincide with a slot of $\tau_h F$ in their common enclosing slab. These are alternatives in a sum, never multiplied there. No estimate of the literal word at growing displacement is needed. `YangMills/FiniteVolume.lean` (fixedPeriod) permits the fixed separated points before the outer refinement. Extend beyond the grids by norm continuity of strictly ordered point vectors, as in the [word lemma](../proofs/window.md#2-why-the-point-words-see-the-physical-space).
2. Under the common adjoint, label coverage, ordered waves and cyclicity in `YangMills/{LatticeFields,VacuumReconstruction,Wightman}.lean`, the literal difference has measure $(1-e^{-E})^2\,d\mu_{\chi,W}$ for $E=\ell_0 H_{\chi,\mathrm{phys}}$ in spectral notation. The resulting **averaged** Laplace moment at each integer $t$ is bounded by $e^{-\gamma t/c}$ times its zeroth moment. By `Hierarchy.Reconstructed` in `YangMills/CorrelationHierarchy.lean`, each such moment is continuous before averaging over the full-support character measure. Approximate a continuous bump of $e^{-E}$ supported in a compact subinterval of $0<E<\gamma/c$ by polynomials. The approximation error is uniform across characters by bounded zeroth mass. Positive weight anywhere would give positive average and a slower decay, impossible as $t\to\infty$. This applies word by word, with no simultaneous almost-sure assertion. The multiplier has no positive zero, so totality annihilates the band in each phase.
3. W0 identifies the energy-zero projection with the vacuum by the forward cone and uniqueness of translation invariants. A finite positive edge still needs a nonvacuum vector. In the selected phase `Hierarchy.TraceTest` gives a centered label independent of the unit by its nonzero ultraviolet limit and centering. The labels are common and each `PhaseSource` is faithful. On a one-dimensional space every smeared field would be a translation-invariant scalar distribution, a multiple of integration, contradicting this independence. A nonzero vector orthogonal to the vacuum has positive mass in some finite $(0,N]$. The thermal test in isolation also passes on a rank-one projection, which has no positive edge. The other [Jaffe–Witten requirements](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6) remain separate.

## 3. Counterexamples and their limits

* For the two-state transfer with ratio $\rho=e^{-am}$, uniform stationary signs have joint probabilities $(1+\sigma\sigma' C(q))/4$. Thus $d_{\mathrm{TV}}=|\Delta C|/2$, and $C(q)=(\rho^q+\rho^{n-q})/(1+\rho^n)$. Both curvatures are asymptotic to $L^{-mc}$ after taking the mesh limit. At the half-$b$ endpoint the midpoint comparison costs $\sqrt Y/2$ asymptotically. A reading at a strictly positive fixed height adds twice that height to the separation and leaves the exponent unchanged.
* For $d_0-1=\lceil e^{3L/2}\rceil$ equal excited eigenvalues at unit energy, $f(t)=\log(d_0-1)-at+O(e^{-L/2})$ through $n$, while $f(2n-b)=O(e^{-L/2}L^c)$ in the mesh limit. The stated $Y_0$ and $Y$ follow. Tensoring in a massive bit adds its own curvature and preserves a nonzero observable excitation. The affine part alone need not have a nontrivial limiting thermal excitation.
* For a second bit of energy $(\log L)^{-\nu}$ with $\nu=1$ or $1/2$, the slow term in $F_p(b)$ is bounded by $(\log L)^{-2\nu p}$, the two terms with the massive bit by $2L^{-mc}$ in total. With $p=\lceil A\log L/\log\log L\rceil$ the rate follows for $2\nu A\ge mc$. Both $Y$ and $Y_0$ tend to $\log(1+e^{-c})$ at $\nu=1$ and are asymptotic to $e^{-c\sqrt{\log L}}$ at $\nu=1/2$. Any exact direct repetition cancels in the normalized moments. A slow bit becomes static in the fixed-time limit.
* In the local model, for each distinguished direction the longitudinal transfer sums the common color on a plane. This is the Gram matrix with entries $R,H$, hence eigenvalues $R\pm H$. A transverse transfer on this factor is the identity on the allowed ring configurations and zero on their complement. The number of allowed configurations is $(R+H)^s+(R-H)^s$ for ring length $s$. This explains why the factor independent of time period really is an integer multiplicity. With softened constraints the longitudinal crossing-color sum is a positive weighted Gram sum, and transversely the transfer sandwiches a tensor of positive equality replacements between equal diagonal factors. Every entry is strictly positive on the finite state space. At fixed regulator, continuity permits a common sufficiently small softening on any prescribed finite list of periods and the parent sign marginal. This yields no uniform ellipticity.
* The rational approximation to $H/R$ has the requisite accuracy since $2\operatorname{artanh}(H/R)/a\to m$ at fixed $L$. Spatial differences must use fixed **physical** shifts as in [packing](../proofs/log-packing.md). Each bit then has full support on the finite sampled patterns, so the nonzero difference polynomial has positive squared amplitude. A one-site shift tending to zero would fail this check. For $J=\lfloor\sqrt{\log L}\rfloor$ independent copies, after the mesh limit the single-bit contributions to $Y$ are $(1+o(1))L^{-c/j}$ uniformly for $1\le j\le J$ because $L/J\to\infty$ and $(\log L)/J\to\infty$. Their sum lies between the last term and $J$ times it up to relative $o(1)$. The dominated sign sum carries nonzero mass at each $1/j$, so no positive threshold survives. The factorized covariance violates Euclidean rotations and the static spatial variables fail the vacuum interpretation without further decomposition. These examples refute symmetry-only or transfer-only improvements. They do not establish sharpness for relativistic Wilson limits.
* A frozen sector can label phases, and restricting all probes to one massive tensor factor can miss an adjoining soft sector. The latter destroys totality. Deleting the soft sector from the trace would also destroy the stated path identity. Without full support, a character invisible to the averaging measure can violate the conclusion.

## 4. Further proposal for (8) using positive partition data

These are analytic sufficient bounds, independent of the preceding verdict. They use the **same** scalar throughout each comparison, with the $J_{2n}/J_n$ condition still in force. They avoid the order-$2p$ alternating sum. None is a uniform relative-error algorithm for an arbitrarily small moment.

### A. At most two triplets of ordinary short traces

Split $b=s_1+\cdots+s_p$ into integers $s_j\ge2$. The balanced split uses only $\lfloor b/p\rfloor$ and its successor. For $s$ in this list put
\[
 d_s=\log(J_s J_{s+2h}/J_{s+h}^2)\ge0,\qquad
 l_s=\log(J_{s+h}/J_s),\qquad
 W_s=J_s\left[\operatorname{expm1}(l_s)^2+
                 e^{2l_s}\operatorname{expm1}(d_s)\right].
\]
Then $W_s=\sum_i x_i^s(1-x_i^h)^2$. In the product of these nonnegative sums retain just the tuples with all indices equal. This proves
\[
 \boxed{\displaystyle
 \frac{F_p(b)}{J_n}\ \le\
 \frac{g}{J_n}\prod_{j=1}^p \frac{W_{s_j}}{g}}\ .                  \tag{A}
\]
Always take $g=1$ unless a common lower bound $g\ge1$ on the multiplicity of each contributing **distinct eigenvalue** is proved. For the refinement, group equal eigenvalues first. An eigenvalue of multiplicity $m$ contributes a factor $m^p/g^{p-1}\ge m$ on the retained diagonal. A large $J_n$ does not justify setting $g=J_n$.

For certified upper bounds one can directly use $|l_s|\le u$, $d_s\le v$ and $J_s\le B$, obtaining $W_s\le B[(e^u-1)^2+e^{2u}(e^v-1)]$. The costly precision now concerns a first ratio and a single log curvature per short period. Bounding $d_s$ by a poor estimate of order $|l_s|$ can lose the quadratic gain. One can upper bound $W_s$ independently at each period and add logarithms of the bounds. No large binomial coefficients occur.

**Nonvacuity and cost.** On the top-normalized massive and slow bits of §3, with $g$ identical copies, $W_s/g\le(\log L)^{-2\nu}+2e^{-mas}$. For balanced $s$ and that choice of $p$, this is at most $(\log L)^{-\min(2\nu,mc/A)+o(1)}$ in the ordered limits. Since $g/J_n\le1$, (A) recovers the full $L^{-mc+o(1)}$ for $2\nu A\ge mc$. Thus even upper errors of the same order in each $W_s/g$ are affordable. In contrast, resolving the alternating sum from independent enclosures of the long traces may require absolute accuracy of order $L^{-mc}$ or smaller after dividing by $J_n$. The price of (A) is evident for $N$ degenerate massive excitations and one top state at eigenvalue one with $g=1$ used in the bound. The bound overcounts by exactly $N^{p-1}$. For many-body spectra the short traces themselves can also be enormous. The test need not improve the existing trace-count route in that regime.

### B. Open partition functions that do not count each frozen copy

Reserve $s\ge2$ and write $b=s+2pr$ with integer $r\ge1$. For example take $r=\lfloor(b-2)/(2p)\rfloor$. Use the positive open partition kernels $K^r$ and $K^{r+h}$. Suppose a symmetric nonnegative majorant $G$ satisfies
\[
 |K^r(x,y)-K^{r+h}(x,y)|\le G(x,y),\qquad
 \int G(x,y)u(y)\,dy\le q u(x)
\]
for a finite strictly positive measurable weight $u$, almost everywhere in slice Haar measure. For positive kernels $A=K^r(x,y)$ and $B=K^{r+h}(x,y)$, an upper bound $v(x,y)$ on $|\log(A/B)|$ gives $G=(A+B)\tanh(v/2)$, with the trivial $A+B$ allowed when a kernel vanishes. Such a bound can use a direct comparison of open path weights. No subtraction of many closed traces is involved.

For this choice of reserve the symmetric Schur test gives $\|K^r(I-K^h)\|\le q$. Indeed integrate $G(x,y)|f(x)f(y)|$ and use the arithmetic mean of $|f(x)|^2u(y)/u(x)$ and its transpose. Consequently
\[
 \boxed{\displaystyle
 \frac{F_p(b)}{J_n}\le\frac{J_s}{J_n}q^{2p}}\ .                    \tag{B}
\]
This needs no spectral multiplicity information. A direct sum of identical copies keeps $q$ unchanged with the repeated weight and cancels from $J_s/J_n$. For a stochastic bit of energy $E$ the absolute row sum of the difference is $e^{-Ear}(1-e^{-E})$. For a tensor product of two bits telescoping the product and using unit row sums bounds $q$ by the sum of the two costs with $u=1$. With the same slow bit and the indicated choice of $r$, $q\le (\log L)^{-\nu}+e^{-mar}$, $J_s/J_n\le4$, and (B) again gives the full exponent. Bounding a maximum over all slice endpoints or dealing with extensive $J_s/J_n$ could be prohibitive on Wilson cubes. A weighted integral estimate, or a genuinely sharper argument, is required there.

### C. A direct positive loop bound without the reserve

The preceding choice can force $s$ to be microscopic, where $J_s/J_n$ is exceptionally costly. Split $b=\sum_{j=1}^{2p}r_j$ instead, $r_j\ge1$, preferably balanced. With $A_j=K^{r_j}$, $B_j=K^{r_j+h}$, write $C_j=A_j+B_j$ and choose $0\le g_j(x,y)\le1$ so that $|A_j-B_j|\le C_j g_j$ pointwise. One may use the hyperbolic tangent bound above, assigning zero on a common zero. Define a positive probability measure on cyclic slice lists by
\[
 d\pi=Q^{-1}\prod_{j=1}^{2p} C_j(y_j,y_{j+1})\,dy_j,\qquad
 y_{2p+1}=y_1,\qquad
 Q=\sum_{i=0}^{2p}\binom{2p}{i}J_{b+ih}.
\]
Every factor is a sum of two open partition functions. Expanding the positive product makes $\pi$ a mixture of ordinary periodic slice marginals, with one optional extra $h$-step interval on each segment and weights proportional to the appropriate $J$. On the other hand the trace of the ordered product of the differences $A_j-B_j$ equals $F_p(b)$ by commutation. Taking absolute values **after** integrating each open block gives
\[
 \boxed{\displaystyle
 \frac{F_p(b)}{J_n}\le
 \frac{Q}{J_n}\,\mathbb E_\pi\prod_{j=1}^{2p}g_j(y_j,y_{j+1})} .     \tag{C}
\]
The integrals close at least two Hilbert–Schmidt factors. The joint estimate needs no independence assumption on the seams. A weaker bound uses only individual two-slice marginals by Hölder, replacing the expectation by $\prod_j (\mathbb E_\pi g_j^{2p})^{1/(2p)}$. This loss can be substantial for rare endpoint pairs. Log convexity gives $Q\le 4^p\max(J_b,J_{b+2ph})$, where $4^p=L^{o(1)}$. The bound is unchanged by any number of identical disjoint copies. With the exact absolute ratios on a top-normalized bit it is equality, since $A_j-B_j$ is a positive multiple of the sign projection and all signs telescope around the cycle. For the tensor of the two bits, the positive cyclic integral is at most four times the product of the maximum absolute row sums, by bounding each diagonal entry by the row sum. Balanced lengths give the same rate as (B). Thus (C) can use averaged open comparisons, with neither a residual microscopic partition function nor a supremum over boundary conditions. It can still be loose when kernel signs cancel along a cycle.

**Why precision cannot disappear in general.** Even for two strictly positive bit transfers of masses $m$ and $2m$, all top-normalized ordinary traces at lengths at least $b$ differ by at most $L^{-mc}$, whereas $F_p(b)/J_n$ has exponents $-mc$ and $-2mc$ for $p=o(\log L)$. Uniform data intervals wider than this difference can contain both sets of traces. The shorter lengths or additional endpoint information in (A)–(C) are substantive new inputs.

## 5. Verification and prior art

**Small exact regression.** I used single-threaded Python integer and rational arithmetic on $(n,b,w,h)=(24,6,3,2),(28,8,3,1),(29,9,3,2),(33,9,4,3)$. Let $H_{ij}=(-1)^{\operatorname{popcount}(i\mathbin{\&}j)}/2$ for $0\le i,j<4$ and $K=H\operatorname{diag}(1,2/3,1/4,0)H$ times $2/3,1,3/2$ in turn. Use $B_{ij}=(K^w)_{ij}(((d i+2j)\bmod7)-3)/3$ in the slice basis for $d=1,2,3$. For all 36 cases I checked both Jensen and trace bounds on rows and columns, and the commutator identity against the three translated traces at all 684 admissible gaps in total. I also checked $(C_A(b)/4)^k\le[2(1-U)]^{k-1}$ using the strict rational upper enclosure $U=(1+\lfloor10^{40}\sqrt{J_{(b+n)/2}^2/(J_bJ_n)}\rfloor)10^{-40}$ by integer square root. For each transfer and $p=1,2,3$, I verified (A) with balanced split and $g=1$ in 36 tests and (B) with the maximum absolute row sum in the 33 tests with $r\ge1$. For all 36 filter tests I also verified (C) with balanced lengths and exact absolute ratios, including the positive binomial normalization, by multiplying the signed, entrywise absolute and sum kernels separately. These finite checks supplement the algebra. They are neither Lean proofs nor Wilson estimates.

The root fidelity formula is [Zanardi et al., v1, (6)](https://arxiv.org/pdf/quant-ph/0612008v1#page=3) and [You, Li and Gu, v2, (14)](https://arxiv.org/pdf/quant-ph/0701077v2#page=4). For the classical positive-kernel estimate see [Toland and Williams, J. Funct. Anal. 160 (1998), 543–560](https://doi.org/10.1006/jfan.1998.3319). The existing [short-trace argument](../proofs/log-period.md) and [phase audit](log-period-audit.md) supply the project setting. The references support those ingredients only. No priority claim, external text or redistributed third-party code. The proposed comparisons (A)–(C) merit independent challenge before use. None supplies a continuum construction, an identification of the ultraviolet theory or the missing infrared input.

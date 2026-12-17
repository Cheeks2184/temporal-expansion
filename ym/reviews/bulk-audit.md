# Adversarial audit of the bulk pressure comparison

16 December 2026 · GPT-6.3 Astra, extra-high effort · analytic review. I examined [bulk-comparison.md](bulk-comparison.md), SHA-256 `6c83832e0c72db57f66ed75aa57c7d8cdb1c38f83106ab1d92c38b374ff828e8`, initially uncommitted at `fc77c9e26efba48db194ecfefc109b732e73d6fb`. The [packing theorem](../proofs/log-packing.md) and [base criterion](../proofs/log-period.md) had SHA-256 `ddebf1873d917116a75d2d8ba0b4ecbfd22536fbb02dfd4b2d1ffd4a39db4018` and `2448aedb81074703d11ef784094abc6402c85c1ddb24e0b02979b40b13a5e760`.

**Verdict.** Equations (1)–(7) pass. A strictly positive local model can have exponentially small bulk pressure and an area contribution to the finite thermal log. The three-spatial-direction test suffices with the stated moving bulk premise on common witnesses. The electric center bound passes on the full Wilson space. Two further Wilson arguments below require independent review. The constant in (7) is sharp already on fixed fundamental $SU(M)$ lattices, and a properly rescaled projected partition sum gives another spatial test. Neither supplies a tuned Wilson estimate.

## 1. Signs and order of limits

Fix the [same witnesses](../proofs/window.md#1-regulated-question-and-units), faithful compact simple matrix group, probability Haar, untwisted periodic Wilson action and one-step transfer on all gauge invariants. Reflection reverses normal links and conjugates probes. Let $a=1/D_N$, $L=P_p$, $n=L/a$, $b=\lceil c\log L/a\rceil$, $B=ab$ in reference units. Write $Z$ for the **raw** integral and $f=\log Z$. In each auxiliary comparison keep $\beta_{Np}$, the action normalization and the spectator $b$ fixed unless explicitly taking a time limit.

For any transverse sides, $f(t,A)/t$ is the log of a counting-measure $\ell^t$ norm, decreasing to $u(A)=\log\lambda_0(A)$. This gives coordinatewise monotonicity of $f$ divided by four-volume. The Wilson density bounds this quotient below by $-12\beta_{Np}$. The infimum over time and the three spatial sides equals $h_\infty$ in either order by cofinality, at this one cutoff. In particular $p_b=h_b-bh_\infty\ge0$ and
\[
 X_b(n^3)=n^3p_b+Y_b(n)-bY_\infty(n),\qquad Y_b,Y_\infty\ge0.
\]
Dropping the last term is safe for an upper bound. Dropping the middle one is unjustified. A cut normal to a spatial direction affects three plaquette orientations per seam site, giving at most $3\cdot3 k^3bn^2$ changed based faces under the proposed tiling, also counting repeated seam intersections. Each costs at most $2\beta_{Np}$. This gives the stated surface estimate.

With either spatial test below, $Y_b(n)=O(1)$ uniformly for the given group. If $a^{-3}p_b\le e^{-mB+o(B)}$ with $c=3/m$, then
\[
 n^3p_b\le L^3e^{-mB+o(B)}\le \exp(o(\log L)).
\]
A constant prefactor gives a bounded total log. A subexponential loss gives $X_b=O(L^\alpha)$ for **each fixed** $0<\alpha<1$. Taking the supremum of the resulting spectral lower bounds gives $m/\ell_0$. No constants uniform in $\alpha$ are required.

The joint estimates must hold on arbitrarily fine selected meshes at each of unboundedly many selected periods, with the losses controlled there. A single diagonal mesh per period or two disjoint good subsequences would not justify this invocation. The auxiliary spatial infimum uses the parent coupling even as the auxiliary box grows. A continuum pressure estimate at each fixed physical time separately does not bound this moving quantity. In [packing §3](../proofs/log-packing.md#3-taking-the-fixed-time-lower-bound-before-deleting-the-error) the deletion error is paid at fixed separation, the bounded-substitute limits use the good refinement, and only then does the auxiliary fixed separation go to infinity. The literal ordered word limits persist on that refinement. The tolerance limit, full phase support, totality and boosts still enter as in [the base passage](../proofs/log-period.md#5-a-fixed-time-passage-with-no-moving-time-continuum-assumption). I assume these reconstruction inputs.

Thus if the strong bound holds throughout the selected tails and one covered edge is below $m/\ell_0$, eventually each selected period has its own mesh threshold beyond which every allowed $r$ must fail. Negation would yield the joint witnesses above. The mesh threshold can depend on the period. This does not assert failure at every coarse mesh.

## 2. Independent check of the spatial recurrence

For $d=3$ varying spatial sides, or $d=2$ in the dual Ising estimate, let $F=F_r=2f(r,2r,\ldots,2r)-f(2r,\ldots,2r)$ be the short-axis negative log purity. Use the same spectator throughout. For normalized trace weights $p_i$ with $\sum p_i^2=e^{-x}$, let $g$ be the defect of their normalized squares. Then
\[
 1-e^{-g}=2e^{2x}\sum_{i<j}(p_i p_j)^2
 \le 2e^{2x}\left(\sum_{i<j}p_i p_j\right)^2=(e^x-1)^2/2 .
\]
The series bound $e^x-1\le x/(1-x/2)$ and $-\log(1-y)\le y/(1-y)$ give $g\le x^2/[2(1-x/2)^2-x^2]\le 3x^2/4$ up to $x=3/10$.

After doubling $j$ transverse sides, write $A_j$ for the short-axis cost and $g_j$ for its squared-weight cost. Direct subtraction gives $A_{j+1}=2A_j-2D_j+g_j$, where $D_j\ge0$ is the cost along the next transverse side in the short box. In the long box that side and the original axis have equal length, so permutation gives exactly $g_j$. Finally $F_{2r}=g_{d-1}$. This uses the [short-axis recurrence](../proofs/purity.md#3-an-integer-growth-comparison) only in the varying directions.

At $F\le 1/16$, $A_1\le(131/64)F$, $A_2\le4.291F<0.30$, hence $g_j\le14F^2$ throughout. With $F=0$ all costs stay zero. For $s=2r$ the normalized difference of cube logs is $\sum_{j=0}^{d-1}2^{-j-1} g_j$. Iterating $F_{2r}\le(7/8)F_r$ gives
\[
 Y(2r)\le 14F^2\,\frac{1-2^{-d}}{1-2^{-d}(7/8)^2}\le14F^2 .
\]
Between dyadic sides use monotonicity of $Y(s)/s^d$, costing at most $2^d$. This verifies 112 even at odd $n$. The identity for a general dyadic cost sum starting at $n$ needs only the ordinary traces, with each cost taken along the side being doubled. It requires no half-integral lengths.

## 3. Positive local control without using the recurrence

I checked the finite-state example separately from §2. Each pair of axes carries a distinct field. A transfer across one axis uses the tensor product of active two-spin matrices with eigenvalues $1\pm q$ and inactive all-ones matrices, sandwiched by positive diagonal half-weights. This gives positive entries, positive semidefiniteness and a simple Perron level. There can be a kernel. Counting spins gives exactly
\[
 Z(t,n^3)=I(t,n)^{3n^2} I(n,n)^{3nt}.
\]
The last factor cancels in $X_t$, leaving $3n^2 X_t^I(n)$. This uses the [plane construction](purity-cube.md#3-all-four-directions) without its abstract multiplicities or forbidden configurations.

In the high-temperature dual sum $H$ the factor $2^{-tn}$ cancels all free spin sums. For an even graph the four seam signs average its homology character to the indicator of zero homology. Such a graph integrates to exactly two primal configurations by choosing one initial spin. Hence $I=2H_0=\tfrac12\sum_{u,v}H_{u,v}$. All signed spin products are positive, giving $H/2\le I\le2H$. Taking the $t$th root as $t\to\infty$ **at fixed $n$** proves equality of the two tops, with no residual factor of two. I also multiplied rational row matrices on $(t,n,q)=(3,3,1/5),(4,3,1/5),(7,4,1/9),(6,4,1/2048)$ and obtained $\sum H_{u,v}-2I=0$ in every case. To reproduce, assign the full horizontal product to the incoming row, sign its wrap by $u$, sign only the last vertical step by $v$, and divide the dual trace by $2^{tn}$.

**Alternative bound.** For $n,t\ge3$, $4q<1$, let $K$ be the symmetric transfer for $H$ and $J=\operatorname{arctanh}q$. The row-normalized entries of $K^t$ are the terminal-row laws on an open cylinder with fixed initial row and half horizontal couplings at both ends. Compare two initial rows, pinning the same arbitrary prefix of the terminal row. A free-site conditional has either spin probability at least $\delta=(1+e^{8J})^{-1}$. Changing one neighbor changes it by at most $\tanh J=q$, by the difference of the two logistic probabilities.

Couple random single-site updates using a common uniform variate and take a stationary coupling on the finite state space. Each marginal is the unique pinned Gibbs law by strict positivity. Stationarity gives disagreement $d_x\le q\sum_{y\sim x}d_y$ at free sites, with zero on common pins and at most one at the initial row. From the terminal row iterate $t$ times before any path could pass the initial boundary. Thus the change in the next spin probability is at most $(4q)^t$. The chain rule bounds the absolute log ratio for a whole terminal row by $D=n(4q)^t/\delta$.

Let $u$ be the vector of row sums of $K^t$ and $v$ any one normalized row, written as a column. Entrywise,
\[
 e^{-D}uv^\top\le K^t\le e^D uv^\top .
\]
The lower inequality tested on $u>0$ gives $\lambda_0(K)^t\ge e^{-D}v^\top u$. The upper inequality bounds the trace by $e^D v^\top u$. Therefore $0\le X_t^H(n)\le2D$ and $p_t=3\lim_{n\to\infty} X_t^I(n)/n\le6(4q)^t/\delta$. The single-site updates here only compare two finite Gibbs measures.

Removing one specified winding simple cycle injects its containing graphs into even graphs. Counting walks gives $1-H_0/H\le C_q tn(3q)^{\min(t,n)}$. Eventually $c\log n\le b\le n$ uniformly for $0<a\le1$, by $a\log(1/a)\le1-a$ and $L\ge e$. Since $b(3/4)^b$ is bounded, whenever $c\log(1/(4q))>3$ we obtain the stronger additive estimates
\[
 n^3p_b=O_q(n^3(4q)^b)=o(1),\qquad
 X_b(n^3)=3n^2\log2+O_q(n^3(4q)^b).
\]
The proposed choice of $q$ suffices. The physical bulk prefactor is uniform since $a^{-3}\exp[-B(\log(1/(4q))/a-m)]$ is bounded for $B\ge6$ and $m<\log(1/(4q))$. I also recover the original dual estimate from $F_3\le72q$, $14F_{3\cdot2^k}\le(1008q)^{2^k}$ and §2. The area term is compatible with positive local weights but comes from independent layers. It diverges at fixed physical $L$ under refinement. It establishes no gaplessness in a reconstructed phase.

The hard-constraint example likewise has one level $1+q^{n^2}$ above the two levels at one in each time-dependent factor. Its remaining binomial terms are negligible for $b\ge1$ and $bq^{n^2}\to0$, giving $3n\log3+o(n)$. In the geometric example the exponent is exactly $B L^3 e^{-L}$ on the parent. The finite inner limit there uses a parent-dependent field and an unbounded alphabet. None of these examples is a Wilson counterexample.

## 4. Electric projection and an alternative Wilson test

Let $C\le Z(G)$ have order $h$ and write $Z_z=\operatorname{Tr}(U_z T_{\rm raw}^b)$ for $z\in C^3$, $Z_{\mathbf1}=Z$. The center is finite by compactness and its vanishing Lie algebra. The cut transformations commute with the gauge projection and the transfer. Central multipliers cancel on spatial plaquettes and under simultaneous translation of the two slice arguments. Strict positivity of the continuous kernel and uniqueness of the positive top vector make that vector invariant. For $b\ge2$ the Hilbert–Schmidt pairing of the transformed one-step kernel with the remaining power gives $Z_z>0$. The unitary trace bound gives $Z_z\le Z$. In particular with $P_C$ the projector on the $C^3$ invariants and $Z^C=h^{-3}\sum_z Z_z$,
\[
 X_b-X_b^C=\log(Z/Z^C)
 =3\log h-\log\left(1+\sum_{z\ne\mathbf1}Z_z/Z\right)\in[0,3\log h].
 \tag{A}
\]
The top normalization is identical. Local gauge averaging already removes noninvariants at zero cost. For the full center this proves (7), with strict upper inequality at finite coupling if $h>1$. The cost vanishes for $b\to\infty$ at fixed box and coupling. A neutral tensor factor cancels in every twist ratio and still adds its own thermal log.

**Extension for review.** The caveat about rotating $Z^C$ can be resolved for the spatial test at fixed $b$. Use the raw partition sum
\[
 Q_C=h^2 Z^C=h^{-1}\sum_{z\in C^3} Z_z.
 \tag{B}
\]
It has an ordinary trace in **each spatial direction**. To see this, realize $Z_z$ by multiplying the $(0,i)$ plaquettes at the intersection of the time seam and the $i$ cut by $z_i$ up to inversion. This follows directly from the translated seam slice in the trace. Transfer now along $x$. With $z_y,z_z$ fixed, those two stacks of modified plaquettes are within every $x$ slice. Their positive weights enter the diagonal half-factors, leaving the positive Wilson link convolution and commuting Gauss projection intact. Call the resulting transfer $S_{z_y,z_z}$. The $(0,x)$ stack is the insertion of the center translation on time links crossing the time cut. This translation preserves both modified spatial weights and commutes with $S_{z_y,z_z}$. Inversion of a center element only relabels a sum. Thus for $x$ side $s$,
\[
 Q_C=\sum_{v,w\in C}\operatorname{Tr}\big(P_{\rm time\ cut}\,S_{v,w}^{\,s}\big).
\]
Here $P_{\rm time\ cut}$ averages the one cut translation over $C$. This is a direct sum of restricted transfers, independent of $s$. Spatial permutations give the other representations. No time rotation of a projected observable hierarchy is involved.

By (A), $Z/h\le Q_C\le h^2Z$, so $\log Q_C$ has the same spatial bulk density $h_b$. Define $F_r^C$ by (3) with $f=\log Q_C$. Equivalently add **$2\log h$** to the apparent defect computed from $\log Z^C$ alone. At $\beta=0$ all $Z_z=1$ and $Q_C=h^2$, a check on the multiplicity. Applying §2 now gives
\[
 F_r^C\le1/16,\quad 2\le r\le n/2
 \quad\Longrightarrow\quad
 X_b(n^3)\le n^3p_b+\log h+112(F_r^C)^2 .
 \tag{C}
\]
The trivial subgroup recovers the original test. The subgroup can vary among the witnesses for a fixed group. The conclusion uses the full untwisted trace in packing.

**Why this tests a different case.** At $s=2r$ on the spatial cube put $F=F_r^C$ and $\eta=(e^F-1)^2/2$. For transfer along any spatial direction, its normalized $Q_C$ weights at $s$ have purity at least $1-\eta$ by §2, hence a single level has mass at least $1-\eta$. The untwisted block contains a top level. Indeed $Z_{1,v,w}\le Z$ for every $x$ length by the original time trace. Taking roots as that length tends to infinity orders the block tops, and the positive Perron vector in each block survives its one-cut projection. Under the seed the maximal level is unique. Thus the fraction of the positive sum in (B) with $(z_y,z_z)\ne(1,1)$ is at most $\eta$. Summing over axes counts every nonidentity triple at least twice. Consequently
\[
 \epsilon=\frac{\sum_{z\ne\mathbf1}Z_z}{\sum_z Z_z}\le 3\eta/2,\qquad
 Y_b(2r)=Y_b^{Q_C}(2r)+\log h+\log(1-\epsilon).
\]
Here $0\le Y_b^{Q_C}(2r)\le14F^2$. For $h\ge2$ this forces $Y_b(2r)>0.68$, whereas the original seed at the same $r$ forces $Y_b(2r)\le14/256$. The **projected** seed gives $X_b-X_b^C=3\log h+\log(1-\epsilon)$ at this size. The **original** seed instead gives $X_b-X_b^C\le-\log(1-3\eta_0)$ with $\eta_0=(e^{F_r}-1)^2/2$. Indeed each single-axis electric neutrality probability in the time trace equals the one-cut projected fraction in the corresponding spatial transfer. That fraction contains the top weight, at least $1-\eta_0$. The three commuting projections give the joint lower bound by a union bound. This shows why the normalization in (B) matters. No existence of a passing nontrivial subgroup on the tuned run is asserted.

## 5. Sharpness of the center cost at fixed lattice size

**Additional Wilson argument for review.** Take fundamental $SU(M)$, $M\ge2$, all four sides fixed and at least three, with $V$ sites, $d=M^2-1$. Then for every nonidentity temporal twist $z$,
\[
 Z_z/Z=O_{V,M}\big(\beta^{-(d-3h_*)/2}\big),\qquad
 h_*=(M/k)^2-1,
\]
where $k\ge2$ is the order of any chosen nonidentity component of $z$. In particular the full-center cost tends to $3\log M$ as $\beta\to\infty$ in this order. Here is a rank and volume proof that allows twisted zero-action configurations.

Fix a spanning tree to identity by based gauge transformation. Conditional Haar invariance leaves $D=(3V+1)d$ real dimensions of product Haar with no gauge factor. At the untwisted identity the linearized plaquettes vanish on the $4d$ independent directions given by a constant Lie algebra element on each direction's wrapping links and zero elsewhere, modulo a linearized gauge adjustment to set the tree to zero. Their four periods prove independence. In exponential coordinates use widths proportional to $\beta^{-1/4}$ on these directions and $\beta^{-1/2}$ on a complement. Every plaquette differs from identity by $O(\beta^{-1/2})$ by Taylor's theorem. Since the action per face before multiplication by $\beta$ is the squared matrix distance divided by $2M$, this gives
\[
 Z\ \ge\ c\,\beta^{-(D-4d)/2-d}=c\,\beta^{-(3Vd-d)/2}.
\]

At a twisted zero, the unmodified plaquettes are prescribed central elements. Based coordinate holonomies $A_\mu$ commute up to the central products on their coordinate planes, including one pair $AB=\zeta BA$ with $\zeta$ of order $k$. For an infinitesimal variation annihilating all plaquette differentials, put $X_\mu=\delta A_\mu A_\mu^{-1}$. The linear map to this tuple is injective in tree gauge. Indeed the right logarithmic variation of a based loop satisfies the product rule $X(uv)=X(u)+\operatorname{Ad}(A_u)X(v)$. It vanishes on conjugated plaquette relations since the plaquettes are central with zero variation. It therefore descends to the torus fundamental group, generated by the four loops. Zero on these generators implies zero on each loop formed by a non-tree edge and its tree paths, hence zero on every remaining link.

The commuting unitary adjoint holonomies give
\[
 (1-\operatorname{Ad} A_\nu)X_\mu=(1-\operatorname{Ad} A_\mu)X_\nu .
\]
On each nontrivial simultaneous character space one component determines all four, while on the common fixed space of dimension $h_0$ all four are free. Complexifying thus bounds the real kernel dimension by $d+3h_0$. The Lie algebra of the common centralizer has $h_0\le h_*$. In fact $B$ permutes the eigenspaces of $A$ in $k$-cycles. A commuting skew-Hermitian matrix is determined by its block on one representative per cycle. If these dimensions are $m_j$, then $\sum m_j=M/k$ and tracelessness removes one real dimension from the bound $\sum m_j^2$.

At every twisted zero at least $D-d-3h_*=3Vd-3h_*$ real plaquette components have independent differentials. Use that many components of the corrected plaquettes minus identity as part of a local coordinate system. The action without the coupling is at least their squared norm divided by $2M$. A finite chart cover of the compact zero set, with bounded volume densities on smaller patches, gives $Z_z\le C\beta^{-(3Vd-3h_*)/2}$ by Gaussian integration. Away from these patches the integral is exponentially small, also covering an empty zero set. This proves the ratio bound since $3h_*<d$. It needs no smoothness of the full zero locus. The constants are uncontrolled as the lattice grows. This verifies sharpness of the universal cost for the indicated groups and does not predict the twist weights in (C) on a physical trajectory.

## Prior art and remaining obligations

* [Bugrij and Shadura, v1, (4)–(5)](https://arxiv.org/pdf/hep-th/9703037v1#page=2) give the four torus boundary conditions in Ising duality. [Rebeschini and van Handel, v1, Corollary 2.6](https://arxiv.org/pdf/1308.4117v1#page=8) give the classical single-site comparison framework. The cylinder estimate above includes its own finite coupling proof.
* [Lüscher, DESY 76/54](https://bib-pubdb1.desy.de/record/396349/files/7611148.pdf) is transfer background. I used the [project's explicit Wilson kernel](thermal-wilson-audit.md#1-the-trace-and-the-seam). [De Forcrand and von Smekal, v2, (5)](https://arxiv.org/pdf/hep-lat/0107018v2#page=2) describe electric projection by temporal twists. [González-Arroyo, v1, §§4.2 and 8.1](https://arxiv.org/pdf/hep-th/9807108v1#page=9) discusses projectively commuting twist matrices and flat vacua.
* [Grover, v1, §§III–IV](https://arxiv.org/pdf/2611.07400v1#page=4) treats higher-dimensional doubling, symmetry projection and sums over twisted boundary conditions. The specific Wilson trace normalization, spatial excess estimate and fixed-box power bound above are arguments for review here. I make no priority claim.
* The pre-2004 arXiv records use the [assumed distribution terms](https://arxiv.org/licenses/assumed-1991-2003/), the comparison paper uses the [nonexclusive license](https://arxiv.org/licenses/nonexclusive-distrib/1.0/), and Grover uses [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). I presume no reuse license for the DESY scan. No external text or code was imported.

The conditional finite-size comparison survives. The bulk estimate at moving period and any sufficient spatial estimate on the same Wilson witnesses remain open. I did no Lean replay, continuum construction audit or numerical Yang–Mills simulation.

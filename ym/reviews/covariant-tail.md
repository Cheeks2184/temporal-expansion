# The bottom of the covariant lattice Laplacian

**Statement-first independent investigation, GPT-6.3 Astra, 16 December 2026 (Chicago).** I received the question about the expected integrated density of states (IDS) for the Wilson and matched retained laws. I did not use a PI proof of this question. I worked against the existing ledger and earlier dependencies at `4c0803ebd59d530b501e8a9992b5e69d0a7ab743`. These are original analytic arguments for review. The uniform retained lower bound in §§4–7 in particular needs separate scrutiny. The matched claims take the reported construction and specified estimates as inputs. No new kernel replay.

**Verdict.** I get, with constants independent of $X,s$ in the indicated families,
\[
 c s^{-2}\log(1/(Xs))\ \le\ -\log N_X(s)\ \le\ C s^{-2}\log(1/(Xs)),
 \qquad 0<Xs\le c_0<1.                                           \tag{1}
\]
This implies the proposed fixed-$X$ comparison. The upper bound on the IDS and the fixed-$X$ lower bound use very little about either law. The uniform lower bound on the IDS needs more. In the Wilson case a map collapsing an inner cube avoids a boundary loss. In the retained case I use the actual quadratic matching identity, an estimate on the compulsory signed sum, and a local Gaussian integral. Simply connectedness can be avoided in the latter estimate by surrounding whole clusters of large faces, with a polynomial size cost. This does **not** give exponential spatial localization on a quotient.

## 1. Laws, spectrum and two box tests

Fix compact connected simple $G$ in the given faithful unitary Wilson realization of dimension $d_0$, chord $r(U)=\|1-U\|_{\rm HS}/\sqrt{d_0}$ and price $r^2/2$. Write $g=\dim_{\mathbb R} G$. Haar is probability, one coordinate per positive link, reverse by inversion, one plaquette per base and increasing axis pair. Take either

* any stationary infinite-volume Gibbs law for the Wilson specification with weight $\exp(-X\sum_p r(U_p)^2/2)$, $X\ge2$, or
* the ordinary stationary law at depth $k$ obtained from the [matched history](coarse-information.md#1-law-and-order-of-quantifiers), $X=\widehat\beta_k=\bar\beta+b_G\log D_k$, at sufficiently large $k$. Start on side $P_pD_N$ at $\beta_{NpN}$, block to $k$ with the actual kernels, take the selected cutoff accumulation at each period, then the period accumulation on fixed windows. Constants may depend on the fixed run. Fixed earlier stops with $X\ge2$ can be included by adjusting constants, using §2.

The first class is nonempty by periodic compactness and continuity of the finite-range specification. No ergodicity is required. Fix a continuous unitary $\rho:G\to U(d)$, $d\ge1$, with no fixed vector except zero. It can be reducible and need not be faithful. On $\ell^2(\mathbb Z^4;\mathbb C^d)$ use $D_i u(x)=\rho(U_i(x))u(x+e_i)-u(x)$, $L=\sum D_i^*D_i$, $0\le L\le16$. Set
\[
 P=1_{[0,s)}(L),\qquad N_X(s)=d^{-1}\mathbb E\operatorname{tr}P(0,0).
\]
Here and below $s$ is in lattice units. This is a gauge-invariant spectral average, with Borel measurability by continuous approximation. Compression to increasing cubes gives the same expected density measure weakly, by testing powers and discarding the fixed-width boundary for each degree. The estimates also hold for the closed upper endpoint. No continuity assumption at $s$ is needed. No reflection, choice of vacuum or transfer generator enters these definitions.

For a cube $Q$ with $V$ vertices let $\lambda_Q$ denote the bottom with **only internal edges** in the form. Then
\[
 N_X(s)\le 2\Pr(\lambda_Q\le 2s).                                \tag{2}
\]
Indeed, sum the internal energies of all columns of $P$ over $Q$. Their expectation is at most $V\mathbb E\operatorname{tr}(LP)(0,0)\le Vs d N_X(s)$ by stationarity. For each direction the expected trace on a positive edge is that of $D_i P D_i^*$ at its base, equal by translation and cyclicity to the expected diagonal trace of $D_i^*D_i P$. The total squared mass of the restricted columns is $\operatorname{Tr}(1_Q P 1_Q)\le dV$ and has mean $dVN_X(s)$. On $\lambda_Q>2s$ it costs at least $2s$ times this mass. This proves (2).

Conversely let $R=\lceil A/\sqrt s\rceil$ and let $F_Q$ mean that in some vertex gauge all internal links on an $R$-by-$R$-by-$R$-by-$R$ vertex cube have chord $\le a\sqrt s$. For fixed sufficiently large $A$ and small $a>0$,
\[
 N_X(s)\ge \Pr(F_Q)/(2dR^4).                                      \tag{3}
\]
Use the normalized scalar Dirichlet sine product times a fixed unit vector in that gauge, zero outside. The free energy is $8(1-\cos(\pi/(R+1)))$, and squaring the triangle inequality bounds the new energy by twice this plus $8C_\rho^2 a^2s$, since $\|1-\rho(U)\|\le C_\rho r(U)$. Crossing edges cost exactly their scalar value. Make the total $\le s/2$. The trial vector then sees at least half its mass in $P$, so the trace on the cube does too. This works sample by sample. The existence event is closed by compactness of the gauges.

## 2. One free direction and a tree of approximate vectors

The one-link densities needed here are mixtures of positive smooth densities $w$ with
\[
 \operatorname{osc}\log w\le C X,\qquad
 (\log w(v\exp(tY)))''\ge -C X\|Y\|^2.                             \tag{4}
\]
It suffices to condition on the other links of any fixed window. For Wilson use the six staples and mix out the remaining exterior. For a retained link condition on the last predictions including the shared tags. The noise density is proportional to $\exp[-\kappa\beta_{Np,k+1}r(vQ_e^{-1})^2/2]$, with fixed $\kappa>0$ and $\beta_{Np,k+1}\le 2\widehat\beta_{k+1}\le4X$ eventually. Inequalities for conditional probabilities survive posterior averaging. At a fixed stop the finite-window densities converge uniformly along the weak accumulations, since these mixtures of products have common bounds and equicontinuity in the outputs. This also transfers the inequalities. For several varied links, before mixing, the second derivative bound along simultaneous geodesics is $-CX\sum\|Y_e\|^2$ by product form or bounded plaquette incidence.

For unit $z$ choose a unit Lie generator $Y$ with $\|d\rho(Y)z\|\ge b>0$ uniformly. Otherwise compactness would give a unit vector killed by every generator, hence fixed by connectedness. On a segment of length $2h$, $h=b'/\sqrt X$ with $b'$ sufficiently small, the curve $\rho(v\exp(tY))z$ has pairwise distances $\ge b|t-t'|/2$ by Taylor's formula. For any target $w_0$ the set $E=\{v:\|\rho(v)z-w_0\|\le u\}$ therefore occupies length $\le C u$ along any such segment. Symmetric averaging in (4) gives
\[
 w(v)\le C h^{-1}\int_{-h}^h w(v\exp(tY))\,dt .
\]
Integrate on $E$, use right Haar invariance and the length bound on the translated segment. Thus every one-link conditional satisfies
\[
             \Pr(E\mid\text{other links})\le C\sqrt X\,u.           \tag{5}
\]
A supremum bound on the full density followed by a Haar tubular volume estimate would generally lose powers of $X$.

Use (2) with side $m=\lfloor b_0/\sqrt s\rfloor$, $b_0$ small. On its event take a section with squared mass $V=m^4$ and energy $\le2s V$. Its norms have scalar Neumann energy at most this, so their mean-square deviation from 1 is $\le C m^2s$ by the product path Poincaré inequality and mean square one. In particular an arbitrarily small fixed fraction of vertices have norm outside $[1/2,2]$ if $b_0$ is small.

Fix any spanning tree, and condition on its links. Gauge this tree to identity, using just those links. Round every vector in this frame to the $\sqrt s$-mesh in $\mathbb R^{2d}$. The integer tree increments of the rounded field have total squared length $\le C_d V$. Thus there are at most $e^{C_d' V}$ rounded fields, uniformly for small $s$. Indeed bound the root count by $(1+C\sqrt{V/s})^{2d}$ and sum $\exp(-\sum |n_e|^2)$ over all integer increments, paying $e^{C_dV}$. Arbitrary choices of a different unit vector at every site without this entropy estimate would lose the tail.

There are $4(m-1)m^3-(V-1)$ nontree edges. After dropping edges touching the exceptional vertices and those with original error above $B\sqrt s$ for a large fixed $B$, at least $V$ remain for large $m$. On each, the rounded vectors have norms at least $1/3$ and satisfy the transport equation within $C\sqrt s$. For fixed rounded data and a specified subset the constraints each involve just one nontree edge with fixed endpoint rotations. Divide by the transported vector's norm and apply (5) successively, by conditioning, without independence. Taking the union over fields and subsets gives
\[
 \Pr(\lambda_Q\le 2s)\le e^{CV}(C\sqrt{Xs})^V .
\]
Shrinking $c_0$ proves the lower bound on $-\log N_X$. This avoids the incorrect inference that individual small eigenvalues of a plaquette defect require its holonomy to be close to identity. In the adjoint representation every single holonomy has a fixed direction.

For the reverse bound at fixed $X$, (4) gives $\Pr(F_Q)\ge(e^{-CX}c s^{g/2})^{4R^4}$ by forcing links in the original gauge. This already proves the fixed-$X$ result for both laws. It gives only $C s^{-2}(X+\log(1/s))$ on $-\log N_X$ when $X$ varies.

## 3. Uniform Wilson lower bound

Use a cube $B$ of side $m$ in bonds. Fix all tangential boundary links and vary the free links (at least one endpoint strictly interior). The [axial integral comparison](../proofs/wilson-moments.md#1-uniform-comparison-up-to-a-factor-of-two) uses
\[
 q=4m(m-1)^3-(m-1)^4
\]
remaining links after fixing the interior forest. Its proof through (3) there uses only a faithful compact matrix group, with no topological hypothesis. In particular, for $E(B)=\sum_{p\subset B}r(U_p)^2/2$ and minimum $a_B$, one has $\mathbb E[E(B)\mid\text{exterior}]\le2a_B+C m^4/X$. Taking all free links equal to one shows $a_B\le C m^3$. Stationarity and $m\to\infty$ at fixed $X$ now give $\mathbb E r(U_p)^2\le C/X$ for every orientation.

Take $m=4R$. There is a uniformly Lipschitz lattice map $B\to B$ fixing the boundary and collapsing the central half to the center. In centered coordinates with $u=\|x\|_\infty$ take zero for $u\le R$ and $2(u-R)x/u$ otherwise, rounded to nearest lattice vertices. Send edges to fixed coordinate paths between images, preserving actual boundary edges. Every face becomes a loop of bounded length bounding a bounded number of squares in $B$ by sorting steps and cancelling. Pull back the old links by these paths. The new field has the prescribed boundary, flat central half and expected action $\le C m^4/X$ by the product inequality, Cauchy–Schwarz and the single-face mean bound. There is no need for bounded multiplicity of the collapse. With probability at least $1/2$ the boundary therefore admits such a filling of cost $\le C' m^4/X$.

Gauge this filling by the interior forest. In the remaining $q$ coordinates integrate over balls of radius $a'\sqrt s$ about it. All resulting fields satisfy $F_Q$ on an inner $R$-cube and have cost $X E(B)\le C m^4$, by bounded incidence. The numerator is at least $e^{-C m^4}(c s^{g/2})^q$. The denominator is at most $(C X^{-g/2})^q$ by axial elimination, integrating successive plaquettes using bi-invariance. Forest variables have Haar mass one in both integrals. This proves (1) by (3), including for central quotients and arbitrary stationary mixtures. An arbitrary rough fixed boundary need not admit this cost. Charging it directly at $X m^3$ would fail near $s\asymp1/X$.

## 4. A uniform coercivity fact for the matched quadratic action

Here are the additional inputs for the retained lower bound. Use the [November tree at c1bb5a55](https://github.com/yang-mills-group/OpenAI-YM-20261104/tree/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM), Apache 2.0 with notices, and write paths relative to its `lean/YM/`. I checked the following interfaces in the local checkout.

* Use $E$ from `Integration/WilsonGraphPaperCorrelations.lean`, `construction`, and the run $E.\mathrm{paths}$. [The receipt audit](specific-fisher-homogeneous.md#1-checking-the-actual-inputs) identifies both the selected history and its separate stage prices. I use `RG/History.lean` (especially `Rep.eval`, `Conv` and `Transfer`), `RG/Block.lean` 39–74, `Gauge/MatrixGroup.lean` 116–132 and `OPE/Therm/Law.lean` 31–69 for the normalization, positivity, output kernels and translation rule. The full density is gauge invariant by the block covariance and the bare law, extending each coarse gauge to finer sites.
* Crucially, [RunFormalChain.fromRun](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/Integration/RunFormalChain.lean#L19-L32) gives a chain **for this very run**. [Bulk.Sequence](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/Comparison/RG02/Bulk/Sequence.lean#L29-L68) gives `keeps` and `peak`. See `PCalc/Loop.lean` 102–111 and [PCalc/Chart](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/PCalc/Chart.lean#L21-L110) for the actual unclipped terms, stationary chart, and equality of jets. Merely assuming a selected history and a normalized zero-momentum symbol would not give the argument below.

Write $K_j(A)$ for the second directional derivative at identity of `mainTerm` on level $j$ along the link exponential with one-form $A$, in the normalized real trace metric. Use counting norms. It consists of the signed-channel average of the direct curl square and the squares of the linear transport rows applied to the curl. Curvature differentiates to curl and transport derivatives multiply zero. Cubic and quartic terms vanish through second order. There is no running coupling or loop term in $K_j$. I claim
\[
                   K_k(A)\ge c_\kappa\|dA\|_2^2.                     \tag{6}
\]
Here $d$ on forms denotes the ordinary forward exterior difference. Constants are independent of period, parent depth and stop.

Indeed $K_N(A_N)=\|dA_N\|_2^2$ by `peak`. For any $A_j$ take the tangent $A_{j+1}$ of the fine lifting along the actual stationary chart in `keeps`, at any one allowed forest and tag list. For existence see `Progress/STATIONARY_SCENES/Frames.lean`, `exampleTree`, and the center tags in `RG/Patch.lean`. These charts start at zero. The first derivatives of the fine action and of the penalty at the flat pair vanish. Thus `ClassicalMatch` at order two gives exactly
\[
 K_j(A_j)=K_{j+1}(A_{j+1})+\kappa\|Z_j\|_2^2,
 \qquad Z_j=A_j-Q_j A_{j+1},                                      \tag{7}
\]
where $Q_j$ is the derivative of the prediction. No assertion about a global minimizing saddle is needed.

For clarity, from `RG/Patch.lean` 55–180 and `RG/Block.lean`, at identity the minimizing frame is the identity and has an invertible Hessian on rooted variables (the sum of all squared pair differences, with root fixed). Compactness, uniqueness there and the implicit function theorem give the smooth branch. The bond minimum has the same property, with Hessian identity since the weights sum to one. The strict branch tests hold in a neighborhood. The bond predictor derivative is the weighted mean of connector derivatives. Hence $Q_j$ is the average of straight $L_j$-link sums plus an exact gradient from the two weighted endpoint frames. Here $L_j=D_{j+1}/D_j$ and the offset distribution is the $J_{j+1}$-fold convolution of the uniform centered $L_j$-box. The same site frame enters all incident links, which is essential for the gradient. The straight operator takes gradients to gradients by telescoping. Its curl is the weighted sum of plaquette sums over the corresponding $L_j$-squares.

Under composition from $r$ to $k$ the straight operators thus sum along lines of length $M=D_r/D_k$ with a common random offset. Its law modulo $M$ is uniform in all four coordinates. One independent uniform box digit from each stage gives a complete residue system in mixed radix, and the other independent digits preserve uniformity. Consequently this composite operator $B$ satisfies
\[
          \|B A\|_2\le M^{-1}\|A\|_2,\qquad
          \|d B A\|_2\le\|d A\|_2 .
\]
For each fixed line or square displacement, summing the offset average of a squared entry over output sites gives $M^{-4}$ times its fine sum. Cauchy–Schwarz gives factors $M^2$ or $M^4$ respectively on squared norms. This includes the identity case and remains exact on the periodic grids. Expanding (7) in the fields modulo gradients now gives
\[
 \|dA_k\|_2\le\|dA_N\|_2+C\sum_{j=k}^{N-1}(D_k/D_j)\|Z_j\|_2 .
\]
Here one uses the bounded norm of the lattice curl on each transported noise after the line estimate. The squared coefficients form a bounded geometric sum since every block factor is at least three. Cauchy–Schwarz and telescoping (7) prove (6). This is a real-space use of the block filters, related to [the construction manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf) §8.3, equations (8.2)–(8.3). I did not assume a uniform ellipticity constant from an estimate with stage-dependent constants.

## 5. Changing cold boxes in the presence of distant flags

Work first on each finite retained torus of period $n$ sites with $N>k$. Let $\ell=\log X$, $f=X^{-1/2}\ell^{12}$, $t=X^{-1/2}\exp((\log\ell)^2)$ and $h=\lceil f^{-1/2}\rceil$. All statements below concern sufficiently large $X$. Use the following inputs from [the shell proof §2](../proofs/coarse-shield.md#2-what-is-used-from-the-construction) and its [source audit](coarse-shield-audit.md#5-direct-november-input-audit), **before** any simply connected repair. These inputs apply to the admitted connected global forms.

1. The positive density has form $p(V)=\mathrm{const}\ e^{-S(V)} W(V)$, with $S$ the regular action including the masked remainder, and $W$ the forced sum with exact coverage of the vertices of all faces above $t$. For the regular action the per-site absolute read sum with diameter weight $e^{\lambda\operatorname{diam}}$ is at most $C X(1+\ell)^{12}$, $\lambda\ge c(1+\ell)^{-8}$. For the forced labels the absolute per-site hit bound with connected hull size weight $e^{3\theta H}$ is at most $\theta/8$, $\theta=c(1+\ell)^{-8}\le1/16$, taking $c$ small. Include the final flag reads in the footprints. Changing links with endpoints in $b$ sites changes $\log W$ by at most $u b$, $u=C X(1+\ell)^{12}$, by the regular bound and (4) on the full density. This uses positivity at **complete** configurations.
2. Call faces above $f$ hot. For any prescribed list of $m$ distinct faces the chance all are hot is $\le e^{-K m}$, $K=2\ell^3/3$. This is [ReplicaChessboard.purchased](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/Integration/WilsonThermalReplicaChessboard.lean#L61-L86), `OPE/Therm/Rite.lean` 14–15 and the [array reduction](coarse-flags.md#1-witness-normalization-and-prior-results). Keep a largest base residue and plane class for the common pitch $\le\ell^2$, at most $6\ell^8$ classes, and pay $4\ell^{11}$ per retained entry.

**Repair on a quotient.** Join hot faces whose bases have periodic maximum distance at most four. For each connected hot cluster of $j$ faces use a box of radius $10j+10$ around one of its bases. Exclude for now any cluster of size $\ge n/100$. The excluded probability tends to zero as $n\to\infty$ at fixed $X$, by the bounded-degree connected-set count $n^4 C^j$ and the array estimate. Each remaining box is embedded, after lifting across a seam if needed. Use one global partition into coarse boxes of widths $[h,2h]$. Mark the coarse boxes hitting any of these cluster boxes, plus all neighbors including corner contacts. Take components by closed contact. Their vertex footprints $B_i$ are disjoint and connected. With $b_i=|B_i|$,
\[
                  b_i\le C X\sum_{\text{clusters in }i} j^4.        \tag{8}
\]
Indeed each cluster selects $O((1+j/h)^4)$ boxes of $O(h^4)$ sites each. The selected box neighborhood of one cluster is connected.

The relative flux issue is real. For the universal compact cover with finite central kernel $\Gamma$, choose oriented lifts of links. On every cold face take the central discrepancy $z$ between its lifted product and the small lift of its product downstairs. On hot faces extend $z$ arbitrarily as a $\Gamma$-valued two-cochain. Use additive cochain notation. Its coboundary $\delta z$ vanishes on cold three-cubes by a local corner-tree gauge and near-identity lifts. The contributions on three-cubes incident to each hot cluster are separately closed since all incident hot faces in any one four-cell are in the same cluster. Each contribution is therefore a dual one-cycle with $\Gamma$ coefficients inside its embedded box, well away from its boundary. It bounds a dual two-chain there, by contractibility of the rectangular dual subcomplex (allow two extra layers inside the stated margin). Subtract the corresponding primal two-cochains from $z$. The result is closed and agrees with the old discrepancies on every interface. This handles possible global closed flux without asking that the corrected cocycle be globally exact.

By [the relative criterion and its proof](plaquette-healing.md#5-nontrivial-central-quotients), each marked component can now be filled keeping all interface links, with chords $\le C/h^2<t$. In detail one divides lifted boundary links on each cell by a one-cochain trivializing the corrected cocycle there, fills in the cover, and restores the cochain. Process the missing cells in increasing dimension retaining all prescribed links. The input bound is $f\le4/h^2$, so constants in the scale-$h$ filling are fixed. In the simply connected case the entire cochain step can be omitted. The repair radius here grows with cluster size. A uniformly bounded radius per hot face is obstructed on quotients. No local dependence of the repair on distant interfaces is needed below.

**Roots with sparse surroundings.** Set $\sigma=3\theta+\log(16/\theta)$ and $\delta_*=\theta/[8(\sigma+2u)]$. Say a site $x$ passes if every connected site set $T\ni x$ obeys
\[
                     \sum_{i:B_i\subset T} b_i\le\delta_* |T|.       \tag{9}
\]
Apart from the global exclusion above, failure at a fixed root costs $\le e^{-c\ell^3}$. To see this, a failure of (9) forces for some $j$ at least $m\ge1$ different clusters of size $j$ with representatives in $T$, $m\ge\eta_j|T|$, where $\eta_j=c\delta_* X^{-1} j^{-6}$. Otherwise (8) and summation of $j^{-2}$ contradict failure. A depth-first traversal from $x$ orders their representatives with total graph travel $\le2m/\eta_j$. The number of possible lists is at most $(C e^2\eta_j^{-4})^m$, by summing $e^{-\eta_j d}$ at each step. The shapes rooted there cost at most $C^{jm}$ by bounded degree, including plane choices. Keep only disjoint lists of actual faces and pay $e^{-Kjm}$. The logarithmic overhead per representative is $O(\ell+\log j+j)$, absorbed by $Kj/2$. Sum over $j,m\ge1$. A footprint intersecting the root would itself violate (9), so passing roots lie outside every repair.

**Signed comparison.** Let $V'$ change only links with endpoints in a set $A$ of passing roots, with all affected plaquettes below $t$ in both fields. Use the same original repairs, with the same restored subsets, in the two configurations. They do not meet $A$, their interface links agree, and the demands in each restoration subset are identical. For the finite set $D$ of repair indices form
\[
     P=\sum_{S\subset D} x^S W(V^S),\qquad
     Q=\sum_{S\subset D} x^S W((V')^S),
\]
with square-zero variables, keeping exactly $S$ unfilled. Both constant terms equal one. In the [rooted logarithm estimate](../proofs/signed-locality.md#3-why-the-new-logarithm-is-local) use just **one copy**, no sources. For each prescribed site the absolute sum in either logarithm over clusters with a footprint hitting it, weighted by $e^{-\sigma b(S)+\theta H}$, is at most $\theta$. This follows from the same primitive-atom and hard-core component bounds (9) there with one copy dropped. Here $H$ is total hull size including defects. Clusters without a read hit in $A$ cancel in $\log Q-\log P$. All others have connected hull union containing a passing root and the charged footprints, so $b(S)\le\delta_* H$. Thus
\[
                  \sum_S |[x^S](\log Q-\log P)|e^{u b(S)}
                         \le 2\theta |A|.
\]
This coefficient norm is submultiplicative. Extract $x^D$ in $Q=\exp(\log Q-\log P)P$, using $[x^{D\setminus S}]P/[x^D]P\le e^{u b(S)}$, and reverse the roles. This proves
\[
                  |\log W(V')-\log W(V)|\le2\theta |A|.             \tag{10}
\]
The absolute size of the forced sum alone would not bound this ratio. I use the pointwise density identities of the selected history, including at the centers of the fillings.

## 6. The local volume comparison

Use any specified collection of disjoint vertex cubes $B$ of side $m$ in bonds, $c\sqrt X\le m\le C X^2$, embedded in a sufficiently large torus. Let $V_*$ be their total vertex count. Say that a cube is good for the **old** field if all its sites pass (9) and all plaquettes within distance $10w$ of the cube have chord at most $f$, where $w=\lceil\ell^{12}\rceil$. Include the global exclusion of §5. Each individual cube fails with probability $\le X^{-4}$ for large $X$ and then sufficiently large period, by union bounds. No assertion about simultaneous success on a macroscopic fraction by independence is needed.

Fix the exterior of the free links of these cubes. If there is an old configuration good on all these cubes, choose a common replacement $V^0$ determined just by that exterior as follows. Subdivide each cube boundary into cells of sides $[h,2h]$. The small-curvature boundary can be gauged to link distances $O(1/h)$ by [the interface construction](../proofs/plaquette-healing.md#2-put-small-links-on-a-three-dimensional-interface). On a quotient its discrepancy cocycle on the three-sphere is exact since $H^2(S^3;\Gamma)=0$, so perform this step upstairs. Extend the gauge arbitrarily into the interior. In that gauge taper the boundary connection to identity over an **inward collar of thickness $h$**. More explicitly, in the collar of width $2h$ project radially to the boundary and round, using bounded paths for neighboring images and the actual boundary edge on the boundary. This is uniformly Lipschitz before rounding since $m\gg h$. Multiply the short path logarithms by a cutoff falling from one to zero over distance $h$, exponentiate, and use identity deeper in. On every collar square the signed sum of the uncut logs is $O(h^{-2})$ by the bounded-loop filling and product estimate of [the collar argument](../proofs/plaquette-healing.md#3-fill-the-connection-in-that-gauge), and cutoff variation costs $O(h^{-1})O(h^{-1})$. Undo the gauge. Thus the replacements have chords $O(f)$ on faces, are gauge-flat deeper than $2h$, and leave the exterior fixed. This works for all old fields on the good section with the same boundary. Only existence for each conditional integral is needed.

Let $q$ be the total number of remaining free links after the large-cube forests of §3, so $q=3V_*+O(\sum_B m^3)$. I get the section estimate, with Haar $dV_{\rm free}$,
\[
 \int_{\text{all chosen cubes good}} p(V)\,dV_{\rm free}
                 \le p(V^0)e^{C V_*} X^{-g q/2}.                    \tag{11}
\]
The density here is the full density with the exterior fixed. The following details address the possibility that the direct part of the effective action alone loses powers of $\log X$.

**Regular terms.** In the regular-action difference one may discard long terms at cost $o(V_*)$. For the rows truncate walks at length $w$ before squaring. The row coefficient sum with exponential length weight (rate $\ge10/\ell$) is $O(\ell)$, by `RG/PathActions.lean` and `OPE/Therm/Request.lean` 12–28. In a pair of walks of total length $a$ the number of placements per changed site is $O((1+a+\ell^2)^4)$, including the selector, which by clipping reads only to radius $O(\ell^2)$. Thus after paying this polynomial, $X$ and row budgets, the discarded hit sum tends to zero. Use the same length cutoff on atoms with their summed leg lengths and the diameter cutoff $w$ on the regular remainder using §5. The remaining cubic, quartic, loop and masked remainder terms in the difference cost $o(V_*)$. Indeed at each affected anchor their total bound is
\[
 C\{X\ell(t^3+t^4)+2\exp((\log\ell)^2)t^2+X^{-11/10}\}=o(1)
\]
by the [masked bounds](coarse-flags.md#2-extensive-energy-bound-with-the-correct-denominator). There are $O(V_*)$ such anchors. All short direct and row terms near the changes use cold curvatures $\le C f<t$ in either field, and their selectors retain the rows. The action on the replacement from these terms is zero deep inside and bounded by $C X(1+\ell)^2 f^2$ per face near the collar, including the external strip of width $O(w)$. This costs $O(V_*)$ since $(h+w)\ell^{26}/\sqrt X\to0$. The old corresponding direct and row terms are nonnegative.

**Old local integrals.** In the strictly interior vertices of each cube pack adjoining disjoint vertex boxes of side $b=\lceil\ell^{20}\rceil$ to within a leftover strip of width $O(b)$. Retain from the old nonnegative action just the truncated quadratic terms rooted at distance at least $3w$ from each small box boundary, using actual pulled root positions in each signed channel. Their reads lie inside the small box. One may include every such term in the comparison, since the corresponding new terms were charged above, even when a term happens to be unchanged. Denote the retained sum, including the factor $\beta=\beta_{Npk}\in[X/2,2X]$, by $B(V)$. Equations (10) and the regular comparison give
\[
                    p(V)\le p(V^0)\exp(C V_*-B(V))
\]
on the good section.

For integrating this last bound, gauge **each small box separately** along a corner axial tree containing all direction-one edges, with the other tree edges in its first-coordinate bottom face. The change from the internal edge variables to tree coordinates and gauge-fixed nontree links preserves product Haar. Every retained term is invariant under that change of frame by covariance of curvature and transport. Only the within-box cold restrictions need be kept for the integral. On these restrictions the axial gauge brings all links within $C b f$ of identity, by commuting one step along the ordered coordinate path with direction one last. Use Lie logs $A$ on the nontree links. Haar density per link is bounded above by a fixed constant. Linearize the retained expression into a sum of squares of linear forms with the same coefficients. The error including $\beta$ is $o(1)$ per anchor, uniformly on the integration set. Indeed a plaquette linearization costs $O((b f)^2)$ in the curvature and a walk of length $w$ costs $O(w b f)$ in transport. The row coefficient sum is $O(\ell)$, so the squared-energy error is bounded by $X\operatorname{poly}(\ell) f^3=o(1)$, also for the direct price in the smooth chart.

Integrate the log variables of directions $2,3,4$ with both ends at least $6w$ from the small box boundary. At fixed other variables the linearized expression is a squared affine norm in these variables. Its homogeneous quadratic part is bounded below by $cX\|dA_{\rm in}\|_2^2$, with $A_{\rm in}$ extended by zero to the actual torus. Indeed for this variation the truncated linear rows vanish at every omitted root. In the counting two-norm each omitted walk tail has operator norm $\le C\ell e^{-10w/\ell}$ from curls to rows, by translation isometry and the coefficient sum. Thus truncation changes the full quadratic form by $o(1)\|dA_{\rm in}\|_2^2$ before multiplication by $\beta$. Now apply (6). This is a bound on **variations supported inside**, so it incurs no cost from cutting off a large axial field at a patch seam.

The right side dominates $cX\sum_{i=2}^4\|\partial_1 A_{{\rm in},i}\|_2^2$. On each line the differences from the preceding entry including the initial zero give a triangular matrix with unit diagonal. Hence the Gaussian integral, extended to the entire varied space **after** linearization, is at most $(C X^{-g/2})^{q'}$ where $q'$ is the number of varied links. Completing the affine square leaves a nonnegative minimum. Integrate all remaining links against probability Haar, using log Jacobians only for those actually varied. Summed over boxes,
\[
              q'\ge q-C V_*\left(w/b+b/\sqrt X\right).
\]
The deficit times $\log X$ is $O(V_*)$. This proves (11), without a $\log\log X$ loss per site in the negative log. In particular the small box gauge here evaluates the integral of a bound and leaves the large-cube boundary conditions unchanged.

**Lower mass near the center.** Return to the large-cube interior forests and fix the $q$ gauged links of $V^0$ as centers. Integrate over balls of radius $a'\sqrt s$ there. With $a'$ sufficiently small the resulting fields satisfy the gauge closeness event on each core obtained by trimming $3h$ boundary layers. In these forest coordinates the density is still its full value with tree links fixed, by gauge invariance at the strictly interior vertices. The integrated density is at least
\[
                   p(V^0)e^{-C Xs q}(c s^{g/2})^q .                 \tag{12}
\]
For each component of the last noise use the lower second derivative bound along the simultaneous log displacement, average the two opposite displacements, and use inversion symmetry of Haar balls. Integrate, then mix. This step does not require an upper bound on the Hessian of the log of the mixture, or estimating a noisy center via an absolute row coefficient sum.

Compare (12) to (11) on each exterior, with zero right-hand contribution if its good section is empty. Integrating over exteriors yields
\[
 \Pr(\text{all specified cores gauge-close})
 \ \ge\ e^{-C V_*}(Xs)^{gq/2}
           \Pr(\text{all specified cubes good}).                    \tag{13}
\]
The event on the left is a cylinder. The good-section event on the right was only used in finite volume.

## 7. From polynomial boxes to every $s$

If $R=\lceil A/\sqrt s\rceil\le T=\lceil X^2\rceil$, take one cube with $2R$ bonds per side. Its core contains the required trial cube and its good probability is at least $1/2$. Equations (13) and (3) give the asserted bound.

If $R>T$, partition the $R$ vertices on each axis into $j=\lfloor R/T\rfloor$ intervals of common size $m+1=\lfloor R/j\rfloor$ and fewer than $j$ unused vertices. Each resulting four-cube has between $T$ and $2T$ vertices per axis. Of $J=j^4$ cubes the expected number failing is at most $J X^{-4}$. With probability at least $1/2$ at most $J/X$ fail. There exists a deterministic subcollection covering at least $(1-1/X)J$ cubes with joint good probability $\ge2^{-J-1}$ by a union over subsets. Apply (13) to this one collection. The number of internal trial links outside the union of the successful cores' internal link sets is at most
\[
                   C R^4\{1/X+(h+1)/T\}\le C'R^4/X .
\]
On the cores' event choose witnessing gauges separately and complete the gauges arbitrarily elsewhere. Conditional on those core links each remaining link can be forced into the required ball in those gauges at cost at most $CX+C\log(1/s)$ in negative log by (4). One can choose gauges measurably by compact selection, or apply the uniform conditional density comparison for all target balls in each fixed section. Thus this last cost is $\le C R^4(1+\log(1/(Xs)))$. The choice of subset need not persist under a limit, since the conclusion is the same lower bound for $F_Q$ alone. That closed cylinder event passes through both weak accumulations, first at fixed period with room and then in the period limit for fixed $k,s$. Combining with (3) proves (1). No moving-window passage in the construction limits is required.

## 8. Objections, limits and prior work

* **Invariant sectors and stationarity.** A trivial summand contributes its dimension fraction times the free IDS, of order $s^2$ from $4\sum_i\sin^2(p_i/2)$ near zero. This destroys (1). Stationarity alone also allows the flat field. The Wilson specification or the matched history is material. Phase mixtures present no difficulty for (2)–(3) or for the stationary Wilson estimate. I have used the ordinary matched law, without asserting a separate retained lower bound on every conditional component.
* **What final noise alone cannot do.** On $SU(2)$ in the defining representation take constant predictions $i\sigma_1,i\sigma_2,I,I$ in the four directions (Pauli matrices), optionally gauge-randomized by independent Haar vertices. Add independent translated trace noises with coefficient $X$. This stationary law satisfies (4). Each noiseless $12$ square has holonomy $-I$. In a Neumann cube as in §2, tile disjoint $12$ squares covering all but $O(m^3)$ vertices. If all four link errors on one square are below a sufficiently small constant, the holonomy defect on every unit vector is at least one. Transporting a section around that loop bounds its base norm by the sum of its four edge errors. The low-energy event therefore forces a fixed positive fraction of these squares to have a large noise, by the norm estimate of §2. Conditionally on the predictions these disjoint events are independent and each costs $\le C e^{-cX}$ by the quadratic Haar lower bound on the noise normalizer. Thus (2) gives $N_X(s)\le\exp(-c X s^{-2})$ for large $X$ and small $s$. Taking $s=X^{-2}$ rules out the uniform lower bound based just on the noise. This is neither of the Wilson laws in (1).
* **No spectral gap for this operator.** Even the fixed-$X$ finite-energy bound of §2 ensures arbitrarily many disjoint near-flat trial cubes almost surely. For each fixed size the chance of missing the event on $j$ disjoint cubes is at most $(1-p)^j$ by successive conditioning for some $p>0$, and one may then take countably many sizes. Nonzero parallel sections have constant norm and are not in $\ell^2$. Thus zero is the almost sure lower edge with no zero eigenvector. For the normalized annealed diagonal heat trace $H_X(T)$, the inequalities $e^{-Ts}N_X(s)\le H_X(T)\le N_X(s)+e^{-Ts}$ with $s=(\log(T/X^3)/T)^{1/3}$ give
  \[
      -\log H_X(T)\asymp T^{2/3}(\log(T/X^3))^{1/3}
      \quad\text{as }T/X^3\to\infty .
  \]
  All fixed inverse moments of the expected local spectral measure exist. No eigenfunction localization theorem follows.
* **Physics.** $T$ here parametrizes the heat semigroup of an auxiliary Euclidean covariant operator on colored sections. The physical Hamiltonian comes from time translations on a reflected gauge-invariant space with its vacuum projection removed. Tensoring the probes with an unobserved gapless system would leave the IDS unchanged. At mesh $a_k=\ell_0/D_k$ and fixed positive inverse length squared $\lambda$, the unrenormalized count per physical four-volume $d a_k^{-4}N_X(a_k^2\lambda)$ tends to zero by the upper estimate since $X=O(\log D_k)$. This assertion uses the infinite law separately at each $k$. It does not identify a continuum colored Laplacian, justify a subtraction or exchange of limits, or establish or exclude a physical Yang–Mills gap.

**Prior art checked.** [Nakamura, Ann. Henri Poincaré 1 (2000), Theorems 1–2](https://link.springer.com/content/pdf/10.1007/PL00001016.pdf) treats scalar magnetic phases on $\mathbb Z^2$ with independent plaquette fluxes and a lower small-ball hypothesis. He obtains the double-log exponent $-1$ and a one-square energy inequality. [Klopp, Nakamura, Nakano and Nomura, Ann. Henri Poincaré 4 (2003), §§1–2](https://link.springer.com/content/pdf/10.1007/s00023-003-0147-3.pdf) study a paired-flux two-dimensional model, including a positive spectral edge and additional localization estimates under their hypotheses. [Greensite et al., Phys. Rev. D 71 (2005)](https://arxiv.org/pdf/hep-lat/0504008) investigate localization of low covariant Laplacian modes numerically in several $SU(2)$ representations. These are relevant precedents for the questions, with different hypotheses or conclusions. I found no direct statement of (1) for the present laws in these sources. No priority claim. The external papers were consulted for scope, with no source files imported.

**Verification boundary.** I checked the scalar norm, gauge dimension, line and square normalization, relative flux and limit-order steps analytically and inspected the specified pinned definitions. I did not replay the external proof or numerically infer a tail. The two most consequential independent checks still needed on this argument are the application of the exact quadratic jets to the old-box integral and the use of the polynomial-size repairs for the full signed ratio. The fixed-$X$ argument and the Wilson bound require neither step.

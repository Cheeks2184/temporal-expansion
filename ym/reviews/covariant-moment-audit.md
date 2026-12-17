# Audit of the covariant Green moment scale

**Disposition, 16 December 2026.** I find no blocking error in [the screening argument](covariant-screening.md), SHA-256 `caa4fd7dc3afa63b02581f67cdbf0ca21ff3f4259e74c914f7a59867778fa60c`. Its all-moment bound (1) passes for the specified bare laws and, conditional on the selected history, the retained laws. It applies to the sum of norms of the **lazy** walk kernels. The power of the logarithm and the crossover are necessary up to constant factors for every stationary bare Wilson law when $q\ge X^2$, already for the norm of the Green matrix on the full grid. The fixed-$X$ lower test in the draft by itself would leave a gap when $X$ grows.

This is an independent GPT-6.3 Astra analytic review for [ledger CG](../LEDGER.md). I saw the proof under review. The [other Green proof](../proofs/covariant-green.md) serves only to compare conclusions. Sections 3–6 below give reviewer arguments for separate scrutiny. For periodic bare limits §5 gives the matching $\sqrt X$ obstruction even at the first moment, using a short-square argument from a concurrent draft. Thus the entire scale is necessary on this subclass. For arbitrary stationary DLR states I have the large-moment obstruction above. Section 6 distinguishes the additional input for a sharp joint lower bound on the matched retained law from what the last noise alone supplies. No numerical inference, Lean replay or certification of the external construction.

## 1. Which density and which inverse?

Fix the connected compact simple group, faithful unitary action $\sigma$ of dimension $d_0$ and fixed continuous unitary probe $\rho$ of complex dimension $d>0$, with no nonzero invariant vector. The Wilson price is $s(g)=1-\operatorname{ReTr}\sigma(g)/d_0$, once per base and increasing pair of axes, against probability Haar on positive links. Reverse by inversion. On the unit four-grid take $D_i u(z)=\rho(U_i(z))u(z+e_i)-u(z)$, $L_U=D^*D$ and $P_U=1-L_U/16$. Compress with zero exterior, keeping the diagonal of $L_U$ equal to eight. Write $P$ for the scalar lazy walk, $g$ for its Green function with factor $1/16$, $G_U$ for the matrix Green function with that factor and $H_U=16^{-1}\sum_n\|P_U^n(x,y)\|_{\rm op}$. Length is $r=|x-y|_\infty$ in sites. The claimed bound is
\[
 \|H_U\|_q\le C(1+r)^{-2}e^{-cr/S_q},\qquad
 S_q=\sqrt X+\left(\frac{q}{\log(2+q/X^2)}\right)^{1/4},
 \quad X\ge2,\quad 1\le q<\infty .                                  \tag{A}
\]

* For the bare DLR specification at $\beta=X$, six plaquettes touch each link. The second log derivative along simultaneous link exponentials with velocities $A_e$ is bounded below by $-C X\sum_e|A_e|^2$ using bounded price derivatives and the square of a sum of at most four speeds. No stationarity enters (A). Periodic local limits at fixed $X$ obey this specification by continuity. They also furnish stationary examples.
* I checked the local [November source](https://github.com/yang-mills-group/OpenAI-YM-20261104/tree/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM) at `c1bb5a5566b2bad9d593980d470439f815895317`, Apache 2.0 with notices. [MatrixGroup 115–122][price] and [Wilson/Law 28–59][law] give this price and prior. [History 54–150, 204–240][history] and [Therm/Law 31–68][scene] give the selected band, start, push and normalization. For $N=k$ the bare parameter is at most $2X$, $X=\widehat\beta_k$. For $N>k$ the last step uses the **incoming** $\beta_{Np,k+1}$. [Patch 30–40][patch] and [Block 39–74, 109–150][block] give a fixed $\kappa>0$, nonnegative normalized tag weights and, conditional on the input and the one common set of tags, independent output densities $e^{-\lambda s(v_eQ_e^{-1})}/Z_\lambda$. Here $\lambda=\kappa\beta_{Np,k+1}\le2\kappa\widehat\beta_{k+1}\le C X$ by [Scale 108–123][scale] and the fixed gentle schedule. The ratio $\widehat\beta_{k+1}/\widehat\beta_k$ tends to one, so its supremum over the fixed schedule is finite. These checks concern the [same admitted run](coarse-information.md#1-law-and-order-of-quantifiers). No independent resampling of tags at shared endpoints is allowed.
* Conditioning on unvaried outputs reweights the joint predictions and parameter by the likelihood of those outputs. The resulting mixture still satisfies the symmetric density comparison in §2 below. Alternatively, on any embedded killed region first condition on the entire prediction and parameter. The estimates are uniform in them. For fixed $k$ take the cutoff accumulation at each fixed period, then the period accumulation on fixed windows. The joint variables (predictions, parameter, outputs) admit consistent subsequences by compactness. Testing against continuous cylinders in the predictions and parameter preserves the product conditional on every finite output set by continuity of the translated densities. The conditional independence extends to disjoint infinite sets by cylinder approximation. Thus one may condition on the output tail too. For a time-shift invariant event, move cylinder approximations of summably small errors farther and farther past the origin. Their liminf lies in the tail and equals the event modulo null sets. This justifies the almost-every-component statement for a stationary law. Countably many endpoint pairs, boxes and rational orders suffice by continuity in finite $q$. It gives no pointwise disintegration at a specified exceptional character.
* For an ordinary transported walk $Q_U$, $P_U=(I+Q_U)/2$ and $\sum_{n\ge j}2^{-n}\binom nj=2$. Thus $G_U$ is the ordinary $1/8$ Green kernel. One cannot move the norm across that identity to infer a bound on the **ordinary** sum of norms from (A). The same crossing proof works for that variant by padding the even loops with backtracks and using the two Fourier extrema of the ordinary walk. The continuous heat kernel has the stated majorant by integrating its Poisson weights, each of integral $1/16$. Scalar domination by $P^n$ handles continuity in fixed windows and subsequent exhaustion at fixed endpoints, without an infinite-volume bounded inverse or a periodic inverse.

## 2. Attempts to break the crossing proof

**Near-invariant directions, lines 46–74.** The $m>2d$ marked edges are private. For $t=X^{-1/2}$, simultaneous independent centered Lie-ball shifts $T_Z$ of those edges cost at most
\[
 f(w)\le e^{C X t^2\sum |Z_j|^2/2}
             \sqrt{f(T_Z w)f(T_{-Z}w)}
\]
by the two Taylor lower bounds. Average arithmetically, use Haar invariance and reverse the shifts. This controls the original event by a constant times its largest probability after perturbation of a frozen configuration. The arithmetic inequality is linear in $f$ and hence survives mixtures. For a fixed unit vector the small interval estimate along a maximizing Lie direction holds uniformly since $\inf_{|v|=1}\max_{|A|=1}|d\rho(A)v|>0$ by connectedness. Smoothness keeps at least half the directional derivative in the chosen real projection on a sufficiently small ball. Independence is only used for the shifts. An adjoint matrix can always have an axis, so choosing the direction after sampling and then applying a fixed-vector bound would fail. Instead, the unperturbed tuple $T$ defines the norm $|v|+t^{-1}\|Tv\|_{\max}$. All possible unit witnesses lie in a fixed-radius ball in that norm. Comparing volumes of disjoint $u/2$ balls with the enclosing ball costs at most $(1+C/u)^{2d}$ and the perturbed residual changes by at most $Ctu$ at a net point. This proves (2) with $\gamma=m-2d>0$, with no lost factor of $X$.

**Returns and packing, lines 78–91.** Put $h=2m+4$, $K=P^h$, $p_0=K(0,0)$. The chosen loops have length at most $h$ before padding, and weight at least $16^{-h}$. The diagonal block is positive semidefinite by evenness. Reversal alone would only imply self-adjointness. Each surviving path costs half its squared displacement in the real quadratic-form deficit, and a missing return costs its entire probability. Thus one may use
\[
 b_0=\frac{16^{-h}\delta^2}{2p_0},\qquad 0<\delta\le1 .
\]
Sites outside a killed region can be declared good because the embedded block vanishes there. If extending to a tangentially pinned box, also declare good whenever any return is missing. A private edge on the boundary permits an exit and return in at most $2(m+2)$ steps, since its base is $j\le m$ steps away. This extension uses no fixed interior links.

A set larger than $\eta R^4$ contains at least $aR^4$ sites at mutual distance $>2h$, $a=\eta/(4h+1)^4$. For each prescribed packing all other chosen events are measurable off each private set. Tower conditioning, then a union bound, give a log probability at most
\[
 R^4\left[81\log 2+a\log(C_m\delta^\gamma)-a\gamma\log(R/\sqrt X)\right]
\]
once $C_m\delta^\gamma\le1$. Taking the first two terms inside the bracket at most $-a\gamma\log 3$ gives (4) with $c_1=a\gamma$. This works conditionally off the enlarged ball, even if the exterior interacts through shared Wilson faces.

**Uniform row loss, lines 93–113.** Here are explicit compatible choices. Fourier inversion gives $\sup_w P^j(z,w)\le\pi^2/j^2$ for $j\ge1$ by bounding the multiplier by $\exp[-|\xi|_2^2/(4\pi^2)]$ on $[-\pi,\pi]^4$. The variance per coordinate per lazy step is $1/8$. Set $\alpha=1/(4h)$, $n=\lfloor\alpha R^2\rfloor\ge\alpha R^2/2$ and $\eta\le \alpha^2 h^2/(16\pi^2)$. The maximal inequality for squared Euclidean displacement up to $2n$ sampled steps costs at most $nh/R^2\le1/4$. For each $n\le i<2n$ the chance of being at a bad site in the ball is at most $\pi^2\eta R^4/(hi)^2\le1/4$ off (4). On staying inside through $i$ the next threshold has not been reached. An ensuing return occurs with probability $p_0$. The draft's chord bound on the number of such returns gives
\[
 \theta=1-\frac{p_0}{2}(1-e^{-b_0\alpha/2})<1.
\]
Paths that never reach the next threshold contribute zero and only help this upper bound.

For $R=\lceil A S_q\rceil$, $A\ge10h$, one can use $R^4\log(2+R/\sqrt X)\ge A^4q/16$. Indeed if $v=q/X^2\ge1$, then $\log(2+v)\le2\sqrt v$ and
$(2+(v/\log(2+v))^{1/4})^8\ge256+v/4\ge\sqrt{2+v}$. For $v\le1$ use $R\ge A\sqrt X$. Choose $A$ also such that $e^{-c_1 A^4/16}\le(1-\theta)/2$. The conditional row norm is at most $\theta'=(1+\theta)/2$, for all real $q$ in (A).

**Selection of landing sites, lines 115–129.** A threshold row reads the field only within $R+2h$ of its start. With overshoot at most $h$ and thresholds $8R$ apart these reads lie in disjoint slabs of half-width $3R$. Even a return walk deep into previous slabs uses the *free* kernel there. Thus the previous landing weights are exterior-measurable when applying conditional Minkowski to the next row. Taking the supremum over the transverse plane inside the norm would instead select exceptional balls. Iterating the row bound costs $(\theta')^J$ for $J=\lfloor r/(16R)\rfloor$. For $J>0$ every contributing path has crossed by its last block point. The remainder has length $<h$ and the landing site is still at least $r/2-h$ away. After dropping later losses, the restart sums $hl+i$, $l\ge0$, $0\le i<h$, each remaining length exactly once. This produces the free inverse-square prefactor with no $R$ cost. One may take the exponential constant $-\log(\theta')/[16(A+1)]$ after absorbing a constant factor. For $J=0$ scalar domination suffices. This verifies the gain over the other proof's length $\sqrt{q/\log(1+q/X)}$.

## 3. A pointwise lower test from approximate parallel sections

**Reviewer argument.** Path-by-path telescoping in line 137 asks for link accuracy $O(r^{-2})$. Accuracy $O(r^{-1})$ suffices, including for specified endpoints of the full Green matrix. This difference matters when $r\asymp\sqrt X$.

Fix $r\ge1$ and $B=B_L(x)$ with $L\ge A_0 r$, $A_0$ a large fixed number. Superscript $B$ means Dirichlet. Let $f$ be any measurable, possibly field-dependent section on $B$ with $|f|\le1$, $|f(x)|=1$ and
\[
 \sup_{e\ \mathrm{internal}}(\mathbb E |D_U f(e)|^2)^{1/2}\le b .
\]
Then
\[
 \mathbb E\|G_U(x,y)\|\ \ge\ g(x,y)-C[(L-r)^{-2}+b/r].               \tag{B}
\]
This includes point masses on fields. A section for a single fixed field need not be selected measurably when using that deterministic version.

To prove it, write $a=G_U^B(\cdot,x)v$ for a unit color $v$, $w=g^B(\cdot,y)$, and $e=(z,z')$ with positive orientation. Subtract the Dirichlet form pairings of $a,fw$ and of $f^*a,w$. On crossing edges the two terms agree. On internal edges use
\[
 D_U(fw)=f(z)\partial w+(D_Uf)w(z'),\qquad
 \partial(f^*a)=f(z)^*D_Ua+(D_U f)^*\rho(U_e)a(z').
\]
Hence the modulus of the pairing of $v$ with $f(x)g^B(x,y)-G_U^B(x,y)f(y)$ is bounded by
\[
 \sum_{e\ \mathrm{internal}} |D_U f(e)|
       \big(|D_Ua(e)|\,|w(z')|+|a(z')|\,|\partial w(e)|\big).           \tag{C}
\]

Both Green columns are bounded by $C(1+\text{distance to pole})^{-2}$. On a patch of radius $u$ with a fixed enlargement away from the pole, the two-norm of the corresponding gradient is at most $C u$ times the supremum of the column on the enlargement, also at the Dirichlet boundary. Indeed test harmonicity against $\chi^2 a$ with $\chi=1$ on the patch and slope $C/u$ in the enlargement. On each edge the real part equals $|D_U(\chi a)|^2-(\partial\chi)^2\operatorname{Re}\langle a(z),\rho(U_e)a(z')\rangle$. Zero continuation gives the same identity across the boundary. Unit scales touching the pole use the bounded column directly.

In a dyadic annulus of radius $u\le r/8$ about $x$ the gradient two-norms are therefore $\le C/u,Cu/r^2$, respectively, and the column suprema $\le C/u^2,C/r^2$. Use annuli with a small fixed enlargement or cover by a bounded number of such patches. The expected two-norm of $D_U f$ there is at most $Cbu^2$ by Jensen. Cauchy–Schwarz in the edge sum bounds the expected contribution by $Cbu/r^2$. Interchange the poles near $y$. In the remaining part at scale $u\gtrsim r$ both distances are comparable to $u$ and the same bound is $Cb/u$. Bounded endpoint shifts and the innermost sites are included at unit scale. Both geometric sums cost $Cb/r$. This proof is uniform in $v$ (one can take $v=f(x)$ sample by sample). Finally the scalar and matrix differences upon removing the killing are each bounded by $C/(L-r)^2$ by restarting the free walk at first exit. This proves (B).

In the scalar normalization $g(x,y)\sim 1/(4\pi^2|x-y|_2^2)$. Indeed the lazy Fourier multiplier is $1-|\xi|_2^2/16+O(|\xi|_2^4)$, giving the rescaled Gaussian $16(\pi n)^{-2}e^{-4|x-y|_2^2/n}$ in the diffusive window by dominated convergence. The split-walk Gaussian upper bound controls both tails in the rescaled sum with factor $1/16$. In particular $g\ge c/r^2$ for all $r\ge1$. Fix $A_0$ large and then $\epsilon>0$ small. Whenever in some vertex gauge all internal link distances to identity on $B_{\lceil A_0 r\rceil}(x)$ are $\le\epsilon/r$, take a constant unit section in that gauge and use smoothness of $\rho$. Equation (B) gives
\[
                      \|G_U(x,y)\|\ge c/r^2                         \tag{D}
\]
for **every** exterior. Testing after arbitrary gauge changes is valid since the two endpoint factors are unitary.

## 4. Necessity for stationary bare laws, jointly in $q,X$

Here I use the construction of a flat central box from [the concurrent tail proof, §§2–3](../proofs/covariant-tail.md) (SHA-256 `8eb1f41a65be1b31c1e7cc8e4cad02e3b6246dd0838838cabcf015fb1b6b4c5d`) and [the independent argument, §3](covariant-tail.md). The following check uses stationarity and needs neither simple connectivity nor the proposed retained comparison.

For a cube of side $m$ bonds with fixed tangential links, write $a$ for the minimum total face price. Fix an axial forest from the lower first-coordinate wall, leaving $j=4m(m-1)^3-(m-1)^4$ free Haar variables after quotienting the strictly interior vertices. The [forest bounds](../proofs/wilson-moments.md#1-uniform-comparison-up-to-a-factor-of-two) give, with $g_0=\dim G$ and $b'\ge1$,
\[
 e^{-b'a}(c(b')^{-g_0/2})^j\le Z(b')\le(C(b')^{-g_0/2})^j .
\]
For the upper bound integrate the residual top first-direction edges down direction two against one distinct $12$ face each, then the transverse edges down direction one against the faces just below them. Each Haar integral costs at most $C(b')^{-g_0/2}$ by the faithful quadratic minimum. For the lower bound perturb the remaining links about a minimizer by $(b')^{-1/2}$ using bounded incidence and zero first variation. Thus $X\mathbb E E/2\le\log(Z(X/2)/Z(X))\le Xa+C m^4$ for the total price $E$. Setting all free links to identity gives $a\le C m^3$. Average, divide by the volume and let $m\to\infty$ at fixed $X$. Stationarity and nonnegativity give $\mathbb E s(U_p)\le C/X$ separately for every face orientation.

Fix $r\ge\sqrt X$ and $l=\lceil A_0r\rceil$. On $B_{2l}(x)$ use centered coordinates. Collapse $B_l$ to zero and send each remaining vertex $z$ to the nearest lattice vertex to $2(|z|_\infty-l)z/|z|_\infty$. This map fixes the boundary and has bounded neighbor displacements. Send each positive edge along a shortest ordered path between its images, reversing on reversed edges. This preserves tangential boundary links. A face becomes a loop of bounded length which can be contracted by boundedly many coordinate swaps and cancellations within its rectangular hull. The new price is bounded by a constant times the sum of the corresponding old face prices by the chord triangle inequality. Thus the expected pulled-back action is $\le C l^4/X$ by the single-face bound. There is no multiplicity requirement since each new face is estimated separately. With probability at least $1/2$ the boundary therefore admits a filling of price $\le C' l^4/X$ flat on $B_l$. The boundary event is measurable by compactness, taking the minimum with the core links constrained to identity.

Condition on such a boundary. In the forest coordinates of the large cube, $m=4l$, take balls of radius $\epsilon/r$ about all $j$ remaining links of the gauged filling. On the core the filling is now pure gauge. The perturbed price is $\le C(l^4/X+j\epsilon^2/r^2)$ by bounded incidence and the triangle inequality. The conditional numerator is at least $e^{-C l^4}(c_\epsilon r^{-g_0})^j$. Dividing by the forest upper bound restores the factor $X^{g_0 j/2}$, which would be lost by forcing every link independently in the original gauge. Integrating and applying (D) yields, for all prescribed endpoints at this distance,
\[
 \Pr\{\|G_U(x,y)\|\ge c/r^2\}
 \ \ge\ \exp[-C r^4\log(2+r/\sqrt X)] .                            \tag{E}
\]

For every $v=q/X^2\ge1$ take $r=\lceil S_q\rceil$. Then $r^4\log(2+r/\sqrt X)\le Cq$ since $\log(2+v)/v\le\log 3$ and $r/\sqrt X\le C(1+v^{1/4})$. Taking $q$th roots in (E) gives $\|\|G_U(x,y)\|\|_q\ge c' r^{-2}$. Any replacement $T_q(X)$ in (A), with fixed positive rate and fixed prefactor constants, must therefore obey
\[
                         T_q(X)\ge c'' S_q,\qquad q\ge X^2 .         \tag{F}
\]
This proves optimal **order for the uniform envelope**. It does not identify an asymptotic Lyapunov exponent at fixed $q,X$ as $r\to\infty$. The same argument works for $q\ge c_*X^2$ with constants depending on any fixed $c_*>0$.

## 5. A first-moment obstruction on periodic bare limits

This extra argument uses the rectangular loop comparison, so I restrict it to infinite-volume limits of untwisted periodic Wilson laws at fixed $X$. For a coordinate rectangle of sides $a,b$ its holonomy $W$ satisfies
\[
               \mathbb E\|\rho(W)-I\|_{\rm op}^2\le C ab/X .          \tag{G}
\]
Here is a check of the classical area bound in the needed generality. Write $F(a,b)=\mathbb E\operatorname{ReTr}\sigma(W)/d_0$ and take the second side as transfer direction of period $n$. With the [slice kernel](wilson-strip-moments.md#1-the-path-variable-and-its-moment), let $T$ act on scalars and $T_1$ on the real matrix fiber with normalized Hilbert–Schmidt metric, inserting the rotation $M\mapsto\sigma(u_i)M\sigma(u_j)^{-1}$ for the temporal links at the two ends of the spatial path. Both operators are positive. Before averaging temporal links the kernel at identity is a product of Gaussian difference kernels sandwiched by spatial half-weights. It commutes with simultaneous slice and fiber gauge rotations. Averaging inserts the commuting orthogonal projection. Let $J$ multiply a scalar by the spatial path matrix of length $a$. Then $J^*J=I$ and the cyclic integral is
\[
 F(a,b)=\frac{\operatorname{Tr}(T^{n-b}J^* T_1^b J)}
                   {\operatorname{Tr} T^n}.
\]
In orthonormal spectral bases the weights are nonnegative squares times $\alpha^{n-b}\gamma^b$ for nonnegative eigenvalues $\alpha,\gamma$. Each second forward difference is nonnegative by the factor $(\alpha-\gamma)^2$. It suffices to take periods larger than the fixed sides by three, so all sums are finite in trace norm using the two Hilbert–Schmidt kernels. From $F(a,0)=1$ it follows that $1-F(a,b)\le b(1-F(a,1))\le ab(1-F(1,1))$ by switching axes. Pass to the local limit and use §4. The action chord dominates the probe norm difference up to a constant by faithfulness, compactness and smoothness. This proves (G).

Take $L$ dyadic between $A_0r$ and $2A_0r$, centered at $x$. Use straight transported edges on each grid of spacing $s=L,L/2,\ldots,1$ in that cube. At the $3^4$ coarsest vertices transport one unit vector from $x$ along coordinate-ordered paths. At each refinement keep old values. At a new vertex average the transported values of all nearest old corners with equal weights, using a fixed coordinate order. Each changed coordinate travels $s$ in the interpolation from mesh $2s$. Thus every section $f_s$ has norm at most one and $f_s(x)$ stays unit. Write $e_s$ for the maximum over mesh edges of the **individual** $L^2$ norm of the covariant difference there.

Commuting a single step through the other runs costs at most three rectangular errors, so $e_L\le C L/\sqrt X$ by (G). For a mesh-$s$ edge in direction $i$, label the endpoint even in that coordinate first, allowing the reverse orientation. Couple both corner averages by using the same transverse choices. The odd endpoint chooses the common longitudinal coordinate with probability $1/2$ and the opposite old coordinate with probability $1/2$. In the first case the step cancels after reordering. In the second case one old edge difference remains. To see the cost, move the longitudinal run first in the odd endpoint path, then commute the resulting length-$2s$ run past the transverse displacements to the old edge. All swaps give rectangles with sides at most $2s$. Multiplication by other unitary factors and action on vectors of norm at most one cannot enlarge a swap error. Minkowski therefore gives
\[
            e_s\le \tfrac12 e_{2s}+Cs/\sqrt X,\qquad
            e_1\le C(1+\log L)/\sqrt X .
\]
In particular no supremum over random errors is put inside the expectation. Using (G) alone here would leave a logarithm.

**Removing the logarithm.** After deriving this test I saw [the concurrent parallel-frame draft, §§1–2](../proofs/covariant-parallel.md) at SHA-256 `1355af6db1aceb7bbe457110dd1568d52938b981928e954d0616ad3869a3d505`. It also uses dyadic interpolation. Its idea of starting the area estimate at a growing side closes the first-moment question here. I checked that input as follows, using only a polylogarithmic starting side. This application of (B) needs neither the full-rank construction nor the walk-bridge argument of that draft.

Let $m_*$ be the least dyadic integer at least $\log^2(2+X)$. For every square of side $l\le m_*$ the [Maxwell comparison (2) and face moments (3)](../proofs/maxwell-scale.md), [reviewed here](maxwell-sixth.md), give
\[
                1-F(l,l)\le Cl/X .                                  \tag{G1}
\]
Indeed take $M=\lfloor X^{1/6}\rfloor$, patch side $k=l+1$ vertices and a tree containing the perimeter except for one edge. The patch hypotheses hold for large $X$ and periods tending to infinity at that fixed $X$. The scaled chord log agrees, in a maximal coupling, with the Maxwell loop up to a failure probability $C l^2 X^{-1/12}$ including chart failure. On agreement the squared chord is bounded by $C/X$ times the squared Gaussian norm. For the signed edge current $j$ of the square, the variance per color is $\langle j,\Delta^{-1}j\rangle$, with the scalar lattice Laplacian acting componentwise. Indeed pair a filling with the exact two-form covariance $d_1\Delta^{-1}d_1^*$, the Fourier projection onto the range of exterior multiplication by the forward difference symbol almost everywhere. The boundary of the filling is $j$. The free inverse-square kernel sums to a bounded amount along each straight side from each base edge, giving variance $O(l)$. On failure Cauchy–Schwarz uses the **unconditional** chord fourth norm $\le C l^2/\sqrt X$ by filling with $l^2$ faces. Its contribution to the squared moment is at most $C l^5 X^{-1-1/24}\le C l/X$. This proves (G1) before passing the bounded loop expectation to the limit.

By convexity of $F$ in either side and its value one at zero, for $l\ge m_*$ we have $1-F(l,l)\le(l/m_*)^2(1-F(m_*,m_*))$. Let $w_l$ denote the largest root mean square probe defect over specified squares of side $l$. We have $w_l\le C\sqrt{l/X}$ below $m_*$ and $w_l\le C l/\sqrt{X m_*}$ above it. Each $s$-by-$2s$ swap costs at most $2w_s$ by concatenation. Therefore the recurrence is actually $e_s\le e_{2s}/2+Cw_s$ with $e_L\le C w_L$, and for $L\le\sqrt X$,
\[
 e_1\le C\sum_{l\le L\ \mathrm{dyadic}} w_l/l
     \le C X^{-1/2}(1+\log(2+X)/\sqrt{m_*})\le C' X^{-1/2}.
\]
Take $r=\lfloor c_0\sqrt X\rfloor$ with $2A_0c_0<1$ and $c_0$ sufficiently small. Equation (B) with $f=f_1$ yields $\mathbb E\|G_U(x,y)\|\ge c/r^2$. Monotonicity of norms on a probability space and (F) now give $T_q(X)\ge c S_q$ at **every** finite $q\ge1$ on periodic bare limits for large $X$. For bounded $X$ and $q<X^2$ a fixed distance and the uniform finite-energy test in §6 suffice. This argument concerns the norm envelope. It gives no claim that general stationary Wilson DLR states have the rectangular transfer inequality.

## 6. What changes under retention?

**For both laws from finite energy alone.** Forcing the internal links of the §3 box within $\epsilon/r$ of identity in the original gauge costs at most $Cr^4(X+\log(2+r))$ in negative log probability. This follows directly by bounded incidence for Wilson and by the lower density of each translated final noise for retained laws, uniformly in the mixing variable. It proves the draft's fixed-$X$ sharpness and even uniform sharpness in (F) when $\log(2+q)\gtrsim X$ with fixed comparison constant and $q\ge X^2$. It can lose a factor of order $X$ in the exponent at $r\asymp\sqrt X$.

**Additional sufficient retained input.** The favorable-core probability at the end of [the concurrent tail investigation, §§6–7](covariant-tail.md) (version `52e9ccd971865266fc498412d139c200f809108186dc1b906cc94038e07ab40d`) would give (E) and (F) also for the ordinary matched law. Indeed choose its energy $s_*=c_*/r^2$ with $c_*>0$ small enough that its trial cube contains the §3 box, that its link tolerance is $\le\epsilon/r$ after metric comparison, and that $Xs_*$ is in range. The cost $C s_*^{-2}\log(1/(Xs_*))$ is then $\le C' r^4\log(2+r/\sqrt X)$. All boxes are fixed before the two ordered limits at fixed $k$. I have not independently verified that investigation's quadratic matching and signed-density comparison. This implication does not promote those steps to checked inputs.

**Two checks of the last-noise hypothesis.** Stationary mixtures allowed by the last-noise argument can have different optimal lengths.

* With identity predictions and coefficient $X$, the faithful quadratic minimum gives $\mathbb E\|\rho(U_e)-I\|^2\le C/X$. A constant section in (B) gives sharpness at $r\asymp\sqrt X$ with a small proportionality constant already for $q=1$. For $r\ge\sqrt X$ each noise has probability at least $c(\sqrt X/r)^{g_0}$ of the $\epsilon/r$ ball, giving (E) by independence. This proves the whole scale for this control. It also checks the conclusion of lines 139–150 without a bridge estimate. In that estimate the pair sum at separation $j$ indeed has weight $P^j(0,0)P^{n-j}(0,y)$ by translation, with $n+1-j$ choices, and site-visit squares dominate unoriented edge-count squares up to a constant.
* Conversely take the [noncommuting control](covariant-tail.md#8-objections-limits-and-prior-work) on defining $SU(2)$ with predictions $i\sigma_1,i\sigma_2,I,I$ (Pauli matrices) and independent translated noises of coefficient $X$. I get a strictly shorter upper length
\[
                 1+\left(\frac{q}{X+\log(2+q)}\right)^{1/4}.         \tag{H}
\]
Indeed a noiseless $12$ square is $-I$, and for any actual $SU(2)$ square the two singular values of its difference from $I$ coincide. If the common value is $\le\delta/R$ with $\delta$ small and $R\ge1$, at least one of the four noises is a fixed distance from identity. Their joint density on that event is at most $C X^6 e^{-cX}$ by the one-link Gaussian lower normalizer. Haar volume is at most $C(\delta/R)^3$ by integrating one link last. For separated squares the product estimate holds also given the slab exterior. Packing as in §2 now gives bad-ball probability $\le\exp[-c'R^4(X+\log(2+R))]$ after reducing $\delta$. Repeat the crossing argument with just the length-four square and $R$ a large multiple of (H). Here $R^4(X+\log(2+R))\gtrsim q$ by separating $X\ge\log(2+q)$ and its complement. At $q=X^2$ this gives order $X^{1/4}$. Independent Haar vertex changes make both examples gauge invariant while preserving the norm laws, since the noise distribution is conjugation invariant. Neither example identifies the actual retained predictors.

## 7. Prior art and physical scope

I checked [Brydges–Fröhlich–Seiler, IHÉS preprint P/78/237, §3.1](https://repo-archives.ihes.fr/FONDS_IHES/I_Prepublications/FROHLICH/1978-1980/P_78_237/P_78_237_web.pdf#page=44) for the lattice path and free domination arguments. Its [introductory Theorem C](https://repo-archives.ihes.fr/FONDS_IHES/I_Prepublications/FROHLICH/1978-1980/P_78_237/P_78_237_web.pdf#page=7) concerns a coupled two-scalar theory and points elsewhere for proof. [Kassel–Lévy v2, Corollary 3.2 and Definition 3.3](https://arxiv.org/pdf/1607.05201v2#page=26) give graph transport and Green sections. [Kosygina–Mountford–Zerner v2, Theorem 1](https://arxiv.org/pdf/0903.4928v2#page=4) give the scalar i.i.d. weak-potential exponent $\sqrt{2d_{\rm space}\mathbb E V(0)}$ after division by the square root of the strength in their walk normalization. [David–Gloria–Mayboroda v1, Theorem 3](https://arxiv.org/pdf/2307.11182v1#page=3) give a cell-integrated continuum scalar estimate with rate $c(\sqrt\lambda\wedge1)/p$ and prefactor depending on $\lambda,p$. [Bali, (4.20)](https://arxiv.org/pdf/hep-ph/0001312v2#page=31) records the classical plaquette-power rectangle bound behind (G). [Chatterjee v6, §9](https://arxiv.org/pdf/1602.01222v6#page=19) treats axial fixing and Haar coordinates. I found no equivalent of the joint bound and obstruction (A), (F) in these comparisons. No priority claim. The papers were consulted for scope with no text or source files imported.

The draft's countable rare-box test is consistent with (A). Uniformly positive conditional chances at any fixed size give infinitely many successes almost surely by successive conditioning. Scalar Dirichlet bumps then give spectral bottom zero, while a zero eigenvector would have constant norm. A fixed source can still have an exponentially summable column by the first moment. An invariant probe summand would violate (A) by the free kernel. A shared random predictor label can preserve distant invariant covariances, and a decoupled massless singlet can leave all these kernels unchanged. These are controls on the inference. Walk time is auxiliary. No physical time reflection, cyclic invariant observable space, vacuum projection or exclusion for the reconstructed time generator enters. The fixed-moment upper length $O(\ell_0\sqrt{\widehat\beta_k}/D_k)$ does not supply a physical Yang–Mills gap.

[price]: https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/Gauge/MatrixGroup.lean#L115-L122
[law]: https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/Wilson/Law.lean#L28-L59
[history]: https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/RG/History.lean#L54-L240
[scene]: https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/OPE/Therm/Law.lean#L31-L68
[scale]: https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/Lattice/Scale.lean#L108-L123
[patch]: https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/RG/Patch.lean#L30-L40
[block]: https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/RG/Block.lean#L39-L150

# Audit of the centered Wilson limit with prescribed boundary

**Disposition.** I find no blocking error in §§1–7 of the [independent report](wilson-centered-independent.md). With the reviewed bare Wilson inputs, joint total variation tends to zero uniformly over tangential boundary data for each fixed common-tree observation if $n/\beta^{1/4}\to\infty$. For every $0<c<\infty$ with $n/\beta^{1/4}\to c$ I recover a strictly positive lower bound for the worst boundary, already for a single prescribed square. The adverse boundary at radius $n$ is obtained by existence. The explicit field is prescribed at radius $3n$. No color direction at the center has to be biased.

**Revision.** GPT-6.3 Astra, independent adversarial review, 16 December 2026. I read the completed argument before checking it. Its SHA-256 was `d57ae53af14068f16dd4880f07fec28d04a16c5ebcb8de49ecc7b8fd83818087` at working base `f166708e3733efa2b56e39a4b32bf1ab41c602ae`. The [moments audit](wilson-moments-audit.md) records the earlier moments hash in §7 of the report. I use (1) and (3) of the [reviewed moments text](../proofs/wilson-moments.md), now SHA-256 `be92e55316ad9427f0ba321074de09cfecb22a09457baa2210a7d6b38a0e5d16`. The [filling](../proofs/wilson-filling.md), [curvature](../proofs/wilson-curvature.md) and [periodic fixed-set](maxwell-local.md) hashes match §7. Equation numbers below refer to the independent report unless qualified.

## 1. Measure and scope of the inputs

Take a fixed compact simply connected simple Lie group of dimension $g$ in a fixed faithful unitary representation of dimension $d_0$. Write $|A|^2=\operatorname{ReTr}(A^*A)/d_0$, $r(U)=|I-U|$. On a closed unit-mesh box in four dimensions take positive links, inverses on reversal, faces in increasing coordinate pairs with the first step along the first index. Use $E=\frac12\sum_p r(U_p)^2$ including frozen faces, probability Haar tilted by $e^{-\beta E}$, all sectors, only tangential boundary links fixed. The minimum $a$ is continuous in those links by compactness, and $D=E-a$. An $i$-link is free exactly when its three transverse coordinates are strictly interior. Hence all six incident faces are in the box. This gives the specified conditional law for every deterministic subbox by conditioning off its free set, also at a shared wall.

In $B_n=[-n,n]^4$ write $b_*=\beta^{1/4}$. At each base within $O(b_*)$ of the center when $n/b_*\to\infty$, condition on a translated cube of radius $\lfloor n/2\rfloor$. The moments bound $C_G(m^{-2}+\sqrt{p/\beta})$ at radius $m$ gives (1), also at fixed interior fractions for $n/b_*\to c>0$ with a $c$-dependent constant. Only $p=2,4$ are needed. In particular on each such side-$O(b_*)$ cube, $\|E\|_2\le\frac12\sum_p\|r_p\|_4^2=O(1)$. I use no assumed sharp upper estimate on the conditional action above its minimum, no periodic translate selection and no centered law as input.

## 2. Recovering the exact thermal term

**Attempted obstruction from degeneracies.** At side $k=\lceil(\log\beta)^2\rceil$, the incoming first link at each strictly interior vertex forms the forest attached to the lower wall. Fix these links by conditioning on them under reference Haar and translating the other coordinates. The forest integrations then give one. There are $h=(3k+1)(k-1)^3$ remaining Haar variables. In the scalar linear problem extend variations by zero on boundary and forest. Sum $1j$ curls to recover transverse edges at heights $1,\ldots,k-1$. At height $k-1$, sum $12$ curls along direction two to recover the last first links from a fixed predecessor and the known transverse links. These two steps cost at most $Ck^2$ in sup norm, then $\sqrt h$ to bound the Euclidean norm. Thus the scalar curl Gram matrix $H_k$ has spectrum in $[c_0 k^{-8},C_0]$, the upper bound by bounded incidence. A free axial end mode would spoil this calculation. The last layer accounts for it.

For $a_{\rm cell}\le k^{-32}$ first change **all** gauges by a fixed transformation from one minimizer, transforming the prescribed values too. This relates equal integrals by Haar invariance. Use coordinate paths from a corner with direction one last. Every first link of the minimum is now identity, including those on side walls. Every other link differs from identity by at most $3k\sqrt{2a_{\rm cell}}$ by the path interchanges. In this transformed boundary, after forest fixing, any field with $E_{\rm cell}\le2k^{-32}$ has plaquette chords $\le2k^{-16}$. The transverse recurrence now costs $O(k^{-15})$ including the lower wall, the final first-link recurrence $O(k^{-14})$. This excludes a second distant low-cost well even for highly rotated initial boundary data.

In left exponential coordinates about the minimum, the Hessian at the trivial field is $H_k\otimes I_g$. On the segments in the preceding chart, each nonzero block changes by $O(k^{-14})$, with bounded row and column counts. The relative quadratic error is $O(k^{-6})$ using the small eigenvalue bound and zero first variation. The log Haar error is $O(h k^{-14})$. With $j_0$ the Haar density at zero in orthonormal exponential coordinates, $b=t\beta$ and $1/2\le t\le2$, the two Gaussian integrals differ in log from the reference integral
\[
 J_k(b)=j_0^h(2\pi/b)^{gh/2}(\det H_k)^{-g/2}
\]
by $O(h k^{-6})$ before truncation. For the lower bound the cube of link radii $k^{-16}$ has lost Gaussian mass at most $C h e^{-c\beta k^{-40}}$ by the covariance bound $C k^8/b$. The Taylor estimate on this cube is direct, independent of its action. For the upper bound the omitted high-action integral after stripping the minimum costs at most $e^{-b k^{-32}}$, negligible even compared with $e^{-C k^4\log\beta}$. This proves (3) with uniform log error $o(k^4)$. For other cells, restricting all free links within $\beta^{-2}$ of a minimum gives the crude $O(k^4\log\beta)$ log error by bounded derivatives.

**Attempted obstruction from a costly skeleton.** For side $m\asymp b_*$ take $N=\lfloor m/k\rfloor^4$ cells. Holding the remaining free links $\sigma$ fixed leaves disjoint affected face sets. Put all other faces into the fixed price once. Their contributions cancel when a cell log integral is taken relative to its minimum. At any simultaneous minimizer given $\sigma$, each face occurs in at most four full cell actions, since only its two normal coordinates can lie on cuts. The sum of those minima is at most $4A(\sigma)$, with $A$ the constrained whole minimum. On $A\le(\log\beta)^2$ the bad cells therefore cost at most $Ck^{36}(\log\beta)^3=o(\beta)$ in log error, and the good cells cost $N o(k^4)=o(\beta)$. On the complement $e^{-b(\log\beta)^2}$ beats the scale $e^{-O(\beta\log\beta)}$ when $a(Q)\le\log\beta$. For the lower bound constrain $\sigma$ near a global minimizer as above. The price
\[
 O((m^4/k+km^3)\log\beta)=o(\beta)
\]
includes the untiled strips, and $b(A-a)\le C b m^4\beta^{-2}=O(1)$. This verifies (4).

At fixed cells, boundary and $\beta$, the convex function $f(t)=\log Z_Q(t\beta)+t\beta a$ has $f'(1)=-\beta\mathbb E_\beta D$. The secant from 1 to $t$ is $-(Ngh/2)\log(t)/(t-1)+o(\beta)$ at fixed $t\ne1$. Thus $t>1$ bounds the expected decrease from below and $t<1$ from above. Use $Nh=3m^4+o(\beta)$, send $\beta\to\infty$ and only then $t\to1$ to obtain (2) uniformly on these boundaries,
\[
 \mathbb E_\beta D(Q)=\frac{3g}{2\beta}m^4+o(1).
\]
For random exteriors the discarded contribution is bounded by $\mathbb E E^2/\log\beta$, and the discarded probability by $\mathbb E E^2/(\log\beta)^2$. The comparison with $2a$ in the moments proof alone could leave an order-one discrepancy here.

## 3. Simultaneous minima

For a tiling of $Q$ by closed $Q_i$, partition its faces into those with at least one free link of a tile and those with none. In the former case any links of the face free in their respective tiles must all belong to one tile. Indeed the face lies in that tile, and a face in two tiles is tangential to their common wall with every link fixed there. In the latter case the entire contribution is unchanged, including any multiplicities in the tile sums. The common interfaces may be arbitrary. For the field $V$ assembled by minimizing all tiles while preserving these interfaces,
\[
 E_U(Q)-E_V(Q)=\sum_i (E_U(Q_i)-a_U(Q_i)),\qquad
 a_V(Q)=a_U(Q),\qquad E_V(Q_i)=a_U(Q_i).
\]
This proves exactly the nonnegative difference of decreases in §3. No assertion of additivity of minima, independence of tile laws or measurable optimizer selection enters. As a finite cross-check I enumerated positive faces for tile sides and counts per axis $(2,2),(2,3),(3,2),(4,2)$. For each edge test strict interior in its transverse coordinates, then collect the tile owners of the four edges of each face. No face had two owners. For $(2,3)$ the numbers in one, two and four closed tiles were $5400,4320,864$, respectively. Of these, $1944$ faces had an owner, all in just one closed tile.

For $Q=B_{Jr}(y)$ at fixed odd $J\ge5$, $r\asymp b_*$, $|y|_\infty=O(b_*)$, (2) applies in expectation to the whole and all tiles. The leading terms cancel since $(2Jr)^4=J^4(2r)^4$, so $\mathbb E D_V(Q)=o(1)$. In filling (3) take $R=\lfloor Jr/2\rfloor$. A decrease on $B_{2R}(y)$ is admissible in $Q$, and $r/R\le C/J$. Thus $\limsup_\beta\mathbb E a_U(B_r(y))\le C J^{-\sigma}$ with $C,\sigma$ from filling independent of $J$. Only now let $J\to\infty$. This proves (5) even for arbitrarily slow divergence of $n/b_*$. Requiring this conclusion at a fixed finite ratio would fail, as §6 below demonstrates.

## 4. Excluding a harmonic field at a specified base

Exact compact tests alone admit an independent random two-form constant in all four directions added to Maxwell curvature. This is a genuine counterexample to stopping at the local equations. I checked the extended test as follows.

Take $R=K\lfloor\epsilon b_*/K\rfloor$ with $K\ge1$ integral and $0<\epsilon<1$ fixed first. One coordinate step commutes past $O(R)$ later steps, also on negative runs. In the ordered rooted gauge, $A_e=\widehat U_e-I$ thus has $L^2$ norm $O(R/\sqrt\beta)$, improving to $O_e(\beta^{-1/2})$ on fixed edges. For $F=\pi(\widehat U_p-I)$, real orthogonal algebra projection, the corresponding estimate is $O(\beta^{-1/2})$. A smooth test of size $O(R^{-4})$ and first difference $O(R^{-5})$ can be made constant on cubes of side $l=2R/K$ with scaled $L^1$ error $O(K^{-1})+o_\beta(1)$ including the $O_K(R^3)$ duplicated faces.

On a loop, telescope each factor minus identity against its preceding product and then telescope the latter minus identity. The nonlinear remainder is bounded by $C\sum_{i<j}r_i r_j$ globally. Reversal negates the projected linear term. In each planar $l$-square the unit-face linear sums therefore cancel internally, and the perimeter expansion has the same remaining linear sum. Cauchy–Schwarz costs $C l^2 R^2/\beta$ in expectation for the combined remainders, verifying (8). The perimeter chord is unchanged by the rooted conjugation and is determined by tile boundary links. Bound it using the elementary chords of **one minimizing filling** in that plane. Summing over the $(l+1)^2$ planes costs at most $l(l+1)\sqrt{2a_U(Q_i)}$ per orientation. After scaling, the resulting total is bounded by
\[
 C\sqrt\beta R^{-4} K^4 l^2\max_i\sqrt{\mathbb E a_U(Q_i)}=o(1)
\]
at fixed $K,\epsilon$ by (5). Its prefactor may grow like $K^2/\epsilon^2$. The remainders cost $C R^2/\sqrt\beta\le C\epsilon^2$ uniformly. This order of limits gives (7) without summing absolute curvatures of the original sample.

With forward $d$, $\delta=d^*$, $L=d\delta+\delta d$, take the scalar infinite-lattice inverse kernel $G_0$ and $v=\chi(\cdot/R)(G_0*w)$ for fixed finite color two-form $w$. Use the stated quarter/half-cube cutoff. Differences of order $j\le3$ on a frequency annulus of radius $h$ have kernel bound $C h^{2+j}(1+h|x|)^{-6}$ by rescaling the inverse symbol and integrating by parts. Since $2+j<6$, summation gives $(1+|x|)^{-2-j}$ up to constants. Hence $b_R=Lv-w$ meets the size, difference and support requirements of (7), and $\|\delta v\|_1+\|dv\|_1\le C_w R$ by shell summation. On fixed sets $d\delta v=Pw$ eventually. At nonzero frequency the symbol is $\epsilon_\xi\epsilon_\xi^*/|\xi|^2$, where $\epsilon_\xi$ is exterior multiplication by $\xi=(e^{iq_j}-1)_j$. This projects onto the exact range. No square summability of $G_0*w$ is required.

Use $a=\delta v$ as the one-form in the report's field $X$, with coefficient $\operatorname{Ad}_{T_x^{-1}}a_e$ on the original link. Even if a simple root path to $x$ uses $e=(x,y)$, it can only end by traversing it backwards. Then $T_x=T_y U_e^{-1}$ with $T_y$ here the preceding path product independent of $U_e$. The component is $U_e\operatorname{Ad}_{T_y^{-1}}a_e$, an invariant field in that factor. Otherwise the left multiplier is independent of $U_e$. In fact the Haar divergence vanishes identically for these paths.

For the action freeze the gauge at the sample. Differentiating the plaquette price gives $XE=\langle F,d_{\widehat U}a\rangle$ by cyclicity and skew adjointness. Each replacement of transport by identity costs a chord times the shifted norm. The [cube identity](../proofs/wilson-curvature.md#2-a-covariant-elliptic-estimate) bounds $d_{\widehat U}F$ by a fixed sum of squared face chords. Thus the scaled $L^1$ errors against $a,dv$ are bounded by $C_w(R^2+R)/\sqrt\beta$. Now
\[
 \langle F,da\rangle=\langle F,w+b_R\rangle-\langle dF,dv\rangle .
\]
This gives (10). For the rooted observable, differentiate the conjugating paths too. On fixed paths the coefficients stabilize, the rooted links tend to identity and the path derivatives cancel there. Boundedness on this fixed set gives $XF\to Pw$ in $L^1$.

Haar integration by parts against $\exp(i\sqrt\beta\langle F,z\rangle)$ now passes on each fixed finite set by tightness and uniform integrability. First send $\beta\to\infty$ along the same subsequence for fixed $K,\epsilon$, then $K\to\infty$, then $\epsilon\downarrow0$. For $z=tw$ the limiting characteristic function solves $\phi'(t)=-t\langle Pw,w\rangle\phi(t)$ with $\phi(0)=1$. All finite $w$ are allowed, which excludes the constant-field control at the specified base.

## 5. Joint total variation

Use a fixed finite deterministic tree with one root in the central patch, distinct unoriented chords with both endpoints on the tree, one orientation each, and $\sqrt\beta\log$ in a fixed identity chart. A bounded shift of the root leaves the preceding estimates valid. In an enclosing box the ordered rooted link deviations are $O_{\mathbb P}(\beta^{-1/2})$ on this finite set. The linearized cycle log is the pairing of scaled projected face curvature with a finite filling, up to $o_{\mathbb P}(1)$ by Taylor expansion and linear Stokes. Differing fillings have difference in $\ker\delta=\ker P$. A combination of fillings in that kernel has zero boundary, forcing each color coefficient to vanish by its unique chord. Thus the target is a nonsingular Gaussian on the chord coordinates. Tree entries can be reinserted as zeros.

For the upgrade beyond weak convergence, fix this observation tree by Haar translations with the root fixed, transforming all incident links. The joint law on remaining links has smooth density $\rho$. An invariant unit derivative $Y_e$ on a chord differentiates at most six face prices, so
\[
 \mathbb E|Y_e\log\rho|^2=\beta\mathbb E Y_e^2 E\le C\beta
\]
by integrating $Y_e(\rho\,Y_e E)$. Restrict by a smooth cutoff in the chart losing $o(1)$ mass. Each scaled log coordinate derivative brings $\beta^{-1/2}$, absorbing the score by Cauchy–Schwarz. Chart, Haar and cutoff derivatives have bounded coefficients. Integrating out the other links preserves the uniform $L^1$ gradient bound. Translation then bounds the $L^1$ error of mollification at radius $\eta$ by $C\eta$. At fixed $\eta$ weak convergence and convergence of masses give $L^1$ convergence of the convolutions by Scheffé. Now send $\eta\downarrow0$. The argument works along every deterministic boundary sequence, giving uniformity. It gives no rate for a growing observation.

I tested two extensions that would fail. Separate unaligned roots permit independent adjoint rotations, destroying cross covariances that need not vanish in one frame. Adding the product of two observed chords as a third log gives a linear relation in the Gaussian limit that fails generically at finite coupling by the nonzero Lie bracket. See the [fixed-set controls](maxwell-local.md#frame-and-rank-counterchecks). Neither is among the asserted observations.

## 6. A finite positive limiting ratio

Fix $n/b_*\to c\in(0,\infty)$, $L=6n$, a unit color $T$ and $0<\theta<\operatorname{inj}(G)$ in the induced bi-invariant metric. On $[0,L]^4$ prescribe the tangential restriction of $U_2(x)=\exp(q x_1 T)$, $U_j=I$ otherwise, $q=\theta/L^2$. There are $N=L^2(L+1)^2$ faces parallel to $12$. This competitor costs at most $Nq^2/2$ since exponential path length bounds chord. Every full $12$ perimeter has fixed distance $\theta$ from identity, also in interior transverse planes. Individual single-row holonomies would not have this property.

**Attempt to screen the flux.** Compactness and faithfulness give $d_G(I,H)\le r(H)+C r(H)^2$ globally, using the identity differential in a small chart and a positive minimum chord outside it. For any filling $V$, tiled plane products and bi-invariance imply $\sum_{12}r_p\ge Nq-C\sum_{12}r_p^2$. Hence, for the vector $u_p=q\,1_{\{p\parallel12\}}$ and all-face chord vector $r$,
\[
 \|r-u\|_2^2=2E(V)-2q\sum_{12}r_p+Nq^2
 \le 2E(V)-Nq^2+4Cq E(V).
\]
This proves (11) even for noncommuting fillings or large defects. No alignment of the individual color directions follows.

The large-box minimum is bounded and the [two-temperature tail (3)](../proofs/wilson-moments.md#1-uniform-comparison-up-to-a-factor-of-two) gives $\mathbb E E_U^2=O_c(1)$ since $L^4=O_c(\beta)$. Every closed tile action is bounded by this sample's whole action. Thus (2) applies to the large box and to each of its $3^4$ side-$2n$ tiles in expectation, including wall tiles. Section 3 gives $\mathbb E D_V=o(1)$ after simultaneous minimization. The last display is now bounded by $2D_V+4Cq E_U$, of expectation $o(1)$. Restrict to the central tile, with $N_0=(2n)^2(2n+1)^2$. The reverse triangle inequality gives
\[
 \mathbb E\left(\sqrt{2a_U(B_n)}-q\sqrt{N_0}\right)^2=o(1),
 \qquad \mathbb E a_U(B_n)\to\theta^2/(2\cdot 3^4).
\]
These are inequalities in measurable minimum values, regardless of the optimizer. The expected original action adds $3g(2n)^4/(2\beta)+o(1)$. Multiplying by $2\beta/(6N_0)$ gives exactly
\[
 \frac1{6N_0}\sum_{p\subset B_n}\mathbb E[\beta r_p^2]\longrightarrow
 \frac g2+\Delta_c,\qquad
 \Delta_c=\frac{\theta^2}{6\cdot 3^4\cdot16 c^4}>0 .
\]
The Maxwell mean square is $g/2$ because the exact projection has rank three per color at each nonzero frequency and the six face directions are equivalent after integration. The thermal term persists for arbitrarily large fixed $c$, and the additional term remains strictly positive at each such $c$.

**Attempt to localize the excess only at atypical sites or in rare tails.** Every base in the central tile supports its own radius-$n$ cube inside the large box. For each deterministic face separately, condition off that cube's free links. A coordinate permutation and, if needed, inversion preserve the price and chord. Thus each expectation in the mean is bounded by the same maximum over deterministic radius-$n$ data for one prescribed central orientation. This maximum exists by compactness and continuity of the finite integrals. No conditioning on a sample-selected site is needed. For all sufficiently large $\beta$ choose data with $\mathbb E X\ge g/2+3\Delta_c/4$ for $X=\beta r_p^2$.

Use the square with three edges in the tree. Its chord holonomy is conjugate to the face or its inverse. By the fourth moment $\mathbb E X^2\le B_c$, for example $B_c=C_G^4(4/c^2+2)^4$ once $n\ge c b_*/2$. Fix $H\ge\max(1,4B_c/\Delta_c)$. For the scaled log $z$ use the nonnegative test $f_\beta(z)=\min(H,\beta r(\exp(z/\sqrt\beta))^2)$. On a chart failure take any nonnegative value at most $H$ if the output is a separate marker. The lost expectation from truncation is at most $B_c/H$, and discarding failures costs at most $H B_c/(\beta^2 r_*^4)$ for a fixed chord ball of radius $r_*$ in the chart. The Gaussian test mean is at most $\mathbb E|z|^2=g/2$. Therefore in the supremum-over-events convention,
\[
 \liminf_{\beta\to\infty}\ \sup_{\partial B_n}
 d_{\rm TV}(\mathcal L(z),\Gamma)\ \ge\ \Delta_c/(4H)>0 .
\]
This conservative bound holds for every fixed positive $c$. The data may depend on $\beta,n$. Neither the direct center law of the explicit large box nor a unique limiting flux law is identified.

**Qualification on monotonicity.** For a fixed local reading including its chart convention, the worst TV is nonincreasing with radius by conditional mixing. If one changes the failure convention with the box, this exact monotonicity need not be invoked. For a bounded ratio subsequence choose a larger radius $\lceil c' b_*\rceil$ with fixed $c'$ above its bound. Use the just-proved witness there, now taking $1_{\{r(U_p)<r_*\}}\min(H,X)$ as a function of the plaquette. Its mean still exceeds $g/2$ by a fixed amount by the same fourth-moment bound. Condition down to the smaller radius. Some deterministic smaller boundary preserves that lower bound for the restricted test. Its scaled log test $f_\beta$ dominates the restricted test pointwise for any chart failure convention, and its Gaussian mean remains at most $g/2$. This also covers ratios tending to zero whenever the square is defined. Necessity concerns the uniform assertion for all fixed observations, since a tree without chords is vacuous.

## 7. Prior art and remaining obligations

I checked [Chatterjee v6, Theorem 14.1, Lemmas 15.4 and 16.2](https://arxiv.org/pdf/1602.01222v6) for Gaussian coordinate restrictions, subdivision of Maxwell integrals and the small-link quadratic Wilson approximation for $U(N)$, and [Brennecke v2, Theorem 2, (14)](https://arxiv.org/pdf/2511.07297v2) for the limiting Maxwell free energy. The records link the [arXiv nonexclusive license](https://arxiv.org/licenses/nonexclusive-distrib/1.0/) and [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), respectively. These are antecedents. No limiting determinant value or arbitrary-boundary centered estimate is imported from them. The earlier [constant-flux comparison](../proofs/wilson-boundary.md#4-necessity-of-the-collar-scale) used defining $SU(2)$ and concentration at fixed radius before increasing the radius. That order alone does not prove (12). The [periodic entropy comparisons](maxwell-quarter-audit.md) likewise do not supply a uniform conditional law at one specified base. This was a limited prior-art check with no priority claim or copying of external material.

This is an analytic audit with a small incidence check, without simulation or kernel replay. The result controls fixed microscopic observations under the unrestricted bare specification. It permits mixtures of exteriors and determines no phase uniqueness. A gapless Maxwell comparison field or a decoupled gapless sector supplies no contradiction. Faithful central quotient actions can lose the [filling and moments inputs](wilson-quotient-ground-audit.md). No retained-level upper bound, correlation length, reflected physical time generator, vacuum projection, continuum identification or mass gap follows.

# Audit of the Wilson interior entropy comparison

**Verdict.** I find no blocking error in (1)–(9) of the [proposed proof](../proofs/wilson-interior-entropy.md). There is one minor geometric qualification at the outer endpoint, detailed in §3 below. The bound controls sums of local divergences for the bare law. It does not by itself control the marginal at one specified point. Sections 5–6 below are additional proposals for independent scrutiny, including a direct score estimate on a prescribed growing patch and a lower bound from a forced flux.

**Record.** GPT-6.3 Astra, independent adversarial reviewer, 16 December 2026 (Chicago). I received the complete statement and proof. I tested the uncommitted file at SHA-256
`c9d814a5d56cf7d05f83db98d14396692505b887fc5f9aa7d35441bc95ca859d`
on intake base `f166708e3733efa2b56e39a4b32bf1ab41c602ae`. This is an analytic audit. No numerical or formal certificate is claimed. I used the current Yang–Mills charter, working state, roadmap and [ledger](../LEDGER.md), in particular WF, WC, WM and the distinct periodic UV comparison.

## 1. What is integrated, and the three tests on an open block

Use unit spacing on the four-dimensional lattice, one positive orientation per link and per coordinate plane, inverse on reversal, normalized real Hilbert–Schmidt metric and probability Haar. The group is compact, connected and simply connected, of Lie dimension $g$. Constants may depend on its fixed faithful unitary representation. Write $s(U)=r(U)^2/2$, $r(U)=|I-U|$, and sum $s$ over **all** faces of a closed box. Only tangential links are frozen. A free link has all transverse coordinates interior and all incident plaquettes in the box. This gives the ordinary Wilson conditional at the unchanged $\beta$ for each embedded cube, with any boundary-only costs retained in both the action and its normalizer. The compact product has a minimizer and the minimum value is continuous in the boundary links by uniform continuity. No measurable selection of a field is needed. The trivial group, if allowed, gives zero divergence identically.

The $m$ in the proof counts vertices per block axis, so the chord count is $4(m-1)m^3-m^4+1$. On the open block any tree containing a boundary tree will do. Conditional on its original link values under reference Haar, the uniquely determined root-fixed gauge multiplies every remaining link by two fixed endpoint factors. These variables retain product Haar. This argument gives tree integration factor one. It does not claim independence under the Wilson tilt.

* A fundamental cycle uses $O(m^4)$ steps, allowing retracing. Sliding all vertices to one coordinate value sweeps at most $m$ squares per step, and does not lengthen the projected walk. Four such moves give $O(m^5)$ faces with multiplicity. Conjugation and multiplication preserve the chord triangle bound. The same argument adds signed curls in the linear problem. Squaring and summing over chords costs $O(m^{14})$ times the squared curl norm. The precision spectrum is therefore in $[c m^{-14},C]$, also for principal restrictions, and $|\log J_m|\le C m^4\log\beta$. All real coordinates here use orthonormal colors. No representation-dimension factor survives in the identity Hessian.
* For the good event the **unscaled** logarithms are $O(m^5\beta^{-2/5})$. The scaled energy remainder is bounded by $C\beta m^4(m^5\beta^{-2/5})^3=C m^{19}\beta^{-1/5}$, and the Haar correction by $C m^9\beta^{-2/5}$. Both vanish. Outside, even half the energy gives an integral at most $\exp(-\beta^{1/5}/4)$ before normalization, negligible against $J_m$. The centered Gaussian with any coordinates pinned to zero has variances at most $Cm^{14}$. The cutoff $m^{10}$ on the scaled variables thus loses at most $C m^4 e^{-c m^6}$ and maps inside the good event since $m^{10}\ll\beta^{1/10}$. This proves (2), in fact with $o(1)$.
* For fixed dimensions and orientation each rectangle contains at most $m^2$ faces and each face occurs at most $m^2$ times. Hence $\sum r(U_P)^2\le 2m^4 E$ even in a nonabelian group, by cancellation of interior edges with conjugations and Cauchy–Schwarz. There is no sum over all choices of dimensions here. With $c$ small the tilted bad part still has the half-energy bound. On the chart, the nonlinear remainder per scaled perimeter is $O(\sqrt\beta (m^6\beta^{-2/5})^2)$. Summing its square and dividing by $m^4$ costs $O(m^{24}\beta^{-3/5})$. The rectangle incidence matrix has row and column sums at most $m^2$ and squared Hilbert–Schmidt norm $O(m^6)$. Composing with the exact-curl projection can only decrease these operator and Hilbert–Schmidt norm bounds. After division of the quadratic form by $m^4$, its norm is bounded and its trace is $O(m^2)$ with colors. Diagonalization gives (3) since $-\log(1-t)\le2t$ on $[0,1/2]$.
* For (4) the projected matrix of $I$ vanishes. The frame is fixed by the tree and the final norm is invariant under root conjugation. The bad part follows from $|\sum\widetilde F|^2\le 2m^4 E$. The analogous linear row divided by $m^2$ has norm at most one per color. The error on squaring with a factor two costs $O(m^4(m^{10}\beta^{-3/10})^2)=o(1)$. This proof also permits arbitrary deterministic real coefficients of modulus at most one in place of the indicator. The constant stays uniform. It gives no simultaneous maximum over coefficients chosen from the sample.

## 2. The lower bound at a rough minimum and the entropy sign

A separate interior gauge at each disjoint block fixes the minimizing field on its own tree. It changes cut links, including those between two blocks, and leaves the prescribed boundary unchanged. For the integral one first performs the analogous transformation **for each set of integration tree values**, also translating all cut links. Only then restrict the remaining coordinates near the transformed minimum. Thus the two uses of tree gauge are compatible. Restricting the original cut links before this change would not prove (5).

There are $O(m^3)$ boundary chords per block. The Schur matrix over them has eigenvalues in $[c m^{-14},C]$ by minimizing the quadratic form over interior coordinates and comparing with zero interior. Consequently the log ratio of the pinned to full Gaussian integrals is $O(m^3\log m)$, including all Gaussian $2\pi$ factors. The pinned Gaussian truncation preserves central symmetry. On **each** chord the common chart factor is $j(0)\beta^{-g/2}$. For boundary chords, the additional Lebesgue ball of scaled radius $\beta^{-1/2}$ costs another $(g/2)\log\beta+O(1)$ per chord. A remaining free link has a Haar ball of actual radius $\beta^{-1}$ and costs $g\log\beta+O(1)$. These losses have the right sign for a lower bound.

The seams of the vertex partition account for $O(V/m)$ links and the exterior remainder strips for $O(m r^3)$, absorbed since $r\ge m^2$. The same bound holds for outside faces, including frozen ones. If a face leaves a block and uses one of its internal edges, that edge lies in the boundary complex, since a transverse coordinate is an endpoint. Hence these faces see perturbations of size at most $C/\beta$ on every edge, even when a normal edge of $Q$ starts at its wall. No positivity of a cut interaction after subtracting its background value is presumed.

On each internal face the simultaneous exponential perturbations have zero mean linear term under the comparison law. The scaled quadratic is the identity curl price plus an error bounded by $C m^{20}$ times the sum of the four background chords. Smoothness near identity and compactness away from it justify this globally. For a block of background energy $e_i$ the sum of these chords with bounded incidence is at most $Cm^9\sqrt{e_i}$. Since $b\le V/m^4$ and $\sum e_i\le a_Q$, summing costs $Cm^7\sqrt{V a_Q}$ before multiplying by $m^{20}$. The resulting exponent is $27$. Substituting zero boundary variables in the quadratic costs $C m^{10}/\sqrt\beta$ per face. The cubic costs $C m^{30}/\sqrt\beta$, covered by the exponent $35$ in (5). The Haar log variation has the stated smaller order. Factoring out the pinned Gaussian integrals leaves **plus** their energies in the exponent. Jensen cancels the thermal quadratic at this step and retains the coefficient exactly one on $\beta a_Q$.

Against the product of open block probabilities and leftover Haar, the conditional divergence equals the log partition difference minus the expected omitted costs times $\beta$. All omitted costs are nonnegative. Superadditivity here is just the chain rule against a product, with a nonnegative dependence term. Convexity gives the same upper bound in expectation on the unconditional marginals. Apply [WM](../proofs/wilson-moments.md) at $p=2$ inside translated boxes of radius $\lfloor n/2\rfloor$ to get $\mathbb E a_Q\le CV/\beta$. After expectation the three errors per site are bounded by
\[
 C\left(\frac{\log\beta}{m}+\frac{m^{27}}{\sqrt\beta}
                 +\frac{m^{35}}{\sqrt\beta}\right)\le C\gamma .
\]
Averaging over $m^4$ residues counts each eligible origin once divided by $m^4$, exactly the factor in $d(x)$. All origins in $B_r$ qualify. Dividing by $\beta$ gives (6). This use of convexity would fail if the law were selected for a low-cost boundary after seeing the field.

## 3. Translates, corners, entropy of tiles and pitch summation

I checked the input from [WF §2](../proofs/wilson-filling.md#2-a-multiscale-boundary-price). Its pointwise comparison is on **each** box, with all its boundary links preserved. The padded dyadic size lies between the actual side and twice that side, hence is $O(r)$. Coordinatewise padding yields rectangles of possibly unequal lengths at most $h$, based at fixed displacements from the lower corner. Collapsed rectangles have identity product. The number at pitch $h$ is $O((r/h)^3)$ even for the finitely many pitches above $r$. Using only the existence of a cheap translate in WF (1) instead would not justify the averaging in this proof.

**Minor endpoint correction.** In line 95 the boxes and the blocks needed to cover the tiles are in the central half. If “all ... relevant blocks” includes *every* origin summed in line 116, that wording is too strong. At $n=16T$, $r=2T$, $w=r$, a block with one origin coordinate equal to $8T$ can extend beyond $n/2$. Even the full enlarged family ends by $8T+m-1<3n/4$, strictly interior. The moment estimates on $Q$ only need the central half. Alternatively sum first over $B_{r+2w}\setminus B_r$ and enlarge the nonnegative entropy sum afterwards. Indeed all sampled coordinates have absolute value at most $r+2m+w$, and shifting the tile base back by at most $\lfloor m/4\rfloor$ stays within $r+2w$. Even the block extension then fits within $6T+m<n/2$. This resolves the endpoint without changing (7).

For any tile there is a normal coordinate at an endpoint of absolute value at least $r+2m$. The same shifts keep its block origin strictly outside $B_r$ on both signs. In every direction the shifted block contains the tile, including its far vertices since $\lfloor m/4\rfloor+\lfloor m/2\rfloor\le m-1$. This gives $\gtrsim m^4$ containing blocks, independent of the tile aspect ratio. Each fixed subtile in the enumeration is translated by four independent shifts, hence has any particular position with probability at most $(w+1)^{-4}$. Independence between different subtiles is unnecessary.

Write $\Delta D=D_*(r+3w)-D_*(r)$. Applying the entropy inequality to the **sum** in (3) for one pair of lengths, then dividing by the covering multiplicity and averaging the position, gives
\[
 \frac{C}{w^4 m^4}\frac{m^4}{\beta}
       \left(m^4\beta\Delta D+C m^2 r^4\right)
   =C(m/w)^4\left(\Delta D+C m^{-2}r^4/\beta\right).
\]
There is no loss for the number of possible lengths because each enumerated tile uses just one fixed pair. A rectangle uses $N\le C(h/m)^2$ such tiles for $h\ge m$, and the cost is $N^2$ times a uniform individual bound. Consequently $(r/h)^3(h/m)^4(m/w)^4=(h/r)(r/w)^4$. This gives (8) since $m^{-2}\le\gamma$. At $h<m$, uniform WM and unit tiling give total $O(r^3m/\beta)$ by summing dyadically. Here $m/r\le\gamma$. For the remaining pitches set $t=h/r$. Summing $\min(tH,t^{-3})$ costs $O(H)$ for $H\le1$ and $O(H^{3/4})$ otherwise, including a crossing below the smallest available pitch. Combining with (6) proves (7) even at $w=4m$ and $w=r$.

## 4. Two iterations and limits

The floor differences in the first iteration are $T/2^{j+1}+O(1)$. Until the stopping rule, $w_j\ge 4m$, $r_j/w_j\le C2^j$, and $r_j+3w_j\le r_{j+1}$. Since $\gamma(2T)^4/\beta\le16\sqrt\gamma$, (7) implies
\[
 1+D_*(r_j)\le C 2^{3j}(1+D_*(r_{j+1}))^{3/4}.
\]
The crude density comparison includes incident faces crossing the tested block and costs $O(\beta m^4)$ in log density. Hence $D_*(2T)\le CT^4$ and its log with one added is $O(\log\beta)$ because $T\le a m^{1/16}$. With $J=\log_2(T/m)+O(1)$ steps, $(3/4)^J\log\beta=o(1)$ uniformly even for the smallest $T$, since $T/m\gtrsim\beta^{1/4-1/1000}$. The sum of $(3/4)^j(1+j)$ is finite.

For $w=r$ use the linear bound and move the negative annular term across, obtaining $q=C/(1+C)$ before any enlargement. With $1/4<q<1$ and $4^k r\in(T/4,T]$, the error series is at most
\[
 C\gamma r^4\beta^{-1}\sum_{i<k}(4^4q)^i
 \le C\gamma T^4\beta^{-1} q^k\le C q^k .
\]
The terminal term is also $O(q^k)$, including $k=0$. This gives (1) with $\sigma=-\log q/\log4\in(0,1)$. Integer radii suffice, with monotonicity or integer rounding at endpoints. For fixed $A>0$ the lower radius condition holds eventually at $\lfloor Aa\rfloor$, while $T/a\to\infty$ along every indicated joint sequence. No exchange of infinite-volume and weak-coupling limits is used. No power rate in $\beta$ alone follows at arbitrary collar growth.

## 5. Proposed improvement at a specified point by correcting the observed derivatives

This section is my additional argument, **not independently audited**. I use the common-frame Green test of the [independent centered argument, §4](wilson-centered-independent.md#4-flux-and-a-green-test-at-the-actual-center) and the same observation as in the concurrent [centered comparison](../proofs/wilson-centered.md). The correction below is designed to avoid differentiating a test function twice and to measure the error directly in the exact curvature space. It gives a way to exclude a random coherent component, including one of mean zero.

Put $\lambda=T/a$, $\tau=\lambda^{-2\sigma/(8-\sigma)}$. For an arbitrary deterministic spanning tree of $B_j$ rooted at zero, $j\ge1$, read all scaled chord logs in the same frame, with a common failure mark outside a fixed identity chart. For the centered Gaussian take the linear readings of the same cycles on infinite Maxwell curvature. I obtain the proposed bound
\[
          d_{\rm TV}(\mathcal L,\Gamma)\le C j^2\tau .                 \tag{A}
\]
The patch must be strictly interior. All estimates are uniform in the tangential boundary data. It suffices to consider $\lambda\ge4$, $j^2\tau\le1$, by increasing $C$. Set $R=\lfloor a\lambda^{-\sigma/(8-\sigma)}\rfloor$. Since $\lambda\le m^{1/16}$ we have $\tau\ge m^{-1/56}$, $j\le m^{1/112}$, $j\ll R$, $R\ge\beta^{1/5}$ and $3R\le T$ for large $\beta$.

### An average in one frame, with no smoothness constraint

Use the ordered coordinate paths from zero with signed runs, and write $g_y$ for their transports, $V_i(y)=g_y U_i(y)g_{y+\hat i}^{-1}$, $X_{ij}(y)=\sqrt\beta\,\pi(V_{ij}(y))$, with $\pi$ real orthogonal projection on the algebra. By WM and commuting an added step past each subsequent run, for fixed $p\ge2$ in $B_{3R}$,
\[
 \|X_{ij}(y)\|_p\le C_p,\qquad
 \|r(V_i(y))\|_p\le C_p(1+|y|_\infty)/\sqrt\beta .
\]
For deterministic real weights $|c_y|\le1$ supported in $B_{2R}$ and a fixed orientation,
\[
 \left\|R^{-4}\sum_y c_y X_{ij}(y)\right\|_2
 \le C\left[m^{-2}+\left(\frac{\beta}{R^4}D_*(3R)\right)^{1/2}
                              +\frac{m^4R}{\sqrt\beta}\right].       \tag{B}
\]
Indeed in a block's own tree frame, the squared $L^2$ norm of its sum divided by $m^4$ (normalization **before** squaring) is at most $C(m^{-4}+d(x))$ by the weighted version of (4) and the entropy inequality. Rotate the entire sum to the global frame at the block root, preserving its norm. The remaining relative transport to each base traverses at most $m^4$ globally framed links. Its distance from identity in $L^4$ is at most $C m^4R/\sqrt\beta$. Hölder with the fourth moment of $X$ bounds the change of each term in $L^2$ by this same order. Sum over all blocks meeting the support, of which there are $O(R^4)$ with origins in $B_{3R}$. Each unit face occurs exactly $(m-1)^2m^2$ times. Triangle inequality and Cauchy–Schwarz over the block origins now give (B). There is no assumption that the rotations are independent of the sums.

With (1) the middle term of (B) is bounded by $C(a/R)^2(R/T)^{\sigma/2}\le C\tau$. The choice of $R$ balances this with $R^2/\sqrt\beta\le\tau$. The other terms of (B) are smaller. In particular arbitrary signed deterministic averages at the Green cutoff vanish when $\lambda\to\infty$. Their vanishing alone would not justify passing to a fixed location.

### A field for every local face and color

Write $d,\delta$ for ordinary exterior difference and adjoint, $L=d\delta+\delta d$ on two-forms, $G$ for the scalar infinite Green kernel and $P$ for the orthogonal projection onto the closed exact two-forms on the infinite lattice. For each face-color coordinate $h$ of $B_j$ centered at its base $x$, let
\[
 v_h(y)=\chi((y-x)/R)G(y-x)e_h,\qquad b_h=\delta v_h,\qquad
 W_h=Lv_h-1_x e_h ,
\]
where $e_h$ selects the component and $\chi$ is one on the half cube and zero outside the unit cube. Differences of order $s\le2$ of $G$ are $O((1+|y|)^{-2-s})$ by the [dyadic Fourier argument](../proofs/wilson-curvature.md#3-green-functions-and-the-center) with six integrations by parts and a factor of the dyadic frequency for each difference. Thus $\|b_h\|_\infty\le C$, $\|b_h\|_1+\|dv_h\|_1\le CR$ in counting norms, $|W_h|\le C R^{-4}$ on $B_{2R}$ and zero beyond. Throughout the patch $db_h=P(1_x e_h)$ by the Fourier identity $d\delta L^{-1}=P$ away from zero frequency.

Let $A_h$ vary each positive link based at $y$ with left coefficient $\operatorname{Ad}_{g_y^{-1}} b_h$. Only free links are involved. The Haar divergence is bounded by $CR$ from the sum of diagonal derivatives, since each path is simple. For the action derivative freeze the gauges at their current values. The [exact variation and cube identity](../proofs/wilson-curvature.md#2-a-covariant-elliptic-estimate) give
\[
       \|\sqrt\beta A_h E-X_h\|_2\le C\tau .                         \tag{C}
\]
In detail the derivative is $\langle X,d_V b_h\rangle$. Switching to $d$ costs $C R\|b_h\|_1/\sqrt\beta$ in $L^2$ by the two fourth moments above. Then $db_h=Lv_h-\delta dv_h$, the term with $W_h$ is bounded by (B), and $\|dX(y)\|_2\le C(1+R)/\sqrt\beta$ by the quadratic cube error and the same change of transport. Multiplying by $\|dv_h\|_1$ completes (C).

### Correcting the derivative and estimating the score

Write $H_l$ for a rooted chord holonomy and $q_l=\log H_l$ in unscaled coordinates, indexed by chord and color when scalar. Use a smooth extension of the log equal to it on a smaller chart. Put $z=\sqrt\beta\,d_1 q$ on the patch, inserting zero on tree edges. Let $S$ be the finite exact two-form space with colors. The map from chord logs to $S$ by curl is a linear isomorphism since a closed tree-fixed one-form vanishes. Write $\operatorname{res}$ for restriction to the patch and $\operatorname{res}^*$ for extension by zero. The comparison Gaussian in $z$ has covariance $K=\operatorname{res} P\operatorname{res}^*$ on $S$, zero on $S^\perp$, with $cI_S\le K|_S\le I_S$ by the [uniform extension proof](../proofs/maxwell-local.md#3-a-dimension-independent-restriction-estimate). In that proof the minimum-norm primitive costs $O(j)$ and the reflected cutoff costs $O(1/j)$, so the lower bound is uniform. Linear Stokes identifies the inverse image of this Gaussian with $\Gamma$.

Take a nonnegative smooth cutoff $W$ that is a product of one fixed factor per chord holonomy, supported strictly inside the true log region and one near identity. For $Z=\mathbb E W^2$ we have $1-Z\le Cj^{14}/\beta$ by the $O(j^4)$ paths of length $O(j^4)$, each step with chord $O_{L^p}(j/\sqrt\beta)$ in the ordered frame. On this support
\[
           \|W(z_h-X_h)\|_2\le Cj^{10}/\sqrt\beta .
\]
Indeed in the observation tree gauge each link chord is $O_{L^4}(j^5/\sqrt\beta)$ by the same product estimate. The difference of the linear curl of its logs and the projected face is quadratic in these four log norms. The change of frame from the ordered gauge to this tree gauge costs a conjugation by an element within $O_{L^4}(j^5/\sqrt\beta)$ of identity against $X_h$.

Let $L_{hl}$ be the signed sum of $b_h$ around chord loop $l$ in its color, and $B_{hl}=A_h q_l$. On the cutoff support,
\[
 |L_{hl}|+|B_{hl}|\le Cj^4,\qquad
             \|W(B_{hl}-L_{hl})\|_4\le Cj^9/\sqrt\beta .
\]
For this derivative the root-fixed ordered gauge can again be frozen, since the loop is based at zero. The change from the identity derivative is bounded by $C\sum_{e\in l}|b_h(e)|\sum_{e\in l}r(V_e)$ by differentiating the product and the smooth log. Multiplicities in the walk are included.

For each scalar chord coordinate choose a smooth field $Y_l$ varying **only its nontree link** with $Y_l q_s=\delta_{ls}$ near the cutoff support. This is the coordinate vector in the log chart transported back through the fixed left and right tree products, smoothly cut off further out. No other chord uses this link. Its coefficients and divergence are bounded independently of $j$. Also $\|\sqrt\beta Y_l E\|_p\le C_p$ by bounded incidence and WM. We have $|Y_l B_{hl}|\le Cj^4$ there. In the differentiated loop product each summand has one insertion of $b_h$. Each raw link and each path to a vertex uses the varied chord at most once per simple path, and the chord loop itself uses this chord only once. Differentiation of the insertion's ordered frame thus costs $O(1)$ per summand, as does the derivative of the remaining loop factors and smooth log differential.

Now set
\[
         D_h=A_h+\sum_l(L_{hl}-B_{hl})Y_l .
\]
On the cutoff support $D_hq_l=L_{hl}$ exactly. The ordinary curl of these loop sums equals $db_h$ restricted to the patch, as subtracting tree gradients leaves curl unchanged. Thus $D_hz=\sqrt\beta K e_h^{\rm loc}$, where $e_h^{\rm loc}$ is the corresponding local coordinate vector. By the preceding estimates,
\[
 \|W(\sqrt\beta D_h E-z_h)\|_2\le C(\tau+j^{13}/\sqrt\beta),\quad
 |\operatorname{div}D_h|\le C(R+j^8),\quad |D_h W|\le Cj^8
\]
on the relevant support. The first bound sums $O(j^4)$ products in $L^4\cdot L^4$. The last uses $D_hq_l=L_{hl}$ and bounded cutoff derivatives.

Let $\nu$ be the law of $z$ under $W^2\mu/Z$. This has smooth compactly supported density on $S$ by conditioning on all except the chords and using their independent Haar changes of coordinates before tilting. For smooth tests, integrating $D_h$ by parts shows that minus the $h$ component of $K\nabla_S\log(d\nu/d\Gamma_S)$ is the conditional expectation given $z$ of
\[
 \sqrt\beta D_h E-z_h-\frac{\operatorname{div}D_h}{\sqrt\beta}
                   -\frac{2D_h W}{\sqrt\beta W},
 \qquad \Gamma_S=N_S(0,K).
\]
Division by $W$ occurs only under its squared weight. Equivalently the identity follows in weak derivative form and then on the positive-density set. Since $j^{13}/\sqrt\beta\le C\tau$, conditional Jensen and the uniform lower eigenvalue bound give
\[
 \int |K^{1/2}\nabla_S\log(d\nu/d\Gamma_S)|^2\,d\nu
                     \le C j^4\tau^2 .
\]
To see the TV consequence without a dimension loss, apply Gaussian Poincaré to the square root of the density ratio. A universal constant suffices, by integrating the derivative along $Z_1\cos t+Z_2\sin t$ for independent $\Gamma_S$ vectors on $[0,\pi/2]$, using independence of position and velocity and Cauchy–Schwarz. Regularize the square root by adding a positive constant inside it and pass to zero. The integral above equals four times the gradient energy of that square root, in the covariance metric. Its variance controls the squared Hellinger distance since its second moment is one. Cauchy–Schwarz gives TV at most $C j^2\tau$. Returning through the isomorphism and removing the cutoff costs at most $1-Z$ in TV, also covering the failure mark. This proves the proposed (A). Only the smoothly cut law is asserted to have the score bound.

## 6. Proposed obstruction for slowly growing collars

Here is a separate proposed quantitative control, also awaiting independent review. Take a positive-dimensional group. For $1\le t=n/a\le m^{1/16}$ I obtain deterministic boundary data with
\[
       \mathbb E\,\beta r(U_{12}(0))^2\ge g/2+c t^{-4},\qquad
       d_{\rm TV}(\mathcal L_{\rm square},\Gamma_{\rm square})
                       \ge c' t^{-4}/\log(2+t).                        \tag{D}
\]
The square is read as one based log, with three other edges on the tree. The data at radius $n$ are obtained by conditioning. This is an existence statement. It builds on the [large-square obstruction](wilson-entropy-interior.md#6-a-flux-obstruction-to-any-uniform-power-of-the-inverse-coupling-alone) and the [fixed-ratio extraction](wilson-centered-independent.md#6-sharpness-at-every-finite-positive-ratio). The additional step is to reserve an orthogonal family of thermal directions while retaining a plane flux at growing $t$.

### Keeping flux away from the outer boundary

Let $N=Dn$ with a fixed large integer $D$ chosen below. On $B_N$ prescribe the tangential data of $U_2(x)=\exp(x_1 H/(2N)^2)$, $U_i=1$ otherwise, for a fixed algebra element with $r(\exp H)=\rho>0$. This field has bounded energy and each complete $12$ plane has perimeter chord $\rho$ in **every** extension. By [WM (3)](../proofs/wilson-moments.md) the original random field satisfies $\mathbb E E(B_N)\le C(1+N^4/\beta)$.

Use (5) and the divergence calculation directly on the entire box, whose minimum is bounded. These steps need no central-half assumption before taking the expectation of the minimum. The sum of $d(x)/\beta$ over all strictly interior $m$-blocks is bounded by a constant independent of fixed $D$ for sufficiently large $\beta$ depending on $D$. Indeed $N^4/\beta\le D^4 m^{1/4}$, and after division by $\beta$ the errors are bounded by
\[
 C\left[\frac{N^4\log\beta}{m\beta}
            +\frac{m^{27}N^2}{\beta}
            +\frac{m^{35}N^4}{\beta^{3/2}}\right]=o(1).
\]
Put $k=\lfloor m/2\rfloor$, $H_0=B_{N-2m}$, and write $W_z$ for the side-$k$ square in orientation $12$ at $z$. Summation of (3) exactly as in §3, now without random translation, yields $k^{-4}\sum_{z\in H_0}\mathbb E r(W_z)^2\le C$. The Gaussian error $O(N^4/(\beta m^2))$ vanishes.

For the full planes at $|x_3|,|x_4|\le N/2$ tile the central region by the complete side-$k$ squares on a randomly shifted planar grid of pitch $k$ within $H_0$. Use units on the remainder, which lies in strips of total width $O(m)$ per plane. Perimeter cancellation and Cauchy–Schwarz on the units give
\[
 c N^2\le k^{-2}\sum_{z\in H_0}\mathbb E r(W_z)
              +C(mN^3)^{1/2}(1+N^4/\beta)^{1/2}.
\]
Here the probability of selecting any given full tile is at most $k^{-2}$. The last term is $o(N^2)$, including all boundary units. By the squared bound the first term from outside $B_{\lfloor(1-\alpha)N\rfloor}$ is at most $C\sqrt\alpha N^2$. Choose $\alpha>0$ small independently of fixed $D$, then fix $D>8/\alpha$. Another Cauchy–Schwarz gives
\[
 \sum_{z\in B_{\lfloor(1-\alpha)N\rfloor}}\mathbb E r(W_z)^2\ge c k^4 .
\]
Now partition into vertex-disjoint blocks of side $k$ in **edges** with uniform shift modulo $k+1$ in every direction, keeping only full blocks within $B_{\lfloor(1-\alpha/2)N\rfloor}$. Every square in the last display belongs to one such block as a full planar section with probability $(k+1)^{-2}$. Its tangential coordinates must align and both normal coordinates always belong to some interval. The strict margin covers the whole block. Fix a deterministic offset for which the sum of expected squared chords of the full sections of kept blocks is at least $c k^2$.

### Orthogonal thermal directions

Within each kept block use ordered paths from its lower corner and write $F_p$ for the unscaled projected plaquette in that frame. For fixed $s\ge2$ the moment bound on translated cubes gives $\|F_p\|_{L^s}\le C_s/\sqrt\beta$, and each framed link has chord norm at most $C_s k/\sqrt\beta$ in that same probability norm. In each selected section $S$,
\[
 \left\|\sum_{f\in S}F_f-(V_{\partial S}-I)\right\|_2
                         \le C k^4/\beta ,
\]
where $V$ denotes the framed links. Expand on each unit face and on the perimeter, cancelling the signed projected edge terms. For any unitary product its error beyond the sum of deviations is bounded by a constant times the sum of pairwise chord products by telescoping. Replacing a single deviation by its algebra projection costs at most the chord squared times a constant by the chart and compactness. Fourth moments give the display. There are $O(N^4/k^2)$ sections so the total squared error is $O(N^4 k^6/\beta^2)=o(k^2)$. The normalized indicators of these disjoint sections, separately for each color, are orthonormal. Their contribution to expected squared scaled curvature is therefore
\[
             \frac{\beta}{k^2}\sum_S\mathbb E\left|\sum_{f\in S}F_f\right|^2
                                 \ge c\beta .                         \tag{E}
\]
Each is orthogonal to the ordinary curls of all link arrays vanishing on the block's tangential boundary, by planar Stokes.

For completeness, for **each** unit vector $w$ of this latter curl space in one block I get
\[
            \mathbb E\big(\sqrt\beta\langle F,w\rangle\big)^2
                              \ge 1-C k^9/\sqrt\beta .                 \tag{F}
\]
Choose a primitive $b$ vanishing on the boundary and on the first-axis incoming forest of interior vertices by subtracting an interior vertex gradient. Then $\|b\|_2\le C k^4$ and $\|b\|_1\le Ck^6$ in counting norms. Indeed, transverse entries are recovered from the lower wall by summing at most $k$ first-axis curls. The residual first links at the last layer are recovered from the second-axis wall in at most $k$ steps, using those transverse entries and the $12$ curls. This bounds every entry by $Ck^2$ and proves injectivity of curl on the forest-fixed space. Its real dimension is $g[4k(k-1)^3-(k-1)^4]$.

Use the field $A$ with left coefficients $\operatorname{Ad}_{g_y^{-1}} b_e$ on the free block links, where $g_y$ is now the block transport. Put $Y=\sqrt\beta\langle F,w\rangle$. As in (C), $\|\sqrt\beta A E-Y\|_2\le C k\|b\|_1/\sqrt\beta\le C k^7/\sqrt\beta$, since all affected faces are in the block. Also $\|Y\|_2\le Ck^2$ and $|\operatorname{div} A|\le Ck^6$. For a face derivative one must add to the frozen-frame calculation a term from differentiating its conjugating path, bounded by $C\|b\|_1|F_f|$. In the frozen frame the difference from $(db)_f$ is at most $C\sum_{e\subset f}|b_e|\sum_{e\subset f}r(V_e)$ by the product rule. Thus $|\mathbb E A Y/\sqrt\beta-1|\le C k^9/\sqrt\beta$ using $\|w\|_1\le Ck^2$ and $\langle db,w\rangle=1$. Integrating $A$ by parts gives $\mathbb E[Y\sqrt\beta A E]=\mathbb E[(AY+Y\operatorname{div} A)/\sqrt\beta]$, which proves (F).

Sum (F) on an orthonormal basis and add (E) by orthogonality. Each block has $6k^2(k+1)^2$ faces, and the dimension used in (F) differs from $g/2$ times this count by $O(k^3)$. Over all kept blocks the deficit and errors are bounded by $C N^4(1/k+k^9/\sqrt\beta)=o(\beta)$. Since $r(U_f)\ge |F_f|$, at least one face in these blocks has expected $\beta r^2$ above $g/2$ by $c\beta/N^4$. Its radius-$n$ box lies inside $B_N$. Conditioning on the complement of the free links of that box and permuting coordinates gives the first assertion of (D) for some deterministic data.

The infinite Maxwell expectation per face is $g/2$ by the rank-three Fourier projection in six equivalent orientations. For the second assertion test the scaled log $z$ with $\min(L,\beta r(\exp(z/\sqrt\beta))^2)$, giving the mark value $L$. For large $\beta$ a chart failure is already above this truncation. On Maxwell the expectation is at most $g/2$ by the path length bound. By WM, for $n\ge a$ the actual truncation loss is at most $C e^{-c L}$, so $L=C_1\log(2+t)$ with sufficiently large $C_1$ gives (D) after dividing by $L$. In particular a uniform rate polynomial in $\beta^{-1}$ fails at $t\asymp\log\log\beta$. This does not determine the sharp collar exponent or produce a preferred mean color at the center.

## 7. Source checks and scope

I checked the local [filling](../proofs/wilson-filling.md), [moments](../proofs/wilson-moments.md), [curvature](../proofs/wilson-curvature.md) and [open partition comparison](../proofs/maxwell-scale.md) at SHA-256 prefixes `59017b98d7a6`, `be92e55316ad`, `38f910291c84` and `fecdae7ce066`. I used their stated reviewed inputs, without re-certifying the topological extension or the entire moment bootstrap. I compared the concurrent [entropy derivation](wilson-entropy-interior.md) and [independent centered report](wilson-centered-independent.md) at prefixes `d998db97e327` and `d57ae53af140`. Their proposed extensions are separate from the verdict on (1)–(9).

[Chatterjee, arXiv:1602.01222v6, §9 Lemma 9.3 and Corollary 9.4, §10 Theorem 10.1 and Lemma 10.2](https://arxiv.org/pdf/1602.01222v6#page=19) verifies the axial product-Haar method and the small-box restriction to near-identity variables for $U(N)$. His action uses unnormalized real trace, so matching equal matrix-size exponents requires dividing the present $\beta$ by the representation dimension. The paper carries the [arXiv distribution license](https://arxiv.org/licenses/nonexclusive-distrib/1.0/). [Brennecke, arXiv:2511.07297v2](https://arxiv.org/abs/2511.07297v2), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), concerns the limiting Maxwell free-energy constant. Neither source is being invoked for arbitrary tangential data, the minimum subtraction or the annular entropy inequality. No source text or code was imported. No priority claim.

All estimates above concern finite bare Euclidean specifications with no sector constraint. Conditioning also permits arbitrary mixtures of exterior data under the same specification. A decoupled field could be invisible to every tested marginal, and the comparison Gaussian itself has massless long-wavelength modes. There is no estimate for a retained marginal after arbitrarily many eliminated levels, no physical time or vacuum identification, no uniqueness claim and no mass-gap conclusion.

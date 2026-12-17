# Larger Wilson patches with no boundary logarithm

**Analytic strengthening for independent review.** Use exactly the groups, action, face count, TV convention and Maxwell comparison of [the microscopic theorem](maxwell-local.md). Suppose
\[
        \log\beta\le M\le\beta^{1/6},\qquad
        2\le k\le M/4,\qquad \min_j L_j\ge M                           \tag{1}
\]
in lattice sites. For every fixed faithful representation of a positive-dimensional compact matrix group, on the full periodic Wilson law,
\[
           d_{\rm TV}\big(\mathcal L(X_D),\Gamma_D\big)
                  \le C_G\sqrt{k^4/M}.                                 \tag{2}
\]
Here $X_D$ is the vector of scaled logarithms of all chords in any prescribed rooted tree gauge on an open four-dimensional $k$-cube. $\Gamma_D$ reads the corresponding linear cycles of infinite lattice Maxwell theory with independent orthonormal colors. Off-chart values may be flagged or retained in a tagged copy of the group. No parity restriction is needed. Assume $k^4\le M$ since otherwise the result is trivial. On a sufficiently large torus this gives convergence for $k=o(\beta^{1/24})$. At logarithmic running this is still a shrinking physical patch.

This proof combines two improvements. The [integrated review of the original range](../reviews/maxwell-integrated.md) independently obtains face moments by replication, eliminates the boundary logarithm by integrating a forest of cut links and proposes $M\le\beta^{1/10}$. We retain those arguments. For the larger exponent in (1) we use ordered coordinate paths, a Green function bound for the pinned Gaussian, a change of variables for **local** chord readings without changing the **global** tree, and a final Gaussian tree comparison. This avoids paying a worst-case loop area on every chord.

## 1. Uniform face moments, including odd periods

Let $V$ count vertices and $Z$ use normalized link Haar. For every face $f$ we have
\[
       \mathbb E_\mu e^{\beta s_f/2}
                \le (Z(\beta/2)/Z(\beta))^{1/V}\le C.                   \tag{3}
\]
Indeed, halve the coupling on this face. Replicate the modification along one axis at a time. At each stage it lies in one slice or one slab transverse to the next axis. If that axis is in the face, write $T$ for the unmodified transfer and $A$ for the step with the selected temporal plaquette couplings reduced. Both operators are positive semidefinite. Temporal convolution on each link by $e^{-b s}$ is positive for $b\ge0$ by the power series in the real part of a character. Each power is a nonnegative combination of characters. The product commutes with the gauge averaging projection, and sandwiching by the spatial half-weights preserves positivity. This works for different $b$ on different links. For transfer conventions see the [electric derivation](../reviews/electric-test.md).

If the axis is orthogonal to the face, the modification is multiplication by a positive bounded function $g$ on one slice. Take $A=T^{1/2}gT^{1/2}$. For an axis of length $L$ the partially modified partition function in either case is $\operatorname{Tr}(A T^{L-1})$ and its replicated counterpart is $\operatorname{Tr} A^L$. Hölder for Schatten norms gives
\[
 \frac{\operatorname{Tr}(A T^{L-1})}{\operatorname{Tr}T^L}
     \le \left(\frac{\operatorname{Tr}A^L}{\operatorname{Tr}T^L}\right)^{1/L}.
\]
The kernel is Hilbert–Schmidt. In the slice case $T^{1/2}$ lies in Schatten class four, so the displayed products have the asserted cyclic traces for $L\ge2$. After four replications the numerator is at most $Z(\beta/2)$ by nonnegativity of all plaquette costs. No positive association assumption is involved.

Gauge fixing a global spanning tree and restricting the other links to radius $\beta^{-1/2}$ gives $Z(\beta)\ge e^{-CV}\beta^{-h(3V+1)/2}$ where $h=\dim G$. Conversely gauge away the nonwrapping links of any one axis, a forest, and retain only the nonwrapping plaquettes involving this axis. The transverse links now form open convolution chains. Successive end integrations give $Z(\beta/2)\le(C\beta^{-h/2})^{3V(1-1/L)}$ by the isolated quadratic minimum of the faithful cost. This proves (3) since $L\ge\log\beta$. In particular $\|1-U_f\|$ has $L^p$ norm at most $C_p/\sqrt\beta$ for every fixed finite $p$.

## 2. A lower bound with the exact number of cut links

Use the partition into open boxes $B$ of sides in $[M,2M]$ from [§1 of the first comparison](maxwell-local.md#1-cost-of-opening-the-torus). Write $v_B$ for box volume, $b$ for the number of boxes and $q=O(V/M)$ for the total number of cut links, including any wraps cut within one box. Let $J_B$ be the integral of the scaled Gaussian including the zero-coordinate Haar factor as in that proof. It is independent of the tree. Changing a tree by subtracting a vertex gradient in the linear coordinates gives an integer change on chord readings with integer inverse. We prove
\[
          \log Z\ge\sum_B \log J_B-\tfrac h2 q\log\beta-CV/M .           \tag{4}
\]

Use a shortest-path tree of the cubical boundary, a shortest-path tree of the interior, and one connecting edge. Their combined diameter is $O(M)$ because each face of the boundary has that diameter and opposite faces are joined along adjacent faces. For the boundary variables take the nontree bonds **lying in the boundary complex**. An edge with both endpoints on the boundary lies there for these side lengths. The Schur complement on boundary chords of the scalar tree-fixed curl energy dominates the Gram matrix of face curls in the boundary alone. Indeed interior minimization cannot change such curls. The latter matrix is positive definite since this boundary is a cubical three-sphere with zero first cohomology and the boundary tree is fixed. It is integral, hence has determinant at least one. This removes the logarithmic determinant loss from the earlier argument.

We need a variance estimate for the remaining pinned Gaussian. In any diameter-$O(M)$ tree a scaled chord has variance at most $C M^2$ per color. Its cycle $j$ has $\|j\|_1\le CM$. The variance is $\langle j,\Delta_1^{-1}j\rangle$, where $\Delta_1=d_1^* d_1+d_0 d_0^*$ on open-box edges. To verify the formula take the least-norm filling $d_1^*f=j$. It is $d_1\Delta_1^{-1}j$ since $j$ is a cycle and the coexact subspace is invariant. Its squared norm gives the variance on standard exact curvature. Each entry of $\Delta_1^{-1}$ is bounded by a constant. In the product basis of path sines and cosines in [§3](maxwell-local.md#3-a-dimension-independent-restriction-estimate) the normalized eigenfunctions are bounded by $C M^{-2}$ and eigenvalues below by $c|n|^2/M^2$, for multi-indices $0<|n|\le CM$. The diagonal is at most $CM^{-2}\sum_{0<|n|\le CM}|n|^{-2}=O(1)$ in dimension four. Positivity bounds the other entries. Conditioning any chord coordinates to zero only reduces variances.

Use independent unit balls with uniform Lebesgue measure for the scaled boundary chords. Use the centered Gaussian with those chords pinned to zero for the interior variables, restricted to stay in the fixed exponential chart after dividing by $\sqrt\beta$. The Gaussian probability of the restriction is at least $1-CM^4 e^{-c\beta/M^2}\ge1/2$ by the variance estimate. Under the resulting product comparison, each scaled log $u_e$ has $L^4$ norm at most $CM$ and each linear face curl has $L^2$ norm at most $C$, since the unconditioned pinned curls are Gaussian with covariance a projection and boundary terms are bounded. The boundary energy costs $O(v_B/M)$ and its cross term with the interior variables has mean zero. Normalized ball volumes and Gaussian factors cost at most $O(v_B/M)$ in negative log relative to $J_B$ by the Schur determinant estimate.

For logs $a_e=u_e/\sqrt\beta$ in the chart and $A_f$ the largest of the four norms on $f$,
\[
 \left|s_f-\tfrac12|(d_1a)_f|^2\right|
         \le C\left(|(d_1a)_f| A_f^2+A_f^4\right).                     \tag{5}
\]
This is the first-order product expansion of $U_f-1$ with error $O(A_f^2)$. One may also use $\|U_f-1\|$ in place of $|(d_1a)_f|$. Thus the expected absolute error in the scaled action is at most $C(M^2/\sqrt\beta+M^4/\beta)\le C/M$ per face by (1). The log Haar error per chord is $O(M/\sqrt\beta)$ in mean. Jensen on the exponential of the combined corrections yields the internal lower bound. Restrict the gauge-transformed cut links to radius $\beta^{-1/2}$. Each crossing face contains only these links and boundary bonds so the additional action costs $O(q)$ and the cut ball volumes give the explicit term of (4).

For fixed internal links $U$ put $H(U)=\int e^{-\beta S_\times}dU_{\rm cut}$, with $S_\times$ the crossing cost. On each of the $4b$ positive interfaces the parallel cut links are indexed by a transverse connected box. Keep just the faces joining successive cut links on a spanning tree of that box. Their other two links are internal. Integrating out the leaves gives a factor at most $C\beta^{-h/2}$ per tree edge by Haar invariance. These trees have disjoint cut variables, also when an interface wraps onto the same box. Consequently
\[
                 \log H(U)\le-\tfrac h2(q-4b)\log\beta+Cq.             \tag{6}
\]

## 3. Reading many local trees in a single global chart

Return to the actual periodic measure. Write $G_B$ for the event $\max_{f\subset B}\|1-U_f\|\le c_0/M$ with fixed sufficiently small $c_0$. By (3), $p_B=\mu(G_B)\ge 1-CM^4 e^{-c\beta/M^2}$. Use a global tree in $B$ whose paths change coordinates in the same prescribed order from the lower corner. The paths to two neighboring vertices differ along a strip of width one. After the differing coordinate the later steps are identical parallel steps one unit apart. Thus each global chord is a product of conjugates of only $O(M)$ plaquettes. Its log $a_e$ is in the chart on $G_B$ and $\|a_e\|_{L^p(G_B)}\le C_p M/\sqrt\beta$ by Minkowski and (3), where the norm uses the conditional law. The bound (5) with the actual face norm applies in expectation. In particular
\[
       \|(d_1 a)_f\|_{L^2(G_B)}\le C(\beta^{-1/2}+M^2/\beta)
                                      \le C/\sqrt\beta.               \tag{7}
\]

Pack disjoint $k$-cubes $D_i$ in $B$, away from the lower plane in the **last** coordinate of the path order. There are at least $c v_B/k^4$ such cubes. The global tree inside each cube consists only of last-direction bonds. They all belong to its own local ordered tree. Let $a'$ be the log after local tree fixing, based at the lower corner of the cube, and $b'$ the linear tree fixing of $a$ there. Both vanish on the local tree. The local chord logs are in the chart on $G_B$ with $L^p$ norms at most $C_p k/\sqrt\beta$. Change only the local nontree chords by
\[
                         \widetilde a=a+(a'-b').                       \tag{8}
\]
Outside them keep $a$. This preserves the global tree gauge. The linear local readings of $\widetilde a$ are exactly $a'$, since $a-b'$ is a vertex gradient within the cube. Holding the local tree links fixed, the change on each remaining edge is a left and right group translation in exponential coordinates followed by an additive translation depending only on the fixed variables. It is injective on $G_B$ and has absolute Jacobian $j(a_e)/j(a'_e)$ there, where $j$ is the chart Haar density. This follows by first retaining the local tree coordinates and using the triangular derivative. No injectivity assertion on an unbounded Lie algebra is needed.

For an internal face the plaquette computed from $a'$ is conjugate to the one from $a$ by a path of length $O(k)$ in the global frame. The conjugator has $L^4$ distance to one at most $C k M/\sqrt\beta$. Its change on $U_f-I$ therefore has $L^2$ norm at most $C k M/\beta$ by (3). Applying the product expansion to both sets of links yields
\[
 \|(d_1(a'-b'))_f\|_{L^2(G_B)}
   =\|(d_1(a'-a))_f\|_{L^2(G_B)}\le C M^2/\beta .                    \tag{9}
\]
Moreover $a'-b'$ vanishes on the local tree. The same strip argument applied linearly to (9) gives $\|(a'-b')_e\|_{L^2(G_B)}\le C k M^2/\beta$. Faces that touch a changed edge without being internal to a single patch number at most $C v_B/k$. On these use the last, weaker bound for the curl difference.

By (7), (9) and Cauchy–Schwarz the mean absolute change of quadratic action per site is bounded by
\[
 C\left(M^2/\sqrt\beta+ M^4/\beta+
       \tfrac1k(kM^2/\sqrt\beta+k^2 M^4/\beta)\right)\le C/M.          \tag{10}
\]
The factor $1/k$ here is the boundary fraction. Power counting uses $k\le M$ and $\beta\ge M^6$. The expected absolute log Jacobian and original log Haar corrections cost at most $C v_B M/\sqrt\beta$. Together with (5) these estimates compare the true action and the Gaussian energy of $\widetilde u=\sqrt\beta\,\widetilde a$ at entropic cost $C v_B/M$.

## 4. Entropy with the correct sign of the missing faces

Let $\lambda_B$ be product Haar inside $B$. Integrating the cut links out and using subadditivity of relative entropy against a product yields
\[
  \sum_B[D(\mu_B\Vert\lambda_B)+\beta\mathbb E_\mu S_B]
                     \le -\log Z+\mathbb E_\mu\log H .                 \tag{11}
\]
Write $\rho_B$ for the law of $d_1\widetilde u$ under the conditioned marginal and $\gamma_B^{\rm ex}$ for standard Gaussian on the exact face space. In tree gauge the scaled chart density of Haar relative to the Gaussian in the transformed coordinates is
\[
  J_B e^{\|d_1\widetilde u\|^2/2}
         \prod_e \frac{j(a_e)}{j(0)}
         \left|\det\frac{\partial\widetilde u}{\partial u}\right|^{-1}.
\]
The product is on global chords. Using data processing and splitting the marginal at $G_B$ at binary entropy cost at most $\log2$ gives
\[
 p_B D(\rho_B\Vert\gamma_B^{\rm ex})
 \le D(\mu_B\Vert\lambda_B)+\log 2+p_B\log J_B
       +\beta\mathbb E_\mu[1_{G_B} S_B]+C v_B/M .                     \tag{12}
\]
The bad part of the internal action enters with a nonpositive sign after summing and using (11). Replacing $p_B\log J_B$ by $\log J_B$ costs at most $C(1-p_B)v_B\log\beta$ using the elementary determinant lower bound on $J_B$. Combining (4), (6), (11) and (12) cancels the cut-link logarithm. The remaining $O(b\log\beta)$ fits inside $O(V/M)$ since $b=O(V/M^4)$ and $M\ge\log\beta$. For at least one box,
\[
                       D(\rho_B\Vert\gamma_B^{\rm ex})\le C v_B/M .
\]
Apply [the exact-subspace restriction, entropy and trace estimates](maxwell-local.md#3-a-dimension-independent-restriction-estimate) to the disjoint cubes of §3. The transformed field is a genuine exact linear curvature, and each of its readings is the desired local gauge-fixed group log by (8). Thus some cube has combined entropy costs at most $C k^4/M$. Root conjugation, Pinsker, removal of the conditioning and translation as in the earlier proof give (2) for the ordered local tree. This already includes spatial slices by ordering time first.

## 5. Changing to an arbitrary patch tree

We give the remaining TV argument to avoid assuming that nonlinear tree changes preserve a Gaussian. Start with the infinite Gaussian compressed to the exact space of $D$, denoting its covariance by $\Sigma$. By [the extension estimate](maxwell-local.md#3-a-dimension-independent-restriction-estimate), $cI\preceq\Sigma\preceq I$. For a sample $F$ let $u$ be its ordered-tree primitive and $v$ its primitive in any prescribed tree. With probability at least $1-C\beta^{-5}$,
\[
 \max_f|F_f|\le C\sqrt{\log\beta},\qquad
 \max_e|u_e|\le C k\sqrt{\log\beta},\qquad
 \max_e|v_e|\le C k^3\sqrt{\log\beta}.                                \tag{13}
\]
The ordered bound uses strips. For $v$ the loop current has $\ell^2$ norm at most $C k^2$ since its tree path is simple. The least-norm filling has norm at most $C k^3$ by the open Hodge eigenvalue bound in the first comparison. Apply Gaussian tails and union bounds. All constants are independent of the tree.

On (13) exponentiate $u/\sqrt\beta$, gauge fix to the new tree with the new root held fixed, and let $v'$ be the resulting scaled logs. Write $\eta=\sqrt{\log\beta/\beta}$. The product for a rooted chord uses $O(k^4)$ factors with total log norm at most $C k^5\eta=o(1)$. Its linear term is $v/\sqrt\beta$, and the log error is at most $C k^{10}\eta^2$ by the product expansion with total norm as parameter. Since $k^7\eta=o(1)$ this gives $\max |v'_e|/\sqrt\beta\le C k^3\eta$. The face holonomies change by conjugators at distance at most $C k^5\eta$ from one. Their distances to one before conjugation are at most $C(\eta+k^2\eta^2)$. As in (9),
\[
                      \max_f |(d_1v'-F)_f|\le C\sqrt\beta\, k^6\eta^2.
\]
With $F'=d_1v'$ it follows on (13) that the Gaussian exponent changes in absolute value by at most $C k^{10}\beta\eta^3$, using the bounded inverse covariance and $k^6\eta=o(1)$.

Choose the same root for both gauges, even when this reroots the ordered tree. Its linear readings do not depend on the root. The group change of trees with common root is invertible and preserves product Haar on chords, by gauge fixing from the same Haar link law in both trees. The linear change between tree coordinates has absolute determinant one, so their volume factors relative to exact curvature cancel. Hence $F\mapsto F'$ is injective on (13) and the absolute log Jacobian is bounded there by $C k^7\eta$ from the two chart densities. Both log costs are at most $C k^4/M$ since $k^4\le M\le\beta^{1/6}$. In particular $M k^6(\log\beta)^{3/2}/\sqrt\beta$ is bounded. Integrating the positive part of the density difference on the image of (13), and allowing arbitrary outputs on its complement, costs at most $C(k^4/M+\beta^{-5})$ in TV. If the ordered readings of the true law have a failure mark, apply an arbitrary rule there and charge their probability once more, bounded by their TV error against a Gaussian without marks. This proves (2) for every prescribed tree.

The [assignment on the earlier exponent](../reviews/maxwell-integrated.md) does not certify (8)–(10) or §5. These require a separate check. The remaining physical obstacle is unchanged. A TV result at this scale alone cannot decide the thermal rank at fixed physical length.

# Flatness of unrestricted Wilson ground configurations on the four-dimensional grid

**Role and verdict.** Independent mathematical challenge, GPT-6.3 Astra, 16 December 2026, project base `455e4afe9d5ed6472ccba5dc80315f4489e61b9b`. I took the proposed comparison as a question, without the proposer's proof. I used the [local repair note](../proofs/plaquette-healing.md) and [earlier review](plaquette-healing.md) for the pointwise precedent and topology checks. **I obtain the comparison even in translation average, and hence flatness.** The argument below is an original analytic derivation for independent audit. There is no kernel replay or priority claim. This concerns classical local minimizers of the unscaled lattice action. It gives no physical spectral conclusion.

## 1. Definitions and result

Fix a connected simply connected compact matrix Lie group $G$ with faithful unitary representation of dimension $d$, in particular defining $SU(2)$. Write $|u|$ for distance from the identity in a fixed bi-invariant Riemannian metric and use the same bars for its Lie algebra norm. At unit lattice spacing prescribe $U_{yx}=U_{xy}^{-1}$ and multiply in path order. Gauges act by $U^g_{xy}=g_xU_{xy}g_y^{-1}$. Count each geometric elementary square once, in either orientation and at any of its corners. Then
\[
 s(u)=1-\operatorname{ReTr}(u)/d=\|1-u\|_{\rm HS}^2/(2d)\asymp_G |u|^2 .
\]
The comparison follows from faithfulness, the differential at the identity and compactness. An initially nonunitary compact matrix group can be conjugated to this convention by averaging the Hermitian form, leaving the trace unchanged. Constants denoted by $C$ may change and include the fixed metric and representation. Set
\[
 B(D)=\sum_{p\subset D}|U_p|^2,\qquad S(D)=\sum_{p\subset D}s(U_p).
\]
All cubes are closed. Boundary links are the links **contained in** the boundary, including the seams. Inward edges can change. Ground means that every finite change of links, with all other links held fixed, has nonnegative difference of the finitely many affected plaquette terms. No boundary condition at infinity, finite total action, path of decreasing action, topological sector restriction or stationarity of a probability law is imposed.

Let $R=2^k$, $k\ge0$, $N=4R$, $D_r=[-r,r]^4$, and choose $a_i$ independently uniformly among the integers in $[-3R,-R]$. Then $D_R\subset Q_a=a+[0,N]^4\subset D_{4R}$. Put $E=S(D_{4R})-S(D_{R-1})$. The proof also works counting only those original squares in $D_{4R}$ **disjoint from** $D_{R-1}$, since every boundary square used is disjoint from it. Define $m(Q_a)$ as the minimum of $S(Q_a)$ with the boundary links prescribed, including their square terms. Compactness gives a minimum. I claim
\[
                      \mathbb E_a m(Q_a)\le C\min(E,E^{3/4}).          \tag{1}
\]
The only probability in (1) is the finite average over translations of an arbitrary deterministic field. Sections 2–5 prove (1), §6 gives a quantitative finite-volume implication, §7 checks obstructions, and §8 records prior work.

The main issue is a sum of squares. Bounding a maximum curvature using the total action would cost too much. Instead, on a boundary three-cube of side $l$ we seek a frame with $l\sum_e|U^g_e|^4$ bounded. A collar of thickness comparable to $l$ can then cost a constant. One must pay for **both** boundary dimensions two and three and choose compatible frames.

## 2. A small-action gauge on a lattice cube

Let $P=[0,l]^q$ with integer $l\ge1$ and $q=2,3$. Use counting norms over positive cells and write $D=l^{2-q/2}B(P)^{1/2}$. For $D\le\epsilon$ there is a vertex frame $b$ in which the short logarithms $A_e=\log U^b_e$ satisfy
\[
 l^{1-q/4}\|A\|_{4,P}
    +l^{(5-q)/4}\|A\|_{4,\partial P}\le C D.                        \tag{2}
\]
Only tangential boundary edges enter. Here and below all small constants are fixed independently of $l$.

**Linear estimate.** Use the additive coboundary $d_0$ on vertex functions with sign $(d_0 v)_{xy}=v_x-v_y$, the oriented curl $d_1$ on edges, and the counting adjoint $d_0^*$. For any algebra-valued one-cochain $A$,
\[
 \|d_1 A\|_2^2+\|d_0^* A\|_2^2
   =\sum_i\left(\|\partial_i^* A_i\|_2^2+
                \sum_{j\ne i}\|\partial_j A_i\|_2^2\right).          \tag{3}
\]
Here $\partial_i$ is the vertex-to-edge difference on $[0,l]$ in coordinate $i$, tensored with the identity in other coordinates. The mixed terms cancel by commuting differences with adjoints in distinct directions. The longitudinal adjoint term includes both squared endpoint values as well as all squared longitudinal differences. By telescoping it controls $l^{-2}\|A_i\|_2^2$ up to a constant. Copy the last value of $A_i$ once at coordinate $i=l$ to view it on the vertex grid. The right side controls all its first differences up to a fixed factor.

Writing $H$ for the square root of (3) gives
\[
 \|A\|_{4,P}\le C l^{1-q/4}H,\qquad
 \|A\|_{4,\partial P}\le C l^{(3-q)/4} H,\qquad
 \|v\|_{4,P}\le C l^{1-q/4}\|d_0v\|_2\quad(\text{mean }v=0).         \tag{4}
\]
For detail, interpolate affinely on the ordered simplex subdivision of the grid rescaled to the unit cube. The $H^1$ norm for $A_i$ is at most $C l^{1-q/2}H$. On each simplex the $L^p$ norm to power $p$ is comparable to the sum of vertex powers times its volume, also on boundary simplices. The unit cube Sobolev bound into $L^4$ and trace bound into $L^4(\partial)$ apply in both dimensions. For the trace one can integrate the normal derivative of $|f|^4$ along lines and use $\|f\|_6^3\|\nabla f\|_2$ for its integral, with the ordinary $H^1$ to $L^6$ bound. For mean-zero $v$, the grid Poincaré bound $\|v\|_2\le C l\|d_0v\|_2$ follows by telescoping on intervals and successively averaging coordinates. This proves (4) with the required endpoint convention.

**Continuation estimate.** Seek $d_0^* A=0$, $X=l^{1-q/4}\|A\|_4<\eta$. Then $\max|A_e|\le\eta$, so the short logarithms are in one fixed chart. Comparing the logarithm of a product of four exponentials with the signed sum gives
\[
 \|d_1A\|_2\le C(B(P)^{1/2}+\|A\|_4^2),\qquad
 X\le C(D+X^2).                                                     \tag{5}
\]
Every edge enters boundedly many curls. The estimate holds also at $X=\eta$ for sufficiently small $\eta$. Fix $\eta$ small enough to absorb the quadratic term on $[0,\eta]$. With $D$ sufficiently small every such solution has $X\le C D<\eta/2$, and (4)–(5) give (2).

Existence of such a frame is open among fields along a continuous path satisfying this smallness hypothesis. Indeed vary the frame on the left by $\exp(v_x)$ with $\sum v_x=0$. The derivative of an edge logarithm at zero is
\[
      (d_0v)_{xy}+O\big(|A_{xy}|(|v_x|+|v_y|)\big)
\]
by smoothness of logarithm and multiplication. The derivative of the divergence has mean-zero range. Paired with $v$, its error relative to $\|d_0v\|_2^2$ is at most $C\|d_0v\|_2\|A\|_4\|v\|_4\le C X\|d_0v\|_2^2$. Thus it is invertible on the mean-zero space for our choice of $\eta$ and the finite-dimensional implicit function theorem applies. Closedness follows by compactness of the vertex frames at each fixed $l$ and the strict improvement in (5).

**A path of controlled action.** This step matters on the grid. Scaling the logarithms of arbitrary original links need not work. First gauge all links in the last direction to one along their separate lines. With $z$ the last coordinate choose a slice $z=h$ with tangential $B$ at most $B(P)/(l+1)$. At integer step $t=0,\ldots,l$ put the tangential links from slice
\[
                 h+\operatorname{sgn}(z-h)(|z-h|-t)_+
\]
on slice $z$, and keep normal links one. The chosen slice may be used $l+1$ times, all other slices at most once. Adjacent slice labels coincide or are consecutive, with each noncollapsed step used at most once. Hence the action $B$ is at most $3B(P)$. Between steps $t,t+1$ join corresponding tangential links along shortest geodesics. The sum of squared distances moved is at most $B(P)$, since each changing pair corresponds to a different original normal plaquette in this gauge. By the product triangle inequality and bounded incidence, every intermediate $B$ is at most $C B(P)$. At the end the field repeats one slice. Continue the same procedure within that slice, repeating each stage on every copy. This multiplies the lower-dimensional bound by $l+1$, canceled by the choice of slice. The last one-dimensional field is flat. Any intermediate frame changes can be repeated on all identical copies and preserve the existence property.

This supplies a path, up to gauge equivalences, from a flat field through fields of $B$ at most $C B(P)$. A flat field on this cube has the zero logarithms in a tree frame by elementary square commutations. Choose $\epsilon$ small enough for (5) along the whole path. Open and closed continuation from the flat end proves (2).

## 3. Extending compatible frames

For a $q$-cube $P$ of side $l$ let
\[
 T_q(g,P)= l^{1-q/4}\Big(\sum_{e\subset P}|U^g_e|^4\Big)^{1/4}.
\]
A prescribed boundary frame $g$ has boundary size $T_{q-1}(g,\partial P)$ with the same side length. For $q=2,3$ and $D\le\epsilon$, if the boundary size is bounded by a fixed $M$, one can extend $g$ with
\[
                     T_q(g,P)\le C_M\big(T_{q-1}(g,\partial P)+D\big). \tag{6}
\]
Here is the needed trace extension argument in detail.

In the frame $b$ of (2), the boundary values $f=g b^{-1}$ satisfy $\operatorname{dist}(f_x,f_y)\le |U^g_e|+|U^b_e|$. Thus
\[
  J= l^{(5-q)/4}\Big(\sum_{e\subset\partial P}
                    \operatorname{dist}(f_x,f_y)^4\Big)^{1/4}
       \le T_{q-1}(g,\partial P)+C D .
\]
We need an extension with the corresponding bulk size at most $C_M J$. On the rescaled unit cube boundary, interpolate $f$ in the ambient matrix space on the fine simplices, projecting back in a fixed tubular neighborhood. Each simplex oscillates by at most $C l^{-(5-q)/4}J$, so this works for all large $l$ with bounded $J$ and for all $l$ with sufficiently small $J$. The resulting map has tangential $L^4$ derivative at most $CJ$, by scaling the affine interpolation on each simplex, including its diagonal edges by paths of bounded length. It agrees at every original vertex.

For small $J$, Morrey's inequality on the connected unit cube boundary puts the image within $C J$ of a single value. Extend in a chart by radial projection on the outer half collar and taper the chart difference to zero on its inner edge, using the max norm radius about the center. This gives a continuous $W^{1,4}$ map with derivative norm at most $C J$. For $J$ bounded but above this small threshold, the family of boundary maps is precompact in the uniform topology by the same Morrey bound. Take a finite uniform net of maps in the family, with radius sufficiently below the injectivity radius. Each net map has a continuous filling because $\pi_1(G)=\pi_2(G)=0$ in the respective dimensions. Approximate its filling uniformly by a Lipschitz map, using fine affine interpolation and projection without requiring exact agreement at the boundary. Put this approximation on the inner half cube. Join its boundary radially to the actual map by short geodesics across the outer collar. Geodesic interpolation on the chosen compact neighborhood of the diagonal has bounded derivatives. The collar's $L^4$ derivative is therefore bounded in terms of the net, $M$ and $G$, as is that of the whole filling. Since $J$ is bounded below here this is at most $C_M J$. In the remaining case of bounded $l$ and $J$ bounded below, arbitrary interior vertex values suffice after adjusting $C_M$.

To sample a continuous $W^{1,4}$ filling $F$, apply Morrey on each rescaled fine $q$-cube $K$. Its vertex oscillation to power four is at most $C l^{q-4}\int_K|\nabla F|^4$, since $q<4$. Summing recovers the desired bulk bound for the vertex map. Multiply it on the right by $b$ and apply (2) to get (6). No four-dimensional extension theorem for the **frame** has been assumed.

## 4. The mesh on the whole boundary

For every dyadic $l\in[1,N]$, subdivide the eight facets of $Q_a$ into three-cubes of side $l$, using the common grid from $a$. For each such three-cube $P$ define
\[
 K(P)=l B(P)+l^2\sum_{F\text{ square facet of }P} B(F),\qquad
 H_l=\sum_{P\text{ at scale }l} K(P).
\]
We have
\[
                       \mathbb E_a H_l\le C E l/N.                    \tag{7}
\]
Indeed, for any fixed elementary square to be in a facet of $Q_a$, one of its two transverse coordinates must equal one of the two corresponding end values. This has probability at most $C/N$. To lie in a subdivision two-face, the other transverse coordinate must also be on the corresponding translated $l$-grid, independently at probability at most $C/l$. There are only two choices of which transverse coordinate is first, and all incidences at a fixed scale have bounded multiplicity. All contributing squares belong to the annulus. This calculation uses four independent translation coordinates, avoiding fixed costly ridges.

**Adaptive case.** Call a three-cube of side $l\ge2$ bad if $K(P)>\epsilon^2$ with $\epsilon$ as in (2). To balance sizes across *all* seams, mark every three-cube of side $l\ge2$ within ambient max distance $4l$ of any bad cube of side $\le l$, using even the abstract grid cubes not yet reached by subdivision. Every ancestor of a marked cube is marked. Subdivide the marked cubes, starting at the eight roots, stopping at unmarked cubes or side one. Write $\mathcal P$ for the leaves and $M_l$ for the number of marks at scale $l$.

A bad cube of side $\le l$ has only $C$ scale-$l$ three-cubes within this distance, including those on other facets, by counting separately in each facet. From (7),
\[
 \mathbb E_a M_l\le C\min\big((N/l)^3,\ \sum_{2\le j\le l,\ j\ {\rm dyadic}} E j/N\big)
             \le C\min\big((N/l)^3,E l/N\big).
\]
Since each split increases the leaf count by seven, summing the two geometric series about $l/N=E^{-1/4}$ gives
\[
 \mathbb E_a\sum_l M_l\le C\min(E,E^{3/4}),\qquad
                   \#\mathcal P=8+7\sum_l M_l .                       \tag{8}
\]
For $E\le1$ just sum the second bound and for $E>N^4$ just sum the first. In particular there is no logarithmic loss.

If a leaf $P$ of side $l$ is at distance at most $l$ from a leaf $P'$ of side $\le l/4$, the parent of $P'$ has side $j\le l/2$ and was marked by a bad cube of side $\le j$. That bad cube is at distance $\le l+j+4j\le4l$ from $P$, contradicting its stopping. Consequently touching leaves differ in size by at most two, also at corners. The function
\[
                 w(y)=\min_{P\in\mathcal P}
                         (l_P+\operatorname{dist}_\infty(y,P))
\]
is 1-Lipschitz on the boundary and $l_P/2\le w(y)\le l_P$ on $P$.

Use the following common subdivision of the lower-dimensional interfaces. Take the two-dimensional intersections between adjacent leaves, counting each once. They are dyadic squares of side the smaller of the incident sizes. Indeed the grid coordinates on adjacent facets agree along their ridge. Each side of a leaf faces a unique neighboring direction, in its own facet or across an original ridge. It is covered by one such square or by four of half side. Cut the sides of the resulting squares at all incident corners and junctions. Along a leaf of side $l$ all these cuts have coordinates on its $l/2$ grid (on the unit grid if $l=1$) since all incident leaves have size at least $l/2$. Thus their nonempty segments are comparable to $l$ and their number per leaf is bounded. Interfaces touching only in lower dimension share the same segments and vertices. In particular this construction never introduces a new two-dimensional cut through the interior of a leaf.

Choose frames arbitrarily at the resulting vertices. On a segment of length $j$, choose the vertex frames so the transformed links are all the same $j$-th root along a shortest geodesic of the prescribed endpoint-adjusted product. Successively solving for the frames from one end gives the prescribed frame at the other. The link distances are $\le \operatorname{diam}(G)/j$. Next extend frames on each interface square by (6) and finally on each three-cube by (6). Each square of side $j>1$ is a facet of a leaf of that size, giving $j^2 B(F)\le\epsilon^2$. Each leaf of side $l>1$ gives $l B(P)\le\epsilon^2$. Unit cells require no new vertices and satisfy the bounded conclusions by compactness. At each step sums over a bounded number of comparable boundary pieces keep the input $M$ bounded. This yields **one** gauge on the entire boundary satisfying
\[
          l_P B(P)\le C,\qquad T_3(g,P)\le C \qquad(P\in\mathcal P). \tag{9}
\]

**Small root case.** If $H_N\le\delta$ for sufficiently small fixed $\delta$, take just the original eight facets and $w=N$. There is an improved gauge with
\[
                   N B(P)\le H_N,\qquad T_3(g,P)\le C\sqrt{H_N}.     \tag{10}
\]
For each original two-face $F$ the distance of its perimeter product from one is at most $\sum_{p\subset F}|U_p|\le N B(F)^{1/2}\le\sqrt{H_N}$, by elementary path sweeps. Gauge at the sixteen coarse corners by transport from the lowest corner in coordinate order along full sides. Commuting a final side through the ordered path costs at most three such perimeter bounds. Every endpoint-adjusted coarse product is therefore $O(\sqrt{H_N})$ from one. Distribute these products along the sides as above, then apply (6) on the two- and three-faces, using $D\le\sqrt{H_N}$ at both stages. This proves (10), including its zero case. It avoids paying even a constant for an exactly flat trace.

## 5. A collar of varying thickness and the cost of a filling

Work first in the boundary gauge of (9) or (10). For the mesh in either case I claim that the action of a filling is at most
\[
 C\sum_{P\in\mathcal P}\left(l_P B(P)+
              l_P\sum_{e\subset P}|U^g_e|^4+
              l_P^{-1}\sum_{e\subset P}|U^g_e|^2\right).            \tag{11}
\]
The last two quantities in parentheses are bounded by $T_3^4$ and $C T_3^2$ respectively, by counting edges and Cauchy–Schwarz.

Write $o$ for the center and $t(x)=N/2-\|x-o\|_\infty$ for depth. On vertices of depth at most $N/4$, project radially about $o$ to the boundary and round coordinatewise to a nearest boundary vertex $\pi x$, with fixed ties. This fixes the boundary. In this collar the unrounded projection is uniformly Lipschitz in lattice units. For each edge between such vertices choose a bounded-length boundary path between projected endpoints, reversing on reversal, using the given edge on the boundary. Close projected vertices can be joined in a common facet or via a common ridge, as they cannot be on opposite facets for large $N$. Call the transport $W_e=\exp A_e$ along this path, taking shortest logarithms and opposite signs on reversal.

The projected paths from any elementary square wholly in the collar make a loop of bounded length in a bounded neighborhood of the projected vertices. It fills on the boundary by boundedly many unit squares in this neighborhood. Indeed its coordinate bounding box cannot reach opposite ends in any axis. In each coordinate move all vertices a unit at a time toward the touched end if there is one, otherwise toward a fixed coordinate in the box, stopping when reached. A moving transverse edge lies in a boundary facet preserved by the slide, and a parallel edge only shortens or retraces. Thus the slides sweep boundary squares and contract the loop. This also covers corners. By the product distance estimate, $|W_p|$ is bounded by the sum of the boundary square distances in this bounded filling, irrespective of individual link sizes.

Set $\lambda(x)=(1-8t(x)/w(\pi x))_+$ on the collar and zero elsewhere. For an edge there set $\lambda_e$ to the minimum of its endpoint values, prescribing $\exp(\lambda_e A_e)$. Put identity on all other edges. The original gauged boundary is retained. Any square with a nonzero edge weight is wholly in the collar for sufficiently large $N$. Fix one projected vertex $y$ of such a square and write $w=w(y)$. All its projected data are within a bounded distance of $y$. Depth is at most $Cw$, and the weights on that square differ by at most $C/w$ by Lipschitz control of $w$ and bounded displacement of projections. For bounded $w$ these assertions follow by increasing the constant, using $w\ge1$.

For the resulting square $V_p$ one has
\[
 |V_p|^2\le C\left(|W_p|^2+
              \sum_{e\in\partial p}|A_e|^4+
              w^{-2}\sum_{e\in\partial p}|A_e|^2\right).             \tag{12}
\]
Indeed for small logarithms compare each product with the exponential of its signed sum to second order, taking one common weight out of the sum at error at most $(C/w)\sum |A_e|$. If any logarithm is above the fixed chart threshold, the quartic term already controls the squared diameter. This deals with isolated large links, including cut-locus values. The terms involving $A_e$ are bounded by the corresponding sums of powers of the gauged boundary link distances along the bounded paths.

Each boundary datum at $z$ is charged at most $C w(z)$ times in (12), using any incident vertex for $z$. At a fixed integer depth the inverse of the unrounded projection on the corresponding concentric shell is dilation about $o$ by $1-2t/N$. Thus all vertices at that depth projecting within a fixed distance of $z$ lie in a ball of bounded radius even after rounding. They meet boundedly many unit squares. The eligible depths are $O(w(z))$, since $w$ is Lipschitz and at least one. The weights $w$ and $w(z)$ are comparable for every such occurrence. Summing (12), and using $w(z)\asymp l_P$ on each incident leaf, gives (11). For bounded $N$ one may simply keep the gauged boundary and put identity elsewhere, bounding the cost by a constant times the boundary link squares, as covered by (11). Finally extend the vertex frame to the remaining lattice vertices arbitrarily and undo it. All prescribed links return exactly.

It follows from (9) that $m(Q_a)\le C\#\mathcal P$ for all translations. By (10) it is at most $C H_N$ whenever $H_N\le\delta$. If $E\ge1$, use (8) directly. If $0\le E<1$, use the latter bound on $H_N\le\delta$ and the leaf bound on its complement. The probability of that complement is at most $C E/\delta$ by (7), and (8) charges all splits by $C E$ in expectation. This proves (1) for all $R$, uniformly in the original field.

## 6. Ground states, finite boxes and limits

Write $A(r)=S(D_r)$. Any square incident on a changed nonboundary link of $Q_a$ is contained in $Q_a$. In fact for an edge in direction $i$ its other three coordinates are strictly interior unless it is a boundary edge. Thus no exterior term changes, even for edges with one boundary endpoint. A ground configuration satisfies $S(Q_a)=m(Q_a)$, so (1) gives
\[
 A(R)\le C\min\{A(4R)-A(R-1),\, A(4R)^{3/4}\}.                     \tag{13}
\]
Take $C\ge1$. Iterating the second bound $n$ times gives
\[
 A(R)\le C^4 \big(C'(4^nR)^4\big)^{(3/4)^n},
\]
using only boundedness of the plaquette cost. For each fixed dyadic $R$ the last factor tends to one. Thus the total action is finite. The annulus in (13) now tends to zero, forcing every square to have zero action. Conversely every flat field is ground by nonnegativity. Such fields exist, and they are vertex gauges of identity since square commutations and backtracking contract all finite loops on this grid.

**Quantitative consequence.** On $D_L$, $L\ge2$, fix arbitrary boundary links and let $h=S(D_L)-m(D_L)$. For $0\le h\le1$, (13) holds with $+h$ on the right whenever $4R\le L$, by comparing to the replacement in the smaller cube. Even when a boundary facet coincides, its links stay fixed. Put $n=\lfloor\log_2 L\rfloor$, $a_j=A(2^j)$ and $\rho=C/(1+C)<1$. Then
\[
 a_j\le C a_{j+2}^{3/4}+h,\qquad
 a_j\le \rho a_{j+3}+(1-\rho)h
\]
when the displayed larger index is $\le n$. For the second inequality use $R=2^{j+1}$ so that $R-1\ge2^j$ and move the inner term to the left. The first inequality applied to $\max(1,a_j)$ with constant $C+1$ gives a uniform bound for $a_j$ at all $j\le n/2$, by at least $\lfloor n/4\rfloor$ iterations back from the crude $C'2^{4n}$ bound. The second then gives
\[
          A(1)\le h+C_G L^{-\alpha},\qquad
          \alpha=-\tfrac16\log_2\rho>0 .                             \tag{14}
\]
Constants cover the finitely many small $n$. Thus for a fixed central plaquette action $\ge u$, $0<u\le1$, a box of radius chosen depending only on $G,u$ allows a decrease of at least $u/2$. If $h>1$ this last conclusion is automatic. There is no monotone path requirement.

For example, take a Wilson conditional law with fixed boundary at inverse coupling $\beta$ and normalized product Haar on the interior links. For any fixed $0<\eta<u$, first take $L$ large enough in (14) that this event requires excess $\ge u-\eta/2$. A neighborhood of any minimum of product Haar mass at least $c(G,L,\eta)>0$ has excess below $\eta/2$, by uniform continuity on the compact product and translation invariance of Haar on each link. Comparing integrals gives a bound $c^{-1}\exp[-\beta(u-\eta)]$ uniformly in the exterior. The constants are for **fixed** $u,\eta,L$. This yields no estimate of their adequate size for shrinking thresholds, no claim for effective actions and no commutation of limits.

## 7. Topology and an obstruction outside the hypotheses

The argument fills maps into $G$ only over two- and three-cells. For $SU(2)=S^3$ the two vanishings in §3 are immediate. For the other stated groups we use the classical $\pi_2(G)=0$ theorem, also explained in the [earlier review, §6](plaquette-healing.md#6-prior-art-and-limits-of-the-result). A boundary pure gauge sampled from a smooth map of nonzero degree has a flat lattice filling by arbitrary extension of its vertex frame. Thus $\pi_3(G)$ gives no obstruction here. Instanton arguments requiring a fixed bundle, regular frame or deformation through admissible fields change the comparison class. Conversely a torus with short cycles cannot be treated as this boundary by the same argument.

**Independent counterexample for a central quotient.** For $G=\widetilde G/\Gamma$ with $\widetilde G$ simply connected compact simple and $\Gamma\ne1$ finite central, and a faithful representation downstairs, both conclusions can fail. The following argument gives a nonflat ground configuration on $\mathbb Z^4$ as well as a failure of the sublinear comparison. In particular it applies to defining $SO(3)$. It uses the [relative flux test](plaquette-healing.md#5-nontrivial-central-quotients) with a spatial flux at infinity.

Work first on $\mathbb Z^3$. On squares with $|U_p|<\tau$ use the unique near-identity lift $s_0(U_p)$ for fixed small $\tau$. Choose arbitrary oriented link lifts to $\widetilde G$ and put $z_p=\widetilde U_p\,s_0(U_p)^{-1}\in\Gamma$ on such squares. Opposite orientations invert $z$ and moving the basepoint preserves it. Changing lifts changes $z$ by a central coboundary. The oriented product of $z_p$ over a closed small-square surface is thus well-defined, and continuous in the small-square domain (use local continuous choices of link lifts). In particular it is locally constant there.

On a unit three-cube with all six squares small the product is one. To check this, put the edges in a corner tree gauge. All edges are $O(\tau)$ from identity by a bounded number of square sweeps. Their short lifts have plaquette products equal to the short lifts of the plaquettes, for $\tau$ sufficiently small, and gauge transformations preserve the product. By multiplying cube identities, a nonidentity product on the boundary of a box forces a square of distance at least $\tau$ somewhere in it. Fields of finite total spatial action have finitely many such squares, so the flux product on large enclosing boxes stabilizes, independent of the exhaustion or any finite link change.

**Nonempty charged class.** Choose $1\ne\gamma\in\Gamma$, $\exp_{\widetilde G}X=\gamma$, and $b=(1/2,1/2,1/2)$. Let $F_p$ be the oriented flux through $p$ of $(x-b)/(4\pi|x-b|^3)$. Sums over unit cube boundaries are zero except for one value $1$ by the divergence theorem and the unit flux of a small sphere. Thus $F\bmod1$ is a closed $\mathbb R/\mathbb Z$-valued cellular two-cochain on the contractible cubic complex, hence is the coboundary of an edge cochain $a$ (ordinary cohomology, no support restriction). Set $U_e=\exp_G(a_e X)$, well-defined modulo one. Then $U_p=\exp_G(F_p X)$ and the action is finite, since at radius $r$ there are $O(r^2)$ squares of distance $O(r^{-2})$ from identity in the group. On large enclosing boxes the product of near lifts is $\exp_{\widetilde G}(X\sum F_p)=\gamma$ with outward orientation, whereas the products of the chosen commuting edge lifts cancel. Thus the stabilized flux is $\gamma^{-1}$.

Repeating these links on all fourth-coordinate slices and putting the fourth-direction links to one gives $E\le C R$. Every permitted translated cube has $N+1$ spatial slices with fixed outer square data enclosing $b$, all boundary squares small for large $R$. Each slice costs at least a fixed $c>0$ for **any** filling, by the cube identity. Hence $m(Q_a)\ge c(N+1)$ for every translation, contradicting the claimed power for this quotient.

**Existence of a nonflat ground configuration.** Minimize the three-dimensional total action over *all* finite-action fields with nonidentity stabilized flux, allowing the nonidentity value to vary. The infimum is finite by the construction, and positive by the cube test. Here is a compactness argument to prevent escape to infinity.

In a minimizing sequence the number of squares with distance at least $\tau/2$ is uniformly bounded. Pass to a subsequence with constant positive count and label these squares. By further subsequences each pair has a fixed relative position and orientations, or separating distance tending to infinity. This partitions the squares into finitely many bounded clusters drifting apart. Around each cluster choose a translated box of fixed sufficiently large radius whose interior contains it with a margin of two, and no other cluster for large sequence index. All boundary squares have distance $<\tau/2$. Multiplying the cube identities in the complement of the disjoint boxes inside one large enclosing box gives the stabilized flux as the product of the cluster fluxes. At least one cluster therefore has nonidentity product, and by another subsequence fix this cluster and product.

Translate to center that cluster and take a diagonal pointwise limit of links by compactness. The action is at most the infimum by lower semicontinuity of the nonnegative sum. The selected box still has its nonidentity product by continuity, and every square outside the box has distance $\le\tau/2$ in the limit since the other clusters have escaped. The limit has the same nonidentity flux at infinity, so it attains the infimum. Every finite change remains in this class, proving three-dimensional ground minimality. Repeating the minimizer on the fourth axis with unit transverse links now gives an unrestricted four-dimensional ground configuration. Every finite change costs a nonnegative spatial difference on each slice and a nonnegative additional transverse action. Nonflatness is forced by the flux. The same issue arises for a nonfaithful action factoring through such a quotient, since arbitrary link replacements downstairs lift independently.

## 8. Prior work and scope

**Finite checks.** I separately expanded both sides of (3) in ordered scalar edge pairs with integer arithmetic for $q=2,3$ and $l=1,2,3,4$. The coefficients agreed on all eight cubes (116,132 ordered pairs including zeros). To reproduce, for each signed list representing a divergence or curl add its coefficient vector times its transpose on the left. On the right do the same for each longitudinal adjoint difference with zero exterior values and for each transverse difference. I also enumerated all $1\le l\le64$, $0\le h\le l$, $0\le t<l$ in the slice map of §2. In all 91,520 transitions the nonconstant spatial steps at each stage were distinct forward unit pairs, only $h$ could repeat, and the changed layer pairs between stages were distinct unordered unit pairs. These are finite implementation checks of two identities. The general justifications are in §2.

I searched for lattice Wilson ground configurations under finite replacements, small-curvature lattice gauges, boundary extensions, and flux sectors. I did not locate (1) or the ground-configuration classification in those searches. This is limited search evidence.

* [K. Uhlenbeck, *Connections with $L^p$ bounds on curvature*, CMP 83 (1982), 31–42](https://doi.org/10.1007/BF01947069) is the continuum small-curvature Coulomb gauge precedent. The continuation strategy in §2 follows that idea. The cochain estimates, trace normalization and controlled grid path were derived here.
* [T. Bałaban, *Spaces of regular gauge field configurations on a lattice and gauge fixing conditions*, CMP 99 (1985), 75–102](https://doi.org/10.1007/BF01466594) concerns lattice regularity under gauge fixing. I checked the abstract only. [I. Chevyrev, arXiv:1808.09196v3, Theorems 4.5 and 4.12](https://arxiv.org/pdf/1808.09196v3) gives a two-dimensional lattice gauge construction with multiscale rectangle hypotheses. I use neither paper as a black box for (2).
* [M. Lüscher, arXiv:hep-lat/9811032v2, Lemma 7.3](https://arxiv.org/pdf/hep-lat/9811032v2) proves quantization and constancy of flux through parallel planes for admissible periodic $U(1)$ fields. [Ph. de Forcrand and O. Jahn, arXiv:hep-lat/0205026v1, equations (1)–(2)](https://arxiv.org/pdf/hep-lat/0205026v1) discuss local cube and global plane constraints in the $SO(3)$ Villain description. The noncompact spatial comparison and compactness argument in §7 use the Wilson action directly.

References are linked for context, with no external source files or code imported and no redistribution rights assumed. The deterministic estimate treats a single unit mesh. There is no selected quantum phase, reflection, vacuum projection or time generator in it. Flat classical ground configurations alone cannot exclude a gapless fluctuation spectrum, phase coexistence at finite coupling or an extra decoupled sector. The [physical infrared obligations](../LEDGER.md) remain open.

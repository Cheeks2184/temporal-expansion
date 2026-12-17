# Local replacement of large plaquettes

**Independent mathematical review.** Base SHA 0374a66b9c646ff0dc98600d4d36eea4eda7ea10 on research/yang-mills. I examined the proposed statement before reading any PI proof. The arguments below are analytic and have no kernel replay.

**Verdict.** The boundary extension holds for every union in a face-to-face cubulation at the stated scale. This proves the support claim on every periodic cube, and on rectangular tori with all periods at least $3\lceil C_0/\sqrt t\rceil$. If “periods arbitrarily large” includes arbitrary relative rates of divergence as $t\downarrow0$, the support claim in that generality is **false**, even for $SU(2)$. A short periodic direction gives a counterexample. For nontrivial central quotients there is a further flux obstruction even on cubes. Section 5 gives a necessary and sufficient condition for the local version for compact connected semisimple groups.

## 1. Conventions and claim

Use unit lattice spacing, oriented links $U_{yx}=U_{xy}^{-1}$, ordered products along paths and $U^h_{xy}=h(x)U_{xy}h(y)^{-1}$. Write $d$ for a bi-invariant Riemannian distance on the fixed compact connected group and $|g|=d(1,g)$. In the given faithful matrix representation, put $r(g)=\|1-g\|$. There are fixed $a,b>0$ with
$$
|g|\le a r(g),\qquad r(g)\le b |g|.
$$
This follows from the injective differential at the identity and compactness away from it. The constants include the chosen representation and norm. Thus we can use $d$ even if the original matrix coordinates require a change of basis to be unitary. Path reversal, conjugation and changing a base point preserve the distance to the identity. Replacing a path segment across one square changes its transport by at most that square's distance to the identity, by bi-invariance.

Let $Y$ be a union of closed coarse four-boxes, of integer side lengths in $[R,2R]$, with the fine lattice subdivision understood. Let $B$ consist of the coarse three-faces separating selected and unselected boxes, and all their subfaces, including all fine cells in them. This is the topological boundary even at singular contacts. Indeed the incident four-boxes at any face form a connected adjacency graph by facets containing that face, so mixed incidence gives a separating facet. Fix all links in $B$ and outside $Y$. An inward link whose open edge is inside $Y$ may change even if one endpoint belongs to $B$.

For simply connected $G$ I prove the scale-free statement
$$
\max_{p\subset B}|U_p|\le R^{-2}
\quad\Longrightarrow\quad
\exists V,\quad V|_B=U|_B,\qquad
\max_{p\subset Y}|V_p|\le K R^{-2}
\tag{1}
$$
for $R\ge R_*$ with finite constants independent of the volume, number and arrangement of boxes. An empty maximum here means zero. No condition is needed on the original interior links.

## 2. One box with prescribed boundary

Let $Q=\prod_{i=1}^k[0,n_i]$, $R\le n_i\le2R$, $2\le k\le4$. Assume all boundary square transports have distance at most $A/R^2$ from the identity, vacuously for $k=2$. For every fixed $A$ we can fill $Q$ with bound $F_k(A)/R^2$, for all sufficiently large $R$ depending only on $G,k,A$. All estimates in this section have those dependencies.

### Getting small boundary links in a single gauge

On any rectangular $m$-face carrying the plaquette bound, parallel transport from one corner in increasing coordinate order defines a gauge $s$ with
$$
|U^s_e|\le 2m A/R .
$$
For a positive edge in direction $i$, commute the appended step left past the steps in later directions, using at most $\sum_{j>i} n_j$ squares. The resulting path is the chosen path to the other endpoint. On a one-face the tree gauge makes all links exactly the identity.

Choose $h$ arbitrarily at the coarse corners of $Q$. Build it on successively higher dimensional faces of $\partial Q$ up to $m=k-1$. On a one-face take the relative gauge $f=h s^{-1}$ at its endpoints, join by a minimizing geodesic, and sample at the vertices. Setting $h=f s$ makes the transformed edge lengths at most $\operatorname{diam}(G)/R$. On an $m$-face with $m=2,3$, use its own tree gauge $s$. The already assigned boundary values of $f=h s^{-1}$ satisfy on each boundary link
$$
d(f(x),f(y))\le |U^h_{xy}|+|U^s_{xy}|\le D/R .
$$
We need an extension with edge differences at most $D'/R$. Here $D'$ can depend arbitrarily on the fixed $D$.

To see uniformity, rescale each coordinate of the face to $[0,1]$. Triangulate the fine boundary rectangles by a compatible ordered subdivision, interpolate $f$ affinely in a Euclidean embedding of $G$, then project from a fixed tubular neighborhood back to $G$. Simplex diameters are $O(1/R)$, aspect ratios are bounded, and vertex images in a simplex are $O(D/R)$ apart. This gives a uniformly Lipschitz boundary map agreeing at the vertices for large $R$. The intrinsic path metric on the unit cube boundary is comparable to Euclidean distance for $m\ge2$.

Every such map extends continuously to the unit cube since $\pi_1(G)=0$ and $\pi_2(G)=0$, respectively. The second vanishing is the classical Lie-group theorem. Here is why a uniform Lipschitz extension bound follows without assuming any quantitative null-homotopy theorem. The family with the fixed Lipschitz bound is compact in the uniform metric by Arzelà–Ascoli. Take a finite net at a radius less than a quarter of the injectivity radius. For each net map approximate a continuous filling uniformly to this accuracy by a Lipschitz map, using a fine affine subdivision and tubular projection again. Place this approximate filling on the concentric half-size cube. In the remaining collar join its boundary values to the actual boundary data at corresponding radial points by short geodesics. Radial coordinates on the collar are Lipschitz, and geodesic interpolation is smooth with bounded derivatives for these uniformly close pairs. The maximum of finitely many resulting bounds suffices. Sampling gives $D'/R$ and preserves the prescribed vertex values exactly.

Consequently $h=f s$ extends over this face with the required $O(1/R)$ transformed links. All faces agree where previously assigned. There are only three stages, yielding a single boundary gauge with $|U^h_e|\le D_*/R$. This step never requires $\pi_3(G)=0$.

### Extending the connection without losing a power of R

In normalized coordinates $z_i=2x_i/n_i-1$ put $\rho(x)=\|z\|_\infty$. On $\rho\ge1/3$ send $z$ to $z/\rho$ and round each resulting coordinate in lattice units to a nearest integer, using fixed ties. This map $P$ fixes boundary vertices and sends neighbors to boundary vertices at bounded graph distance, uniformly in $R$. Indeed the unrounded map is uniformly Lipschitz there in lattice units. Two close boundary points share a facet or lie on intersecting facets, in which case a path via the intersection has bounded length. For each collar edge choose such a path between its projected endpoints, reversed on reversal, using the edge itself for boundary edges. Allow empty paths. Let $W_e$ be the product of the gauged boundary links on that path.

For every fine square wholly in this collar,
$$
|W_e|=O(R^{-1}),\qquad |W_p|=O(R^{-2}).
$$
For the second bound the four paths make a loop of bounded length $M$ on $\partial Q$. Pick a facet met by the loop. The opposite facet cannot be met for $R>M$. Move the loop one layer at a time towards the chosen facet, stopping each vertex when it reaches that facet. Every moving tangential edge sweeps out a boundary square because it lies in a transverse facet. Normal edges only collapse or retrace. After at most $M$ layers the loop lies in one face, where commuting coordinate steps and cancelling inverse pairs costs at most $M^2$ more squares. This also handles $k=2$, when the final face is an interval. The entire cost is at most $2M^2$ boundary squares. This local argument controls rounding at ridges and corners.

Use $\chi(u)=\max(0,2u-1)$ on $[0,1]$ and $\lambda_{xy}=\chi(\min(\rho(x),\rho(y)))$. Give a positive-weight edge the link
$$
V^h_e=\exp(\lambda_e X_e),\qquad X_e=\log W_e,
$$
and use the identity at zero weight. Large $R$ puts the logs in the identity chart. Every square with a positive weight lies entirely in the projection collar, so all four $X_e$ exist there, with the appropriate signs on reversal. The product expansion at the identity gives
$$
\left\|\sum_{e\in\partial p}X_e\right\|
\le \|\log W_p\|+O\!\left(\max_e\|X_e\|^2\right)
=O(R^{-2}).
$$
On that square all weights differ from any one of them by $O(1/R)$. Hence $\sum_e\lambda_e X_e=O(R^{-2})$ as well. The same product expansion gives $|V^h_p|=O(R^{-2})$. This uses a curl estimate and requires no bound on individual first differences of the logs. At the outer boundary the weights are exactly one and the links are unchanged in this gauge.

Extend $h$ to the remaining **vertices** arbitrarily and undo it on all links. No continuous extension of a chosen map $S^3\to G$ is requested or used. For a winding boundary pure gauge, for instance, one can choose its trivializing frame at the boundary and extend that frame arbitrarily at interior vertices to obtain an exactly flat discrete filling. There is no assertion that the replacement lies in the original topological sector or is reached by a path of admissible fields. This proves the one-box claim.

## 3. Assembly, constants and support

Keep the boundary subcomplex fixed throughout. Assign identity links on each remaining coarse one-face. In order $k=2,3,4$, apply the one-box result on each coarse $k$-face of $Y$ outside $B$, keeping its entire already assigned boundary. Each new open cell is filled once. Adjacent boxes need no common gauge because each local gauge was undone before passing on the links. Every fine square lies either in the fixed subcomplex or in a unique minimal coarse cell in this procedure. The constants obey
$$
K_1=1,\qquad K_k=\max(K_{k-1},F_k(K_{k-1})),\qquad K=K_4 .
$$
Take $R_*$ large enough for these three applications. Neither the extent of a cluster nor cycles in its adjacency graph enter. Even a periodic cell description with identified boundary faces works by pulling back to each characteristic box and assigning only its open cells, provided the subdivision is compatible. This proves (1).

Take
$$
C_0\ge\max(1,\sqrt{bK}),\quad R=\lceil C_0/\sqrt t\rceil,\quad
0<c\le\min(1/2,1/(4a C_0^2)).
$$
For sufficiently small $t$ we have $R\ge R_*$ and $C_0^2\le tR^2\le4C_0^2$. Thus $r_p\le ct$ on $B$ implies the input of (1), and $bK/R^2\le t$ gives the desired output. The order of these choices prevents circular dependence of the filling constants on the permitted input. Fixed rounding factors in the scale can be absorbed by the same inequalities.

If every period $n_i\ge3R$, partition each circle into $\lfloor n_i/R\rfloor$ intervals of lengths between $R$ and $2R$ by distributing its remainder. Select **all** coarse boxes containing any closed bad square $r_p>ct$, including every incident box when the square lies on a coarse face. A boundary square cannot be bad since it is also in an unselected box. Every link changed lies in a box containing a bad square, hence within $8R$ in lattice graph distance of such a square. Every unselected box retains all its links and has no bad square. This gives the claimed support with, for example, $C=16 C_0$, using minimum distance between incident vertices. With no bad squares keep the field. On an equal-period torus of side $n<3R$ with any bad square, the whole torus has graph diameter at most $2n<6R$ and replacement by the identity suffices.

**Measurable choice if needed.** In the simply connected case one may choose fillings by a fixed Borel rule per oriented box shape and stage. For fixed $R$ the set of allowed boundary and interior link pairs is compact by the closed curvature inequalities. Cover the compact interior-link space at stage $j$ by finitely many closed sets of diameter at most $2^{-j}$. In a fixed order choose the first set still admitting a filling in its intersection with all previously chosen sets. For each finite history the feasibility test projects a compact set onto the boundary coordinates and is closed. The nested intersections determine a unique feasible limit, Borel by taking limits of representatives of the chosen sets. This yields a Borel replacement on each finite torus. With fixed grid the support construction only examines incident boxes and descends through at most four face dimensions, so the input neighborhood of a link is also $O(R)$ in radius. No continuity, gauge equivariance or measure comparison follows from this selection.

**Boundary wording matters.** Fixing all links *touching* $B$ at even one endpoint would invalidate the local statement. In a single box take the unit square in coordinates 1 and 2 at their lower corner, with other coordinates strictly interior. All four edges touch the boundary, but only two lie in it. Set all boundary links to the identity and one inward edge of the square to a fixed nonidentity element. The strengthened rule would freeze a bad square. The usual relative-cell interpretation above avoids this failure.

## 4. Independent volume and scale checks

**Thin periodic direction.** Suppose $G$ is nontrivial. Let $n=\lceil t^{-1/4}\rceil$ be the first period and take the other three periods even and much larger than $t^{-1/2}$, for example $2\lceil t^{-1}\rceil$. On one seam of the first circle put first-direction links equal to $g\ne1$ for the first half of the second circle and $1$ for the other half. All other links are the identity. Only the two jumps make bad squares, for every sufficiently small $t$.

For any proposed fixed $C$ take first-direction winding loops at second coordinates a distance $\lceil C/\sqrt t\rceil+3$ on opposite sides of one jump, well away from the other. Every link in both loops is protected. Their holonomies are $1$ and $g$. For a repaired field with $r'_p\le t$, transport one loop's base point to the other along the second direction. Sweeping the intervening strip of width $w=O(C/\sqrt t+1)$, or just commuting steps in its lifted rectangle, gives
$$
0<|g|\le a t n w=o(1).
$$
Conjugations of $g$ do not change this inequality. Thus even divergent periods do not suffice without a scale or shape condition. This is consistent with the positive local theorem because this torus cannot be cubulated at its required scale.

**Sharp exponent on cubes.** The same seam construction on a large cube rules out any universal support radius $D(t)=o(t^{-1/2})$. Take a contractible rectangle in directions 1 and 2 surrounding a single jump plaquette at fixed transverse coordinates, with each side at distance at least $\lceil D(t)\rceil+2$ from it and side lengths $O(D(t)+1)$. Take the torus large enough that the other jump and all periodic images are remote. Its boundary crosses the nonidentity part of the seam once. The protected holonomy has distance $|g|$ from the identity but the filled rectangle costs at most $O(a t(D(t)+1)^2)=o(1)$. This shows why an area scale enters even in a simply connected group.

## 5. Nontrivial central quotients

Let $G=\widetilde G/\Gamma$ with $\widetilde G$ compact connected simply connected and $\Gamma$ finite central. Give the cover the lifted metric. With the constants chosen for this pair, the exact extra condition for the local theorem is
$$
[z_B]\ \in\ \operatorname{im}\big(H^2(Y;\Gamma)\longrightarrow H^2(B;\Gamma)\big).
\tag{2}
$$
Here cochains use the fine cubical subdivision, multiplicative notation and constant coefficients. The condition does not require global vanishing of flux.

**Necessity.** Choose oriented lifts $\widetilde U_e$ of each link with inverses on reversal. For each small square let $s(U_p)$ be the unique lift close to the identity and put
$$
z_p=\widetilde U_p\,s(U_p)^{-1}\in\Gamma .
$$
For small $t$ the lift is unambiguous, respects inverse and conjugation, and is isometric from an identity neighborhood. Thus $z_p$ is independent of base point, reverses by inversion, is unchanged by vertex gauges with lifted vertex values and changes by a coboundary under new choices of link lifts. On a unit three-cube with small plaquettes the corner tree gauge makes every link $O(t)$ from the identity. Choose the near-identity lifts there. Their four-link products are near the identity too, so all six $z_p$ equal one in that choice. In any choice $\delta z=1$ on the cube. Hence each sufficiently small field gives a cocycle. A filling induces an extending class, proving necessity.

**Sufficiency.** Fix boundary lifts. If (2) holds, take an extending cocycle and correct it by the coboundary of an extended boundary one-cochain so its restriction equals the actual $z_B$ pointwise. Call it $z$. Carry out the skeleton construction with *lifted* links, maintaining
$$
\widetilde V_p=z_p\,s(V_p)
$$
on every assigned square. On an individual characteristic box $Q$, contractibility gives a central one-cochain $u$ with $\delta u=z|_Q$. Divide the prescribed lifted boundary links by $u$. Their square products are now the small lifts and satisfy the same metric bounds as downstairs. Fill in $\widetilde G$ by Section 2, then multiply by $u$ on every link of $Q$. The prescribed lifted boundary links return exactly. The new square products are $z_p$ times small elements, which are the unique small lifts of their projections for all large $R$. This proves the induction, including the dimension-two step with no prescribed squares. Project to $G$. Compactness of the cover matters for the uniform constants in this argument.

**Failure without (2), locally and globally.** Choose $1\ne\gamma\in\Gamma$ and $X$ in the common Lie algebra such that $\exp_{\widetilde G}X=\gamma$ by a minimizing geodesic for the bi-invariant metric. Then $\theta\mapsto\exp_G(\theta X)$ is defined on $\mathbb R/\mathbb Z$. Let $Q=[-L,L]^3$ with $L$ a large multiple of $R$. On $\partial Q$ assign circle-valued links with oriented outward plaquette phase $1/N$ modulo one on each of the $N=24L^2$ squares. Such links exist. Fix all edges outside a dual spanning tree at zero, then solve from each leaf towards the root using its last free edge. The root equation follows since the total phase is zero modulo one. Map the links into $G$ via $X$. The plaquette sizes are at most $b\|X\|/N$. Choose lifts in the same one-parameter subgroup upstairs. Their oriented plaquette products multiply to one by edge cancellation, while the small lifts multiply to $\gamma$. Thus the flux of $z$ on this sphere is $\gamma^{-1}\ne1$.

On a four-torus of side $4L$ take $Y=Q\times S^1$, with the same boundary data on every slice and fourth-direction links the identity. The boundary sizes can be arbitrarily far below $ct$. Yet the sphere bounds $Q$ in any slice of $Y$, contradicting (2) for any small filling. This can be realized by a union of boxes of side $R$.

For the global support counterexample, extend the sphere data to the shell $\|x\|_\infty\ge L/2$ in $Q$ by the rounded radial paths of Section 2, **without** gauging or tapering. Every shell plaquette is bounded by a fixed multiple of $L^{-2}$ by the bounded-loop argument, irrespective of the individual links. Assign the remaining links arbitrarily. Fold each of the first three circles of length $4L$ onto $[-L,L]$ by the identity on $[-L,L]$ and reflection $x\mapsto2L-x$ on $[L,3L]$. Pull back the links, repeat in the fourth coordinate and put fourth-direction links equal to one. Each unit spatial square maps to a unit square up to orientation. All bad squares lie in or within one step of the inner cores of the reflected copies when $L$ is sufficiently large. The original sphere is at distance at least $L/2-O(1)$ from them. Taking $L$ large compared with both $C/\sqrt t$ and $1/\sqrt{ct}$ protects all its links, contradicting the same flux calculation. This works in particular for $SO(3)=SU(2)/\{\pm1\}$ and gives a periodic field with no imposed twist.

## 6. Prior art and limits of the result

* [S. Chatterjee, The leading term of the Yang–Mills free energy, arXiv:1602.01222v6, §§9–10, proof of Lemma 10.2](https://arxiv.org/pdf/1602.01222v6) uses a corner tree and controls a link by a sum over a linear number of plaquettes for $U(N)$. Section 2 above gives the direct metric argument for this ingredient.
* [M. S. Raghunathan, Compact Lie groups and their representations, lecture of 16 January 2023, Proposition 36, p. 36](https://www.atmschools.org/sites/default/files/Lectures_on_Compact_Lie_groups_and_their_representations_final.pdf#page=36) gives the classical $\pi_2(G)=0$ proof via the regular locus. The notes flag their transcription as awaiting proofreading. The argument uses codimension at least three to move a sphere into the regular locus, lifts through the covering by $G/T$ times regular torus elements, and contracts the torus component inside $T$ to the identity before applying conjugation.
* [M. Lüscher, arXiv:hep-lat/9811032v2, §§2.2 and 7.2, Lemma 7.3](https://arxiv.org/pdf/hep-lat/9811032v2) treats quantized magnetic flux for admissible periodic $U(1)$ fields. [P. de Forcrand and O. Jahn, arXiv:hep-lat/0205026v1, equations (1)–(2) and (5)](https://arxiv.org/pdf/hep-lat/0205026v1) discuss the distinct cube and global plane constraints in the $SO(3)$ Villain formulation. These are precedents for the flux tests. The relative extension criterion, construction and counterexamples above are independent arguments. I make no priority claim. These sources are linked for mathematical context only, with no source files or code imported.

This is a deterministic finite-lattice existence result. It assumes no Wilson law, coupling, reflection, transfer matrix, phase or continuum limit. It supplies no control of multiplicity, Jacobians, action differences summed over an ensemble, blocking errors, information decay or the physical time-translation spectrum. In particular the open infrared estimate in the ledger remains open.

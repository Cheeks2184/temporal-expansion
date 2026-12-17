# Filling a four-dimensional Wilson box at a cost below the boundary energy scale

**Geometric theorem, analytically reviewed.** In four dimensions a translated box can be filled, keeping every tangential boundary link, at an action cost bounded by the three-quarter power of the action in an annulus. A second bound is linear for small energies. Consequently every classical Wilson configuration on $\mathbb Z^4$ minimizing against arbitrary finite modifications is flat. This statement permits arbitrary fields at infinity. The proof also gives a quantitative interior bound for approximate minimizers.

Fix a compact connected simply connected matrix group $G\subset U(d)$ in a faithful representation. Count positive links once, invert on reversal, and count one face per base and coordinate pair. Put
\[
 r(Y)=\|I-Y\|_{\rm HS}/\sqrt d,\qquad
 s(Y)=r(Y)^2/2=1-\operatorname{ReTr}(Y)/d,\qquad
 E(Q)=\sum_{p\subset Q}s(U_p).
\]
Here $Q$ is a closed cubical lattice region, including its boundary faces. Energies exclude the coupling factor. Write $B_R=x+[-R,R]^4$ for an integer cube and $E_R=E(B_R)$. Write $\mathfrak d(Q)$ for the maximal decrease in $E(Q)$ preserving all tangential boundary links. A free link of $Q$ is incident only to faces in $Q$. Thus a replacement in a subbox is admissible inside every larger box, even with a common boundary face, and the action differences agree. Throughout $C$ can depend on $G$ and its representation.

For integers $1\le w\le R$ let $A$ be the action in $B_{R+w}$ on faces outside the **interior** of $B_R$, including the tangential faces on $\partial B_R$. There is a side $2R+w$ box $Q$ between $B_R$ and $B_{R+w}$ and a filling with
\[
       E_{\rm new}(Q)\le C\min\{H,H^{3/4}\},
          \qquad H=(R/w)^2 A.                                      \tag{1}
\]
The boundary data are those of the original field on $Q$. A useful consequence, also when the annular energy is large, is
\[
  E_R\le C\left(1+\mathfrak d(B_{2R})\right).                          \tag{2}
\]
For some $C<\infty,\sigma>0$, all $1\le r\le R$ satisfy
\[
  E_r\le C(r/R)^\sigma (1+\mathfrak d(B_{2R}))
                      + C\mathfrak d(B_{2R}).                       \tag{3}
\]
No measure, smallness of the exterior or limit in a coupling is assumed. These are statements for the plaquette action, without additional blocked interactions.

## 1. A cell with a refined boundary

We need a version of the [geometric repair](plaquette-healing.md#2-put-small-links-on-a-three-dimensional-interface) that tracks the magnitude of the data. All cell dimensions below are at most four, with integer side lengths between $h$ and $2h$. The constants may increase at each of a bounded number of dimension steps.

* On a two-cell prescribe its subdivided perimeter. If the total holonomy has chord at most $a$, the cell can be filled with elementary chords at most $C a/h^2$.
* For a three- or four-cell prescribe all boundary links, with elementary chords at most $a/h^2$. For $0\le a\le A_0$, with fixed $A_0$, there is a filling with the same bound up to a factor depending on $A_0$.

For the first assertion gauge the edges along a shortest root of the perimeter holonomy, i.e. make each a common $m$-th root along the traversal of length $m$. A logarithm of length at most $C a$ exists by compactness, connectedness and local comparison. The gauge exists by telescoping around the loop. Thus boundary links in this gauge have chord $O(a/h)$.

For the second assertion a boundary gauge with link bound $C_{A_0}/h$ follows by the skeleton construction of the repair lemma. On each boundary facet, axial transport incurs at most $C h$ elementary faces per link. Fix gauges on the coarse vertices and extend successively on edges, squares and three-faces relative to the axial gauges. After rescaling, the boundary gauge differences are uniformly Lipschitz. The extension uses path connectedness, $\pi_1(G)=0$ and $\pi_2(G)=0$, respectively. Uniformity follows from the compactness and collar argument in that proof. This suffices when $a$ is bounded below by a fixed small constant.

For small $a$ the stronger link bound $C a/h$ follows with the same construction, starting with a spanning tree on the **coarse** boundary graph. Indeed its chord loops bound a bounded number of coarse two-faces since the boundary has dimension at least two and is simply connected. Each such face costs $O(a)$ by the product inequality, summing over its $O(h^2)$ plaquettes. Gauge the tree to identity. All coarse edges now have total transport $O(a)$ from identity and their fine links can be gauged to evenly spaced roots with the coarse endpoint gauges fixed. Induct over the remaining boundary cells. In the axial gauge of a cell, the prescribed relative boundary gauge has successive distances $O(a/h)$. Its image lies in a ball of radius $O(a)$ by the bounded rescaled diameter of the boundary graph. Use a logarithm chart translated to a point in that ball and extend each real coordinate with Lipschitz constant $O(a/h)$, clipping to its original range. Boundary graph distance between vertices is at most a constant times ambient lattice distance. Exponentiating gives the required gauge on the cell with all previous choices fixed. There are at most two extension stages after the edges. Choose the smallness threshold accordingly.

In all cases with large $h$ use the [radial collar filling](plaquette-healing.md#3-fill-the-connection-in-that-gauge) in this boundary gauge, with arbitrary vertex gauges inside for the final inversion. To check linear dependence on $a$, a bounded-length boundary path has logarithm $O(a/h)$. A bounded plaquette loop projected to the boundary fills by a bounded number of elementary boundary squares, so the signed sum of the path logarithms is $O((a+a^2)/h^2)$. In the two-cell case the local loop in the boundary graph simply reduces. Multiplication by the radial cutoff changes neighboring coefficients by $O(1/h)$. The resulting elementary products differ from identity by $O_{A_0}(a/h^2)$. At bounded $h$ set all missing links to identity in the boundary gauge and enlarge the constant. The construction returns every prescribed link after inversion. It never extends a continuous boundary gauge through a four-cell.

## 2. A multiscale boundary price

First use a box $Q_0=[0,m]^4$ of dyadic side $m\ge2$. On $\partial Q_0$ sample its links on the dyadic skeleton at pitch $h=1,2,\ldots,m$ (powers of two), taking the ordered product on straight edges of length $h$. Write $S_h$ for the sum of $s$ over the resulting coarse boundary squares, each counted once. We claim
\[
                 \inf_{\rm fillings} E(Q_0)\le C\sum_h S_h.         \tag{4}
\]
An estimate by a constant times the number of cells, with no small-holonomy gain, would not suffice.

Use the four-dimensional cubical complex in a five-coordinate lattice
\[
    \mathcal C=(\partial Q_0\times[0,m-1])\cup(Q_0\times\{m-1\}).
\]
The last axis is an auxiliary construction coordinate. Keep the given links on the bottom boundary. At height $h-1$ prescribe a refined version of the pitch-$h$ skeleton. Assign the edges of each coarse link any subdivision with its prescribed product. Fill the two-cells then three-cells by §1, once each, retaining all common boundaries. In each coarse facet of dimension three, elementary chords are bounded by $C h^{-2}$ times the maximum chord of its coarse two-faces. For $h=1$ the original boundary already has this property.

Between heights $h-1$ and $2h-1$, take prisms on the three-faces of pitch $2h$. The bottom of each prism carries the previously chosen finer data. On vertical edges through coarse vertices prescribe identity transports. A vertical rectangle on a coarse edge has total holonomy identity since upper and lower products agree. Fill it flat, which is also the zero case of §1. Next fill the vertical three-cells, then the four-cells, always retaining their whole subdivided boundaries. For a given prism the two horizontal levels have elementary chords bounded by $C h^{-2}$ times the largest chord of the constituent pitch-$h$ and pitch-$2h$ boundary squares, including those on ridges. Apply §1 with this maximum times a fixed constant. The prism contains $O(h^4)$ plaquettes, so its total action costs at most a constant times the sum of the corresponding coarse actions. Every such square is used a bounded number of times at these two levels. Fill the top cap by §1 on one side-$m$ four-cell at cost $C S_m$. The total on $\mathcal C$ is bounded by the right side of (4), with no iteration of interpolation constants through successive levels.

For completeness pull this connection back to the original unit mesh. In centered coordinates $x$ on $Q_0$ put $u=\|x\|_\infty$. Send the outer region $u\ge m/4$ to
\[
  \left(\frac{m}{2u}x,\,2(m-1)(1-2u/m)\right),
\]
and the inner region to $(2x,m-1)$. This fixes boundary points at height zero. Both the map and its inverse are uniformly Lipschitz in the ambient metrics. For the inverse at $(y,t)$ the formula everywhere is $(1-t/(2(m-1)))y$. Round coordinates to nearest lattice points, keeping facet coordinates fixed. Adjacent images join by paths of bounded length in $\mathcal C$, using the original edge at the bottom and reversing on reversal. For large $m$ their coordinate bounding box touches no opposite facets. Hold one defining facet coordinate until reaching a defining facet of the other point, then finish within that facet. Every image plaquette loop so obtained has bounded diameter and length and fills at bounded cost in unit squares of $\mathcal C$. In its coordinate bounding box contract coordinates successively to a touched outer facet value if available, otherwise to any value in range. Every point on a defining facet stays on that facet during this contraction. By the inverse Lipschitz bound each elementary face is charged by only boundedly many loops. The product inequality and Cauchy–Schwarz give (4). At the finitely many smaller $m$ gauge a spanning tree on the unit boundary graph, bound the remaining links by the bounded filling areas of its chord loops, and fill by identities in that gauge.

For arbitrary integer side $L\ge2$ take $m$ the least dyadic integer at least $L$. Pull the given boundary back by the coordinatewise map $i\mapsto\lfloor iL/m\rfloor$, with collapsed edges assigned identity. After using (4), sample back by $i\mapsto\lceil im/L\rceil$, a right inverse. Adjacent images differ by at most two, and every boundary link is recovered by multiplication along the coordinate line. A unit square pulls back using at most four squares with bounded overlap. Thus (4) holds up to an absolute factor with $S_h$ taken on the padded boundary.

## 3. Averaging the skeleton and iterating

Take $L=2R+w$. Choose the four lower coordinates of the box independently uniformly from $x_i-R-w,\ldots,x_i-R$. All four-dimensional boxes obtained contain $B_R$ and lie in $B_{R+w}$. Their boundary squares are contained in the closed annulus of (1). At pitch $h$ on the padded boundary a coarse square uses a rectangle of side lengths at most $h$ of the original boundary, possibly degenerate. Its action is bounded by $h^2$ times the sum of the unit actions in that rectangle, by tiling with transported faces and Cauchy–Schwarz.

Fix an original unit square. One of its two normal coordinates must be an endpoint of the random box, probability at most $2/(w+1)$. The other must belong to its shifted coordinate list $\{\lfloor ihL/m\rfloor:0\le i\le m/h\}$. Its expected multiplicity is at most $C(1/h+1/w)$ by spacing and a bounded rounding error. The coordinates are independent. In the two tangential directions the nondegenerate intervals partition, so there is no multiplicity loss. Summing the two choices of normal and using $h\le m\le6R$ gives
\[
 \mathbb E S_h\le C h^2 w^{-1}(h^{-1}+w^{-1}) A
                 \le C (h/R) H.
\]
There are at most $C(R/h)^3$ squares and each action is at most two. Therefore
\[
  \mathbb E\sum_h S_h\le C\sum_h\min\{(h/R)H,(R/h)^3\}
                     \le C'\min\{H,H^{3/4}\}.                        \tag{5}
\]
For $H\le1$ use the first term. Otherwise split at $h/R=H^{-1/4}$ and sum both geometric series. This proves (1) by choosing one translate for the full sum.

Write $d_*=\mathfrak d(B_{2R})$. To prove (2) put $R_j=2R-\lfloor R/2^j\rfloor$, $j=0,\ldots,J$ with $J=\lfloor\log_2 R\rfloor+1$. Up to the last step $w_j=R_{j+1}-R_j\ge R/2^{j+2}$, $1\le w_j\le R_j$. The sublinear bound in (1) and monotonicity of the allowable drop imply
\[
                 E_{R_j}\le d_*+C\,2^{3j/2} E_{R_{j+1}}^{3/4}.
\]
With $z_j=\log(1+E_{R_j}/(1+d_*))$ this gives $z_j\le C'(1+j)+(3/4)z_{j+1}$. The terminal $z_J=O(1+\log R)$ by bounded single-face action. Both the initial end contribution $(3/4)^J z_J$ and the weighted series are bounded. This proves (2).

For $2\le u\le R/2$ apply (1) with inner radius $u$ and width $u$. The comparison annulus is disjoint from all faces of $B_{u-1}$, including when an endpoint of a sampled interval is the original inner boundary. Hence
\[
 E_{u-1}\le C(E_{2u}-E_{u-1})+d_*,\qquad
 E_{u-1}\le q E_{2u}+(1-q)d_*,\quad q=C/(1+C)<1 .
\]
Apply this with $u=r+1$, using $2u\le4r$, while $4r\le R$. Iteration and (2) give (3) with $\sigma=-\log q/\log 4$. In particular if every finite change is nonimproving, let $R\to\infty$ with fixed $r$. Every plaquette is identity. The converse is immediate. Flat fields on $\mathbb Z^4$ are pure gauge by path independence. This argument does not concern the local second variation or barriers to a continuous path of changes.

**Scope.** The comparison charges all unit faces of a four-dimensional filling once up to bounded multiplicity. The power $3/4$ here is an upper bound, with no optimality claim. The construction uses the simply connected hypothesis in §1. It preserves the boundary links but does not impose a continuum bundle sector or constrain the admissibility of intermediate fields. Compare the [Yang–Mills Plateau problem of Petrache and Rivière](https://people.math.ethz.ch/~riviere/pdf/pub/petrache-riviere-ym-06-13.pdf) for continuum weak connections and the [prior lattice repair](plaquette-healing.md) for a uniform small-plaquette threshold. The result here is a discrete comparison for unrestricted rough boundary links. No statement on the physical vacuum, continuum field regularity, uniqueness of an infinite-volume Gibbs measure or the mass gap follows from classical ground-state flatness.

**Review and checks.** [Separate construction with a translation average](../reviews/wilson-ground-independent.md) and [adversarial review](../reviews/wilson-filling-audit.md). The latter records the pre-review proof hash. Run `python3 ym/experiments/filling_geometry.py` from the root for exact small-box checks of padding and multiplicities. These checks do not verify the analytic extension.

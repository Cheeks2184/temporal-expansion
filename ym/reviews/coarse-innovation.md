# One retained level and the conditional covariance

Independent research note, 16 December 2026. **Candidate analytic argument, awaiting adversarial review.** I find an annealed estimate for the selected run for **simply connected** compact simple groups. The important point is to keep the exterior in each replica as a full positive density evaluated at a locally repaired field. One can lose a polynomial in the inverse coupling in the *logarithm* of the resulting ratio, since the covariance itself has an absolute ceiling. I do not have the required repair for arbitrary global forms of the group.

## 1. Scope and provenance

Read against §§1 and 6 of [coarse-information](coarse-information.md), SHA-256 `7b9a94392e6ee36b8c2b927f0e5609dcb782a682bfb4be8dab41bca372fd085b`, on `research/yang-mills`, starting HEAD `7fab6558065530edc667ea823b9b330181e78472`. The branch advanced through `90f38ca855a7bb1e9aa6adf53e4e172f4a55787a` to `406ad256106deb59977e536cadcb4ac7ac72dfd3` during inspection. No assumption of a clean checkout.

* [November formal source](https://github.com/yang-mills-group/OpenAI-YM-20261104/tree/c1bb5a5566b2bad9d593980d470439f815895317), `c1bb5a5566b2bad9d593980d470439f815895317`, Apache 2.0 with accompanying notices. Paths below are under `lean/YM/` except where specified. This is a source inspection, without a fresh kernel replay.
* [15 November informal archive](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02), `6ca21d98b4022263fd7f2a3de5b5913b8495ee02`, PDF SHA-256 `1b010c933d7fa42ac693b6f3fba27ff1a7b9e32564d811ba5f66e10c814fac24`. I use the local `~/.cache/ym-research/continuum.txt`, SHA-256 `dce292cd9dfbb36ed011c7370b4129f94b9906bf753e200d273812ff3561f9e4`, lines 2270–2373, 2398–2447, 12443–12479, 12558–12632 and 13676–13749 (including §22.7) for context on masking, forced terms and insertion transport. No reuse license inferred for the manuscript. The exact quantitative inputs below are from the formal source.

Take the published matched construction for a fixed faithful matrix realization of a connected simply connected compact simple \(G\). Use the periodic four-torus with side \(P_p D_N\) sites, \(a_i=1/D_i\) in units of the fixed reference length \(\ell_0\), Haar probability per independent positive link and Wilson weight
\[
 \exp\{-\beta_{NpN}\sum_{x,\mu<\nu}
 (1-\operatorname{ReTr}U_{x,\mu\nu}/d_{\rm rep})\}.
\]
Divide by the exact top partition function. Apply the actual successive positive block kernels at the history's \(\beta_{Npi}\), including random frames, shared site tags and link noise. Write \(V_i\) for the resulting links. Integrate all auxiliary variables. No twist, extra sector selection or boundary conditioning. Time is the last coordinate, with reflected oriented links (inverse on reversal) and conjugation of tests at the zero plane, \(c_{\rm light}=\hbar=1\). We use no reflection positivity of a posterior. This is a Euclidean estimate before reconstruction, with no identification of the conditional expectation with the vacuum projection \(P_\Omega\) of the physical \(H_\chi\).

**Proposed result.** Fix one sufficiently large \(k\), then any fixed \(b>k\). Take unit-bounded Borel gauge invariants \(F,G_1\) in bounded stencils at level \(b\), centers projected down by the centered parent maps to \(x,y\). Let \(r\) be their periodic max-distance in \(k\)-sites. Uniformly over \(N\ge b\) and parent periods,
\[
 \mathbb E\left|\mathbb E[FG_1\mid V_k]-
 \mathbb E[F\mid V_k]\mathbb E[G_1\mid V_k]\right|
 \le C_{b,k}e^{-c_{b,k}r}.                                      \tag{1}
\]
The covariance is bilinear. Conjugate the second test for the sesquilinear version. For \(W_R\) the links with both endpoints within \(R\) of \(x\) at level \(k\), I also obtain
\[
 \left\|\mathbb E[F\mid V_k]-\mathbb E[F\mid W_R]\right\|_1
 \le C_{b,k}e^{-c_{b,k}R}.                                       \tag{2}
\]
Constants can depend on \(G\), the run and the stencil bounds. For the directly paid smooth or healthy-masked tests of §2 the rate can be chosen depending only on the retained level and run, with test and finer-level dependence in the prefactor. The extension to arbitrary bounded Borel tests in §8 loses rate. For \(b=k\) (1) is zero. In physical distance the rate in (1) is \(c_{b,k}/(a_k\ell_0)\), up to the fixed displacement of centers. This is a finite-volume assertion usable with \(N\) first, then \(p\), at fixed test levels. No simultaneous limit of varying tests is implicit. Even (1) and (2) together leave the infrared correlations of the retained links to be bounded.

## 2. What the November machinery must supply

Here is my reading of the imported assertions, followed by the additional arguments. The distinction between a pointwise representative and equality of its individual activities matters.

* Start with \(\mathcal E=\) `construction.{0} g hg`, \(R=\mathcal E.\mathrm{paths}\), \(C=R.\mathrm{family}\), \(H=C.\mathrm{path}\). See `lean/YangMills/WilsonProof/PublishedLattice.lean` 11–31, `Construction.lean` 95–103, `Integration/WilsonGraphPaperCorrelations.lean` 56–83 and `SignedWilsonExpansion/Public/World.lean` 43–48. The same receipts give the stage bounds of `OPE.Therm.Poetry` via `receipts.way.paid.stoves`, `SignedWilsonExpansion/Warehouse/Election.lean` 48–52, 80–89 and `R2I/Campaign/Accepted.lean` 54–68, 114–119. See `RG/History.lean` 70–110, 155–241, `OPE/Therm/Law.lean` 30–92 and `Integration/ActualCoveredNormalization.lean` 14–28 for the law and actual push.
* Use `receipts.paid.books` and `support` in `Integration/WilsonOriginalAllOrderCourse.lean` 68–86, `Integration/WilsonOriginalCollarPhysicalBooks.lean` 53–71. Take a fixed auxiliary rank and \(k\) beyond its `Burn.horizon` plus two in the stage order \(J_k\), so the station and concourse exist. Obtain the ticket by `WayStation.station` (`QuadraticLocal/Found/Pass.lean` 30–34, `AllOrder/Transit/Tavern.lean` 45–58). Keep one supplied chain \(\Psi_i\) on \([k,b]\). Its support exponent is 100 by the support receipt and the point equality. Its parameters are the actual stage parameters and its evaluation and beta agree with the selected ones. See `AllOrder/Transit/Refuge.lean` 73–78, `Shoot/Criteria.lean` 74–81, `QuadraticLocal/Expo.lean` 54–58, `Advent.lean` 64–80 in that directory. I do **not** identify the hard arrays of different representatives.
* In `QuadraticLocal/Lamps.lean` 35–66, 122–139 and `Manifold.lean` 30–42 take the full two-generator square-zero algebra, \(u^2=v^2=0\), \(uv=vu\), and singleton test space. See also `Marker/Console.lean` 22–42 and `Marker/Weight.lean` 74–77. The marked log terms are masked regular or field-independent, with support containing their marked origins. Hard terms have the original quiet coefficient, a fixed **nonempty** inventory inside their support, eligibility including exact flag intersection, and dependence only on support links and terminal flags there. A nonzero mode requires all its origins in the support. See `RG/Activities.lean` 40–133, `RG/Masks.lean` 85–104, 155–169. The packings are disjoint on sites and cover all actual flags. No positivity of individual terms.
* `QuadraticLocal/Advent.lean` 111–135 (`growth`), `Pique.lean` 77–108 and `Board.lean` 80–119 (`PaceR.claim`) transport the paid gallery under the **unnormalized** actual push, with centers projected by parent. Use degree two and shrink marker radii by the finite positive budget factors over \([k,b)\). No source separation at intermediate steps is needed. All shrinking factors at fixed levels can be taken independently of \(p,N\).

More explicitly let \(d_i(X)\) denote the least number of stage-radius balls whose **connected union** covers \(X\) (`Lattice/Support.lean` 46–74). At level \(k\) put \(M\) equal to that radius, \(w\) to the hard allowance. Rescale each source by an additional factor at most \(w\) at output, and restrict total radii \(a_F,a_G\) to at most one. In ordinary coefficient units the paid bounds give, with \(d=d_k\),
\[
 \sup_z\sum_{\alpha:X_\alpha\ni z} e^{100d(X_\alpha)}
 \sum_{S\subset\{x,y\}}\sup_V |K_{\alpha,S}(V)|\le 2w.             \tag{3}
\]
Here the vacuum part costs at most \(w\) and every other mode gains at least one factor \(w\) against a bill at most one. The corresponding log bound for the marked modes is at most a fixed constant. These are site sums of majorants, valid also at **different** configurations in different terms.

**Initialization argument.** At \(b\), first take a smooth local invariant \(F\) on sites \(X\) including its center. Insert its healthy part in the log, so its exponential contributes \(1+u a_F 1_{\mathrm{healthy}(X)}F\). A test already of that masked form requires nothing else. For the complement expand \(1+u a_F 1_{\mathrm{unhealthy}(X)}F\) in the hard packing. Do the same for the other stencil \(Y\), taking disjoint stencils for the nontrivial large-distance case. For any chosen set of complement marks, merge their stencils with **all** chosen vacuum labels meeting them, by connected components of intersection. A component contains an owned flag since each such stencil is unhealthy and the packing covers it. Give it support the union, inventory the union of the owned inventories, and coefficient the product including the complement indicators. Require the original internal compatibility and eligibility. The merged footprint has exactly this flag intersection on every nonzero admissible term. Use a distinct blank slot per internal history and mode (`Advent.spare`, `Progress/DIRECTED_RECIPE/Pellets.lean` 185–221, `tile_exact`, `tile_test`, `HasSlots`). The new coefficient respects final reads and gauge symmetry and has zero quiet part. Use only original nonblank partners, since the blank vacuum weights vanish identically. Unmerged labels are unchanged. Splitting the recorded histories recovers the original expansion since exterior supports are disjoint from the whole merged footprint. Products with the healthy marks give the intended source exactly.

For each nonempty source mode the new hard bill even summed globally is bounded before rescaling by
\[
 \exp\{100\textstyle\sum_{X'\ {\rm marked}} d_b(X')
             + w_b\sum_{X'\ {\rm marked}} |X'|\}.
\]
Indeed connected covers concatenate at intersections and every original partner hits a marked stencil. Drop restrictions and bound the sum over subsets by the exponential of the one-label sum. Choose small positive radii to fit the available bill above the original \(w_b<1\), and to pay the regular derivative bound (`RG/Masks.lean` 155–169). Each radius need only shrink inversely in \(1+\) the finite-order derivative norm on its own stencil, with constants depending on levels and stencil sizes. Products of healthy masks are the mask of the union. This also handles finite linear combinations by expansion, subject to the indicated derivative and support bounds. For nearby centers use the elementary bound 2.

**Application to the actual lenses.** `MergeProof/South/Lens.lean` 21–48 writes each one as a constant plus a healthy mask times a candidate. The candidate at fixed level and axis is a scalar multiple of a placed polynomial in matrix entries and conjugates, by `Push/GRID_APPROXIMATION/Candidates.lean` 25–46 and `Source/Local.lean` 84–146. This gives the needed finite derivative bound uniformly in period by compactness on a fixed stencil, including all identifications of its finitely many edges. Translates, conjugates and signed reflections preserve this description. `MergeProof/South/Dine.lean` 27–65 bounds the sum of absolute coefficients by `stockK` independently of the top and period for each fixed level and token. For fixed words, expand the constants and take the union of the active stencils per summand. Use a root in that union, allowing its fixed displacement in the prefactor. Entirely constant summands have zero covariance and zero localization error. Thus this class uses the common retained-level rate, without invoking the smoothing loss of §8. The prefactors can grow without control as \(b\) increases.

Consequently, at \(V=V_k\) the unnormalized density with insertions \((1+u a_F F)(1+v a_G G_1)\) is
\[
 e^{A(V)}\exp(uL_x+vL_y+uvL_{xy})Z(V;u,v).
\]
Here \(A\) is the entire quiet exponent of \(\Psi_k\), \(Z\) its marked hard gas, \(Z_0>0\) because \(e^A Z_0\) is the actual positive density before top normalization. Denote the other coefficients by subscripts. Coefficient division gives the scaled mean \(L_x+Z_x/Z_0\) and scaled covariance
\[
 L_{xy}+\frac{Z_{xy}Z_0-Z_xZ_y}{Z_0^2}.                          \tag{4}
\]
The log term costs \(C e^{-c r/M}\) by its two roots. In a difference of means with matching fields on a ball, the log difference has the same bound with the ball radius less a fixed read margin. No logarithm of a truncated gas has been used.

## 3. Joint rarity in the actual law

Use the following quantities from `RG/History.lean` 70–78 and `OPE/Therm/Rite.lean` 12–34,
\[
 B=\widehat\beta_k,\quad \sigma=\log B,\quad M=\lceil\sigma^2\rceil,\quad
 m=\exp((\log\sigma)^2),\quad t=m/\sqrt B,\quad
 w=e^{-m^{1/5}},\quad s=\sigma^{12}/\sqrt B .
\]
The flag threshold is \(t\), with \(s/t\to0\). Fix a large group constant \(A_*\) and partition each coordinate cycle into integer intervals of lengths \(n\) to \(2n\), \(n=\lceil A_*/\sqrt t\rceil\). Every period eventually accommodates this with room to spare by `OPE/Therm/Request.lean` (`ember_mul`). Then \(n^2s\to0,\ M/n\to0,\ n\le B^{O(1)}\). Declare a **closed** four-cell defective if any unit plaquette contained in it has chord \(>s\). For any specified \(h\) distinct cells I get
\[
 \Pr(\text{all defective})\le \rho^h,\qquad \rho=\exp(-c\sigma^2). \tag{5}
\]

Here is the upgrade from a one-face estimate. Greedily keep at least \(h/5^4\) cells separated by at least \(n\) in the torus. Choose a witness plaquette in each, with at most \(C n^4\) choices per cell. Use the subgrid of `Rite.lean` 35–87 (`fits_memento` and proof of `rare`), with spacing \(q=D_k/D_i\) between \(\sigma\) and \(\sigma^2\) and `room` for radius two. Keep one common base residue mod \(q\), orientation and tiling reflection parity, losing at most \(C q^4\) in count. After a common translation the retained bases are distinct cell centers. Parity can be fixed **after** the translation. On that class these tests are copies of a single inverse-reflected test at zero supported within radius two.

Apply the top Wilson chessboard inequality (`T.planted`) at those occupied cells. The pullback of their product factors exactly and transforms as the corresponding copies by `Push/GRID_APPROXIMATION/Many.lean` 19–79 and `Iterate.lean`. Follow `OPE/Therm/Law.lean` 69–end (`repeated`), replacing its singleton application of `planted` by this injection of the occupied subset and using `backTo_copies` for the subset and full array. The price **per retained cell** is at most the full-array expectation raised to the reciprocal number of cells. The proof of `OPE/Therm/Rarity.lean` 49–end (`poll` and the numerator/denominator part of `away`) bounds that root by
\[
 \exp\{q^4(\Xi+\#\mathrm{PlaqAxes})-s\,\mathrm{strength}/g\}
 \le \exp\{\sigma^{10}-5\sigma^{11}\},
 \qquad g=\beta_{Npk}^{-1/2}.
\]
Indeed the copied faces are distinct by their chambers, the exponent retains one chord penalty per face, the vacuum denominator is paid once for the full array, \(g\le 2/\sqrt B\), strength \(\ge10/\sigma\), and \(\Xi+\#\mathrm{PlaqAxes}\le\sigma^2\) as in `Rite.rare`. The same proof works for the reflected seed since its touched sites still fit the chamber. One must retain this stronger exponent **before** the last weakening in `rare`. Even after the \(q^4\le\sigma^8\) loss there is a gain \(c\sigma^3\) per separated cell, beating \(\log(C n^4)=O(\sigma)\). The residue and parity were chosen deterministically for each witness tuple. This proves (5) without any independence assumption.

**Shorter source route verified on final comparison.** The parallel [plaquette audit](plaquette-audit.md) identifies `Integration/WilsonThermalReplicaChessboard.lean` 61–86 and `Integration/WilsonThermalReplicaPressure.lean` 129–162. Checking these directly, `ReplicaChessboard.purchased` supplies the heterogeneous array at exactly \(s=\mathrm{cool}\), with price \(e^{-4\sigma^{11}}\) per occupied cell and price one for a constant. This permits the inverse-reflected seed separately per cell, without the parity loss. It supplies the same estimate (5) and avoids any dependency on calling a private lemma.

## 4. A local repair with a buffer between the two thresholds

Join defective cells at cyclic index max-distance at most four. Call the resulting components islands. Different islands are separated by at least \(n\), with room for the flag reads. Every actual flagged site belongs to a unique island. The following geometric assertion is the group-sensitive step.

**Repair lemma (original argument).** One may replace the links inside any selection of islands, leaving all links in good closed cells untouched, so that precisely the flags on the selected islands disappear. One can use the same replacements regardless of the subset selected. The replacement with every island off can be chosen locally, with dependence radius \(C n\) in the original field and the fixed rectangular grid. At most \(C n^4 h\) links change for islands consisting of \(h\) cells.

**Proof.** Distances on the group can be measured in a bi-invariant metric. For small distances chord and geodesic distance are comparable with group-dependent constants. First prescribe all lower-dimensional macro-faces in the boundary skeleton which lie in a good closed cell, with their full lattice data. This is a subcomplex. On these faces every elementary curvature is at most \(C s\). We need a gauge making all their links \(O(1/n)\). Work inductively through dimension three.

1. Choose the gauge at macro-vertices, say identity. On each prescribed one-face use a parallel frame and interpolate the endpoint gauge values in that frame by a constant speed shortest geodesic. The group has bounded diameter.
2. On each prescribed \(j\)-face, \(j=2,3\), choose a coordinate-ordered axial tree from a corner. In this frame each link is within \(C n s\) of identity. Comparing the two coordinate paths for the endpoints of an edge moves the one extra step past at most \(2jn\) other steps, each exchange costing a conjugate plaquette. The prescribed boundary gauge relative to this frame thus varies by \(C/n+Cns\le C'/n\) across boundary edges.
3. Such boundary data extend to all lattice vertices with edge differences \(C''/n\). Rescale to a unit box of bounded aspect ratio, triangulate its boundary, interpolate in an ambient Euclidean embedding and project from a tubular neighborhood. The Lipschitz bound is uniform, using that boundary path distance is comparable to chordal distance on the box. Each resulting map of the boundary sphere extends since \(\pi_1(G)=\pi_2(G)=0\). For the second equality one can use Cartan's theorem for compact Lie groups. A continuous extension gives a Lipschitz one with the same boundary by fine piecewise affine approximation, projection and interpolation on a collar back to the given boundary. Uniformity for a fixed boundary Lipschitz bound follows by Arzelà–Ascoli, using a finite uniform net of such maps and shortest-geodesic interpolation on a fixed collar to the filling of the nearest net point. Restrict to lattice vertices. This finishes the gauge choice on prescribed faces. Give any remaining vertices identity gauge. No gauge extension through a four-cell is required.

In this gauge fill unprescribed one-faces by identity links. Fill unprescribed \(j\)-faces in order \(j=2,3,4\), including the defective four-cells. The inductive input on the boundary is link distance \(\le C_j/n\) and elementary curvature \(\le C_j/n^2\), the latter void on one-dimensional boundaries. Here is a discrete extension preserving both orders.

In the outer half of the box in normalized max-radius, radially project to its boundary and round to boundary lattice vertices, fixing the boundary. Neighboring images are a bounded number of lattice steps apart on the boundary. Replace each edge there by transport along a bounded boundary path joining its images, respecting reversal and using the original edge on the boundary. Each elementary square maps to a boundary loop of bounded length. For \(n\) large such a loop fills with a bounded number of boundary squares. Indeed its bounding box meets at most one end face per axis. Contract the coordinates normal to these incident faces one at a time to their corresponding endpoints. Each strip stays on the boundary since a point on the face being contracted is fixed and any other point retains another boundary coordinate. In the common intersection use ordinary rectangle swaps. For \(j=2\) the local boundary loop simply backtracks. This proves the two orders for the pulled links by the bi-invariant triangle inequality.

Multiply their small Lie logarithms by a scalar cutoff evaluated at edge midpoints, one near the outer boundary and zero already before the inner edge of the shell, with variation \(O(1/n)\) across a square. Exponentiate, setting all deeper links to identity. The oriented sum of the four original logarithms is \(O(n^{-2})\) by the product bound and the quadratic BCH error. Multiplication by the common cutoff preserves the order and the variation contributes only \(O(n^{-2})\). Thus the new elementary curvatures are \(O(n^{-2})\), also at the inner seam. The outer boundary is exact.

All constants in these finitely many inductions can be fixed under \(n^2s\le1\), independently of \(A_*\). Choose \(A_*\) so the final chord bound \(C/n^2\le t\), then take \(k\) sufficiently large. Undo the vertex gauge. Every elementary square is contained in some closed four-cell. Hence no new flags occur and no unchanged bad square can touch a repaired island. The prescriptions on shared faces are made once. Each face uses just its own data, adjacent cell statuses and already prescribed subfaces, of bounded recursive depth. Fix the choices as functions of those data, so matching local data give identical all-off replacements. Only pointwise inequalities will be integrated below, with measurable majorants independent of these choices. This proves the lemma.

**Global form warning.** In a quotient by a nontrivial finite center the two-face gauge extension can meet a noncontractible loop. Equivalently lift individual links to the simply connected cover and compare each lifted small plaquette with the unique small lift of its projection. Their central discrepancy is a cocycle on small-curvature cubes by the lattice Bianchi identity and separation of the center. Changing link lifts adds a coboundary. Nonzero flux on a bounding surface in the fixed exterior obstructs a uniformly small filling of its interior. This is a warning about arbitrary conditioned data and this particular construction, not evidence of a long-range Wilson posterior. A proof for a quotient would need to control such flux or keep suitable defects. Lifting the links and then silently treating every plaquette as small upstairs does not work.


## 5. Local changes of the denominator

For two fields differing on \(l\) links at level \(k\), my bound is
\[
 \left|\log\frac{Z_0(V')}{Z_0(V)}\right|\le B^{C}l.               \tag{6}
\]
The exponent \(C\) is fixed as \(k\) increases. This is a deliberately expensive estimate.

For the actual density use the final step \(k+1\to k\) (`RG/Block.lean` 31–79, 106–end). For fixed input and tags only \(l\) translated noise factors change. Since price lies in \([0,2]\), the log ratio costs at most \(2\,\mathrm{penalty}\,\beta_{Np,k+1}l\). Sum nonnegative weights and integrate the positive previous law. The coupling band and schedule give \(\beta_{Np,k+1}=O(B)\), since the growth of \(\widehat\beta\) is the slope times log block size, and the stage track bound is polylogarithmic. The use of these noises is why one must compare **actual link configurations**.

Subtract the change of the quiet exponent \(A\). Here are details of its uniform bound, since discontinuities preclude a naive derivative argument.

* The scalar cancels. Each regular activity has its paid healthy supremum, and vanishes otherwise. A change requires the support or its elementary plaquette read layer to see an edited edge. Thus sum twice the absolute majorants at a bounded number of nearby sites per edited link. Even an anchor-only budget suffices by summing over anchors at distance \(O(Md+1)\) with the factor \(e^{-100d}\).
* In `RG/PathActions.lean` 25–50, 73–110, 137–181, 197–232 each length-\(j\) slot or fixed-degree atom has \(O(1+j)\) translates seeing a specified edge, including the mask layer, even for winding walks. Slot norm is at most two. The coefficient sums with that length factor cost at most \(C(1+\mathrm{width}^{-1})\) times the exponential row budgets. For the square of the row sum use the uniform bound on each row norm and the sum of changes of its slots. The selector `kept` can flip only within distance \(O(1+\mathrm{relaxation}\log(2/t))\) of the edited edge because chord is at most two. Charge the whole square at each such base. The remaining clipped plaquette price is local. Average the same bound over orientations.
* All these costs including the beta multiplier are polynomial in \(B\) by `RG/History.lean` 70–110, `OPE/Therm/Request.lean` 12–31 (track, strip, jobs), and the lawful stage bounds. In particular the loop budget \(2m^{\theta(J_k)}\) is polynomial.

This proves (6) by \(Z_0=\mathrm{eval}\,e^{-A}\). It neither lower bounds an individual signed packing nor requires the reciprocal of an extensive partition sum to be bounded.

## 6. An exact partition formula with a removable exterior

Here and in §7 the argument is additional to the November estimates. Fix a field, its set \(I\) of islands **including ones without actual flags**, and write \(V_T\) for the repair retaining precisely the islands \(T\subset I\) in their original state. Thus \(V_I=V\). Let \(Z_{T,S}\) be the coefficient of mode \(S\) of the marked gas there, \(Z_T=Z_{T,\varnothing}\). Treat sources as two abstract vertices, even if projected centers coincide.

Discard labels whose inventory is not in the full original flag set. Each other label \(\alpha\) owns flags in a nonempty set \(D_\alpha\) of islands. It depends only on the toggles \(J_\alpha\) whose cells meet its support or elementary read layer, with \(D_\alpha\subset J_\alpha\). For \(d_\alpha=d(X_\alpha)\),
\[
 |J_\alpha|\le C(1+M d_\alpha/n).
\]
Indeed take a spanning tree of the \(d_\alpha\) covering ball centers with step at most \(2M+1\), and double it. Every island counted has a center of a covering ball within \(M+O(1)\) of it. Distinct islands are at least \(n\) apart, so an ordered tour must pay \(n-O(M)\) between successive first visits. There is no factor of the area of a complicated interface.

For each mode take the finite Boolean difference expansion
\[
 K_{\alpha,S}(V_T)=\sum_{D_\alpha\subseteq D\subseteq J_\alpha\cap T}
 k_{\alpha,S,D},\qquad
 k_{\alpha,S,D}=\sum_{E\subseteq D}(-1)^{|D|-|E|}K_{\alpha,S}(V_E).
                                                                    \tag{7}
\]
Eligibility forces zero unless all owned islands are on. This step handles dependence on islands where a label **does not** own a flag, including absence tests and altered unflagged links. Summing the absolute coefficients costs at most \(3^{|J_\alpha|}\) times the original majorant. Thus by (3), for large \(k\) the new majorants still have site bill \(Cw\) with exponent 70.

**Partition identity.** There are numbers \(W(A)\) for nonempty subsets of \(I\sqcup\{x,y\}\) such that
\[
 Z_{T,S}=\sum_{\pi\ \mathrm{partition\ of}\ T\sqcup S}
                  \prod_{A\in\pi} W(A).                           \tag{8}
\]
In particular there is no ambient \(T\) in the definition of \(W\). To see this, select a finite label set with pairwise disjoint inventories partitioning all flags of \(T\), modes partitioning \(S\) (empty modes allowed), and decorations \(D\) in (7). Retain the inventory restriction while expanding support disjointness as
\(\prod_{\alpha<\gamma}(1-1_{X_\alpha\cap X_\gamma\ne\varnothing})\).
Connect each label compulsorily to the islands of its decoration and to the sources in its mode. Add the chosen overlap edges with sign minus. Group by connected components on labels and vertices. Each component covers exactly the flags of its own island vertices because ownership is compulsory. Every label has an island. A singleton empty-inventory island without labels has weight one. A source without an incident label is inadmissible. Define \(W(A)\) by summing the connected diagrams on \(A\). Conversely diagrams over disjoint vertex sets cannot repeat a label or share an inventory since each label owns at least one flag. Cross overlap edges are absent in that term of the expansion, which has factor one for each unchosen edge. This proves (8).

**Bound after grouping.** For prescribed islands occupying \(h\) cells and any subset of the two sources, the sum over partitions of absolute connected weights, even charging \(e^{10\sum_\alpha d_\alpha}\) inside the grouped label sums, is at most \(\exp(C n^4 h)\). Here one takes absolute values **after summing the overlap-edge signs for fixed labels, decorations and component partition**.

To verify it, contract the compulsory incidence components. An optional internal edge cancels by \(1-1=0\). Parallel options between components sum to \(-1\) when at least one is chosen. On each block the absolute connected alternating sum is bounded by the number of spanning trees of this simple overlap graph. For example, sort edges and partition connected subgraphs by their Kruskal tree. Optional added edges whose endpoints were already connected at their turn can be independently included or omitted, giving absolute sum at most one per tree. Over all partitions this gives at most the number of forests. Lift each tree edge by a fixed witnessing pair of original labels. This is an injection into forests of the original overlap graph, since a cycle there would project to a closed trail of distinct forest edges. Isolated compulsory vertices without labels give no additional choices.

Sum decorations and modes into
\(b_\alpha=e^{10d_\alpha}\sum_{S,D}|k_{\alpha,S,D}|\).
Every candidate label contains an owned flag among at most \(C n^4 h\) sites. For the overlap relation \(\sim\),
\[
 \sum_{\gamma\sim\alpha} b_\gamma e^{d_\gamma}
 \le C w |X_\alpha|\le Cw M^4 d_\alpha\le d_\alpha .
\]
Root each forest tree, relax distinctness between branches, and use the exponential series for unordered children. The rooted sum of depth at most \(j+1\) with root \(\alpha\) is bounded by
\(b_\alpha\exp(\sum_{\gamma\sim\alpha}T_{\gamma,j})\le b_\alpha e^{d_\alpha}\)
by induction. This counts every tree of distinct labels, since permutations of distinct children recover the factorial. A second exponential for the set of roots gives \(\exp(\sum_\alpha b_\alpha e^{d_\alpha})\le \exp(C w n^4h)\). This proves the claimed bound. One can first truncate labels and then pass to the limit by these grouped bounds and the absolutely converging original gas. No bound on the absolute sum over all ungrouped graphs is asserted.

## 7. The two-copy estimates

In the numerator of (4) use red and blue copies of (8). In the positive product put both marks in red, in the negative product put \(y\) in red and \(x\) in blue. Identify corresponding island vertices across the colors. Switching colors on the entire component of \(x\) cancels every term for which \(y\) is outside it. If the component contains both marks and has island set \(A\), the unrestricted exterior sums **exactly to \(Z_{I\setminus A}^2\)**. This is the purpose of (7)–(8). In particular, no absolute value has been taken on external clusters. The denominator comparison for the ratio to \(Z_I^2\) costs \(\exp(B^{C} n^4 h)\) by (6), where \(h\) is the number of cells of \(A\). The inside estimate is the preceding forest bound twice. Requiring union connectivity can be imposed after fixing the two partitions and before taking absolute values.

For clarity use a wasteful bound on geometry. Within each connected diagram a label can visit **all** sites of its covering balls and their fixed halos by a connected network of at most \(C M^4 d_\alpha\) unit edges. Likewise every island can visit all its sites and a fixed halo, including bridges between its constituent cells, at cost \(C n^4\) per cell. Overlaps, compulsory incidences and source roots therefore give, by doubling and shortcutting the network,
\[
 {\cal T}(A,x)+r\le C M^4\sum_{\text{both colors}} d_\alpha+C n^4 h ,
\]
where \({\cal T}\) is the minimum metric spanning tree length on \(x\) and the centers of the cells of \(A\). Use one fixed lattice representative per cell. Hence the absolute hard quotient \(D\) in (4) satisfies
\[
 |D|\le C\sum_{\varnothing\ne A\subseteq I}
  \exp\{K h-a({\cal T}(A,x)+r)/M^4\},\qquad 1\le K\le B^{C_0},        \tag{9}
\]
for a fixed \(a>0\), by the reserved exponential in the forest estimate. This bound alone can be enormous. But \(|D|\le 2+|L_{xy}|\le C\) by (4) and the original positive probability law with unit-bounded rescaled sources.

Set \(\lambda=1/(1+K)\), \(\delta=a\lambda/M^4\). Use this ceiling to bound \(|D|\le C^{1-\lambda}|D|^\lambda\) and use subadditivity on (9). Each set of \(h\) cells specifies at most one selected collection of islands in a given field. Enlarge to all sets and use (5). This gives
\[
 \mathbb E |D|\le C e^{-\delta r}
  \sum_{h\ge1}(e\rho)^h
  \sum_{\#U=h}e^{-\delta{\cal T}(U,x)}
 \le C e^{-\delta r}\sum_{h\ge1}
   [C\rho(1+\delta^{-1})^4]^h .                                  \tag{10}
\]
For the last bound order the cells and divide by \(h!\), sum over the \((h+1)^{h-1}\) trees on the ordered vertices and root \(x\), then sum leaves with the periodic bound \(\sum_z e^{-\delta d(z,0)}\le C(1+\delta^{-1})^4\). The factorial absorbs the tree count up to an exponential. As \(\delta^{-1}\) is polynomial in \(B\), the series converges for every sufficiently large \(k\), uniformly in period. Unscale (4) to obtain (1) for the directly paid tests.

**Localization of a single posterior.** Take two draws \(V,V'\) conditionally independent given \(W_R\) from the same marginal law. For \(R\gg n\) identify only common islands entirely within the ball of radius \(2R/3\). Their status and membership agree there since neighboring cells are within \(O(n)\), including the check for further neighbors. Keep all other islands as distinct colored vertices. In
\(Z_{I,x}Z'_{I'}-Z_I Z'_{I',x}\)
swap the component of \(x\) if it uses only identified islands and its label read sets are inside the ball of radius \(R/3\). To impose the latter condition, retain the label records in the connected weights, grouping overlap signs as above. The weight is identical under this swap. In (7) each coefficient with decoration on common islands uses the all-off field with just subsets of these islands on. The all-off fields agree in the inner ball by the local construction in §4, **even if part of a long unshared island enters the ball**. This is why even islands without flags were retained. Summands with extra dependencies in \(J_\alpha\) outside the decoration do not alter (7). Inventories and admissibility on the common vertices agree.

Any surviving component reaches distance at least \(R/3-O(n)\) by a label or by an unshared island. The exterior sums to the product of the two respective repaired quiet gases. Use (6) in each field, and the ceiling on the difference of scaled means plus their regular terms. Count colored cell sets with total size \(h=h_1+h_2\), counting shared cells in both copies. The probability for such specified cells is at most \(\rho^{h/2}\) by Cauchy–Schwarz and the marginal (5), irrespective of the coupling. The tree sum has at most two colors per site and allows zero distance between duplicate centers. This only changes \(C\) in (10), with \(\sqrt\rho\) replacing \(\rho\). For \(R=O(n)\) increase the prefactor. Finally Jensen bounds the left side of (2) by the expected absolute difference of the two posterior means.


## 8. Bounded tests and sharp interfaces

A pointwise smoothing error estimate for arbitrary Borel tests is false. The useful norm is a translation estimate for the **joint law**. I get, for a fixed finite set of \(b\)-links and deterministic left translations \(T\) of size at most \(\epsilon\) there,
\[
 \|\operatorname{Law}(TV_b,V_k)-\operatorname{Law}(V_b,V_k)\|_{\rm TV}
 \le C_{b,k}\epsilon .                                             \tag{11}
\]
Here TV denotes the dual norm against tests of modulus at most one. This assertion uses \(b>k\).

First the \(b\)-marginal has this bound by the incoming noise comparison of §5 using smooth price, or by the finite number of touched Wilson plaquettes if \(b=N\). The same ratio comparison for arbitrary changes gives a uniform density bound relative to product Haar on every fixed patch, even conditional on the other links. Its constant can be exponential in patch size and coupling at the fixed level.

Next compare the outgoing kernels at \(U\) and \(TU\), averaged over the \(b\)-marginal. It suffices to compare the first outgoing step by TV contraction. In `RG/Patch.lean` 93–182 and `RG/Block.lean` 31–79 first telescope the product of site tag laws. Then for the *same* site tags telescope the conditional product of bond laws including the tag and noisy output. Only finitely many patches, connectors and bonds see the edit, bounded solely in terms of \(b\) and the stencil. Sum over the finitely many local tag values if necessary. The TV cost is bounded by a constant times the sum of absolute changes of local `frameMass`, `predictorMass` and the real coordinates of the predicted matrices, since the fixed-coupling normalized noise is uniformly Lipschitz in its center. This argument retains shared site tags. It needs no continuity of an individual minimizing branch up to its boundary.

These finitely many real functions of the incoming patch are bounded semialgebraic. For detail, a compact matrix subgroup is real algebraic here. Separate an outside matrix from the subgroup with a continuous right-invariant function on the union of the two compact right cosets, approximate by an ambient real polynomial, and average the polynomial on the right over the subgroup. The average is still polynomial, constant on each coset, with different values. Subtract its value at identity and use Noetherianity for the joint zero set. Products, inversion on the unitary group, chord, price, finite sums and the finite eligibility tests are semialgebraic. Tarski–Seidenberg applies to the inequalities quantifying over candidate minimizers. `Branches` gives uniqueness where the minimizing value is **used as a matrix**. Elsewhere only the minimum score may enter a branch test, and it is unique as a number. See [Coste, *An Introduction to Semialgebraic Geometry*](https://arxiv.org/abs/2611.31550) for the projection theorem.

Here is a direct translation bound for such a function \(f\). Cover the compact product group by finitely many smaller coordinate boxes inside larger smooth semialgebraic graph charts, obtained by local coordinate projection on the embedded manifold. Haar has bounded density on the smaller closed boxes and their slight enlargements. In a chart the superlevel sets of \(f\) admit a fixed Boolean polynomial description including the level as a variable. Every coordinate line intersects any such set in a uniformly bounded number of intervals and points by counting roots, ignoring identically zero polynomials. A chart expression for \(T\) is \(O(\epsilon)\) from identity in \(C^1\). Change coordinates one at a time, using the partial coordinate replacements as changes of variables with bounded inverse Jacobians on smaller boxes. They are injective there by the \(C^1\) bound on a convex larger box. For a one-coordinate step an indicator can differ only within \(C\epsilon\) of a fiber endpoint. Fubini and layer cake give \(O(\epsilon)\) in Haar \(L^1\). This covers equality and tie cases as well. Apply the patch density bound, sum the finitely many terms, and combine with the marginal comparison by a change of variables. This proves (11).

Convolve each test on its own links by independent smooth central approximate identities of radius \(\epsilon\) (a radial bump in normal coordinates suffices). Gauge invariance is preserved by conjugation invariance of the multipliers. The result is bounded by one, and the order-\(o_b\) seminorm in §2 costs \(C_b\epsilon^{-o_b}\), where \(o_b\) is the finite stage derivative order. The derivative directions restricted to a fixed stencil have bounded size under the stage direction constraints. Equation (11) against arbitrary bounded tests of \(V_k\), also multiplied by the untouched distant second test, gives \(L^1\) error \(C_b\epsilon\) in the conditional singles and product. For two smoothed tests telescope, using disjoint stencils. Conditional means have modulus at most one, so the same order of error holds for their product. For (2) use contraction for the smaller conditioning algebra as well. Thus for (1) the bound is
\[
 C_{b,k}\{\epsilon+\epsilon^{-2o_b}e^{-\delta' r}\}
\]
with \(\delta'>0\) depending only on \(k\) and the run. Choosing \(\epsilon\) proportional to \(e^{-\delta' r/(2o_b+1)}\) proves the stated extension, and the same choice with \(R\) works for (2). This step avoids spending an arbitrary modulus of approximation of the test itself.


## 9. Obstructions, controls and scope of the result

**An actual obstruction to the proposed repair on a quotient.** Write \(\widetilde G\to G\) for the simply connected cover and choose a nonidentity central kernel element \(z\). A one-parameter subgroup \(\widetilde h\) through \(z=\widetilde h(1)\) exists by a maximal torus. Its projection descends to \(h:\mathbb R/\mathbb Z\to G\). In a large embedded spatial cubical annulus \(L\le |u|_\infty\le 3L\) prescribe the real plaquette integrals of
\[
 \omega=\frac{1}{4\pi}\,\iota_{u/|u|^3}(du_1\wedge du_2\wedge du_3).
\]
They are \(O(L^{-2})\), closed on cubes, with period one on the oriented middle cubical sphere. Modulo one this two-cochain is exact since the annulus retracts onto a sphere and the period vanishes in \(\mathbb R/\mathbb Z\). Choose circle-valued links realizing it and map them by \(h\). Repeat on all time slices with identity temporal links. Complete the unconstrained links inside and outside arbitrarily on a sufficiently large periodic lattice. For fixed large \(k\) take \(L\gg n+s^{-1/2}\), so a thick neighborhood of the middle sphere is made entirely of good cells. The product of canonical small lifts of its plaquettes, taken in the commuting circle upstairs, is \(z\). With circle lifts of the individual links their plaquette products telescope on the sphere. Thus the central discrepancy of §4 evaluates to \(z^{\pm1}\ne1\), independently of link lifts. If every plaquette in the enclosed spatial cube could be made \(t\)-small with those sphere links fixed, the discrepancy would be a cocycle on that cube and have trivial evaluation on its boundary, a contradiction. The class persists under sufficiently small perturbations by local constancy of the central discrepancies with continuous local link lifts. Such a neighborhood has positive probability at every fixed admissible finite volume by positivity of the actual density. This rules out universal all-off repair fixing all good closed cells for such groups. It says nothing about the decay rate of the probability of this obstruction as \(L\) grows.

**Why simpler bounds fail.**

* An abstract one-flag gas can have a single compulsory label spanning the two anchors at separation \(r\), with weight \(\epsilon_r(1+uv)\), \(\epsilon_r=w e^{-101d}/4\). Its unscaled mixed log coefficient equals one, realizable by two equal centered signs. It obeys a small absolute support bill but its ratio to the empty gas costs \(1/\epsilon_r\). A bounded-size edit with (6) independent of \(r\) would exclude it. Conversely a long connected line of bad cells can pay an extensive edit cost. Its occurrence must be charged jointly, not through one marginal tail.
* A gapless independent scalar erased by the retained step, as in §6 of the motivating review, leaves its separated covariance in the posterior. Bounded odd probes such as sines of nondegenerate centered Gaussian averages have the same small-covariance order by the Gaussian characteristic function. An independent hidden phase sign gives a still simpler order-one example. These controls exclude a proof from positivity, local kernels and ordinary \(L^2\) approximation alone. Such sources have no demonstrated transport with (3) and the anchored common exponent on the same Wilson law. Conversely a phase already measurable in the retained field can give zero innovation and infinite-range total correlations.
* At any global form the healthy case has \(Z_0=1\), no marked hard packing and only \(L_{xy}\) in (4). More generally (9)–(10) use only a simultaneous removable family with the stated costs and geometry. For fields where the §4 repairs exist with uniform constants, (1) holds with their event indicator on its left by the same majorization. Removing that indicator on a quotient would require a different comparison or control of the exceptional contribution **uniform in volume**. A probability estimate for even one obstruction anywhere in the torus is unlikely to be useful.

**Prior work and comparison.** The original signed replica cancellation on unnormalized sums is visible in `Integration/WilsonForcedReplicaBoundary.lean` 87–100 and 125–215. Under `Integration/FVA1Physical/` compare `Marked/JointOwnerCavity.lean` 74–116, `Exchange/CovarianceExpansionRestoredAnnularHearing.lean` 17–47 and `CovarianceExpansionLocalFailureAlternative.lean` 71–99, and `CommonHull/InteractingFiledCrossedTerritory.lean` 29–72 and `InteractingNestedOriginalGas.lean` 68–104. I do not read the local failure alternatives or the full-gas identities alone as an annealed posterior estimate. Classical precedents include [Bertini, Cirillo and Olivieri on graded expansions](https://arxiv.org/abs/1110.6028) and [weak Gibbsianity under block averaging](https://arxiv.org/abs/1110.5799), and [Fernández and Procacci on tree bounds](https://arxiv.org/abs/math-ph/0605041). They motivate techniques for sparse bad regions and counting but do not supply (1) for this kernel. For the Lie-group topology in §4 see the [compact-group second homotopy theorem](https://dl.tufts.edu/downloads/8910k556t#page=129). No priority claim.

After deriving §§3–8 I compared the concurrent [signed locality draft](../proofs/signed-locality.md) at SHA-256 `80e2accaffc0857fc7ffb4a55ce63edf0d7342d46601c34dc07f3e22d4f0b577` and [signed replica review](signed-replica.md) at `e780163ed1c987900f98d0764e5086a3fd821a83e7d2f04aef13b581b71564c1`. Their independent-switch and actual-ratio requirements are pertinent. The argument here uses partitions of the islands after Boolean differences, with exact exterior factors and a fractional power taken **after** recovering the physical ceiling. It does not require applying a clipped gas inequality at a bad interface or inferring sparsity from a chosen enormous hull.

I also compared the [geometric proof](../proofs/plaquette-healing.md) and [quotient analysis](plaquette-healing.md) at the final branch revision above. The shared-face extension, local dependence even within a large component, and failure for protected flux agree. The annulus example here uses the solid-angle cochain directly. The quotient analysis additionally gives a relative cocycle criterion. Neither argument bounds the effect of nonextendible flux on the normalized covariance.

**Remaining checks.** Before using the result as a project theorem I would independently challenge the two-source initialization against the precise `Gallery` API, the fixed-boundary small-curvature extension in dimension four, and the cancellation with different fields in (2). The inputs for the site-root rule are in `Push/CORRECTED_COLUMNS/Totals.lean` 59–64, the chessboard power and injection in `Cells/Chess.lean` 19–26 and `Cells/Embedded.lean` 25–37, and the normalization in `Gauge/MatrixGroup.lean` 116–119 and `Wilson/Law.lean` 23–33. The new argument has no Lean certificate. A separate infrared bound on the retained law for the required growing windows, and a justified transfer to the physical cyclic subspace with a common exponent, remain necessary. I make no claim of a Yang–Mills mass gap, uniqueness of infinite-volume states or completion of the identification problem.

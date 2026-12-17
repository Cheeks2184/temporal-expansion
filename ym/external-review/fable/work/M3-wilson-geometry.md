# Track M3 — deterministic geometry of 4D Wilson lattice gauge fields: independent audit

Reviewer: Claude (Fable 5.2), external review track M3. Date: 17 December 2026.
Reviewed commit: `c9669cc763c3d613305dfeec9759d7e3b05e153e` (verified with `git rev-parse HEAD`).

**Files read.**

| File | Extent | When |
| --- | --- | --- |
| `ym/external-review/fable/work/BRIEF.md` | full | first |
| `ym/proofs/plaquette-healing.md` (DF) | full (statement first, then §§2–4) | before any review |
| `ym/proofs/wilson-filling.md` (WF) | full | before any review (see disclosure below) |
| `ym/proofs/wilson-curvature.md` (WC) | full | before any review |
| `ym/proofs/wilson-boundary.md` (WB) | full | before any review |
| `ym/reviews/wilson-quotient-ground-audit.md` | full | after my own attempt at Q6 (treated as primary, as assigned) |
| `ym/experiments/filling_geometry.py` | full, and run | — |
| `ym/LEDGER.md` | rows DF, WC, WF only | — |
| `ym/reviews/plaquette-healing.md`, `plaquette-audit.md`, `wilson-filling-audit.md`, `wilson-ground-independent.md`, `wilson-curvature-audit.md`, `wilson-curvature-independent.md`, `wilson-curvature-strength-audit.md`, `wilson-boundary-audit.md` | see "Comparison with internal reviews" | only after the result-by-result assessments below had been drafted in this file (see disclosure) |

Not read: `wilson-moments.md`, `coarse-flags.md`, `warm-capacity.md` and every other file of the project. Nothing from `~/.cache/ym-research/` was needed: all four results are deterministic or elementary-probabilistic statements about the bare Wilson action and do not use the 2026 external construction.

**Disclosure on the independence protocol.** When I opened `wilson-filling.md` to read the statement I also read the first paragraphs of its §1 (the two bullet claims about cells) before writing my own attempt. My statement-first reasoning for WF below was formed with that much knowledge of the method (cell-wise filling) but before reading §§2–3 (the multiscale price, the averaging and the iteration). For DF, WC and WB only the statements were read first.
The summary table, the four result-by-result sections and the answer to question 6 were written into this file before I opened any of the eight internal reviews listed last in the table. After reading them I made these changes above the comparison section, none of which altered a verdict: (i) I completed my verification of the loop-filling step in the pull-back of WF §2 (previously marked "outline only") and recorded the argument; (ii) I corrected my own rough estimate of the U(1) filling cost; (iii) I inserted numerical results and softened one sentence about sharpness of the exponent 3/4 to match what the numerics can support; (iv) I corrected the time-spent line.

Time spent: roughly 70 minutes of wall-clock time on this host (about 08:35–09:50 local), of which about 35 minutes overlapped with numerical runs in the background.

---

## Summary table

| Ledger ID / result | Precise statement (1–2 lines) | Verdict | Dep. class | Substance | Confidence | Remaining concerns |
| --- | --- | --- | --- | --- | --- | --- |
| **DF** healing lemma (`plaquette-healing.md` §1, first paragraph) | G compact connected simply connected. Grid of boxes of side in [R,2R], R=⌈A/√t⌉. For any union of boxes, interface links with all interface plaquettes ≤ ct extend to the union with all plaquettes ≤ t/2, constants depending only on (G, rep). | NO ERROR FOUND (all steps of §§2–3 checked; lattice rounding/path bookkeeping in §3 and the measurability remarks of §4 checked in outline only) | A | Real but not deep: a quantitative obstruction-theory argument (π₀, π₁, π₂) plus a radial cutoff. An expert would call it a careful exercise in the Lüscher / Phillips–Stone circle of ideas. | high for the statement, medium-high for the written proof | Proof is a dense sketch; the uniform Lipschitz filling is by compactness, so no explicit constants (A, c, t\* are ineffective). |
| DF corollary (second paragraph: defect components, retained flags, distance CR) | Select boxes containing a plaquette > ct plus all neighbours; components can be replaced independently; exterior untouched; retained components keep their flags. | NO ERROR FOUND | A | Bookkeeping consequence | high | "Thin rectangular period" explicitly excluded. |
| **WF (1)** filling bound | Simply connected G. For 1≤w≤R there is a box Q of side 2R+w between B_R and B_{R+w} and a refilling keeping its tangential boundary links with E_new(Q) ≤ C min{H, H^{3/4}}, H=(R/w)²A. | NO ERROR FOUND (§§1–3 checked step by step; the only ingredient taken on trust is the standard compactness argument for uniformly Lipschitz null-homotopies, and the rounding conventions were checked for consistency but not enumerated) | A | **Real estimate.** The H^{3/4} law is a genuinely nonlinear, lattice-specific statement; I reproduced it on the uniform abelian field by an explicit construction and numerics. | high for the statement (two independent routes plus an explicit example with numerics), medium-high for the written proof | Pull-back from the 5-D complex and padding are written tersely. Bound is not claimed sharp (for w≪R the natural linear bound is RA/w). |
| **WF (2), (3)** | E_R ≤ C(1+𝔡(B_{2R})); E_r ≤ C(r/R)^σ(1+𝔡(B_{2R})) + C𝔡(B_{2R}). | CORRECT given (1) (every line of the iteration re-derived) | A | Standard hole-filling plus a neat "sub-linear exponent beats polynomial volume" iteration | high (conditional on (1)) | none |
| **WF corollary**: ground states flat | Every Wilson configuration on Z⁴ that cannot be improved by any finite modification is flat (simply connected G). | NO ERROR FOUND; follows from (3) | A | True and non-trivial, but it is a statement about a lattice without topological sectors. It says nothing about the continuum, where the analogue is false. The file's own scope paragraph says this. | medium-high | Must never be quoted as evidence about continuum minimisers or a vacuum. |
| **WC (1)** interior curvature bound | Compact matrix Lie G. If E(B_{8R}(y)) ≤ ε then M(y) ≤ C R⁻²√E(B_{8R}) + C Σ_{r≤R dyadic} r⁻²(E(B_{8r}) + √𝔡(B_{8r})). | CORRECT (every step checked: first variation, remainder (2), Sobolev/Kato, (3), (4) incl. the cube identity, (5), (6), (7), final sum) | A | Real estimate: a lattice ε-regularity theorem for almost-minimisers. Method is the standard continuum one transplanted carefully. | high | None of substance. The sum over scales (possible log) is genuine, not a proof artefact (see below). |
| **WC (8)** | 𝔡(B_{KL}) ≤ δ ⇒ M(0) ≤ C(L⁻² + Z_L). | CORRECT given WF (3) and WC (1) (point-picking argument checked) | A | Standard Schoen-type point selection | high | Needs sup over centres in Z_L; correctly stated. |
| **WB (3)** drop tail | Pr(β𝔡(Q) > C u⁴ log β + v) ≤ e^{−v}, uniformly in the conditioning. | CORRECT | A | Routine (volume of a small Haar ball around a minimiser) | high | log β is lossy; irrelevant for correctness. |
| **WB (1)** upper tail | β≥β₀, C₀(log β)^{3/2}/√β ≤ t ≤ 2, R ≥ C₁t^{−1/2}: Pr(r(U_p)>t) ≤ Ce^{−cβt²} for arbitrary tangential boundary data. | CORRECT given WF (3), WC (8), WB (3) | A | Real consequence; correct union bound; threshold carries the honest (log β)^{3/2} | high (conditional on WF) | Statement is at unit mesh for the bare action only, as the file says. |
| **WB (2)** lower tail | Pr(r(U_p)>t) ≥ c e^{−Cβt²} for t ≤ t\*. | CORRECT | A | Routine change of variables once (1) is known | high | none |
| **WB §4** sharpness of collar power 1/2 | Uniform abelian SU(2) data with total flux η<1/2 per plane: every minimiser has central chord 2 sin(a/2) ≍ R⁻²; hence R ≥ o(t^{−1/2}) cannot replace R ≥ C₁t^{−1/2}. | CORRECT (calibration argument checked by hand and numerically) | A | Neat and elementary | high | Shows the power of t is sharp, not the logarithms (as stated). |
| Quotient claim (`wilson-quotient-ground-audit.md`) | For faithful actions of nontrivial central quotients (e.g. SO(3)) there are nonflat unrestricted ground states on Z⁴, and WB (1) fails for arbitrary tangential data. | NO ERROR FOUND; I re-derived the flux law, the "short alternative" existence argument and the 3D→4D lifting independently. The same argument works for U(1). | A | Real and correct counterexample delimiting the theorem | high for existence of nonflat ground states; medium for the quantitative pinning (B),(C) (checked once) | The long "attainment" (concentration-compactness) paragraph was read but not checked line by line; it is not needed for the conclusion. |

Headline: **I found no error in any of the four files.** The results are in dependency class A (they hold independently of every external construction). Their content is classical lattice geometry and statistical mechanics of the bare Wilson action at unit mesh; none of them bears on a continuum limit or a mass gap, and the files do not claim that they do.

---

## Result-by-result

### DF — local removal of large plaquettes (`ym/proofs/plaquette-healing.md`)

**Statement as I understand it.** Fix G compact, connected, simply connected, with a faithful unitary representation, and r(U)=‖1−U‖_HS/√d. There exist c∈(0,1), A≥1, t\*>0 depending only on (G, representation) such that for all 0<t<t\*, with R=⌈A/√t⌉: for every 4D periodic lattice, every product partition of the periods into intervals of lengths in [R,2R] with at least three intervals per direction, every union 𝒰 of the resulting closed boxes, and every assignment of links on the interface 𝒰 ∩ closure(complement) (a cubical complex of dimension ≤ 3) all of whose plaquettes have r ≤ ct, there is an assignment of the remaining links of 𝒰, agreeing exactly with the given ones, with all plaquettes in 𝒰 having r ≤ t/2. Quantifier order: constants first, then t, lattice, partition, union, data. No bound on the number or arrangement of boxes.

**Statement-first attempt (before reading §§2–4).**
*Scaling.* Interface curvature ct on cells of side ≤2R means every coarse 2-face has perimeter holonomy within 4R²·ct ≈ 4A²c of 1. So if cA² is small the interface data are "almost flat at the coarse scale", while single coarse edges carry arbitrary transports. A filling has room for curvature ~1/R² = t/A². This suggests: A large (to afford links of size 1/R from arbitrary edge transports), then c ≲ 1/A².
*Sketch.* (i) On the interface complex find a vertex gauge with all links O(1/R): coarse vertices arbitrary; on each coarse edge spread the transport as equal roots (needs G connected); on each coarse 2-face the relative gauge between the edge gauge and the face's axial gauge is a C/R-Lipschitz loop S¹→G, which must be filled by a C′/R-Lipschitz disc (π₁(G)=0 plus a compactness argument for uniformity); on each 3-face the same with S²→G (π₂(G)=0, true for every Lie group). (ii) In that gauge all prescribed links are exp of small Lie-algebra elements; extend to the remaining cells of 𝒰 by multiplying logarithms by a radial cutoff; curvature of the result is O(1/R²)+O(ct). (iii) Undo the gauge at interface vertices only. No gauge function is extended over a 4-cell, so π₃ is not needed.
*Pathologies tried.* U(1): fails — take 𝒰 a slab between two 3-tori whose flat-looking data carry different total flux through a 2-torus (each plaquette tiny, total a nonzero multiple of 2π); lattice Bianchi forces a plaquette of angle ≥ π/3 in the slab. SO(3): same with ℤ₂ flux. Finite groups: not connected, edge step fails (and the statement is false: a ℤ₂ vortex sheet crossing the interface cannot be removed). π₃ test: interface data equal to a pure gauge g⁻¹dg with g: T³→SU(2) of degree 1 on one side of a slab and trivial on the other: the lattice filling is simply the flat field obtained from *any* vertex extension of g — continuity is not required — so there is no obstruction. Chern–Simons/commuting-triple test (Spin(7), G₂: flat T³ connections in different components): only requires ∫|F|² ≳ 1 over the slab, which is available since the slab volume ×t² ≥ 27A⁴. So I expected the statement to be true exactly under π₀=π₁=0.

**Step-by-step check.**
* §2, axial gauge on one coarse face of dimension j≤3 with links within 6/R of 1 when plaquettes ≤ R⁻²: correct (a link is reached by commuting through ≤ 2jR ≤ 6R plaquettes; triangle inequality for r under products and conjugation).
* §2, relative gauge h=g b⁻¹ has edge variation ≤ (C_old+6)/R: correct by bi-invariance.
* §2, uniform Lipschitz filling of Lipschitz maps ∂[0,1]^j→G, j=1,2,3: uses π₀, π₁, π₂ respectively; the uniformity argument (Arzelà–Ascoli compactness of the Λ-Lipschitz boundary maps, one Lipschitz filling per element of a finite net, geodesic collar to nearby maps) is standard and correct. The constant depends only on Λ, j, G — not on R (after rescaling), not on the number or arrangement of boxes, because every coarse cell is treated by a rule that sees only its own boundary values, and there are exactly three stages, so constants do not compound along the complex. This answers question 2 for DF.
* §2, "no requirement to fill a gauge function on a four-cell": correct; the interface is at most three-dimensional.
* §3, radial collar filling: I checked the three claims — |B_e| ≤ C′/R; signed sum of the four B_e on a collar plaquette is O(R⁻²) (bounded boundary loop filled by boundedly many boundary squares, plus second-order BCH error); multiplying by the cutoff changes this by O(R⁻²). Plaquettes with an edge on the boundary are covered because the projection fixes boundary vertices and uses the original edge. Correct. The claim used near ridges and corners (a bounded loop on the boundary of a cube is filled by boundedly many boundary squares) is proved by the coordinate-contraction argument that I write out under WF §2 below. I did not enumerate the specific rounding and tie conventions.
* Choice of constants: C₂ fixed before A; A²>2C₂; c≤1/(4A²); R≤2A/√t gives ct≤R⁻²; output ≤ C₂/R² ≤ C₂t/A² < t/2. Correct and non-circular.
* Second paragraph of the statement (components, retained flags): every large face lies in a selected box all of whose neighbours are selected, so it is interior to its component; an interface plaquette lies in an unselected box and is therefore ≤ ct; distinct components are disjoint closed sets, so replacements do not interact. Correct. One small check I added: every interface cell of dimension <3 lies in an interface 3-face (the 2^k boxes around a codimension-k cell form a connected adjacency graph), so the "pinch" proviso is harmless.

**Errors / gaps.** None found. Presentation: the proof is a compressed sketch; constants are non-constructive (compactness). §4 (measurable selections, absolute continuity) is outside the deterministic statement and I checked it only for plausibility.

**Topology (question 1, first part).** In DF and in WF §1 the homotopy groups enter only through extension of a *vertex gauge* over cells of a complex on which **all links are prescribed**:

| Cell on which the links are prescribed | Gauge is extended from its boundary using |
| --- | --- |
| coarse edge (1-cell) | π₀(G)=0 (two endpoint values joined by a path; also surjectivity of exp for the equal-root gauge) |
| coarse square (2-cell) | π₁(G)=0 (Lipschitz loop → Lipschitz disc) |
| coarse 3-face | π₂(G)=0 (holds for every Lie group) |
| 4-cell | **nothing** — links in a 4-cell are never prescribed in its interior, so no gauge has to be extended there |

Filling steps proper (links free in the interior of the cell) use no homotopy at all: in the small-link gauge the logarithms are multiplied by a cutoff. In WF §1 the first bullet (2-cell with prescribed perimeter only) needs only connectedness; the second bullet needs π₁ for a 3-cell (its boundary squares carry prescribed links) and π₁, π₂ for a 4-cell; and for small scale-invariant data a (single chart) no topology is used at all.

**Why π₃(G)=ℤ does not obstruct.** Given small-curvature link data on ∂(4-cell)=S³, the construction produces a gauge on the *boundary vertices* in which every boundary link is within C/h of the identity. Two such gauges differ by a map S³→G of arbitrary degree; none of them has to be extended to the interior. What is extended is the connection: Lie-algebra logarithms multiplied by a radial cutoff — an affine operation that is never obstructed. The final "undoing" of the gauge acts at boundary vertices only; at interior vertices the gauge may be anything, e.g. the identity, because a lattice gauge transformation is an arbitrary function on sites. π₃ would be the obstruction to extending the *frame* continuously over the 4-cell, i.e. to the filled connection having a prescribed relative second Chern number with respect to the boundary framing. The lattice problem prescribes boundary links, not a framing class, so that number is simply not part of the data. The proofs say this explicitly (DF §2 last sentence; WF §1 last sentence) and it is correct.

**Comparison with internal reviews:** see the dedicated section at the end.

---

### WF — filling a box below the boundary energy scale (`ym/proofs/wilson-filling.md`)

**Statement as I understand it.** G compact connected simply connected in a faithful unitary representation; s=1−ReTr/d; E(Q) the sum of s over faces of the closed box Q; 𝔡(Q) the largest decrease of E(Q) achievable keeping the tangential boundary links of Q. C, σ depend only on (G, rep).
(1) For all integers 1≤w≤R and every configuration: with A the action in B_{R+w} of faces not in the interior of B_R, there is a box Q of side 2R+w, B_R⊂Q⊂B_{R+w}, and a configuration equal to the given one on all tangential boundary links of Q, with E_new(Q) ≤ C min{H,H^{3/4}}, H=(R/w)²A.
(2) E_R ≤ C(1+𝔡(B_{2R})). (3) E_r ≤ C(r/R)^σ(1+𝔡(B_{2R})) + C𝔡(B_{2R}) for 1≤r≤R.
Corollary: 𝔡≡0 on all boxes ⇒ flat.

**Statement-first attempt.**
*Linear regime.* Pick by pigeonhole a box whose boundary carries action e ≲ A/w. A cone extension in a Coulomb-type gauge costs ≲ R·e ≈ RA/w ≤ (R/w)²A = H. So the H branch is plausible and not sharp.
*Nonlinear regime.* The only mechanism that can beat the linear law is compactness of G (s ≤ 2) together with π₁=π₂=0: cut the boundary into cells of side h; a boundary cell whose data are not small at scale h can still be filled at cost O(1) (curvature 1/h² in volume h⁴) *if* O(1) holonomies can be unwound, which is exactly where simple connectivity is needed. With (R/h)³ cells and a stopping-time count of bad cells ≲ e·h, optimising h gives (Re)^{3/4} ≤ H^{3/4}. So I expected H^{3/4} to be true for simply connected G and false otherwise.
*Derivation of (2) from (1), my own version.* With φ(ρ)=E_ρ and d=𝔡(B_{2R}): φ(ρ) ≤ d + C[(ρ/w)²(φ(ρ+w)−φ(ρ−1))]^{3/4}. A single step w=R only gives φ(R) ≲ R³. But because 3/4<1, choosing steps w_k ∝ R·2^{−k/6}ψ₀^{−1/6} that double ψ=φ−d each time shows ψ would blow up before radius 2R unless ψ(R) ≤ C. So (2) should hold with an absolute bound, and the sub-linearity of (1) is essential. (3) is then ordinary hole filling from the linear branch with w=R.
*Uniform abelian field test (assignment question 1).* Done below in detail: an explicit filling of cost ~f^{3/2}R³ exists in SU(2); in U(1) it does not.
*Instanton test.* A lattice BPST instanton of size ρ≪R has A≈(ρ/R)⁴ in the annulus; (1) predicts a filling of cost ≲(ρ/R)⁴. Indeed: in singular gauge the far field is O(ρ²/|x|³); cut it off. The result is flat inside. In regular gauge this is the original field outside composed with a vertex gauge g that has degree one on the boundary sphere and is extended arbitrarily inside. This is a legitimate finite lattice modification. So the lattice statement is consistent with the existence of instantons: they are simply not ground states of the Wilson action on Z⁴.

**Step-by-step check.**

*§1 (cells with refined boundary).*
* First bullet (2-cell, perimeter prescribed, total holonomy chord ≤ a ⇒ filling with chords ≤ Ca/h²). Checked: W=exp X with |X|≤Ca (compact connected group), gauge the m perimeter links to exp(X/m); in the collar construction every B_e is an integer multiple k_eX/m with Σ±k_e=0 on each plaquette (the boundary is a cycle, short loops reduce), all commute, so a plaquette equals exp((Σ±λ_ek_e)X/m) with |Σ±λ_ek_e|≤C/h. Bound Ca/h² follows with **no smallness and no topology**. Correct.
* Second bullet, a ≥ a₀: boundary gauge with links ≤ C_{A₀}/h by the DF skeleton construction (π₁ at squares, π₂ at 3-faces of a 4-cell). Correct, uniform by the same compactness argument (the family of Λ(A₀)-Lipschitz boundary maps of the unit cube is one compact family; cells are rescaled individually). The requirement a ≤ A₀ is always met in the application because chords are ≤ 2.
* Second bullet, small a: spanning tree on the 16-vertex coarse boundary graph, roots on coarse edges, chart-wise Lipschitz extension. Correct; no topology.
* Collar filling with linear dependence O_{A₀}(a/h²): signed sums are O((a+a²)/h²), cutoff variation O(a/h²). Correct.
* "It never extends a continuous boundary gauge through a four-cell": correct.

*§2 (multiscale price (4): inf E(Q₀) ≤ C Σ_h S_h).*
* Level data at height h−1 = pitch-h skeleton with fine links of prescribed products, squares filled by bullet 1, 3-cells by bullet 2. Consistent across scales because dyadic blocked links are nested products. Checked.
* Prisms between heights h−1 and 2h−1 over pitch-2h 3-faces: vertical rectangles over coarse edges have trivial holonomy (top and bottom products agree, vertical sides identity) and are filled flat; vertical 3-cells and the 4-cell prism then have fully prescribed boundaries with elementary chords ≤ C h⁻²·a_max, a_max the largest chord among the constituent pitch-h and pitch-2h squares; bullet 2 applies with a=C·a_max ≤ 2C=:A₀. Cost of a prism ≤ C h⁴ (a_max/h²)² ≤ C Σ(s over its squares). Bounded multiplicity. Top cap costs C S_m. Checked; I agree with "no iteration of interpolation constants through successive levels": each cell is filled once from data that are themselves defined directly from the boundary, not from previous fillings.
* Pull-back of the 4-complex 𝒞 ⊂ ℤ⁵ to Q₀ by a bi-Lipschitz map with rounding; new link = exact 𝒞-transport along a bounded path; a unit plaquette pulls back to a bounded loop filled by boundedly many unit squares of 𝒞; product inequality and Cauchy–Schwarz. The argument is correct in structure (exact transports, no logarithms, so no smallness is needed). I checked the one delicate point, that a bounded loop in 𝒞 is filled by boundedly many unit squares *of 𝒞*, including at the junction of cylinder and cap and at ridges: 𝒞 is the union of the "defining facets" {y_i=±m/2}, {t=m−1} inside the product box; an edge in direction e lies in 𝒞 iff it lies in a defining facet through a coordinate d≠e. Contract the loop one coordinate c at a time towards the facet value it touches (a loop of diameter <m cannot touch both), or towards any value in range if it touches none. A vertex that moves is not on a facet through c, hence lies on a facet through another coordinate, which the move preserves; an edge that moves lies in a facet through d≠c, and the unit square it sweeps lies in the same facet. So every intermediate loop and every swept square is in 𝒞, and the number of squares is bounded by (length)×(diameter)×5. The same argument proves the corresponding claim for loops on the boundary of a cube in DF §3. Bounded multiplicity of the charging follows from the inverse Lipschitz bound.
* Non-dyadic side L: pull back by i↦⌊iL/m⌋, sample by i↦⌈im/L⌉. I verified ⌊⌈im/L⌉L/m⌋=i, that adjacent images differ by 1 or 2, that boundary links are recovered exactly, and that E ≤ 4·E_padded. Correct. (`filling_geometry.py` checks exactly these integer facts.)

*§3 (averaging and iteration).*
* Random translate: 𝔼S_h ≤ C h²·(1/w)(1/h+1/w)·A. I re-derived it: a unit square contributes to a pitch-h coarse square only if one normal coordinate is an end of the box (prob ≤ 2/(w+1)) and the other is in the shifted padded node list (expected multiplicity ≤ 2/h+1/(w+1), since list spacing is in (h/2,h]); independence of the coordinates; factor h² from Cauchy–Schwarz over the ≤h² faces of a coarse square. Then (h/w+h²/w²)A ≤ 7(h/R)H using w≤R and h≤m≤6R. Correct.
* Σ_h min{(h/R)H,(R/h)³} ≤ C min{H,H^{3/4}}: correct (split at h/R=H^{−1/4}).
* (2): R_j=2R−⌊R/2^j⌋, w_j ≥ R/2^{j+2} for j ≤ J−1 (I checked ⌊x⌋−⌊x/2⌋ ≥ x/4 for x≥1), so E_{R_j} ≤ d\*+C2^{3j/2}E_{R_{j+1}}^{3/4}; z_j ≤ C′(1+j)+(3/4)z_{j+1}; z_J=O(1+log R); (3/4)^J log R bounded. Correct, including the normalisation by (1+d\*) (uses (1+d\*)^{-1} ≤ (1+d\*)^{-3/4}). "Large annular energy" is handled precisely by this step: the terminal bound E_{2R} ≤ CR⁴ is the only input and is killed by the geometric factor (3/4)^J. This answers question 3.
* (3): inner radius u, width u, H=A ≤ E_{2u}−E_{u−1}; E_{u−1} ≤ qE_{2u}+(1−q)d\*, q=C/(1+C); u=r+1, 2u ≤ 4r; iterate while 4r ≤ R; close with (2). Correct. The index shift u−1 is handled correctly (the annulus excludes all faces of B_{u−1}).
* Ground states: 𝔡≡0 ⇒ E_r ≤ C(r/R)^σ →0. Correct.

**Errors / gaps.** None found. The exposition of §2 is the thinnest part of the four files; a referee would ask for the pull-back paragraph and the rounding conventions to be written out (I could reconstruct them, see above). I classify this as presentation, not as a gap in the argument.

**The continuum analogue is false — which lattice feature makes the lattice statement true? (question 1)**
In the continuum, for a connection A on the (trivial) bundle over a ball with prescribed tangential boundary values a, ∫tr F∧F = CS(a) is a boundary term, and ‖F‖² ≥ |∫tr F∧F| makes self-dual connections (instantons, constant self-dual fields) minimisers against compactly supported variations. This uses that competitors live on the *same framed bundle*: the frame on the boundary extends continuously inside.
On the lattice the competitor class is "change finitely many links arbitrarily". This class contains U′ = (filled field in a boundary gauge g)∘g⁻¹ where g is any function on boundary sites, extended by any function on interior sites. If g has nonzero degree on the boundary 3-sphere, the continuum counterpart of U′ is a connection with a point singularity |A′|~1/|x| (finite energy, curvature bounded, but not in L⁴; equivalently a smooth connection on a bundle re-glued to the boundary framing by a clutching map of nonzero degree). For such competitors the Chern–Weil integral is CS(a) − 8π²·deg, the BPS bound no longer pins the energy, and the minimum drops. So the precise lattice features are:
1. **No continuity of frames:** vertex gauges are arbitrary functions, so the relative second Chern number of a filling is not prescribed by the boundary links; the lattice has no topological-charge superselection for unrestricted link fields (a charge exists only for fields obeying an admissibility bound on every plaquette, and the comparison class is not restricted to those).
2. **Bounded action per plaquette** (compact group): gives S_h ≤ C(R/h)³ and hence the sub-linear exponent 3/4 that drives (2).
3. π₁(G)=π₂(G)=0, so that on the three-dimensional boundary O(1) holonomies can be unwound at cost O(1) per cell.
The lattice proof does not "silently fail"; it proves a true statement whose continuum reading would be wrong. Constant self-dual fields are covered by the same mechanism: the filling built below is smooth, but its relative Chern number differs from that of the constant field by a large integer.
Consistency with lattice lore (from memory, unverified): it is well known that the Wilson plaquette action of a lattice instanton decreases as the instanton shrinks, so instantons "fall through the lattice"; the theorem is the rigorous infinite-lattice form of that.

**Uniform abelian field test (question 1, last part).**
Field: U₂(x)=exp(i f x₁σ₃), other links 1; every 12-plaquette is exp(i fσ₃), s=1−cos f; box side N=2R; E_unif = N²(N+1)²(1−cos f) ≈ 8f²R⁴.
*Threshold.* If the flux through a full 12-cross-section, fN², is ≤ π, the uniform field is the **absolute minimiser** for its own boundary data (calibration argument of WB §4; verified numerically below). So nothing can be gained when fR² ≲ 1, in agreement with the H branch.
*Explicit filling for fR² ≫ 1* (my construction). Take h with fh²=2π.
1. Abelian gauge g₁(x)=exp(−i f h⌊x₁/h⌋x₂σ₃). The field becomes h-periodic: U₂=exp(i f(x₁ mod h)σ₃), and the only large links are the 1-links crossing a cell wall, exp(−iθσ₃) with θ=2πx₂/h — a loop winding once around U(1) as x₂ runs over a period.
2. That loop is null-homotopic in SU(2): H(s,θ)=e^{iθσ₃/2}R_s e^{iθσ₃/2}R_s⁻¹ with R_s=exp(i(1−s)(π/2)σ₁) satisfies H(0,θ)=1, H(1,θ)=e^{iθσ₃}, H(s,θ+2π)=H(s,θ). Apply the non-abelian gauge ω(x)=H((x₁ mod h)/h, 2πx₂/h)⁻¹. In the gauge Ω=g₁ω **every** link is within O(1/h) of the identity (numerically the maximal link rotation angle is 1.00·2π/h for h=4 and 1.07·2π/h for h=6).
3. In that gauge put V_ℓ=(U^Ω_ℓ)^{χ(depth)} with χ=max(0,1−depth/D), D≈h..2h, where depth is the lattice distance of the link from ∂B. Tangential boundary links have χ=1. Beyond depth D the field is trivial. Curvature in the collar is O(1/h²)=O(f) on a volume ≈ 8(2R)³·D.
4. Undo Ω (at all sites). Boundary links are restored exactly; the interior is flat.
Cost: C·R³D·f² ≈ C f^{3/2}R³, to be compared with 8f²R⁴ for the uniform field. So on this example (1) is **confirmed constructively**: with w~R, H≈f²R⁴ and the explicit filling has cost of the order H^{3/4}=f^{3/2}R³; and the uniform field is not a minimiser once f^{1/2}R exceeds a constant. Whether the true minimum is also of order f^{3/2}R³ (i.e. whether the exponent 3/4 is sharp on this family) I did not prove; the cooled numerics suggest it is.
The step that is impossible in U(1) is step 2. Within U(1) the flux 2π of each h×h cell cannot be unwound; the natural competitor is a layer of 2π-flux (Dirac monopole) world-lines just inside the boundary, one per cell of each flux-carrying face, each costing O(1) per unit length, i.e. ~R·(R/h)² ~ fR³ in total (my estimate, not proved). This still beats f²R⁴ for fR ≫ 1 but is larger than f^{3/2}R³ and is not scale invariant, so it does not give an H^{3/4}-type law. Numerically (S4) the uniform field is a strict local minimum inside U(1), and the best abelian filling I found has 0.86·E_unif where SU(2) reaches 0.53·E_unif.
For a constant *self-dual* field (F₁₂=F₃₄=f) the same construction works but the small-link gauge exists only on the three-dimensional boundary, not globally (the periodic cell carries c₂≠0); this is exactly the π₃ discussion above. I did not code that case.

Numerical confirmation is in "Scripts run" S3 below: the construction reproduces the boundary links to machine precision (max deviation 4–7·10⁻¹⁶); the raw construction falls below the uniform action at N=32 and N=40 for h=4 (ratios 0.887 and 0.779); and after cooling the action is 0.86, 0.67, 0.53, 0.44, 0.38 of the uniform value for h=4, N=8,…,24, with E/(f^{3/2}R³) between 20 and 25 for all eight (h,N) pairs.

**Comparison with internal reviews:** see the dedicated section.

---

### WC — interior curvature estimate (`ym/proofs/wilson-curvature.md`)

**Statement as I understand it.** Any compact matrix Lie group. ∃C,ε>0 (group, rep) such that for every dyadic R≥1, every site y and every configuration with E(B_{8R}(y))≤ε, inequality (1) holds. (8): for simply connected G, ∃K≥16,δ>0,C: 𝔡(B_{KL}(0))≤δ ⇒ M(0) ≤ C(L⁻²+Z_L).

**Statement-first attempt.** (1) is what the continuum ε-regularity proof gives if "Yang–Mills equation" is replaced by "almost minimality": ±τa variations give |⟨F,d_Ua⟩| ≤ C√𝔡·‖Da‖₂ (optimise τ; the quadratic remainder is controlled by Sobolev in d=4); lattice Bianchi gives d_UF=O(F²); then F(0)=⟨F,LG⟩ with G the covariant Green function ~|x|⁻², decomposed dyadically; each annulus contributes r⁻²(√𝔡+E). Plausible. Sanity checks: (a) uniform small field f with fR²≪1: 𝔡=0 (it is a minimiser), (1) reads f ≤ C′f + C″R²f², consistent; (b) thermal-type input 𝔡(B_r)≈a²r⁴ gives a per scale, i.e. a·log R.
*Is the logarithm genuine?* Yes. In the linearised (abelian, small-field) model, take a conserved current J_i=a(Mx)_i/|x|² (M antisymmetric), δF=J. Then 𝔡(B_r)≈⟨J,G_{B_r}J⟩≈a²r⁴ for every r, while F(0)=∫∇G·J ≈ a·M·∫dr/r ≈ a log R. So no inequality with the sum over scales replaced by a supremum (or an ℓ^p norm, p>1, over scales) can hold deterministically. The file's sentence "This can accumulate logarithmically" is accurate, and the sum is not a proof artefact. (For Gibbs-distributed fields the logarithm *is* an artefact of feeding in a worst-case drop at each scale; the file defers that to `wilson-moments.md`, which I did not read.)

**Step-by-step check.**
* T_i unitary, D_i^\*=T_i⁻¹−1, L=8−Σ(T_i+T_i⁻¹): correct.
* Varied plaquette e^{a_i}e^{T_ia_j}U_{ij}e^{−T_ja_i}e^{−a_j}: I recomputed it (uses U_iU_j(x+î)U_i(x+ĵ)⁻¹=U_{ij}U_j). First variation of s is exactly ⟨F_{ij},(d_Ua)_{ij}⟩ with F the projection of U_{ij} on the Lie algebra: correct, with no gauge condition.
* Remainder (2): write the varied trace as Tr(U e^Z), Z=(d_Ua)_{ij}+O(b_p²) by BCH; s(Ue^Z)−s(U)=s(e^Z)−ReTr((U−I)(e^Z−I))/d; first term ≤ C(|d_Ua|²+b_p⁴), second = linear term + O(|U−I|b_p²). Correct, including for large increments (s ≤ 2).
* Sobolev ‖a‖₄ ≤ C‖Da‖₂ on ℤ⁴ for finitely supported a: Kato ||a(x+î)|−|a(x)|| ≤ |D_ia(x)| because Ad is isometric; scalar inequality via ‖g‖_{4/3} ≤ C‖∇g‖₁ applied to |a|³. Correct.
* (3): with ‖Da‖₂=1, τ=√𝔡: remainder ≤ C(τ²+√ε τ²+τ⁴) ≤ C𝔡 because 𝔡 ≤ E ≤ ε ≤ 1 (needed for the τ⁴ term; implicit in the file). Correct. Variations must be supported on free links of Q; they are.
* (4): dδ+δd=L+𝓑 with 𝓑=Σ_{i≠j}ε_iι_j[T_i,T_j⁻¹]; commutators of shifts differ by Ad of one plaquette minus identity. Correct. Cube identity P_{ij}(T_jP_{ik})P_{jk}=(T_iP_{jk})P_{ik}(T_kP_{ij}): I verified it by writing both sides as W_{ijk}W_{kji}⁻¹ with W_{abc} the three-step path transports. Linearisation gives −d_UF=O(K²). Correct.
* (5): I re-derived it. ‖dδv‖²+‖δdv‖²=‖(L+𝓑)v‖²−2⟨d²δv,dv⟩; the cross term is ≤ C‖K‖₂‖a‖₄‖b‖₄ ≤ C√E‖Da‖‖Db‖; ‖δ²v‖,‖d²v‖,‖𝓑v‖ ≤ C√E‖v‖_∞; and ‖Da‖² ≤ ‖da‖²+‖δa‖²+C√E‖Da‖². Absorb. Correct; no derivative of curvature is used.
* (6): diamagnetic domination of the killed covariant walk series by the scalar one; scalar 4D lattice Green function O(|x|⁻²). Standard, correct.
* (7): Caccioppoli identity ⟨DG,D(ψ²G)⟩=|D(ψG)|²−(Δψ)²⟨TG′,G⟩ verified algebraically; product rule L(χG)=χLG−Σ∇χ·DG−GΔχ; hence ‖Lv_r‖₂ ≤ Cr⁻². Correct.
* Final assembly: ⟨F,Lv_r⟩=⟨F,d_U(δ_Uv_r)⟩+⟨d_UF,d_Uv_r⟩−⟨F,𝓑v_r⟩ ≤ Cr⁻²(√𝔡(B_{8r})+E(B_{8r})); remainder of the full cutoff gives CR⁻²√E(B_{8R}). Correct.
* (8): E(B_{10L}) ≤ η from WF (3) with K large, δ small; z maximising (L−|z|)²M(z); R≈√(λ/m) dyadic (R≥1 needs m ≤ √(2η) ≤ λ); M ≤ 4m on B_{8R}(z); (1) at z gives m ≤ C₁√η m/λ + C₂λm + C₃Z_L. Correct. Note R ≤ L/16, so the dyadic sum at z is inside Z_L.

**Errors / gaps.** None. Minor: the proof of (3) uses 𝔡 ≤ 1 without saying so; (6) is quoted rather than proved in detail.

---

### WB — plaquette tail with arbitrary exterior data (`ym/proofs/wilson-boundary.md`)

**Statement as I understand it.** Simply connected G. Constants β₀, C₀, C₁, C, c, t\* depend only on the representation. For every R, every tangential boundary data on B_R(0) (or every exterior configuration on a larger lattice), under the Wilson law at β≥β₀ on the free links: if C₀(log β)^{3/2}/√β ≤ t ≤ 2 and R ≥ C₁t^{−1/2}, then (1) Pr(r(U_p)>t) ≤ Ce^{−cβt²} for a positive plaquette based at 0; (2) if also t ≤ t\*, Pr(r(U_p)>t) ≥ ce^{−Cβt²}. The condition R ≥ C₁t^{−1/2} cannot be weakened to R ≥ o(t^{−1/2}).

**Statement-first attempt.** Deterministic core needed: every exact minimiser in B_R has |F(0)| ≤ C/R². That is WF (2)–(3) plus an ε-regularity estimate with a point-picking argument. Probabilistic core: β𝔡(Q) has an exponential tail above (#free links)·log β (ratio of e^{−β(E−E_min)} to the mass of a β⁻¹-ball around a minimiser). Summing √𝔡/r² over log R ≲ log β scales gives √(log β/β)·log β, i.e. the stated threshold. For (2): conditionally on the six plaquettes around one link being ≤ t (probability ≥ 1/2 by (1)), translate that link by a group element of chord 3t; cost ≤ 48βt². Sharpness: boundary data of a uniform field with fR²≈const should have a minimiser with central curvature ≈ f ≈ R⁻²; I expected the hard part to be showing that *every* near-minimiser has that central curvature, and did not find the calibration argument by myself before reading §4.
Limiting cases: β→∞ with R fixed (measure concentrates on minimisers; consistent with |F(0)| ≤ C/R²); non-simply-connected G (false: a pinned monopole, see below); t near 2 (vacuous or trivially true).

**Step-by-step check.**
* (3): P(β𝔡>D) ≤ e^{−D}/∫e^{−β(E−E_min)}; denominator ≥ (cβ^{−dim G})^{n}e^{−Cn}, n ≤ Cu⁴ free links. Correct for β≥2, uniformly in the conditioning, because the conditional law of the free links of Q depends on the rest only through the tangential boundary links of Q.
* §2: tests B_{KL} and B_{8u}(z), z∈B_L, u≤L dyadic: all inside B_{KL} (8u+L ≤ 9L ≤ KL) ⊂ B_R; number ≤ CL⁴(1+log L) ≤ poly(β) since L ≲ β^{1/4}; union bound absorbs log(#tests) into Cu⁴log β. (4): Z_L ≤ (1+log₂L)√(C log β/β)+(4/3)√(v/β). Correct. With v=cβt²: 𝔡(B_{KL}) ≤ C₅ log β/(βt²)+ct² ≤ δ; M(0) ≤ C₂(L⁻²+Z_L) < t. Correct; the order of choosing constants (A, then c, then C₀, β₀, C₁) is legitimate.
* §3 lower bound: left translation of one free link by an element of chord 3t preserves Haar measure, moves each of the six incident holonomies by exactly 3t in chord distance, raises E by ≤ 6·(4t)²/2=48t². Correct. Product versions for disjoint cubes by successive conditioning: correct.
* §4: the perimeter of [−R,R]² in each 12-plane consists of tangential boundary links of B_R (I checked: all its links lie in facets x₁=±R or x₂=±R), so its holonomy exp(naX) is fixed; Σθ_i ≥ η; Jensen on [0,π/2]; any θ_i ≥ π/2 costs ≥ 1 > n(1−cos a). Hence the uniform field is an absolute minimiser and every minimiser has all 12-angles equal to a. Correct. In fact the argument works for all η ≤ π, not only η<1/2. Concentration as β→∞ at fixed R and the contradiction with a collar o(t^{−1/2}): correct.

**Errors / gaps.** None.

---

### Non-simply-connected groups (question 6)

**My own attempt first.** For U(1) and SO(3) the simply connected proofs fail at the 2-cell gauge step (a Lipschitz loop need not be null-homotopic), and there is a genuine obstruction: a lattice Bianchi/flux law. For U(1): the sum of principal plaquette angles over the boundary of a 3-cube is 2π·(integer), and is zero if all six angles are < π/3 in modulus; so the flux through a closed surface is conserved under modifications away from it, and nonzero flux forces a plaquette of angle ≥ π/3 inside. I expected a static monopole line to give a nonflat ground state, but my direct attempt (minimise in boxes B_n with Coulomb boundary data and pass to the limit) ran into the problem that the defect might drift to the boundary as n→∞; I could not close this by a simple energy comparison.

**The project's argument** (`wilson-quotient-ground-audit.md`), which I then read as primary, avoids this neatly, and I verified the following chain independently:
1. *Flux law* for G=G̃/Γ: with shortest lifts on small faces, the product over the faces of a cube of transported short lifts is a central element within distance <6τ of 1, hence 1. For SO(3) with τ=π/3 (rotation angle) this is the statement that six unit quaternions each within angle π/6 of 1 cannot multiply to −1. Correct. Consequently the flux through a closed surface of small faces is unchanged by any finite modification away from it, and a nontrivial flux forces a face with rotation angle ≥ π/3, cost ≥ b_G=(2/3)(1−cos π/3)=1/3.
2. *Reduce to three dimensions*, where a point charge has **finite** total action (Coulomb field: Σ_k k²·k⁻⁴<∞). Let m be the infimum of the total 3D action over finite-action fields with nontrivial flux at infinity; b_G ≤ m<∞.
3. *Existence of a nonflat 3D ground state without concentration-compactness* (their "short independent alternative"): take V_n with action ≤ m+ε_n, translate so that a face of angle ≥ τ sits at the origin, pass to a pointwise limit V. Any finite modification of V_n stays in the charged class, so it changes the action by ≥ −ε_n; a fixed finite modification changes the action by a continuous function of finitely many links; in the limit the change is ≥ 0. And V keeps a face of angle ≥ τ at the origin. I checked each sentence; this is correct and is all that is needed.
4. *Lift to four dimensions*: repeat V in the fourth direction with identity links. Any finite 4D modification restricts on every slice to a finite 3D modification of V (spatial action cannot decrease) and makes the mixed plaquettes, which were zero, nonnegative. So the static field is an unrestricted nonflat ground state on Z⁴. Correct.
5. *Failure of WF (1) downstairs*: the static monopole has action O(R) in [−4R,4R]⁴ but every filling of a box containing the axis costs ≥ (number of slices)·b_G; contradiction with C·(O(R))^{3/4}. Correct.
6. *Pinning (A),(B),(C)*: with both caps prescribed, E(U)−E\* ≥ ½Σ_{mixed}r², and moving the central chord from a to t costs ≥ (a−t)²/(4R); hence Pr(r(U_p) ≤ t) → 0 as β→∞ at fixed R, so WB (1) is false for faithful quotient actions with arbitrary tangential data. I checked (A) and the Cauchy–Schwarz count in (B); the argument is sound.

Verdict on the claim: **correct.** The long "Attainment" paragraph (cluster decomposition giving an actual minimiser of m) was read but not verified in detail; steps 3–4 make it unnecessary for the ground-state claim.

**U(1).** Everything above applies verbatim with integer flux (cover ℝ, Γ=2πℤ; the audit's compact-cover hypothesis is not needed for steps 1–4): the Dirac monopole trial field has finite 3D action, m ≥ 1−cos(π/3)=1/2, and the recentred limit is a nonflat 3D ground state whose static extension is a nonflat ground state on Z⁴. So for U(1): nonflat unrestricted ground states exist; WF (1)–(3), DF and WB (1) fail; WC (1) (purely analytic, small energy) remains valid; (8) fails. For the uniform field in U(1), the non-abelian step of my filling is unavailable; a layer of monopole world-lines should cost ~fR³ rather than f^{3/2}R³ (estimate only), and the uniform field is a strict local minimum inside U(1) (numerics S4). A direct numerical illustration of the flux protection in U(1) and of its absence in SU(2) is in S7.
The project's statement in DF ("For a non-simply-connected group, a nontrivial discrete flux on a bounding two-cycle need not extend") and in WF's scope paragraph are consistent with this.

---

## Things the project claims that the proofs do not support

I found none within the four files and the three ledger rows (DF, WC, WF). Specific checks of possible over-claiming:
* The ledger row WF says "every Wilson field on the full four-dimensional lattice minimizing against arbitrary finite changes is flat … No fixed topological sector, no assertion about stochastic barriers or the physical vacuum." This is exactly what is proved. A reader must not upgrade it: the theorem is true *because* the lattice has no topological sectors for unrestricted fields, and its continuum analogue is false.
* `wilson-boundary.md` says bounds (1)–(2) "do not give a spectral bound or estimate the density after infinitely many changes of mesh". Correct and important: the constants are for unit mesh; under a change of mesh the natural plaquette scale is not β^{-1/2} with the same β.
* `wilson-curvature.md` claims no priority and says constants need not be uniform in rank. Correct.
* The words "analytically reviewed" in the headers of WF and WC refer to internal reviews by the same model family; they are not independent validation. My audit supplies one independent reading.

Things that are true but should be stated more plainly somewhere prominent:
1. All constants in DF and WF are ineffective (compactness of Lipschitz maps into G). Nothing quantitative can be extracted for a given β or a given group without redoing the extension step constructively.
2. WF (1) is far from the linear bound when w ≪ R, and the exponent 3/4 is not claimed optimal. On the uniform field with w~R an explicit filling of that order exists and the numerics suggest that nothing better is possible there.
3. The (log β)^{3/2} threshold in WB is an artefact of the worst-case drop per scale; the typical plaquette is ~β^{-1/2} without logarithms.

---

## Scripts run (commands + outputs)

All scripts are in `ym/external-review/fable/scripts/M3/`; logs in `scripts/M3/logs/`. Environment: system `python3` with numpy, single-threaded (`OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1`). SU(2) is represented by unit quaternions; s(U)=1−q₀. The library `su2lat.py` is mine; nothing was imported from the project.

### S1. Project script `ym/experiments/filling_geometry.py`

Command (from the repository root): `python3 ym/experiments/filling_geometry.py` (9.6 s).

```
PASS: padded-side regression; 300 (R,w,pitch) cases, 130992 shell normal pairs, 6095 direct seam enumerations; 24 distinct non-dyadic side lengths; max normalized multiplicity=3.1944 at (6, 5, 1, -6, -6); finite bound checked against 64.
Scope: exact lattice combinatorics for 2<=R<=10 and 1<=w<=R; does not verify connection fillings, Lipschitz pullback paths, continuum limits, or the theorem's analytic action estimates.
```

*What it checks* (I read the whole file): pure integer combinatorics of WF §2 last paragraph and §3 first two paragraphs. For 2≤R≤10, 1≤w≤R and all dyadic pitches: (i) the padded node list ⌊ihL/m⌋ starts at 0, ends at L, has steps in [0,h]; (ii) ⌈im/L⌉ is a right inverse with steps 1 or 2; (iii) nondegenerate coarse intervals tile the unit intervals exactly once; (iv) the exact expected number of padded coarse boundary squares containing a fixed annulus face, over the (w+1)² translates of two normal coordinates, is ≤ the "endpoint × list" bound and ≤ 64·(1/(w+1))(1/h+1/w) (observed maximum 3.19 in these units); a brute-force seam-aware enumeration agrees on a subset.
*What it does not check* (as its own scope line says): any statement about group-valued fields — the cell fillings of §1, the prism construction and pull-back of §2, inequality (4), the sums in (5), or the iteration. It is a regression test for off-by-one errors in the counting, nothing more. Its assertion threshold 64 is generous; the informative output is the number 3.19.

### S2. Library self-test and the calibration (sharpness) example of WB §4

Command: `cd ym/external-review/fable/scripts/M3 && OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 selftest_and_calibration.py` (47 s).

```
gauge invariance of the action: |dE| = 0.00e+00 (E = 2380.9698)
staple formula: exact dE = 1.8827604656, predicted = 1.8827604656
cooling energies: 2380.970 1862.175 1753.696 1726.057 1713.095 1705.184 1699.943 1693.002 1687.957 1685.155 1683.331
tangential boundary links untouched by cooling: OK
uniform field: E = 17.8654043498, expected N^2(N+1)^2(1-cos f) = 17.8654043498; non-12 part = 0.00e+00

calibration check: N=4 (R=2), eta=a*N^2=0.4500, a=0.02813, E_uniform=0.15819270
  seed 0: E_cooled = 0.15819270  (E - E_unif = -1.368e-13), central 12-chord = 0.028124 vs 2 sin(a/2) = 0.028124
  seed 1: E_cooled = 0.15819270  (E - E_unif = -1.601e-13), central 12-chord = 0.028124 vs 2 sin(a/2) = 0.028124
  seed 2: E_cooled = 0.15819270  (E - E_unif = -1.591e-13), central 12-chord = 0.028124 vs 2 sin(a/2) = 0.028124
  lowest cooled energy minus uniform energy: -1.601e-13  (calibration argument predicts >= 0)

calibration check: N=4 (R=2), eta=a*N^2=3.0000, a=0.18750, E_uniform=7.01067476
  seed 0: E_cooled = 7.01067476  (E - E_unif = -1.616e-13), central 12-chord = 0.187225 vs 2 sin(a/2) = 0.187225
  seed 1: E_cooled = 7.01067476  (E - E_unif = -1.483e-13), central 12-chord = 0.187225 vs 2 sin(a/2) = 0.187225
  seed 2: E_cooled = 7.01067476  (E - E_unif = -1.670e-13), central 12-chord = 0.187225 vs 2 sin(a/2) = 0.187225
  lowest cooled energy minus uniform energy: -1.670e-13  (calibration argument predicts >= 0)

calibration check: N=6 (R=3), eta=a*N^2=3.0000, a=0.08333, E_uniform=6.12145626
  seed 0: E_cooled = 6.12145626  (E - E_unif = -1.041e-12), central 12-chord = 0.083309 vs 2 sin(a/2) = 0.083309
  seed 1: E_cooled = 6.12145626  (E - E_unif = -1.050e-12), central 12-chord = 0.083309 vs 2 sin(a/2) = 0.083309
  lowest cooled energy minus uniform energy: -1.050e-12  (calibration argument predicts >= 0)
```

Reading: with the uniform abelian boundary data and total flux η ≤ π per plane, cooling from Haar-random interiors always lands on the uniform action to 10⁻¹² and on the central chord 2 sin(a/2), for η=0.45 (the regime of WB §4) and also η=3.0 (the argument works up to π). This is consistent with, and does not prove, the statement that the uniform field is the absolute minimiser there.

### S3. Explicit filling of the uniform abelian field for fR² ≫ 1 (question 1)

Commands (each from `scripts/M3/`, with the two thread variables set):
`python3 uniform_filling.py 4 N 200 nonoise` for N=8,12,20,24; `python3 uniform_filling.py 4 16 400`; `python3 uniform_filling.py 6 N 200 nonoise` for N=12,18,24; `python3 explicit_filling_large.py 4 32 6 8`; `python3 explicit_filling_large.py 4 40 6 8`. Logs: `logs/uniform_h4.log`, `logs/uniform_h6.log`, `logs/explicit_large_h4.log`; the N=16 run was read from the terminal (its lines are quoted below).

In every run: `gauge check: E(U^Omega) - E_uniform` is ≤ 10⁻¹⁰ in modulus, and `after undoing Omega, max |U' - U| on tangential boundary links` is 4.4·10⁻¹⁶ to 6.7·10⁻¹⁶, i.e. the constructed configuration has exactly the prescribed boundary links. Example of raw output (h=4, N=16):

```
h=4 N=16 (R=8) f=2pi/h^2=0.39270  f R^2=25.13
E_uniform = 5631.6967  (= N^2 (N+1)^2 (1-cos f) = 5631.6967)
gauge check: E(U^Omega) - E_uniform = +8.19e-12; max link chord in small gauge = 1.4142  (times h: 5.657); original gauge max link chord = 2.0000
  identity interior in original abelian gauge    : E = 16607.1577
  identity interior in abelian h-periodic gauge  : E = 8874.6659
  identity interior in small-link gauge          : E = 8426.5269
  collar depth D=  2: E_fill = 7977.1527   E_fill/E_unif = 1.4165   E_fill/(f^1.5 R^3) = 63.312   E_fill/(N/h)^3 = 124.643
  collar depth D=  4: E_fill = 6779.4237   E_fill/E_unif = 1.2038   E_fill/(f^1.5 R^3) = 53.806   E_fill/(N/h)^3 = 105.928
  collar depth D=  6: E_fill = 6416.8521   E_fill/E_unif = 1.1394   E_fill/(f^1.5 R^3) = 50.929   E_fill/(N/h)^3 = 100.263
  collar depth D=  8: E_fill = 6251.8103   E_fill/E_unif = 1.1101   E_fill/(f^1.5 R^3) = 49.619   E_fill/(N/h)^3 = 97.685
best D=8: after undoing Omega, max |U' - U| on tangential boundary links = 4.44e-16; E(U') = 6251.8103
central 01 plaquette action after filling = 1.318e-03 (uniform: 7.612e-02)
  cooled from explicit filling, sweep   400: E = 3001.0286  E/E_unif = 0.5329  E/(f^1.5 R^3) = 23.818  [298s]
```

Summary of all runs (E_unif = N²(N+1)²(1−cos f); "explicit" = my uncooled collar construction at its best tested depth D; "cooled" = the same configuration after checkerboard cooling of the free links, an upper bound for the true minimum):

| h (f=2π/h²) | N=2R | fR² | E_unif | explicit E_fill (D) | explicit / E_unif | cooled E (sweeps) | cooled / E_unif | cooled / (f^{3/2}R³) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 4 (0.3927) | 8 | 6.3 | 394.61 | 515.81 (4) | 1.307 | 339.84 (200) | 0.861 | 21.6 |
| 4 | 12 | 14.1 | 1852.47 | 2170.79 (6) | 1.172 | 1233.01 (200) | 0.666 | 23.2 |
| 4 | 16 | 25.1 | 5631.70 | 6251.81 (8) | 1.110 | 3001.03 (400) | 0.533 | 23.8 |
| 4 | 20 | 39.3 | 13427.65 | 14524.30 (6) | 1.082 | 5969.91 (200) | 0.445 | 24.3 |
| 4 | 24 | 56.5 | 27403.37 | 27824.33 (6) | 1.015 | 10413.53 (200) | 0.380 | 24.5 |
| 4 | 32 | 100.5 | 84884.67 | 75326.85 (6) | **0.887** | not run | — | — |
| 4 | 40 | 157.1 | 204733.61 | 159573.89 (6) | **0.779** | not run | — | — |
| 6 (0.1745) | 12 | 6.3 | 369.72 | 517.61 (6) | 1.400 | 317.27 (200) | 0.858 | 20.1 |
| 6 | 18 | 14.1 | 1776.95 | 2183.46 (9) | 1.229 | 1165.42 (200) | 0.656 | 21.9 |
| 6 | 24 | 25.1 | 5469.21 | 6309.52 (12) | 1.154 | 2868.06 (200) | 0.524 | 22.8 |

Raw lines for the two large boxes:

```
h=4 N=32 f=0.39270 fR^2=100.5  E_uniform=84884.674  frozen boundary-plaquette action=9977.262
  D=  6: E_fill=75326.845  E_fill/E_unif=0.8874  E_fill/(f^1.5 R^3)=74.731  (E_fill-E_bdry)/(N/h)^3=127.636  boundary-plaquette deviation=7.8e-16  central 01 action=0.0e+00  [7s]
  D=  8: E_fill=80686.177  E_fill/E_unif=0.9505  E_fill/(f^1.5 R^3)=80.048  (E_fill-E_bdry)/(N/h)^3=138.103  boundary-plaquette deviation=7.8e-16  central 01 action=0.0e+00  [6s]
h=4 N=40 f=0.39270 fR^2=157.1  E_uniform=204733.609  frozen boundary-plaquette action=19486.840
  D=  6: E_fill=159573.886  E_fill/E_unif=0.7794  E_fill/(f^1.5 R^3)=81.055  (E_fill-E_bdry)/(N/h)^3=140.087  boundary-plaquette deviation=8.9e-16  central 01 action=0.0e+00  [20s]
  D=  8: E_fill=175534.982  E_fill/E_unif=0.8574  E_fill/(f^1.5 R^3)=89.163  (E_fill-E_bdry)/(N/h)^3=156.048  boundary-plaquette deviation=8.9e-16  central 01 action=0.0e+00  [18s]
```

Reading.
1. The uncooled explicit construction, which is flat beyond depth D and has exactly the prescribed boundary links, **drops below the uniform field at N=32 and N=40** (ratios 0.887, 0.779) and its ratio to E_unif decreases monotonically in N, as a surface law against a volume law must. Its constant is poor (links in the small gauge are within ≈2π/h of the identity, which is not small for h=4; the quantity (E_fill−E_bdry)/(N/h)³ is still drifting upward, 109→128→140 at N=24,32,40, compatible with c₃−c₂/N and c₃≈190).
2. After cooling, the action is far below the uniform value already at fR²≈6, and **cooled/(f^{3/2}R³) is nearly constant, 20–25, across both N (a factor 3) and f (a factor 2.25)**, while E_unif/(f^{3/2}R³)=8f^{1/2}R(1+1/N)² grows from 25 to 64 over the h=4 series. At equal N/h the h=4 and h=6 values agree within 7% (21.6/20.1, 23.2/21.9, 23.8/22.8); a law ∝fR³ or ∝f²R³ would give a factor 1.5 between them. This is numerical support for (1) on this family, and it suggests (without proving) that min E ≍ f^{3/2}R³, i.e. that the exponent 3/4 cannot be lowered. Cooling yields upper bounds only; I have no lower bound, numerical or analytic, beyond the trivial frozen boundary action ≈ f²R³.
3. The uniform field is unstable in SU(2): `uniform+noise` runs relax to essentially the same action as the cooled filling (S4).
4. "Identity interior" fillings cost 1.5–3 times E_unif at these sizes; the periodic abelian gauge already removes half of the naive cost, the non-abelian gauge a little more; the gain comes from the collar.

### S4. Instability of the uniform field in SU(2); U(1) restriction of the same problem

SU(2), h=4, N=16, start = uniform field with every free link multiplied by a random element of {±1}·(rotation by ≈1/30) — this was a bug in my first noise generator (random centre flips), kept because it is still a legitimate start: from the terminal output of `python3 uniform_filling.py 4 16 400` (before the fix):

```
  cooled from uniform+noise,       sweep     1: E = 129362.1414  E/E_unif = 22.9704  [1s]
  cooled from uniform+noise,       sweep    50: E = 3158.2627  E/E_unif = 0.5608  [31s]
  cooled from uniform+noise,       sweep   400: E = 3048.1063  E/E_unif = 0.5412  [257s]
```

The corrected small-noise start (rotations by ≈1/30 only) for h=4, N=12, command `python3 uniform_filling.py 4 12 300`, log `logs/uniform_h4_N12_noise.log`:

```
  cooled from explicit filling, sweep   300: E = 1232.7382  E/E_unif = 0.6655  E/(f^1.5 R^3) = 23.191  [44s]
  cooled from uniform+noise,       sweep     1: E = 1860.5647  E/E_unif = 1.0044  [0s]
  cooled from uniform+noise,       sweep     5: E = 1852.4126  E/E_unif = 1.0000  [1s]
  cooled from uniform+noise,       sweep    10: E = 1843.0165  E/E_unif = 0.9949  [2s]
  cooled from uniform+noise,       sweep    20: E = 1342.7567  E/E_unif = 0.7248  [3s]
  cooled from uniform+noise,       sweep    50: E = 1241.0158  E/E_unif = 0.6699  [9s]
  cooled from uniform+noise,       sweep   100: E = 1233.0491  E/E_unif = 0.6656  [19s]
  cooled from uniform+noise,       sweep   200: E = 1228.2046  E/E_unif = 0.6630  [37s]
  cooled from uniform+noise,       sweep   300: E = 1226.4507  E/E_unif = 0.6621  [53s]
```

Reading: at fR²=14 a small non-abelian perturbation of the uniform field first relaxes towards it (sweep 5: within 0.06 of E_unif = 1852.4677, already slightly below), then an unstable mode grows (the lattice form of the Nielsen–Olesen instability of a constant abelian field) and the configuration ends at 0.662·E_unif, marginally below the cooled explicit filling (0.6655). Two unrelated starts thus reach the same action within 0.5%.

U(1) (abelian links only; cooling preserves the abelian subgroup exactly and the script asserts it), command `python3 abelian_contrast.py 4 16 300`, log `logs/abelian_h4_N16.log`:

```
U(1) cooling, h=4 N=16 f=0.39270 flux per 01-plane f N^2 = 16.00 * 2pi, E_uniform = 5631.6967
  A uniform+abelian noise  : sweep  300  E = 5631.6967  E/E_unif = 1.0000
  B start energy = 8874.6659
  B identity, periodic gauge: sweep  300  E = 4857.1095  E/E_unif = 0.8625
  C random abelian seed 0  : sweep  300  E = 6760.2855  E/E_unif = 1.2004
  C random abelian seed 1  : sweep  300  E = 6852.5166  E/E_unif = 1.2168
summary (U(1) upper bounds):
  A uniform+noise              E = 5631.6967   E/E_unif = 1.0000
  B identity/periodic gauge    E = 4857.1095   E/E_unif = 0.8625
  C random seed 0              E = 6760.2855   E/E_unif = 1.2004
  C random seed 1              E = 6852.5166   E/E_unif = 1.2168
```

Reading: inside U(1) the uniform field is a strict local minimum (abelian noise relaxes back to it), yet it is not the U(1) minimiser either once the flux per plane is a large multiple of 2π: a layer of 2π-flux defects near the boundary gives 0.86·E_unif. The best U(1) value found (0.86) is well above the SU(2) value (0.53) for the same boundary data. This is in line with my estimate that U(1) fillings cost ~fR³ and SU(2) fillings ~f^{3/2}R³, but one size and one f do not establish the two exponents.

### S5. Rough boundary data and the interior (illustration of WF (2),(3) and of the R⁻² law)

Command: `python3 rough_boundary_profile.py N 400 0` for N=6,8,10,12; log `logs/rough_boundary.log`. All tangential boundary links are i.i.d. Haar; "depth ≥ k" restricts to plaquettes all of whose sites are at lattice distance ≥ k from the boundary.

```
N=8 seed=0 start=random: E_start=31321.37 E_cooled=14661.1217 after 400 sweeps
    depth>=0: action = 14661.121703   max plaquette chord = 1.99852
    depth>=1: action =   206.745238   max plaquette chord = 0.72533
    depth>=2: action =     2.366430   max plaquette chord = 0.12978
    depth>=3: action =     0.038785   max plaquette chord = 0.04214
N=12 seed=0 start=random: E_start=146047.03 E_cooled=49956.7529 after 400 sweeps
    depth>=0: action = 49956.752878   max plaquette chord = 1.99958
    depth>=1: action =   878.744980   max plaquette chord = 0.84607
    depth>=2: action =    18.691456   max plaquette chord = 0.16344
    depth>=3: action =     1.181695   max plaquette chord = 0.04324
    depth>=4: action =     0.112120   max plaquette chord = 0.02115
    depth>=5: action =     0.006201   max plaquette chord = 0.01370
N=12 seed=0 start=identity: E_start=73382.71 E_cooled=49952.9444 after 400 sweeps
    depth>=0: action = 49952.944352   max plaquette chord = 1.99958
    depth>=1: action =   875.888188   max plaquette chord = 0.83226
    depth>=2: action =    18.859517   max plaquette chord = 0.16618
    depth>=3: action =     1.282414   max plaquette chord = 0.05152
    depth>=4: action =     0.150598   max plaquette chord = 0.02724
    depth>=5: action =     0.010143   max plaquette chord = 0.01820
```

(N=6 and N=10 are in the log and behave the same way.) Reading: with the roughest possible boundary (boundary action ≈5·10⁴ at N=12) the cooled field has action O(1) in the concentric box of half the side (1.2 at N=12, depth ≥ 3; 2.4 at N=8, depth ≥ 2) and the maximal chord at depth k is 0.84, 0.16, 0.043–0.052, 0.021–0.027, 0.014–0.018 for k=1..5, i.e. k²·chord ≈ 0.84, 0.65, 0.42, 0.38, 0.40 — compatible with the predicted |F| ≤ C/dist² for minimisers with arbitrary boundary data (WF (2),(3) + WC (8)). Cooled configurations are only local minima, so this is an illustration, not a test of the theorem.

### S6. Algebraic identities of `wilson-curvature.md` on random SU(2) links

Command: `python3 wc_identities.py` (a few seconds).

```
(a) first variation: <F,d_U a> = 63.30507417, central difference = 63.30507415, |diff| = 2.25e-08
(b) remainder bound (2): sup of remainder/(|d_U a|^2 + |U-I| b_p^2 + b_p^4) over samples = 0.4998
(c) cube identity P_ij (T_j P_ik) P_jk = (T_i P_jk) P_ik (T_k P_ij): max deviation = 1.78e-15
(d) Caccioppoli edge identity: max deviation = 1.22e-14
ALL IDENTITY CHECKS PASSED
```

Reading: the first-variation formula (with the paper's left-multiplication convention and F = Lie-algebra projection of the plaquette), the exact cube identity and the edge identity used for the Caccioppoli estimate hold to rounding error for links far from the identity; the remainder ratio in (2) stayed ≤ 0.5 over increments from 10⁻³ to 10 and plaquettes from near-identity to generic (so C=1 suffices for SU(2) on these samples).

### S7. Flux protection: U(1) versus SU(2) with static monopole boundary data (question 6)

Commands: `python3 monopole_contrast.py 8 300`, `python3 monopole_contrast.py 12 300`; logs `logs/monopole_N8.log`, `logs/monopole_N12.log`. Boundary data: static Dirac monopole of flux 2π in {exp(iθσ₃)}, pole at the centre of a spatial cube, identity links in the fourth direction; all tangential boundary links of the 4D box fixed (including both end caps). (The intermediate SU(2) lines at 50 and 200 sweeps are omitted below; they are in the logs.)

```
static monopole, box N=8: flux-law lower bound for any U(1) filling = (N+1)/2 = 4.5
  trial field (Coulomb)        : E = 39.7675 (spatial 39.7675, mixed 0.0000); min over slices of max plaquette angle = 1.0472 (pi/3 = 1.0472)
  U(1) cooled, 300 sweeps     : E = 39.5826 (spatial 39.5744, mixed 0.0082); min over slices of max plaquette angle = 1.0472 (pi/3 = 1.0472)
  U(1) cooled from random start: E = 50.0976 (spatial 42.8684, mixed 7.2292); min over slices of max plaquette angle = 1.0472 (pi/3 = 1.0472)
  SU(2) cooled,  300 sweeps    : E = 23.8739 (spatial 18.8014, mixed 5.0725); min over slices of max plaquette angle = 0.0953 (pi/3 = 1.0472)
  SU(2) cooled from Haar start : E = 23.8739 (spatial 18.8014, mixed 5.0725); min over slices of max plaquette angle = 0.0953 (pi/3 = 1.0472)
static monopole, box N=12: flux-law lower bound for any U(1) filling = (N+1)/2 = 6.5
  trial field (Coulomb)        : E = 58.7167 (spatial 58.7167, mixed 0.0000); min over slices of max plaquette angle = 1.0472 (pi/3 = 1.0472)
  U(1) cooled, 300 sweeps     : E = 58.4189 (spatial 58.4105, mixed 0.0084); min over slices of max plaquette angle = 1.0472 (pi/3 = 1.0472)
  U(1) cooled from random start: E = 114.5858 (spatial 69.7923, mixed 44.7935); min over slices of max plaquette angle = 1.0472 (pi/3 = 1.0472)
  SU(2) cooled,  300 sweeps    : E = 26.8889 (spatial 20.2803, mixed 6.6086); min over slices of max plaquette angle = 0.0404 (pi/3 = 1.0472)
  SU(2) cooled from Haar start : E = 26.8891 (spatial 20.2769, mixed 6.6122); min over slices of max plaquette angle = 0.0404 (pi/3 = 1.0472)
```

Reading: in U(1) every slice of every cooled configuration keeps a plaquette of angle ≥ π/3 (as the flux law demands) and the action grows linearly with the length of the box (39.6 → 58.4 for 9 → 13 slices, ≈4.5 per slice). In SU(2), with identical boundary links, the defect disappears from the interior slices (largest interior plaquette angle 0.04–0.10) and the action hardly grows with the box (23.9 → 26.9; what remains sits at the two caps, where the monopole is prescribed). Two different SU(2) starts agree to 2·10⁻⁴. This is the mechanism behind "nonflat ground states exist exactly when π₁(G)≠0".

---

## Comparison with internal reviews (read only after the assessments above had been drafted; see the disclosure at the top)

Extent of reading: `plaquette-healing.md` (review), `plaquette-audit.md`, `wilson-filling-audit.md`, `wilson-ground-independent.md`, `wilson-curvature-audit.md` in full; `wilson-curvature-independent.md` §§1–4 in full and §5 skimmed; `wilson-curvature-strength-audit.md` §§1–2 and the verdict only; `wilson-boundary-audit.md` §§1–3 and the opening of §4 only. `wilson-quotient-ground-audit.md` in full (see question 6).

**Overall.** The internal reviews reach the same verdicts as I do on every result, by arguments that largely coincide with my own re-derivations. They caught everything I caught. I found no error they missed. In several places they go further than I did (sharpness examples). They did not do three things that I did: (i) the explicit, numerically verified filling of the uniform abelian field at cost ~f^{3/2}R³; (ii) a statement of exactly what fails in the continuum (framing / Chern–Simons boundary term) and of the constant self-dual case; (iii) the U(1) case of the ground-state question. Because the internal reviewers are the same model family as the authors, their agreement is correlated evidence; the independent content of the present audit is my statement-first analysis, the line-by-line re-derivations recorded above, and the numerics.

| Internal review | Agrees with me on | Caught something I had not | Missed something I found |
| --- | --- | --- | --- |
| `plaquette-healing.md` (independent proof of DF) | Whole structure: tree gauge, skeleton-wise frame extension with π₁, π₂, radial cutoff of logarithms, arbitrary vertex frames inside, no π₃; order of constants; pinches. | (a) **Thin-torus counterexample**: with one period ≈t^{-1/4} the support claim is false even for SU(2), so the "≥3 intervals of length ≥R" hypothesis is necessary. (b) **Sharpness of the radius t^{-1/2}**: a seam of links equal to g creates a vortex sheet whose encircling rectangles have protected holonomy g; a repair with all plaquettes ≤t and support radius D forces |g| ≤ Ct(D+1)². I checked both arguments after reading them: correct. (c) A necessary-and-sufficient cohomological condition [z_B]∈im(H²(Y;Γ)→H²(B;Γ)) for central quotients; I had only necessity (the flux obstruction). I did not verify their sufficiency proof. (d) "Boundary wording matters": freezing links that merely *touch* the interface would falsify the lemma. | Nothing. |
| `plaquette-audit.md` | §3 (geometry): pinch argument by connectedness of the incident-box graph; three stages only; collar estimate. | Two literal errors in an earlier version of the support paragraph (two inequivalent selection rules); the ledger says the proof "now fixes one enlargement rule", and the text I audited is consistent. | §§1–2 concern tails for the external construction and are outside this track; not assessed. |
| `wilson-filling-audit.md` | (1)–(5), padding identities, counting, both iterations, flatness; "no π₃"; centre-sheet and instanton tests. | An SU(N≥5) centre sheet where the single-plaquette action has a *local* minimum at the centre element, defeated by spreading the jump (cost O(1/h) per plane plus O(Mh) transverse). I had done only the SU(2) version by scaling. Their bounded-multiplicity remark for the pull-back (no injective rounding needed). Finite enumeration of the rounded cap maps for m ≤ 16. | No quantitative test on a constant field; no discussion of why the continuum analogue fails beyond "no path through admissible fields is asserted". |
| `wilson-ground-independent.md` | The conclusion, and — interestingly — the route I sketched in my statement-first attempt (stopping-time mesh on the boundary, count (N/l)³ against El/N, break at l/N=E^{-1/4}). | A complete second proof of the averaged bound via a lattice Uhlenbeck gauge with L⁴ norms and a variable-thickness collar; the quotient counterexample (its §7). | I did **not** verify this second proof (in particular the continuation argument of its §2 and the seam bookkeeping of §4). It is methodologically independent support for (1), from a correlated source. |
| `wilson-curvature-audit.md` | Every step of (1) and (8). | (a) In (8), K must be taken ≥ 20 for the substitution into WF (3) with radii 10L and KL/2; the "K ≥ 16" of the statement is only existential. I had written "K large" without noticing the specific trap. (b) A rigorous SU(2) example, A(x)=t x₁ log(N/ρ(x)), showing that the sum over scales cannot be replaced by a supremum; it uses the same calibration argument as WB §4 to bound the drops. My version of this point was a linearised heuristic (conserved current a(Mx)/|x|²). | Nothing. |
| `wilson-curvature-independent.md` | (1) by a variant using the full graded operator d+d\*. | A strengthening (the energy sum can be dropped at small energy; their (17)–(18)). Not verified by me. | — |
| `wilson-curvature-strength-audit.md` | Verdict only. | Proposes a thermal argument without logarithms (outside this track). | — |
| `wilson-boundary-audit.md` | (3), the union bound, (1), (2), products, sharpness. | A stronger reverse bound Pr(r>t) ≥ 1/(1+e^{27βt²}) for all β, using two translations e^{±3tX} and no input from (1). I read it and find it plausible; not checked in detail. The remark that the upper bound fails with interior pins. | Did not note that the calibration argument holds up to total flux π. Trivial. |
| `wilson-quotient-ground-audit.md` | — (treated as primary; see question 6). | The 3D-finite-action reduction and the recentring argument, which resolved the difficulty I could not resolve myself. | States the result for finite central quotients of compact covers; the U(1) case follows by the same argument and is not mentioned there. |

One ledger sentence I could not confirm at its full strength: WC row, "failure of every fixed ℓᵖ replacement for p > 1" (over scales). I verified only the p=∞ case (their example in `wilson-curvature-audit.md` §5, which I read and believe, plus my linearised heuristic). I did not read the ℓᵖ example.

---

## Coverage limits

* **Checked line by line:** `wilson-curvature.md` (all of §§1–4), `wilson-boundary.md` (all), `wilson-filling.md` §§1–3 (with the reconstruction of the pull-back argument recorded above), `plaquette-healing.md` §§1–3.
* **Checked in outline only:** `plaquette-healing.md` §4 (measurable selection, absolute continuity, locality of the rule) — not needed for the deterministic statements; the exact rounding/tie conventions in the radial projections of DF §3 and WF §2 (I verified that some consistent convention exists and that the estimates do not depend on it, not the specific one written); the Fourier-analytic proof of the 4D lattice Green function bound (6) (a textbook fact).
* **Taken as standard without proof:** π₂(G)=0 for compact Lie groups; existence of a uniform Lipschitz bound for null-homotopies of a compact family of Lipschitz maps into G (the argument given in the file is the standard one and I agree with it); surjectivity of exp on compact connected groups.
* **Not examined:** `wilson-moments.md` (the log-free moment bound WM cited in the first line of `wilson-boundary.md`), `coarse-flags.md`, `warm-capacity.md`, `wilson-strip-moments.md`, the tail results in `plaquette-audit.md` §§1–2, the second proof in `wilson-ground-independent.md` §§2–5, the strengthening in `wilson-curvature-independent.md` §5, and §§4–7 of `wilson-boundary-audit.md`. The use that later parts of the project make of DF ("comparison of actual positive densities in a signed expansion") is outside this track; DF by itself gives no probability estimate, as its first paragraph says.
* **Numerics:** SU(2) only; boxes up to 25⁴ sites with cooling and up to 41⁴ without; cooling gives upper bounds on minima, never lower bounds. Nothing was run for SU(3) or for SO(3) in its faithful (adjoint) action; the monopole contrast was done for U(1)⊂SU(2), which exhibits the same mechanism. No test of the healing lemma itself was coded. The constant self-dual field was treated analytically only.
* **Constants:** no constant in DF/WF/WC/WB was estimated; A, c, t\* in DF and C in WF (1) are ineffective as written.
* **Novelty:** not investigated (separate tracks). From memory, unverified: the closest prior work I know is Lüscher (1982) and Phillips–Stone (1986) on bundles from small-plaquette lattice fields; Uhlenbeck (1982), Tao–Tian and Meyer–Rivière on small-energy gauges and ε-regularity; Petrache–Rivière on Yang–Mills Plateau/extension problems with topological singularities; Bałaban's lattice regularity papers; DeGrand–Toussaint (U(1) monopoles) and Halliday–Schwimmer / de Forcrand–Jahn (SO(3) ℤ₂ monopoles) for the flux laws; the Nielsen–Olesen instability and 't Hooft's constant-field solutions on tori for the uniform field; and the lattice folklore that Wilson-action instantons shrink and disappear. I do not know a prior statement of "all unrestricted Wilson ground states on ℤ⁴ are flat for simply connected G", nor of the H^{3/4} filling inequality.

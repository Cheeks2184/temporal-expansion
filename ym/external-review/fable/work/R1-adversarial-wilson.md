# R1 — second, adversarial referee for the unconditional Wilson lattice chain: independent audit

Reviewed commit `c9669cc763c3d613305dfeec9759d7e3b05e153e` (the four proof files are byte-identical at the
worktree HEAD `56e1527`; `git diff --stat c9669cc HEAD -- <the four files>` is empty).

| File | sha256 (first 16) | Read |
| --- | --- | --- |
| `ym/proofs/plaquette-healing.md` | `a5d45380a6858950` | fully |
| `ym/proofs/wilson-filling.md` | `59017b98d7a688d1` | fully |
| `ym/proofs/wilson-curvature.md` | `38f910291c844d21` | fully |
| `ym/proofs/wilson-moments.md` | `be92e55316ad9427` | fully |
| `ym/LEDGER.md` | — | rows DF, WF, WC, WM only |
| `ym/external-review/fable/work/M3-wilson-geometry.md`, `M4-wilson-probability.md` | — | fully, **after** sections 1–7 and 9 below were written |
| `ym/reviews/wilson-moments-audit.md` | — | fully, last |
| seven other reviews under `ym/reviews/` | — | disposition paragraph and headings only, last (section 10.5) |

Not read: `wilson-boundary.md` (cited by the moments file for the necessity of `n^-2`), the project's
`experiments/*.py` (I wrote my own checks). Time spent: one continuous session of about one hour of wall-clock
time on this host on 17 December 2026 (first script written 10:40 CST, report closed about 11:25 CST by file
timestamps; the reading and analysis of the four proofs before the first script is not timestamped), of which
about 35 minutes overlapped with background numerics on a shared machine.

Stance. I was asked to assume the chain contains an error and to hunt for it line by line. I did that. **I did
not find an error in any of the four files.** Every numbered display and every "indeed / hence / by compactness"
was either re-derived (ledger below) or is marked UNVERIFIED with the reason. What I did find is (i) a list of
hidden assumptions and unquantified thresholds, (ii) that the constants are not merely unspecified but
ineffective and, where traceable, astronomically large, so the boxed theorem has no numerical content at any
accessible `beta` or `n`, (iii) one ledger claim ("both scales are necessary") whose `n^-2` half is not
proved inside the audited chain, and (iv) a provenance gap: none of the project's internal adversarial audits
examined the committed bytes of the three Wilson proofs, and healing §4 was extended after its audit
(section 10.5). Protocol note: the four files are short and I loaded each in full, so my
"statement-first" notes were written with the proofs already seen; the plausibility tests in them are
nevertheless my own and were not taken from the files.

Notation: `r(U) = |1-U|_HS / sqrt d`, `s = r^2/2 = 1 - Re Tr U / d`, `E(Q)` = sum of `s` over plaquettes of the
closed box `Q`, `d(Q)` = maximal decrease of `E(Q)` with all links in the boundary of `Q` fixed (written
`\mathfrak d` in the files), `B_R` = max-norm cube of radius `R`, `g = dim G`.

## 1. Summary table

| Ledger ID / result | Precise statement | Verdict | Dep. class | Substance | Confidence | Remaining concerns |
| --- | --- | --- | --- | --- | --- | --- |
| DF — `plaquette-healing.md` §§1–3 | `G` compact connected simply connected. Product grid of boxes with sides in `[R,2R]`, `R = ceil(A/sqrt t)`, `t < t_*`. Any union of boxes; all unit links on its interface with the other boxes prescribed, interface plaquettes `<= ct`. Then the union can be refilled, interface links unchanged, all plaquette chords `<= t/2`. `c, A, t_*` depend only on `(G, rep)`. | NO ERROR FOUND (§§1–3 every step reproduced; §4 measurable/local variants checked in outline only) | A | Real construction; an expert would call it a careful but unsurprising quantitative-topology argument | high for §§1–3, medium for §4 | Constants ineffective (compactness). §4 is not used by the other three files |
| WF — `wilson-filling.md` (1) | For integers `1 <= w <= R` there is a cube `Q` of side `2R+w`, `B_R ⊂ Q ⊂ B_{R+w}`, and a filling of `Q` with the original boundary links and `E_new(Q) <= C min{H, H^{3/4}}`, `H = (R/w)^2 A`, `A` = annular action. | NO ERROR FOUND (all steps reproduced; combinatorics machine-checked) | A | Real estimate; the `3/4` power and the multiscale skeleton price look new to me | high | Proof is a dense sketch: thresholds "large `h`", "large `m`" are not quantified (each has a correct trivial fallback) |
| WF (2), (3), flat ground states | `E_R <= C(1 + d(B_{2R}))`; `E_r <= C (r/R)^sigma (1 + d(B_{2R})) + C d(B_{2R})`; a configuration on `Z^4` that no finite modification improves is flat | CORRECT given (1) (short iterations; fully reproduced) | A | Real; (2) encodes the non-abelian instability of large abelian flux, which my numerics reproduce | high | `sigma = log(1+1/C)/log 4` is tiny for any realistic `C` |
| WC — `wilson-curvature.md` (1) | If `E(B_{8R}(y)) <= eps` then `M(y) <= C R^-2 sqrt(E(B_{8R})) + C sum_{r<=R dyadic} r^-2 (E(B_{8r}) + sqrt(d(B_{8r})))` | CORRECT (every step reproduced; identities machine-checked) | A | Lattice epsilon-regularity; a competent adaptation of continuum small-energy arguments, a real estimate | high | none of substance |
| WC (4), (6), (7), (8) | commutator/Bianchi identities and bounds; diamagnetic Green bound; cutoff estimates (valid for **every** configuration); deterministic bound `M(0) <= C(L^-2 + Z_L)` when `d(B_{KL}) <= delta` | CORRECT | A | routine to real | high | (8) is not used by the moments theorem |
| WM — `wilson-moments.md` (1) | Wilson Gibbs measure on the free links of `B_n`, arbitrary fixed boundary links, `beta >= 2`, `p >= 2`: `‖M(0)‖_p <= C_G (n^-2 + sqrt(p/beta))`, `C_G` depending only on `(G, rep)` | CORRECT given WF (1) (every step reproduced; (2) recounted by machine and checked against equipartition) | A | Real estimate, genuinely sub-Gaussian in `p`; but see concerns | high for correctness | `C_G >= 2K^2` with `K` astronomically large: the bound is trivial (`> 2`) unless `n` and `beta` are far beyond any simulation. Asymptotic statement only |
| WM (7), (8) | sub-Gaussian tail for `t >= C_1 n^-2`; lower bound `Pr(r(U_P) > t) >= c e^{-C beta t^2}` | CORRECT | A | routine corollaries | high | — |
| Ledger WM "both scales are necessary" | lower bounds matching both terms | `sqrt(p/beta)`: CORRECT (moments (8)). `n^-2`: NOT EXAMINED by me (proof lives in `wilson-boundary.md` §4, audited by M3 and M4 as CORRECT for defining SU(2)); numerically supported here for `n = 2..6` by two boundary families | A | — | medium | see sections 7, 8.6 and 10.2 |

## 2. Plaquette healing (`plaquette-healing.md`)

### Statement as I understand it
Quantifiers: first `(G, rep)`; then constants `c in (0,1)`, `A >= 1`, `t_* > 0`; then any `t < t_*`, any periodic
lattice whose periods are each cut into at least three intervals of integer width in `[R, 2R]`, any union of the
resulting closed boxes, any interface link data with interface plaquette chords `<= ct`. Conclusion: an
assignment of all other links of the union with every plaquette of the union of chord `<= t/2`. No bound on the
number or arrangement of boxes; pinches allowed.

### Statement-first notes (plausibility and attempted counterexamples)
* Scale check: a box of side `R ~ A/sqrt t` with plaquette chord `t/2` carries total holonomy up to
  `R^2 t/2 ~ A^2/2` across a coarse 2-face, i.e. more than the diameter 2 of `G` once `A` is large. So an
  arbitrary holonomy around the perimeter of one coarse 2-face can be absorbed. This is why `A` must be large
  and why the statement is not absurd for arbitrary interface data.
* Topological charge: interface data on the boundary `S^3` of one box that is a pure gauge `g_x^-1 g_y` with
  `g` of degree one fills *flat* on the lattice (put `g = 1` at interior vertices). A lattice field does not
  see `pi_3(G)`. No obstruction.
* `U(1)` or `SO(3)`: a coarse 3-cell whose six faces carry a net flux `2 pi k` (monopole) cannot be filled
  with small plaquettes; for `SO(3)` the same with a `Z_2` flux. So simple connectivity is necessary and I
  expected to find it used when a gauge is extended over 2-faces. It is (H7 with `j = 2`).
* Rings: if the union is a solid ring, the interface holonomy around the ring is arbitrary and is realised
  by a flat connection in the ring. No obstruction. If instead a coarse 2-face of the union has all four
  edges on the interface, its perimeter holonomy is arbitrary; absorbed as in the first bullet.

### Step ledger

| # | Location | Claim | Status | Derivation / reason |
| --- | --- | --- | --- | --- |
| H1 | §1 par. 1 | `r` obeys the triangle inequality for products, invariant under inversion and conjugation | VERIFIED | `1-UV = (1-U) + U(1-V)` and unitary invariance of the HS norm |
| H2 | §1 "In particular" | selecting every box containing a plaquette `> ct` plus all 80 neighbours: components replace independently; no interface plaquette exceeds `ct`; every large face is interior to exactly one component; retained components keep exactly their flags at threshold `t`; altered edges within `CR` of the defect set; `<= C R^4 b` sites | VERIFIED | An interface plaquette lies in an unselected box, which by the rule has no plaquette `> ct`. Distinct components are disjoint as closed sets, so each interface is with unselected boxes only. A defect box has all neighbours selected, so the defect is interior. After replacing a subset: replaced interiors `<= t/2 < t`, everything else unchanged. Distances: a selected box is a neighbour of a defect box, diameter `<= 8R` each |
| H3 | §1 last sentences | too-small torus: replace everything by identity; thin periods excluded | VERIFIED (trivial) / scope caveat noted | immediate from the definitions; the exclusion of thin periods is a stated restriction of scope, not a gap |
| H4 | §2 par. 2 | axial gauge on one coarse `j`-face, `j <= 3`: every link within `6/R` | VERIFIED | Gauge = transport from the lowest corner along `x_1`, then `x_2`, then `x_3`. A direction-2 link at `(x_1,x_2,x_3)` becomes the holonomy of a ladder of `x_3` plaquettes; a direction-1 link a ladder of `x_2 + x_3 <= 4R` plaquettes; direction 3 is identity. With chord `<= R^-2` and H1: `<= 4/R`. The stated `2jR` count and `6/R` are valid upper bounds. All plaquettes used lie in that interface face |
| H5 | §2 par. 3 | relative gauge `h = g b^-1` on the boundary of the next face varies by `<= (C_old + 6)/R` per unit edge | VERIFIED | `h_x V h_y^-1 = W` with `V = b_x U b_y^-1`, `W = g_x U g_y^-1`; then `h_x h_y^-1 = W (h_y V^-1 h_y^-1)`, so `r <= r(W) + r(V)` |
| H6 | §2 par. 3 | vertex data extend to a Lipschitz map of the rescaled cell boundary, constant depending on `C_old, G` | VERIFIED | Side lengths in `[R,2R]` so the rescaled Lipschitz constant is `<= 2(C_old+6)`; affine interpolation on a fixed triangulation of unit cells and nearest-point projection in a tubular neighbourhood of `G ⊂ U(d)` is legitimate once `(C_old+6)/R` is below the tube radius, i.e. `R >= R_0(G)`, which `t_*` enforces. Chord-arc comparison of the cube boundary is elementary. `j = 1`: two endpoints, joined by a path of length `<= diam G` |
| H7 | §2 par. 4 | uniform Lipschitz filling of `Lambda`-Lipschitz maps `∂I^j -> G`, `j = 1,2,3`, by compactness | VERIFIED (item a of the brief) | The compactness is Arzelà–Ascoli on maps of a **fixed** unit cube boundary with a fixed Lipschitz bound; its dimension does not grow with `R` or with the union. Each map is null-homotopic (`pi_0 = pi_1 = pi_2 = 0`), hence has a Lipschitz filling `F_0`; for `∣f - f_0∣_∞ < eps` use `F_0` on the cube shrunk by `1-tau` and geodesic interpolation between `f_0` and `f` in the collar, with Lipschitz constant `<= C(Lambda) + eps/tau`. Finite subcover. No continuum limit is taken: the lattice data are interpolated, extended, and sampled back at the lattice vertices, which preserves the vertex values on the cell boundary |
| H8 | §2 par. 4 | `pi_2(G) = 0` | VERIFIED as established mathematics (not re-proved) | Standard theorem for Lie groups; the fibration sketch given is the usual one |
| H9 | §2 par. 5 | after sampling, every interface link is `<= C_1/R` in the gauge `g = h b`; three stages; uniform in the union | VERIFIED (item b of the brief) | The interface is a closed subcomplex of a product cubical complex (no hanging nodes because the partition is a product of interval partitions). The extension is cell by cell relative to the cell boundary, so the constant after stage `j` depends only on the constant after stage `j-1`; non-manifold points and pinches play no role because no cell ever sees more than its own boundary. Unequal side lengths only change the rescaled constants by a factor `<= 2` |
| H10 | §3 par. 1 | fill unspecified coarse edges by identity, then cells of dimension 2,3,4 once each; boundary inputs `C/R` on links, `C/R^2` on plaquettes | VERIFIED | Every unit plaquette of the boundary of a `j`-cell lies in one of its `(j-1)`-faces, which is either interface (given bound) or was filled at the previous stage. A unit plaquette whose four links are all interface links is itself an interface plaquette (checked: a plaquette in a non-interface cell has an interior link) |
| H11 | §3 par. 2 | radial projection to the cell boundary, rounding, bounded connecting paths | VERIFIED | `x -> x/∣x∣_∞` is Lipschitz on `∣x∣_∞ >= 1/2`; bounded aspect ratio gives bounded lattice displacement |
| H12 | §3 par. 3 | signed sum of the four path logarithms is `O(R^-2)`; loop fills on the boundary by boundedly many unit squares via bounding-box contraction | VERIFIED | The four paths concatenate to a closed boundary loop whose holonomy is exactly the product of `exp(B_e)`. Contraction: a boundary point has a coordinate on a facet; contracting any coordinate to the touched end (or to an arbitrary value if no end is touched) keeps that coordinate, so points stay on the boundary. A loop edge in direction `k` lies in a facet `x_l = end`, `l != k`; when coordinate `i != l` is contracted the swept unit square lies in the same facet; when `i = l` the edge is already at the touched end and does not move. So all swept squares are boundary squares; their number is `<=` length × diameter (mechanically tested on 8000 random loops, section 8.7). BCH gives `sum B_e = O(R^-2) + O(∣B∣^2)`. For `j = 2` the boundary is one-dimensional, the loop backtracks and no square is needed (the text only says this in `wilson-filling.md`) |
| H13 | §3 par. 4 | links `exp(lambda_e B_e)`: curvature `O(R^-2)`, boundary reproduced exactly, inner squares identity | VERIFIED | `sum lambda_e B_e = lambda sum B_e + sum (lambda_e - lambda) B_e = O(R^-2) + O(R^-1) O(R^-1)`; exponentiation costs `O(∣B∣^2)`. On a boundary edge both radii are 1, the path is the edge, so the link is unchanged |
| H14 | §3 par. 5 | order of constants: `C_2` fixed before `A`; `A^2 > 2C_2`, `c <= 1/(4A^2)`, `R <= 2A/sqrt t` | VERIFIED | §2 normalises the interface bound to `1 * R^-2`, so `C_1, C_2` do not depend on `A`. Then `C_2/R^2 <= C_2 t/A^2 < t/2` and `ct <= t/(4A^2) <= R^-2`. No circularity |
| H15 | §4 par. 1 | positive Haar volume of fillings with curvature `< t`; measurable kernel; finite union of null sets | VERIFIED in outline | open non-empty condition; finitely many region patterns at fixed period |
| H16 | §4 "Local versions" | deterministic local rule; Borel selection; dependence radius `<= 8R` | UNVERIFIED in detail (not needed downstream) | The locality claim is right in structure: the gauge on a face uses only that face's links and its subfaces, and a filled cell only its own boundary, so an output edge depends on interface data in one box, of graph diameter `<= 8R`. I did not check the Borel-selection statement beyond noting that this compactness is used only for measurability, never for a uniform constant |

### Errors / gaps
None found. Presentation: H12 for `j = 2` is stated as if squares were needed; the `6/R` is not sharp; "for
sufficiently large `R`" is never quantified but is enforced by `t_*`.

## 3. Wilson filling (`wilson-filling.md`)

### Statement as I understand it
Deterministic, for every link configuration on (a neighbourhood of) `B_{R+w}` and every centre. (1) existence
of one translate `Q` and one filling. (2), (3) consequences for the actual configuration through
`E(Q) <= d(Q) + E_new(Q)` and monotonicity `d(Q) <= d(Q')` for `Q ⊂ Q'`. `C, sigma` depend only on `(G, rep)`.

### Statement-first notes
* Dimensional analysis: energy is scale invariant in 4D; a 3D boundary with energy `A/w` and a filling
  that at depth `h` carries the pitch-`h` coarse-graining costs `sum_h h * (A/w)` up to `h ~ R`, i.e.
  `(R/w) A`; the file's `H = (R/w)^2 A` is larger (the ridge terms), so (1) is not too good to be true for
  small `H`. For maximal roughness `A ~ R^4`, `w = R`: `H^{3/4} = R^3`, the trivial boundary-layer cost. So
  the `3/4` power matches the trivial bound at the rough end and the linear bound at the smooth end.
* (2) says a minimiser of `B_{2R}` with *any* boundary has `E_R <= C`. Tests: (i) instanton boundary data
  cost `O(1)`: consistent. (ii) A constant abelian field of plaquette angle `f` has `E_R ~ R^4 f^2`, so (2)
  forces it not to be a minimiser once `f R^2 >> 1`. This is the Nielsen–Olesen type instability of abelian
  flux in a simply connected group and is the right threshold. I tested it numerically (section 8.6 b): at
  `n = 3`, `f = 1.2` the constant field (E = 1124.8) relaxes to E = 852.9 with inner energy 22.96 -> 0.37.
  (iii) `U(1)`: a monopole world line through the box costs energy proportional to `R`, so (2) is false for
  `U(1)`; simple connectivity must be used. It is (F3, through H7 with `j = 2`).
* (3) with `d = 0` forbids a lattice-scale lump deep inside a minimiser. Compatible with (i) because a
  pure-gauge boundary of non-zero degree fills flat on the lattice.

### Step ledger

| # | Location | Claim | Status | Derivation / reason |
| --- | --- | --- | --- | --- |
| F1 | preamble | `s = r^2/2 = 1 - Re Tr/d`; a free link of `Q` meets only faces of `Q`; hence `d` is monotone in the box and replacements in a subbox have the same action difference in a larger box | VERIFIED | `∣1-U∣^2 = 2d - 2 Re Tr U`. A link not contained in the boundary of a box of side `>= 2` has an interior endpoint, so each face through it lies in `Q` |
| F2 | §1 bullet 1 | 2-cell, perimeter holonomy chord `a`: filling with elementary chords `<= C a/h^2` | VERIFIED | Choose `X` with `exp X = W`, `∣X∣ <= C a` (log chart for small `a`, `∣X∣ <= diam` otherwise). Gauge successively so each of the `m` perimeter links is `exp(X/m)`; the last one closes because `exp(-(m-1)X/m) W = exp(X/m)`. In the collar all `B_e` are integer multiples of `X/m`, hence commute, and their signed sum over a plaquette vanishes exactly (the projected loop backtracks on the perimeter), so the plaquette is `exp(sum (lambda_e - lambda) B_e)` of size `O(1/h) O(a/h)`, for every `a <= 2`. `a = 0` gives an exactly flat filling |
| F3 | §1 bullet 2, `a >= a_0` | 3- or 4-cell, boundary chords `<= a/h^2`, `a <= A_0`: filling with chords `<= C(A_0) a/h^2` | VERIFIED | Healing §2 on the boundary complex of one cell (8 or 16 coarse vertices) with curvature bound `A_0/h^2` gives boundary links `<= C(A_0)/h`; healing §3 gives chords `<= C(A_0)/h^2 <= (C(A_0)/a_0) a/h^2`. Needs `h >= h_0(A_0)`; below that any filling works with constant `2 h_0^2/a_0` |
| F4 | §1 par. "For small `a`" | boundary gauge with links `<= C a/h`, via coarse spanning tree, even roots on coarse edges, then McShane extension in a log chart | VERIFIED | Chord loops of a spanning tree of the cube's coarse boundary graph bound boundedly many coarse 2-faces (the 2-skeleton of the boundary of a 3- or 4-cube is simply connected); each has holonomy within `O(h^2) a/h^2 = O(a)` of 1. After the tree gauge every coarse edge has transport within `O(a)` of 1 and its fine links are gauged to equal roots. On a boundary 2-face (then 3-face) the relative gauge has steps `O(a/h)` and image in a ball of radius `O(a)`; in a log chart extend coordinatewise with Lipschitz constant `O(a/h)` with respect to the ambient lattice distance (boundary graph distance `<= C` × ambient distance on a box surface or rectangle perimeter). At most two stages, so one smallness threshold `a_0` suffices |
| F5 | §1 last par. | collar filling in that gauge: chords `O_{A_0}(a/h^2)`; bounded `h` handled by identity filling; prescribed links returned; no gauge extended over a 4-cell | VERIFIED | `sum B_e = O(a/h^2) + O(a^2/h^2)` by BCH and H12; cutoff variation `O(1/h) O(a/h)`. For bounded `h`: boundary links `<= Ca/h` in the gauge, interior identity, plaquette `<= 4Ca/h <= C' a/h^2` |
| F6 | §2 (4) setup | complex `C = (∂Q_0 × [0,m-1]) ∪ (Q_0 × {m-1})`; at height `h-1` the pitch-`h` skeleton with 2-cells then 3-cells filled; chords `<= C h^-2 max` chord of the coarse 2-faces | VERIFIED | Heights `0,1,3,...,m-1` for `h = 1,2,4,...,m` total `m-1`. F2 on each coarse square (any subdivision of the coarse links is allowed because F2 regauges), then F3–F5 with `A_0 = 2C` on each pitch-`h` cube. Ridge squares are filled once |
| F7 | §2 prisms | prism `(2h)^3 × h` between heights `h-1`, `2h-1`: identity on vertical coarse edges, flat vertical rectangles, then vertical 3-cells and the 4-cell; cost `<= C` × (sum of the coarse actions of its pitch-`h` and pitch-`2h` squares) | VERIFIED | Upper and lower products of a pitch-`2h` edge are both the original product over `2h` links, so the vertical rectangle has trivial perimeter holonomy and F2 with `a = 0` is flat. Sides `2h, 2h, 2h, h` are within `[h,2h]` as §1 requires. Boundary chords of the vertical 3-cell and of the prism are `<= C h^-2 max a`; `O(h^4)` plaquettes × `(C h^-2 a)^2 = C a^2 <= 2C sum s`. Each coarse square meets boundedly many prisms |
| F8 | §2 | "no iteration of interpolation constants through successive levels" | VERIFIED | The data at every height are defined directly from products of the *original* boundary links, never from the level below, so a bounded number of applications of §1 enters each prism |
| F9 | §2 top cap | one 4-cell of side `m`, cost `C S_m` | VERIFIED | its boundary is the pitch-`m` data on the 8 facets; F3–F5 |
| F10 | §2 pull-back | bi-Lipschitz map `Q_0 -> C`, rounding, links = transports along bounded paths; each new plaquette is the holonomy of a bounded loop that fills in `C` by boundedly many unit squares; bounded overcounting; hence (4) | VERIFIED | Outer map sends `u = m/2` to height 0 (identity on the boundary) and `u = m/4` to height `m-1`; stretch factors between 1 and 4. `C` is the boundary of the 5-box `Q_0 × [0,m-1]` without the open bottom facet; "defining facets" are the eight side facets and the top. The contraction of H12 with the bottom excluded from the targets keeps every point on a defining facet, so the swept squares lie in `C` (mechanically tested on 2000 random loops in `C`, section 8.7). `s(loop) <= N sum s(squares)` by H1 and Cauchy–Schwarz. No logarithm is taken, so no smallness is needed |
| F11 | §2 small `m` | spanning tree on the unit boundary graph, identity inside | VERIFIED | in tree gauge each boundary link has chord `<= sum` of `<= N(m)` boundary plaquette chords, so `E <= C(m_0) S_1` |
| F12 | §2 last par. | arbitrary side `L`: `pi(i) = floor(iL/m)`, `sigma(i) = ceil(im/L)` | VERIFIED + machine-checked | `pi∘sigma = id`, `sigma` strictly increasing with steps `<= 2`, `m < 2L`; a unit square of `[0,L]^4` is the holonomy of a `<= 2×2` rectangle of the padded filling; boundary links are recovered because collapsed edges carry identity. `filling_combinatorics.py` item 1, `L = 2..399` |
| F13 | §3 par. 1 | translates contain `B_R`, lie in `B_{R+w}`; boundary squares lie in the annulus; coarse square action `<= h^2 sum` of unit actions in its image rectangle | VERIFIED | corner range `x_i-R-w .. x_i-R`; `r(rectangle) <= sum r(p)` over `<= h^2` plaquettes |
| F14 | §3 par. 2 | `E S_h <= C h^2 w^-1 (h^-1 + w^-1) A <= C (h/R) H` | VERIFIED + machine-checked (item c of the brief) | For a unit `(k,l)` square: one normal coordinate must be an end of the box, probability `<= 2/(w+1)`; the other must lie on the image of the pitch-`h` list, expected multiplicity `<= 2/h + 2/(w+1)` (exact enumeration: best constant 1.909 in `C(1/h+1/w)` for all `1 <= w <= R <= 40`); tangentially the non-degenerate image intervals partition `[0,L]`. Coordinates are independent. `h/w <= hR/w^2` because `w <= R`; `h^2/w^2 <= 6hR/w^2` because `h <= m < 2L <= 6R`. Exact worst ratio of `h^2 P` to `(h/R)(R/w)^2`: 21.3 `(<= 24)` |
| F15 | §3 (5) | `sum_h min{(h/R)H, (R/h)^3} <= C' min{H, H^{3/4}}` | VERIFIED + numerically (ratio `<= 10.4` on a grid) | geometric sums split at `h/R = H^{-1/4}`; if `R H^{-1/4} < 1` only the second series occurs and is `<= C R^3 <= C H^{3/4}`. The expectation bound and the deterministic bound `S_h <= C(R/h)^3` may be combined termwise, and one translate realises the bound for the *sum* |
| F16 | §3 (2) | radii `R_j = 2R - floor(R/2^j)`; `E_{R_j} <= d_* + C 2^{3j/2} E_{R_{j+1}}^{3/4}`; `z_j <= C'(1+j) + (3/4) z_{j+1}`; `z_J = O(1 + log R)` | VERIFIED + machine-checked (item d) | `w_j = ceil(floor(R/2^j)/2) >= R/2^{j+2}`, `1 <= w_j <= R_j`, `R_J = 2R` (checked for `R < 3000` and some large `R`). `H <= 2^{2j+6} E_{R_{j+1}}`. `1 + E_j/(1+d_*) <= 2 + C 2^{3j/2} (E_{j+1}/(1+d_*))^{3/4}` because `(1+d_*)^-1 <= (1+d_*)^{-3/4}`. Then `z_0 <= sum (3/4)^j C'(1+j) + (3/4)^J O(log R)`, bounded. The large-annular-energy case is exactly what the sublinear power handles |
| F17 | §3 (3) | `E_{u-1} <= C(E_{2u} - E_{u-1}) + d_*`, `q = C/(1+C)`, iterate with `u = r+1` | VERIFIED | the annulus for inner radius `u`, width `u` consists of faces not in the interior of `B_u`, hence disjoint from the faces of `B_{u-1}`; `min{H,H^{3/4}} <= H` always. `2u = 2r+2 <= 4r`, and `u <= R/2` follows from `4r <= R`. Result `E_r <= q^-1 (r/R)^sigma C(1+d_*) + d_*`, `sigma = -log q / log 4 > 0`; for `4r > R` (3) follows from (2) |
| F18 | §3 corollary | finite-modification minimisers on `Z^4` are flat; flat fields are pure gauge | VERIFIED | `d(B_{2R}) = 0` for all `R`, let `R -> ∞` in (3) |

### Errors / gaps
None found. Hidden thresholds: "large `h`" in §1 depends on `A_0`; "large `m`" in the pull-back; both have the
correct trivial fallbacks F5, F11. The constants are ineffective because of H7.

## 4. Wilson curvature (`wilson-curvature.md`)

### Statement as I understand it
Deterministic. `(G, rep)` fixes `C, eps`. For every dyadic `R >= 1`, every centre `y`, every configuration on
`B_{8R}(y)` with `E(B_{8R}(y)) <= eps`: the bound (1). Only a compact matrix group is needed (no topology).

### Statement-first notes
Scaling: `M ~ F`, `E(B_r) ~ r^4 F^2`, so `R^-2 sqrt E` is the mean-value term and the equation violation
enters through its dual norm `sqrt d`. A harmonic (abelian minimiser) field satisfies the mean value property,
consistent with the first term alone when `d = 0` and the quadratic term is negligible. The quadratic term
`sum r^-2 E(B_{8r})` is the usual non-linear error and is summable because `E(B_{8r}) <= C r^4 M^2`. So (1) is
the expected epsilon-regularity statement; nothing exotic. Abelian case: `B = 0`, `d_U F = 0`, and (1) reduces to
the Green representation; free field check passes.

### Step ledger

| # | Location | Claim | Status | Derivation / reason |
| --- | --- | --- | --- | --- |
| C1 | §1 | `T_i` unitary, `D_i^* = T_i^-1 - 1`, `L = sum (2 - T_i - T_i^-1)` | VERIFIED | direct; also numerically (adjointness to `1e-8` relative) |
| C2 | §1 | varied plaquette `e^{a_i} e^{T_i a_j} U_ij e^{-T_j a_i} e^{-a_j}`; first variation `<F, d_U a>` with `F = P_g(U)`, no gauge condition | VERIFIED + machine-checked | `U_i(x) e^{a_j(x+i)} = e^{T_i a_j} U_i(x)` and the mirror identity on the returning side. `d/dt(-Re Tr/d) = -Re Tr(U (d_U a))/d = Re Tr(U^* d_U a)/d` because `d_U a` is anti-Hermitian. Exact formula agrees to `4e-15`; finite difference agrees |
| C3 | (2) | remainder `<= C(∣d_U a∣^2 + ∣U-1∣ b^2 + b^4)`, also for large increments | VERIFIED | Write `Re Tr(V U W) = Re Tr(VW) + Re Tr((U-1) W V)`. `1 - Re Tr(VW)/d = r(VW)^2/2 <= C(∣d_U a∣ + b^2)^2`. `WV = 1 + d_U a + O(b^2)`, and `Re Tr d_U a = 0`, giving `s(U) + <F, d_U a> + O(∣U-1∣ b^2)`. For `b >= 1` use `∣Δs∣ <= 2 <= 2b^4` and `∣<F,d_U a>∣ <= ∣U-1∣ 2b`. Largest observed ratio 0.454 on random data of all sizes |
| C4 | §1 Sobolev | `‖a‖_4 <= C ‖Da‖_2` for finitely supported `a` | VERIFIED | Kato: `∣ ∣a(x+i)∣ - ∣a(x)∣ ∣ <= ∣D_i a(x)∣` since `T_i` is an isometry (machine-checked). Scalar: Gagliardo–Nirenberg in `L^1` applied to `∣a∣^3` on `Z^4`, then Cauchy–Schwarz, divide by `‖a‖_4^2`, finite because the support is finite. Applied only to finitely supported forms (C5, C7) |
| C5 | (3) | `∣<F, d_U a>∣ <= C sqrt(d(Q)) ‖Da‖_2` if `E(Q) <= eps <= 1` and `a` lives on free links of `Q` | VERIFIED | Normalise `‖Da‖_2 = 1`, vary by `± t a`, `t = sqrt d <= 1`. Remainder `<= C t^2 (‖Da‖^2 + sqrt E ‖a‖_4^2) + C t^4 ‖a‖_4^4 <= C t^2`. Since the action cannot drop by more than `t^2`: `-t ∣<F,d_U a>∣ + C t^2 >= -t^2`. For `d = 0` let `t -> 0`. All touched faces lie in `Q` |
| C6 | (4) | `d δ + δ d = L + B`, `B = sum_{i != j} eps_i iota_j [T_i, T_j^-1]`; `∣Bv∣ + ∣d^2 v∣ + ∣δ^2 v∣ <= C K sum ∣v∣`; `∣d_U F∣ <= C K^2` | VERIFIED + machine-checked | Anticommutator `eps_i iota_j + iota_j eps_i = delta_ij`. `[T_i,T_j^-1] v(x) = (Ad_P - 1)(…) v(x+i-j)` with `P` the plaquette at `x-j`; `[T_i,T_j] v(x) = (Ad_{U_ij(x)} - 1)(…)`. Cube identity `P_ij (T_j P_ik) P_jk = (T_i P_jk) P_ik (T_k P_ij)`: both sides equal `W(ijk) W(kji)^-1`, factored along `ijk→jik→jki→kji` and `ijk→ikj→kij→kji` (each factor computed by hand). Linear parts differ by `-(d_U F)_ijk`; remainder has two chord factors. Numerics: commutator formula exact to `1e-14` in all degrees, `B = 0` on a pure gauge, cube identity to `2e-15` |
| C7 | (5) | `‖D δ v‖_2 + ‖D d v‖_2 <= C(‖Lv‖_2 + sqrt E ‖v‖_∞)` | VERIFIED | `‖d a‖^2 + ‖δ a‖^2 = ‖Da‖^2 + <a, B a>`, `∣<a,Ba>∣ <= C ‖K‖_2 ‖a‖_4^2 <= C sqrt E ‖Da‖^2`. With `a = δ v`, `b = d v`: `d a + δ b = (L+B) v`, cross term `<d^2 a, b>`, the other two squares are `‖δ^2 v‖^2 + ‖d^2 v‖^2 <= C E ‖v‖_∞^2`. Absorb for small `eps`. `a, b` are finitely supported |
| C8 | (6) | `∣G(x)∣ <= C (1+∣x∣)^-2` for the Dirichlet Green two-form, every configuration | VERIFIED + machine-checked | Neumann series over killed walks; each walk contributes an isometry, so the norm is dominated by the scalar killed series and then by the free Green function of `Z^4`. Dense check on a `5^4` Dirichlet box: `max(∣L^-1(x,y)∣_op - G_scalar(x,y)) = -1.2e-6 < 0` for Haar and smooth links |
| C9 | (7) | `‖v_r‖_∞ <= C r^-2`, `‖L v_r‖_2 <= C r^-2`, `‖L(phi_R G) - zeta 1_0‖_2 <= C R^-2` | VERIFIED | `[L, chi] G = sum (chi(x) - chi(x ± i)) (T_{±i} G - G) - G Δ chi`; first part `<= (C/r) ‖DG‖_{2,ann}`, second `<= C r^-2 r^-2 r^2`. Caccioppoli: `<D_i G, D_i(psi^2 G)> = ∣D_i(psi G)∣^2 - (Δ_i psi)^2 <T_i G, G>` (checked algebraically), so `‖DG‖_{2,ann} <= (C/r) ‖G‖_{2,ann'} <= C/r`. The enlarged annulus lies in `B_{3r} \ B_{r/16}` where `LG = 0` (the Dirichlet wall is at `4R >= 4r`). No small-energy hypothesis is used here, which the moments file relies on |
| C10 | §3 last display | `∣<F, L v_r>∣ <= C r^-2 (sqrt d(B_{8r}) + E(B_{8r}))`, sum, (1) | VERIFIED (item e) | `<F, L v> = <F, d δ v> + <d F, d v> - <F, B v>`. First by C5 and C7 (`δ v_r` is supported in `B_{r+1}`, free in `B_{8r}`; `E(B_{8r}) <= E(B_{8R}) <= eps`). Second `<= C ‖v‖_∞ sum K^2`. Third likewise. Telescoping `sum v_r = phi_R G`; the defect of C9 against `‖F‖_2 <= C sqrt E(B_{8R})`. Chord and `∣F∣` are comparable since `F = X + O(X^3)` |
| C11 | (8) | `d(B_{KL}) <= delta` ⇒ `M(0) <= C(L^-2 + Z_L)` | VERIFIED | Filling (3) gives `E(B_{10L}) <= eta`. Maximise `(L-∣z∣)^2 M(z)`; if `d_*^2 m <= 256 lambda` done since `L^2 M(0) <= d_*^2 m`. Else dyadic `R ~ sqrt(lambda/m) >= 1` (needs `m <= sqrt(2 eta) <= lambda`), `8R <= d_*/2`, `M <= 4m` on `B_{8R}(z)`, `E(B_{8r}(z)) <= C r^4 m^2`. (1) at `z`: `m <= C_1 sqrt eta m/lambda + C_2 lambda m + C_3 Z_L`. Order of choices `lambda` then `eta` is consistent. Wording: applying filling (3) with radii `10L` and `KL/2` needs `K >= 20`, so the "`K >= 16`" of the statement is only a lower bound on an existential constant (I checked the range condition but flagged the wording only after reading the first referee, section 10.2) |

### Errors / gaps
None found.

## 5. Wilson moments (`wilson-moments.md`)

### Statement as I understand it
`(G, rep)` fixes `C_G`. Then for all `n >= 1`, all boundary link data on `∂B_n`, all `beta >= 2`, all real `p >= 2`:
`(E M(0)^p)^{1/p} <= C_G (n^-2 + sqrt(p/beta))`. Probability is over the free links only.

### Statement-first notes
* For `n < K` the bound is trivial (`M <= 2`), so the content is `n -> ∞`, `beta -> ∞`.
* `beta -> ∞` at fixed `n`: requires `M(0) <= C n^-2` for every minimiser with every boundary. Consistent with
  filling (3) plus curvature (1). Necessary because weak constant flux `f = c/n^2` is stable (numerics below).
* Thermal scale: the Gaussian energy of `B_r` is about `g r^4/beta`, which is `O(1)` at `r ~ beta^{1/4}`; a mean
  value estimate at that scale gives `M ~ r^-2 ~ beta^{-1/2}`. So `sqrt(1/beta)` is the right order and the
  proof must work at radius `beta^{1/4}`. It does (`R^4 <= rho beta / p`).
* An easy Schwinger–Dyson identity gives only `E |grad_e E|^2 <= C/beta`, i.e. control of the lattice
  divergence of `F`, not of `F`. So the theorem is not a one-line consequence of integration by parts; it needs
  elliptic control uniform in the boundary. Not trivial.
* Possible failure modes I looked for: a missing divergence term for the field-dependent variation; a constant
  depending on `p` in the absorption; an a priori infinite supremum; an exponent `h` that ignores gauge
  directions. None occurs (W3, W8–W12).

### Step ledger

| # | Location | Claim | Status | Derivation / reason |
| --- | --- | --- | --- | --- |
| W1 | §1 | `4m(m-1)^3` free links, `(m-1)^4` interior vertices, forest of direction-1 links, `h = 4m(m-1)^3 - (m-1)^4` remaining | VERIFIED + machine-checked (item f) | a direction-`mu` link is in the boundary iff some transverse coordinate is `0` or `m`. Each interior transverse line carries `m-1` forest links joining the wall vertex to its `m-1` interior vertices. `forest_check.py`, `m = 2..7`: counts, acyclicity, one wall root per tree |
| W2 | (2) lower | `Z_Q(b) >= e^{-b a(Q)} (c b^{-g/2})^h` | VERIFIED | Gauge fixing: `Z` equals the integral over the `h` remaining links with the forest set to 1 (interior gauge group acts freely on the forest coordinates, Haar invariant, boundary untouched). A gauge-fixed minimiser is critical for all free links; along geodesics `d^2E/dt^2 <= C sum ∣X_e∣^2` (each plaquette has four links, each link six plaquettes). Balls of radius `b^{-1/2}` in `h` links: `E <= a + Ch/b`, volume `>= (c b^{-g/2})^h`. The exponent is `h`, not the number of free links; the gauge directions integrate to 1 and must not be counted. Independent numerical confirmation: heat bath at identity boundary gives `<beta E> = 10.47(5), 526.5(8), 3564(3)` for `m = 2,4,6` against `g h/2 = 10.5, 526.5, 3562.5` (the free-link count would give 12, 648, 4500) |
| W3 | (2) upper | `Z_Q(b) <= (C b^{-g/2})^h` by retaining `h` plaquettes and integrating in the stated order | VERIFIED + machine-checked | Family 1: for a link of direction `j != 1` at `x_1 >= 1`, the `(1,j)` plaquette below it; its two direction-1 links are forest or boundary, its other `j`-link is at `x_1 - 1` (boundary if `x_1 = 1`). Family 2: for the residual direction-1 link at `x_1 = m-1`, the `(1,2)` plaquette below in direction 2. The script confirms: `h` distinct plaquettes, each containing its link once, and at the moment a link is integrated its own plaquette is the only surviving retained plaquette containing it (negative controls with a reversed or swapped order fail for `m >= 3`). Each integral is `∫ e^{-b r(Y)^2/2} dY <= C b^{-g/2}` by translation invariance and faithfulness |
| W4 | (3) | `Pr{beta(E(Q) - 2a(Q)) > C m^4 + v} <= e^{-v/2}`, conditionally on everything outside the free links of `Q` | VERIFIED | Markov with `e^{beta E/2}`: `Pr(E > t) <= e^{-beta t/2} Z(beta/2)/Z(beta) <= e^{-beta t/2 + beta a} (C 2^{g/2}/c)^h`; `h <= 4m^4`. Needs `beta/2 >= 1`. The conditional law is the Gibbs law of `Q` because free links of `Q` meet only faces of `Q` |
| W5 | (4) probabilistic part | all cubes of side `>= 2` in `B_{KR}` satisfy `E <= 2a + delta` except with probability `e^{-c beta}` | VERIFIED | `<= (2KR+1)^5` cubes; `C m^4 <= C (2KR)^4 <= 16 C K^4 rho beta <= beta delta/2`; each fails with probability `<= e^{-beta delta/4}`; the count is polynomial in `beta` because `R^4 <= rho beta` |
| W6 | (4) deterministic part | then `E(B_{8R}) <= delta + C' K^-sigma` | VERIFIED | `a(Q) <=` the filling cost of filling (1) for the selected translate, so `E(B_rho) <= E(Q) <= delta + 2C min{H,H^{3/4}}`; then exactly F16 and F17 with `d_*` replaced by `delta`. Geometric series: `E(B_u) <= delta/(1+C) + q E(B_{4u})` sums to `delta + q^k C` |
| W7 | (5), first line | `∣A Y∣ <= C`, `∣div A∣ <= C R^2` | VERIFIED (item f) | `∣a_e∣ <= C w(x_e)` from C8. `∂_e G = -L^-1 (∂_e L) G`; `∂_e L` has blocks only between the two ends of `e`, so `∣∂_e G(y)∣ <= C w(y - x_e) w(x_e)`. `a_i(x) = sum_{j != i} D_j^* v_{ji}(x)` does not contain `U_i(x)` explicitly, so `∂_e a_e = (δ_U phi_R ∂_e G)_e`, bounded by `C w(x_e)`. In a right-invariant frame the frame fields are Haar-divergence free, so `div A = sum_{e,alpha} X_{e,alpha} a_e^alpha`, and `sum_{∣x∣ <= R+1} w(x) <= C R^2`. The Jacobian of the field-dependent variation is exactly this divergence and it is kept |
| W8 | (5), second line | `∣Y - A E∣ <= C R^-2 sqrt E(B_{8R}) + C sum_{B_{R+2}} M(x)^2 w(x)`, for every configuration | VERIFIED | `A E = <F, d δ v> = <F, L v> + <F, B v> - <d F, d v>`; `<F, L v> = Y + <F, L v - zeta 1_0>` with C9 (valid without smallness); the other two by C6 with `∣v∣, ∣d v∣ <= C w` |
| W9 | §4 definition of `A_beta` | finite a priori | VERIFIED | `M <= 2` and the denominator is `>= sqrt(2/beta)`, so `A_beta <= sqrt(2 beta)` at fixed `beta` |
| W10 | §4 trivial cases and choice of `R` | quotient `<= C_eta` if `beta < b_0`, `n < K` or `p/beta > rho`; else `R^-2 <= C_eta b`, `R^2 <= sqrt(rho beta/p)` | VERIFIED | `2/sqrt(2/b_0)`, `2K^2`, `2/sqrt rho`. Note this is where `C_G >= 2K^2` enters |
| W11 | §4 complement of `D` | contributes `C R^2 e^{-c beta/p} <= C_eta sqrt(p/beta)` | VERIFIED | `sup ∣Y - A E∣ <= C R^2`; `R^2 e^{-c beta/p} <= sqrt rho sqrt t e^{-ct}`, `t = beta/p`, and `t e^{-ct}` is bounded |
| W12 | §4 doubling step and (6) | `‖M(x)‖_{2p} <= C A_beta b` for `x in B_{R+2}`; shell bound `C s^-2 min{eta, s^4 A_beta^2 b^2}`; `‖Y - A E‖_p <= C_eta b + C sqrt eta A_beta b` | VERIFIED (item f) | Condition on the exterior of the cube of radius `floor(n/2)` about `x` (inside `B_n` since `n >= 32`); the conditional law is a Wilson box measure with some boundary, so its `2p`-norm is `<= A_beta (floor(n/2)^-2 + sqrt(2p/beta)) <= 16 A_beta b`; average. On `D`, `sum M^2 <= C eta`; in general Minkowski with `‖ M^2 ‖_p = ‖M‖_{2p}^2`. `sum_s min{eta s^-2, s^2 A^2 b^2} <= C sqrt eta A b`, both tails geometric. The supremum defining `A_beta` is over all `p >= 2`, all `n`, all boundaries, so `2p` and the smaller box are admissible tests. The inequality system is `A_beta <= max(C_eta, C''_eta + C'' sqrt eta A_beta)` with `C''` independent of `eta, K, rho, p, n, beta`, and `A_beta < ∞`; hence `A_beta <= max(C_eta, 2C''_eta)` once `C'' sqrt eta <= 1/2` |
| W13 | §4 integration by parts | `beta E[h(Y) A E] = E[h(Y) div A] + (p-1) E[∣Y∣^{p-2} A Y]` | VERIFIED | divergence theorem on the compact product of groups for the smooth field `h(Y) e^{-beta E} A`; `h(Y) = Y∣Y∣^{p-2}` is `C^1` for `p >= 2` with `h' = (p-1)∣Y∣^{p-2}`. Nothing is missing: the density contributes `-beta A E`, the field contributes `div A` |
| W14 | §4 quadratic inequality | `x^2 <= x(C_eta b + C sqrt eta A_beta b + C R^2/beta) + C p/beta` | VERIFIED (item g) | `E∣Y∣^p = E[h(Y) A E] + E[h(Y)(Y - A E)]`, Hölder and Lyapunov; `R^2/beta <= sqrt rho /sqrt(p beta) <= sqrt(p/beta)`. The term `C p/beta` comes from `(p-1) ∣A Y∣ /beta`, linear in `p`, so `x <= B + sqrt(Cp/beta)`: the growth in `p` is genuinely `sqrt p`, with constants independent of `p`. The radius `R` is tied to `p`, which is why no `C_p` appears |
| W15 | §4 end | `Y` components control `M(0)` on `D`; complement `O_eta(b)` | VERIFIED | chord comparable to `∣F∣` for small chord; `2 e^{-c beta/p} <= C sqrt(p/beta)` |
| W16 | (7) | tail bound for `t >= C_1 n^-2` | VERIFIED | Markov at `p = c beta t^2`; for `p < 2` the bound is `>= 1` with a suitable constant |
| W18 | "Limits" paragraph | the bound passes to the central face of any infinite-volume Gibbs state at fixed `beta` | VERIFIED | DLR: condition on the exterior of `B_n`, apply (1) with the random boundary, integrate, let `n -> ∞`; gives `‖M(0)‖_p <= C_G sqrt(p/beta)` with no uniqueness assumption |
| W17 | (8) | `Pr(r(U_P) > t) >= c e^{-C beta t^2}` | VERIFIED | left translations by `e^{±A}` of one link of `P`, Haar preserving, send `{r <= t}` into `{r >= 2t}`; `E(e^A U) + E(e^-A U) - 2E(U) <= C∣A∣^2` so one sign raises the action by `<= C t^2`; hence `2 Pr(r > t) >= e^{-C beta t^2} Pr(r <= t)` |

### Errors / gaps
None found. The smallness hypothesis of curvature (1) is not needed in this file: only C6, C8, C9 are imported,
all valid for every configuration, and the small-energy event `D` enters only through indicators that are never
differentiated.

## 6. Hidden assumptions and unquantified dependencies

1. **Constants are ineffective and, as far as they can be traced, astronomically large.** The Lipschitz filling
   constant (H7) comes from a finite subcover and is not computable from the proof. Independently of that,
   moments §2 needs `C' K^-sigma <= eta/2` with `sigma = log(1 + 1/C)/log 4`, `C` the filling constant, and the
   final constant satisfies `C_G >= 2K^2` (case `n < K` in W10). `constant_size.py`: even with the absurdly
   optimistic `C = 1`, `eta = 0.1` this gives `K >= 10^3.8`, `C_G >= 10^8`; with `C = 100`, `eta = 0.01`,
   `K >= 10^321`. Since `M <= 2`, the boxed bound is informative only when `C_G sqrt(p/beta) < 2`, i.e.
   `beta > C_G^2 p / 4`, and `n > sqrt(C_G/2)`. The theorem is a correct asymptotic statement
   (`sup` over boundaries of `||M(0)||_p = O(n^-2 + sqrt(p/beta))`) with no quantitative content at any coupling or
   volume that could be simulated. The files say "constants may depend on the representation" but never say
   this. Any downstream use that needs a number (for instance a threshold on `beta`) cannot get it from here.
   My small-volume numerics suggest the true constants are of order one (`n^2 M(0) ≈ 0.3–1` for minimisers,
   `||M||_2 sqrt(beta/2) ≈ 1.3`), so the loss is in the proof, not in the phenomenon.
2. **Simple connectivity** is used exactly once in substance: extending the relative gauge over 2-faces at
   non-small data (H7 with `j = 2`), and through it F3, F6–F9, hence (1)–(3) of the filling file and the
   moments theorem. `pi_2(G) = 0` (`j = 3`) is automatic. Curvature (1) needs no topology.
3. **Faithfulness** of the representation: `r(Y) = 0` only at the identity with a non-degenerate quadratic
   minimum (W3), and the tubular neighbourhood in H6.
4. **Product grids.** Healing needs boxes from a product of interval partitions (no hanging nodes). The filling
   file respects this: every cell it fills has prescribed *unit* boundary data and is treated as a single cell.
5. **Thresholds "for large `R` / `h` / `m`"** are finite and depend only on `(G, rep)` (and on `A_0`, itself
   fixed), each with a trivial fallback, but none is stated as a number.
6. **Dyadic `R`** in curvature (1) and in the choice of `R` in moments §4; **`beta >= 2`** only for `b = beta/2 >= 1`
   in W4.
7. **The supremum `A_beta` must range over all boundaries, all `n` and an unbounded set of `p` at once.** The
   bootstrap cannot be run inside a restricted class of boundary conditions (periodic, say) that is not closed
   under conditioning on sub-cubes. This is a feature of the proof, not a gap.
8. **`d(Q)` is the drop against all fillings**, not only nearby ones; C5 uses only one explicit variation, so
   this is harmless, but (1) of the curvature file is therefore strongest when `d` is small, which for a
   thermal configuration it is not (the moments file correctly avoids using (1)).
9. **Local minimisers are not covered.** Filling (2)–(3) concern `d`, a global quantity. My annealing runs found
   a cooled stationary state that is not the global minimiser (flux `n = 4`, `f = 0.15`: energy 69.64 against
   the constant field's 58.21; cooling had converged to a relative drop below `1e-10` per ten sweeps) with
   inner energy 10.4. Nothing in the chain claims otherwise, but the header sentence "interior bound for
   approximate minimizers" must be read as "configurations with small global drop".

## 7. Things the project claims that the audited proofs do not support

* Ledger WM: "Both scales are necessary". The `sqrt(p/beta)` half is proved in the audited file (W17). The
  `n^-2` half is delegated to `wilson-boundary.md` §4, outside this track. My runs support it at small size:
  for the boundary of a constant abelian field with `f (2n)^2 = 4`, kicked cooling and annealing both return
  the constant field, with `n^2 M(0) = 1.00` at `n = 2, 3, 4` (`R1-flux-small.txt`). That is evidence of
  stability at three sizes, not a proof that the constant field is the unique global minimiser for all `n`.
  The centre-vortex boundary (8.6 c) gives `n^2 M(0) -> 1.445` for `n = 3..6`, a second family. (M3 and M4
  audited `wilson-boundary.md` §4 and report the calibration proof CORRECT for defining SU(2); section 10.2.)
* The header labels "analytically reviewed" (filling, curvature) and "independently reviewed" (moments) refer
  to internal audits of pre-commit texts whose hashes differ from the committed files and which are not in
  the repository (section 10.5). The files disclose the pre-review hash, but a reader cannot tell what
  changed afterwards.
* No file states that the theorem is quantitatively empty (item 1 of section 6). A reader of the boxed
  formula, of the ledger row, or of the phrase "down to the thermal scale" could take it as usable at a
  finite `beta`.
* Everything else claimed in the four headers and "Scope/Limits" paragraphs is supported; those paragraphs are
  appropriately restrained (no mass gap, no correlation length, no continuum statement).

## 8. Limiting cases and counterexample attempts (scripts and outputs)

All scripts are in `ym/external-review/fable/scripts/R1/`, run from that directory with
`OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1`, system `python3` (numpy 1.26.4). Peak memory well under 1 GB.

### 8.1 `python3 forest_check.py` (exit 0)
```
m=2: free=8 forest=1 h=7 order_valid=True reversed_stage2_valid=True swapped_stages_valid=False
m=3: free=96 forest=16 h=80 order_valid=True reversed_stage2_valid=False swapped_stages_valid=False
m=4: free=432 forest=81 h=351 order_valid=True reversed_stage2_valid=False swapped_stages_valid=False
m=5: free=1280 forest=256 h=1024 order_valid=True reversed_stage2_valid=False swapped_stages_valid=False
m=6: free=3000 forest=625 h=2375 order_valid=True reversed_stage2_valid=False swapped_stages_valid=False
m=7: free=6048 forest=1296 h=4752 order_valid=True reversed_stage2_valid=False swapped_stages_valid=False
ALL POSITIVE CHECKS PASS
```
(For `m = 2` the "swapped" control is not evaluated and prints False; the reversed order happens to be valid
at `m = 2` because stage 2 has a single `x_1` layer.)

### 8.2 `python3 identities_check.py` (exit 0), abridged to the decisive lines
```
== A/B/C: variation formula, first variation, remainder (2)
  eps_U= 3.00 eps_a=1.0e-04: max err formula A=5.6e-16; dE=-1.119681e-02 <F,d_U a>=-1.120149e-02
  ... (7 parameter sets, formula A error <= 3.7e-15 in all)
  largest observed remainder/(|d_U a|^2+|U-1| b^2+b^4) = 0.454  (claim: bounded by a constant)
== D: cube identity and |d_U F| <= C K^2
  eps_U= 3.00: cube identity max err=1.8e-15; max |d_U F|/K^2=1.71e-07   (similar for 0.5, 0.1, 0.02)
== E: d delta + delta d = L + B, adjointness, bound on B
  eps_U=3.00: ... p=2: |B-formula|=1e-14, |Bv|/(K sum|v|)=1.7e-06 ...
  eps_U=0.00: ... p=2: |B-formula|=1e-14, |Bv|/(K sum|v|)=1.6e-13 ...   (pure gauge: B = 0)
== F: diamagnetic bound for the Dirichlet inverse of L
  eps_U=3.00: N=625 sites; max(|L^-1(x,y)|_op - G_scalar(x,y)) = -1.21e-06 (<= 0 expected up to rounding)
  eps_U=0.30: N=625 sites; max(|L^-1(x,y)|_op - G_scalar(x,y)) = -1.21e-06
== G: Kato inequality and lattice Sobolev quotient
  Kato inequality holds on all samples; largest observed ||a||_4/||Da||_2 = 0.354
ALL EXACT IDENTITIES VERIFIED
```
(The ratios in D and E are tiny because `K` sums chords over a `5^4` neighbourhood; they show boundedness, not
sharpness.)

### 8.3 `python3 filling_combinatorics.py` (exit 0)
```
1. padding maps pi, sigma verified for L=2..399: True
2. tangential partition and rectangle side <= h verified: True; best constant in E(mult) <= C(1/h+1/w): C = 1.9091
3. worst h^2 P(used at pitch h) / ((h/R)(R/w)^2) = 21.2930 at (R,w,h,m)=(22, 22, 128, 128)
4. sup over grid of sum_h min{(h/R)H,(R/h)^3} / min{H,H^(3/4)} = 10.333
5. radii conditions verified: True; sup_R log E_R from the recursion with C=100, d=0: 30.888 (bounded => (2))
ALL COMBINATORIAL CHECKS PASS
```
Item 5 also illustrates section 6 item 1: with a filling constant of 100 the recursion only yields
`E_R <= e^{30.9}`.

### 8.4 `python3 validate_box.py` (exit 0, 61 s)
```
gauge invariance of E under interior gauge transformations: |dE| = 0.00e+00
cooling monotone: True E: 2426.764 -> 1719.220
n=1 (m=2) beta=400: <beta E> = 10.47 +- 0.05;  3h/2 = 10.5;  3*(free links)/2 = 12.0
n=2 (m=4) beta=400: <beta E> = 526.51 +- 0.79;  3h/2 = 526.5;  3*(free links)/2 = 648.0
n=3 (m=6) beta=800: <beta E> = 3564.32 +- 2.90;  3h/2 = 3562.5;  3*(free links)/2 = 4500.0
heat bath reproduces the equipartition value g h/2: True
```
(The gauge check prints exactly zero by cancellation; per-plaquette differences are `<= 9e-16`, their absolute
sum `1.2e-13`, links changed by up to 1.9. I checked this separately.)

### 8.5 `python3 constant_size.py`
First and a middle line: `C=1 sigma=0.50000 eta=0.1 C0=1: need log10 K >= 3.8 => C_G >= 2K^2 ~ 10^8`;
`C=100 sigma=0.00718 eta=0.01 C0=1: need log10 K >= 321.8 => C_G >= 2K^2 ~ 10^644`.

### 8.6 `bash run_all.sh` and the extra flux runs: SU(2) boxes with fixed boundary
Logs: `ym/external-review/fable/work/experiment-logs/R1-minim-small.txt`, `R1-minim-large.txt`,
`R1-flux-vortex.txt`, `R1-therm.txt` (the four streams of `run_all.sh`), `R1-flux-small.txt` (extra commands
`python3 experiments.py flux 2 0.25 1`, `flux 3 0.1111 1`, `flux 4 0.0625 1`, `flux 2 0.6 1`) and
`R1-vortex.txt` (`python3 experiments.py vortex n 1`, `n = 3,4,5`, a duplicate stream with identical output). None of the audited inequalities has an explicit
constant, so none of these runs could be decisive against them; they test scalings. "Minimiser" below means
annealed (heat bath `beta = 1..128`) and then cooled to a local minimum; global minimality is not certified
(and one run shows it can fail).

**(a) Haar-random boundary, minimisers** (`experiments.py minim n seed`). Prediction of filling (2) and of
moments (1) at `beta = ∞`: `E(B_{n/2})` bounded, `n^2 M(0)` bounded.

| n | seeds | total E | `E(B_r)`, r = 1..n (first seed) | `E(B_{n//2})`, all seeds | `n^2 M(0)`, all seeds |
| --- | --- | --- | --- | --- | --- |
| 2 | 4 | 1677–1745 | 11.42, 1727.6 | 9.07–11.42 | 0.53–1.04 |
| 3 | 4 | 5867–5997 | 0.398, 65.98, 5996.7 | 0.32–0.45 | 0.39–0.59 |
| 4 | 3 | 14371–14425 | 0.033, 2.45, 203.4, 14425.3 | 2.45–2.62 | 0.37–0.44 |
| 5 | 2 | 28499–28516 | 0.013, 0.342, 8.24, 464.0, 28516.2 | 0.34–0.37 | 0.32–0.42 |
| 6 | 1 | 49712 | 0.0056, 0.107, 1.15, 18.3, 872.7, 49711.9 | 1.15 | 0.30 |

The total action grows like the boundary volume while the action of the half-size box stays of order one and
`n^2 M(0)` drifts down. No sign of a violation. (The `n = 5, 6` runs hit the sweep cap with the outermost
layer still relaxing, last-10-sweep drop `5e-3` to `7e-2` out of `3e4`–`5e4`; the inner profile had converged.)

**(b) Constant abelian flux boundary** (`experiments.py flux n f seed`): `U_2(x) = exp(i f x_1 sigma_3)`,
boundary links frozen. "kick" = constant field plus small noise, cooled; "anneal" = hot start, annealed, cooled.

| n | f | flux `f(2n)^2 / 2pi` | E constant | E kick / anneal | inner `E(B_{n//2})`: constant → kick / anneal | `M(0)`: constant → kick / anneal |
| --- | --- | --- | --- | --- | --- | --- |
| 2 | 0.25 | 0.64 | 12.435 | 12.435 / 12.435 | 1.119 → same | 0.249 → same (`n^2 M = 1.00`) |
| 3 | 0.1111 | 0.64 | 10.876 | 10.876 / 10.876 | 0.222 → same | 0.111 → same (`n^2 M = 1.00`) |
| 4 | 0.0625 | 0.64 | 10.122 | 10.122 / 10.122 | 0.781 → same | 0.0625 → same (`n^2 M = 1.00`) |
| 2 | 0.6 | 1.53 | 69.866 | 69.866 / 69.866 | 6.288 → same | 0.591 → same |
| 4 | 0.15 | 1.53 | 58.211 | 58.211 / **69.639** | 4.49 → 4.49 / 10.42 | 0.150 → 0.150 / 0.190 |
| 3 | 0.3 | 1.72 | 78.786 | 78.641 / 78.641 | 1.608 → 1.255 | 0.299 → 0.239 |
| 4 | 0.3 | 3.06 | 231.536 | 213.022 / 220.021 | 17.87 → 4.73 / 6.95 | 0.299 → 0.040 / 0.056 |
| 3 | 0.6 | 3.44 | 308.108 | 276.248 / 282.818 | 6.288 → 0.960 / 1.054 | 0.591 → 0.157 / 0.107 |
| 4 | 0.6 | 6.11 | 905.460 | 690.707 / 695.337 | 69.87 → 4.38 / 4.37 | 0.591 → 0.072 / 0.091 |
| 3 | 1.2 | 6.88 | 1124.801 | 852.921 / 852.942 | 22.96 → 0.384 / 0.368 | 1.129 → 0.069 / 0.063 |
| 5 | 0.6 | 9.55 | 2113.439 | 1380.699 / 1413.821 | 69.87 → 0.305 / 0.583 | 0.591 → 0.015 / 0.018 |
| 4 | 1.2 | 12.22 | 3305.537 | 2067.618 / 2077.171 | 255.06 → 2.07 / 2.38 | 1.129 → 0.031 / 0.014 |

Readings. (i) Weak flux (three top rows, `f (2n)^2 = 4`): the constant field is recovered from both starts and
`n^2 M(0) = 1` exactly at three sizes, so the `n^-2` term cannot be dropped. (ii) Strong flux: the constant
field is unstable and the relaxed inner energy is of order one however large the constant-field inner energy
was (up to 255). This is the non-obvious content of filling (2), and it holds here. (iii) Row `n = 4`,
`f = 0.15`: annealing ended in a *higher* local minimum (69.64 against 58.21) with inner energy 10.4. So
annealed states are not certified global minimisers, and non-global stationary states with `O(10)` interior
energy exist; the theorems speak about `d`, a global quantity.

**(c) Centre-vortex loop on the boundary** (`experiments.py vortex n seed`): flip the sign of the boundary
links `U_1` at `x_1 = c`, `x_2 >= c`; the boundary then carries a closed loop of plaquettes equal to `-1` and
every 12-plane has perimeter holonomy `-1`. Start from the thin interior sheet plus noise, cool.

| n | thin sheet E | cooled E | `E(B_r)`, r = 1..n | `n^2 M(0)` |
| --- | --- | --- | --- | --- |
| 3 | 98 | 72.534 | 0.791, 9.99, 72.53 | 1.336 |
| 4 | 162 | 100.459 | 0.201, 2.22, 14.28, 100.46 | 1.425 |
| 5 | 242 | 128.658 | 0.074, 0.818, 3.71, 18.66, 128.66 | 1.444 |
| 6 | 338 | 157.030 | 0.033, 0.375, 1.62, 5.21, 23.12, 157.03 | 1.445 |

The sheet spreads into a thick vortex (possible because `-1` is connected to `1` in SU(2)); the frozen boundary
keeps its 24, 32, 40, 48 plaquettes equal to `-1`. The cooled action grows linearly in `n`
(the boundary loop), the inner action is of order one, and `n^2 M(0)` converges to about 1.445. So this is a
second boundary family, not considered by the first referees, that respects the bound and saturates its
`n^-2` term. There is a one-line deterministic reason for a lower bound of this kind: the perimeter of each
12-plane is frozen with holonomy `-1`, so the plaquette angles in the plane sum to at least `pi`, and some
plaquette of every 12-plane has angle `>= pi/(2n)^2` in *every* configuration with this boundary.

**(d) Thermal moments** (`experiments.py therm n beta kind seed sweeps`), ratio `||M(0)||_p / sqrt(p/beta)`:

| n, boundary | beta | p = 2 | 4 | 8 | 16 | 32 |
| --- | --- | --- | --- | --- | --- | --- |
| 3, identity | 16 | 1.269 | 0.935 | 0.716 | 0.579 | 0.473 |
| 3, identity | 64 | 1.266 | 0.933 | 0.713 | 0.573 | 0.463 |
| 3, identity | 256 | 1.263 | 0.934 | 0.723 | 0.601 | 0.506 |
| 3, identity | 1024 | 1.254 | 0.922 | 0.701 | 0.562 | 0.460 |
| 4, identity | 64 | 1.264 | 0.931 | 0.708 | 0.558 | 0.436 |
| 4, identity | 256 | 1.271 | 0.939 | 0.721 | 0.578 | 0.461 |
| 3, Haar | 64 | 1.311 | 0.968 | 0.746 | 0.616 | 0.509 |
| 3, Haar | 256 | 1.403 | 1.033 | 0.785 | 0.620 | 0.495 |
| 3, Haar | 1024 | 1.784 | 1.307 | 0.993 | 0.810 | 0.680 |

With the identity boundary the ratio is independent of `beta` over a factor 64 and of `n`, and decreases in
`p`: no sign of super-Gaussian growth. With a Haar boundary the ratio rises at `beta = 1024` because the
minimiser's own `M(0) ≈ 0.064 ≈ 0.57 n^-2` is no longer negligible against `sqrt(p/beta)`; both terms of (1)
are visible. Moments with `p >= 16` rest on 600–1500 correlated samples and are only indicative.

### 8.7 `python3 contraction_check.py` (mechanical test of H12 / F10)
The loop-contraction argument was implemented literally (contract one coordinate at a time towards the touched
defining facet; check after every unit move that vertices, edges and swept squares stay in the complex).
Random closed loops of length up to about 50 were generated near ridges, corners and the cap rim.
```
bd3 m=9: 4000 random loops (max length 42, 3733 with swept squares): failures=0; max swept/(length*diameter*dim) = 0.148
bd4 m=9: 4000 random loops (max length 52, 3966 with swept squares): failures=0; max swept/(length*diameter*dim) = 0.172
C5 m=9: 1500 random loops (max length 64, 1498 with swept squares): failures=0; max swept/(length*diameter*dim) = 0.168
C5 m=16: 500 random loops (max length 60, 500 with swept squares): failures=0; max swept/(length*diameter*dim) = 0.150
```
`bd3`, `bd4` are the boundaries of a 3- and 4-cube (healing §3, filling §1); `C5` is the five-dimensional
complex of filling §2 with the bottom facet removed. (The first two lines are from a run of the default
configuration that I stopped by timeout before it reached `C5`; `C5` was then run separately with
`python3 contraction_check.py C5 9 1500` and `... C5 16 500`, logs `R1-contraction-C5-m9.txt`,
`R1-contraction-C5-m16.txt`.)

## 9. Coverage limits

* I did not re-prove `pi_2(G) = 0`, the decay of the free Green function on `Z^4`, or the `L^1`
  Gagliardo–Nirenberg inequality on `Z^4`; all are standard.
* The geometric constructions H11–H13, F10 were checked by reasoning; of these only the loop-contraction
  step was also tested mechanically (8.7, random loops, not exhaustive). The radial projections, the rounding
  and tie conventions and the bounded-overlap count of the pull-back were not implemented.
* Healing §4 (measurable selections, coupled fillings) was read and only its locality claim checked.
* Numerics are SU(2), fundamental representation, `n <= 6`, a handful of seeds, local minimisers. They cannot
  detect a failure that only appears at large `n`, nor confirm any constant.
* I did not examine `wilson-boundary.md`, so the necessity of `n^-2` and the "action-drop approach" that the
  moments file says it supersedes are outside this audit.
* Prior art (from memory, unverified, no source opened in this track): Uhlenbeck's small-energy gauge and
  removable singularity theorems; Tao–Tian (cited by the file); Petrache–Rivière (cited); Lüscher and
  Phillips–Stone (cited); Balaban's 1985 regularity and gauge-fixing papers for lattice configurations with
  small plaquettes, which are the closest lattice precedent for H4–H9 that I know; Chatterjee's axial-gauge
  bounds for the Wilson partition function (cited). I know of no prior statement of a boundary-uniform
  sub-Gaussian single-plaquette bound, but I did not search.

## 10. Comparison with the first referee (M3, M4) and with the internal reviews — read last

Order of reading. Sections 1–7 and 9 of this file, the ledgers and all scripts except `contraction_check.py`
were written before I opened `M3-wilson-geometry.md` and `M4-wilson-probability.md` (both then read in full)
and before I opened anything under `ym/reviews/`. After reading them I made these additions, none changing a
verdict: the mechanical contraction test (8.7), prompted by seeing that M3 had also checked that step only by
reasoning; the provenance finding (item (iv) of the stance paragraph, last bullet of section 7, section 10.5);
the remark in ledger row C11 about `K >= 20`; cross-references to M3/M4 in the last summary row and in
section 7; ledger row W18 (a check I had made but not recorded). The tables of section 8.6 were filled in
afterwards, from runs that had been launched before I read anything.

### 10.1 Agreement
On every result the three independent external readings (M3 for DF, WF, WC; M4 for WM; this one for all four)
give the same verdict: **no error**. The step-by-step re-derivations coincide in substance, including the
places an adversarial reader would probe hardest:

| Probe (brief item) | This audit | First referee |
| --- | --- | --- |
| (a) compactness uniform in the union / in `R` | H7, H9: fixed unit cell, cell-by-cell, three stages | M3 DF §2: same conclusion, same reason |
| (b) pinches, unequal boxes, non-manifold interface | H9, H10: closed product subcomplex, no cell sees more than its boundary | M3: same, plus the remark that every interface cell of dimension `< 3` lies in an interface 3-face |
| (c) power `3/4`, factor `(R/w)^2`, averaging | F13–F15, exact constants 1.909 and 21.3 | M3 §3: same derivation, constant 7 by hand; project script constant 3.19 in its own units |
| (d) hole filling at large annular energy, `sigma > 0` | F16, F17 | M3: same; also an independent a priori derivation of (2) by step doubling |
| (e) remainder (2), Sobolev on compact support, Green test, availability of small energy | C3–C10; small energy not needed in moments | M3: same; M4: same observation that (7) needs no small energy |
| (f) sandwich exponent `h`, Markov, divergence of the field-dependent variation, bootstrap | W1–W14 | M4: same on every point, including "explicit transports do not contain `U_e`" |
| (g) genuine `sqrt p` | W14 | M4: same |
| (h) numerics | section 8.6 | M3 S2–S7, M4 S2–S7: larger and more varied |

Numbers that can be compared agree: equipartition `beta <E> -> 3h/2` (mine 10.47(5), 526.5(8), 3564(3); M4
10.50, 526.2–527.1, 3563.4); minimiser profiles for Haar boundaries (mine `n^2 M(0)` 0.30–1.04 and
`E(B_3) = 1.15` at `n = 6`; M4 0.35–0.98 and 1.19); remainder ratio in (2) (mine 0.454, M3 0.4998); weak flux
stable with `n^2 M(0)` proportional to the flux; strong flux unstable.

### 10.2 What the first referee has that I do not
* M3 constructs an explicit filling of the constant abelian field at cost of order `f^{3/2} R^3` (gauge
  `g_1`, null-homotopy `H(s, theta)`, collar) and checks it numerically up to `41^4` sites. I only observed
  the instability by cooling. Theirs is the stronger evidence for (1).
* M3 audits `wilson-boundary.md` (including the calibration proof that weak flux is the absolute minimiser,
  i.e. the necessity of `n^-2`) and the quotient obstruction; M4 audits §4 of that file too. I did not open it.
  My "NOT EXAMINED" for the `n^-2` half of the ledger sentence is therefore answered by M3/M4: CORRECT for
  defining SU(2), with the presentation caveats M4 lists.
* M3 and M4 run U(1) contrasts (flux protection, monopole line) that show simple connectivity is necessary.
  I argued this only heuristically.
* M3 states precisely why the continuum analogue fails (no continuity of frames, relative Chern number not
  part of the data). I made the same observation in one sentence.
* M3 (following the internal curvature audit) notes that the substitution in curvature (8) needs `K >= 20`,
  while the statement says `K >= 16`. I had verified the range condition `10L <= KL/2` without flagging that it
  contradicts the literal "16". It is harmless (`K` is existential) but it is a wording error I missed.
* M3 observes that every interface cell of dimension `< 3` lies in an interface 3-face (the `2^k` boxes around
  a codimension-`k` cell form a connected adjacency graph, so a selected and an unselected one share a 3-face
  through the cell). I had treated isolated lower-dimensional interface cells as a possible case and checked
  that the construction survives them; in fact they do not occur.
* M4 covers three further results (WE, MC and the "only if" half) outside my assignment.

### 10.3 What I have that the first referee does not
* **Size of the constants.** M3 says the DF/WF constants are ineffective; M4 says `C_G >= 2K^2` with `K`
  "large" and that the bound is informative only for `n >= n_0(G)`. Neither estimates how large. Section 6
  item 1 and `constant_size.py` do: `K >= 10^3.8` under assumptions no proof could meet (`C = 1`), and of the
  order of `10^300` for a filling constant of 100. M4 makes the analogous point quantitatively for WE and MC
  (`beta >= 10^301`) but not for WM. I regard this as the main thing a reader of the boxed theorem is not told.
* **Mechanical test of the loop-contraction step** (8.7) for the cube boundaries and for the 5-dimensional
  complex with the bottom removed. M3 reconstructed the argument (correctly, and in the same form as my H12)
  and says the rounding conventions were "not enumerated".
* **Centre-vortex boundary** (8.6 c): a second family saturating `n^-2`, with a one-line deterministic
  lower bound in every 12-plane.
* **A local minimiser that is not global** (8.6 b, `n = 4`, `f = 0.15`) with interior energy 10.4. M4 also
  saw annealing end above the uniform action (its experiment D, `kappa = 0.4`, `n = 7`); I add the explicit
  reading that the "approximate minimiser" language of the filling file must be understood globally.
* **Exact enumeration of the averaging constants** in F14 and of the radii/recursion in F16.
* A dense numerical check of the diamagnetic bound (6) and of the commutator formula for `B` in all form
  degrees (M3 checked the first variation, remainder, cube identity and Caccioppoli identity).

### 10.4 Disagreements
None on any verdict. Two differences of emphasis:
1. M3 rates the healing lemma "medium-high for the written proof" and the pull-back paragraph as the thinnest
   part. After the mechanical test I am somewhat more confident in exactly that paragraph (high), and I would
   instead single out healing §4 "Local versions" as the least-scrutinised text (see 10.5).
2. M4 writes "CORRECT given its inputs" for WM with overall confidence "medium-high because it stands or falls
   with WF (1)". Having checked WF (1) and WC (4), (6), (7) myself in the same pass, I put the confidence in
   WM at high. This is two readings by the same model family, so the agreement is correlated evidence; what is
   independent is that the two passes were made without sight of each other and with different numerics.

### 10.5 Internal reviews (`ym/reviews/`) and provenance
Read after everything above: `wilson-moments-audit.md` in full; of `wilson-filling-audit.md`,
`wilson-ground-independent.md`, `wilson-curvature-audit.md`, `wilson-curvature-independent.md`,
`plaquette-healing.md`, `plaquette-audit.md`, `wilson-logfree-independent.md` only the disposition paragraph
and the section headings. I therefore rely on M3/M4 for the detailed comparison with those seven and record
only what I saw myself.

* `wilson-moments-audit.md` re-derives the same chain as my W1–W17 and agrees at every point. It caught one
  thing I had not articulated: a single `-1` link in defining SU(2) gives six non-zero plaquette costs and
  zero projected curvature, so `|F|` does not control the chord globally and the last step must go through
  the chart on `D`. (I used the chart on `D` in W15 without noting why a global comparison would fail.) It
  missed nothing that I found, except that it does not quantify `K`.
* **Hash mismatch between audits and committed proofs.** Each of the three Wilson proof files has exactly one
  commit, and its bytes are not the bytes the internal adversarial audit examined: filling audit `9e01c864…`
  against committed `59017b98…`; curvature audit `2e8d68b3…` against committed `38f91029…`; moments audit
  `35693241…` against committed `be92e553…`. The proof files disclose this ("records the pre-review proof
  hash"), and the moments audit does list the *committed* hashes of the filling and curvature files as its
  inputs. But the pre-review texts are not in the repository, so what changed between audit and commit cannot
  be reconstructed, and the label "analytically reviewed" in the headers refers to a text that no longer
  exists. The three external readings (M3, M4, this one) are of the committed bytes, which closes the gap in
  practice.
* **Healing §4 was extended after its audit.** `git diff 90f38ca 406ad25` shows that the paragraphs "Local
  versions for simultaneous comparisons" and "If needed one can perturb each replaced link…" were added after
  the version (`33555362…`) examined by `plaquette-audit.md`. Neither M3 nor I checked them beyond their
  structure (H16). They are not used by the filling, curvature or moments files, but they are used by the
  project's later "signed expansion" comparisons, which are outside this track. This is the one piece of the
  four files that I would flag as not yet independently read at the level of the rest.

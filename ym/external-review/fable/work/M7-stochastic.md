# Track M7 — Langevin obstructions for the bare Wilson measure: independent audit

Reviewed commit `c9669cc763c3d613305dfeec9759d7e3b05e153e` (branch `research/yang-mills`, checked with
`git rev-parse HEAD`). Reviewer: Claude (Fable 5.2), 17 December 2026. Wall-clock time about 65 minutes.

**Files read.**

| File | Coverage |
| --- | --- |
| `ym/reviews/lsi-claim.md` (ledger BS, primary) | fully; §1 and the revision trail first, then §§3–6 after my own attempt |
| `ym/proofs/star-band.md` (ledger SB, primary) | fully; §1 first, §§2–5 after my own attempt |
| `ym/reviews/bare-star-information.md` | §§1–2 fully (lines 1–80); §§3–6 not read |
| `ym/experiments/star_tensor.py` | fully, and run |
| `ym/reviews/lsi-claim-audit.md`, `star-band-independent.md`, `star-band-audit.md` | fully, only after my own assessment |
| `ym/reviews/stochastic-frontier.md` | fully, as context only (not audited; it concerns resampling tests, not the star) |
| `ym/LEDGER.md` rows BS, SB; `STATUS.md` line 17 | read |
| External: ai.viXra 2602.0041v2 PDF (downloaded, SHA-256 `0ec6b80c06bb…99504`, 24 pp.) | abstract, conventions, §1, Thm 2.1, end of §5.5, §6.1–6.2, §7, end of App. A read; the rest not |
| External: Eriksson, AIRR `ARR-2026-1EK8XY3VEJ9J78K0` v1 PDF (downloaded, SHA-256 prefix `a86e819be0ad334b`) | intro, Thms 1.2–1.3, open problems, references read; proofs not |
| External Lean, `~/.cache/ym-research/OpenAI-YM-20261104/lean` (read-only) | `YangMills/LatticeFields.lean` 1–70, `YM/RG/Block.lean` 20–70, lemma statements `patch_dep`, `site_dep`, `connector_dep` in `YM/Push/GRID_APPROXIMATION/Cone.lean`; nothing built or run |
| Web pages opened: ai.viXra abs page of 2602.0041, AIRR `ARR-2026-3TG8KQ8WTF9M4SP7` v2 page, arXiv abs pages 2610.35286, 2204.12737, hep-lat/0209138 | through a fetch tool that returns a machine summary; quotations below from those pages are therefore second-hand |

## Summary table

| Ledger ID / result | Precise statement | Verdict | Dep. class | Substance | Confidence | Remaining concerns |
| --- | --- | --- | --- | --- | --- | --- |
| BS(i): tilt bound, `lsi-claim.md` (1), and mixed form `star-band.md` (6) | Periodic rectangular 4D lattice, all periods ≥ 2, any compact G ⊂ U(n), any set F of distinct plaquettes, 0 ≤ u_p < 1: μ_β exp(Σ_F u_p β s(U_p)) ≤ Π_F (1−u_p)^{−n²}, uniformly in β and volume | CORRECT (every step reconstructed independently; standard trace-ideal facts taken as known) | A | A real, if modest, estimate (Gaussian-kernel domination inside a transfer-matrix Hölder argument; removes the even-side requirement of chessboard estimates) | medium-high | Proof in the file is a sketch that cites `wilson-strip-moments.md`, which I did not read; I rebuilt the argument instead |
| BS(ii-a): star gap bound, (3) | SU(n), n ≥ 5, all periods ≥ 2, β ≥ β₀(n): α_inv ≤ λ_inv ≤ C_n β^{6n²+2} exp(−β m_n/n), m_n = n cos(2π/n) − (n−2) cos(π/(n−2)) | CORRECT | A | Routine for an expert once the single-plaquette well is known; the single-plaquette well is classical (Bachas–Dashen 1982) and the lattice Rayleigh bound was published three days before the project's review by the external author (see §"Prior art") | high | none mathematical |
| BS(ii-b): cube-boosted bound (3a) and "exponent > 2 for n ≥ 10" | Periods ≥ 3: λ_inv ≤ C_n β^{22n²+2} exp(−β(m_n+4J_n)/n); with β/log D → 11n²/(12π²) this is D^{−11n(m_n+4J_n)/(12π²)+o(1)}, and the exponent exceeds 2 iff n ≥ 10 | CORRECT (analytic steps checked; all numbers recomputed) | A for (3a); B for the trajectory statement (needs only β/log D → b) | Same rate formula as Eriksson's Δ₄(N) = m₁ + 4Δ_cube; new here is only the absence of divisibility conditions and the n ≥ 10 arithmetic | high | Purely asymptotic: with the proven prefactor the bound falls below D^{−2} only for D > 10^{6·10⁴} (exact J₁₀) or 10^{10⁷} (the document's loose J). "n ≥ 10" is the threshold of this proof, not of the phenomenon (possible range n ≥ 8) |
| `lsi-claim.md` (4): winding (toron) bound | All n ≥ 2, L ≥ 3, β ≥ C_n L³: λ_inv(L⁴,β) ≤ C_n/L², aΔ_transfer ≤ C_n L/β (all flux sectors) | NO ERROR FOUND (argument followed in outline; the strip estimate it imports was not examined) | A | Known small-volume physics (torons / Polyakov loops) made rigorous; outside the matched regime | medium | Outside ledger row BS; regime β ≳ L³ is disjoint from the continuum trajectory |
| "Challenge" to the external log-Sobolev theorem (2602.0041v2, Thm 1.1(i)) | Project: "the stronger lower bound uniform over all sufficiently large inverse couplings … is false" | Supported only for the literal quantifier reading, N_c ≥ 5. Does NOT show the external theorem false in the fixed-β reading that the external paper's own §7.3 and App. A adopt. For N_c ≤ 4 the counterexample (4) lies outside the external paper's implicit volume domain | A | Low: the external claim was already made conditional by its author (v4, 31 July 2026) and retracted (15 Dec 2026), and the same obstruction was published by that author on 13 Dec 2026 | high | The project words this correctly ("literal joint uniformity") but the ledger/STATUS reader can easily over-read it |
| SB: `star-band.md` (1) | n ≥ 5, matched cubes, fixed k: a subspace of dimension ≥ Σ_{j ≤ c log D} C(⌊c′L⁴⌋, j) inside 1_{(0,D^{−a}]}(𝒜)L²_inv on which E[·\|V] has norm o(1); a = 2.0005 for n ≥ 10 | NO ERROR FOUND (every analytic step (2)–(9) and §5 checked; the channel hypotheses on V were checked only against definitions and lemma statements of the external Lean source) | C as stated; in substance B (any observation = local prediction × independent bounded-log-oscillation noise) | Correct but unsurprising: rare local events with exact conditional centring are invisible through a channel with bounded likelihood ratios. The spectral-projection step is handled correctly | medium-high | Constants make the statement vacuous below log D ≈ 8·10⁵ (c < 1.2·10⁻⁶); says nothing about the retained law's own gap or about the physical gap |
| `bare-star-information.md` §§1–2 (inputs used by SB) | Common-seed realisation; likelihood ratio bound e^{±C_k}; shift identity; fixed-p shortcut | NO ERROR FOUND (partly examined: §1 channel and shift, §2 trajectory constant) | C | Supporting | medium | Radius bookkeeping 30(J_k+5)/D_k not rechecked |
| `lsi-claim.md` §3 (frozen-boundary counterexamples), §6 eq. (5) | — | NOT EXAMINED | — | — | — | outside this track |

## Result-by-result

### 0. Which external claim is being challenged

`lsi-claim.md` challenges **ai.viXra.org:2602.0041v2**, "Uniform Log-Sobolev Inequality and Mass Gap for
Lattice Yang–Mills Theory", Lluis Eriksson (independent researcher), dated February 2026 (v2 submitted
2026-02-12 according to the abs page), Theorem 1.1(i) with Remark 1.2. A secondary target is
ai.viXra 2602.0089v1 by the same author (fixed-coupling version; I did not open it). I downloaded 0041v2;
its SHA-256 begins `0ec6b80c06bb`, matching the prefix recorded in the project file.

From the downloaded PDF (pdftotext extraction; line breaks and the displayed formula re-typeset, part (ii)
truncated after its first sentence):

> Theorem 1.1 (Main Theorem). For SU(Nc) lattice Yang–Mills theory on (Z/Lvol Z)^4 with Wilson action at
> β = 2Nc/g² ≥ β0 (sufficiently large): (i) (Uniform LSI; see Remark 1.2 for provenance) There exists
> α∗ > 0, depending on Nc and β0 but not on Lvol, such that for all gauge-invariant f ∈ L²(µβ):
> Ent_µβ(f²) ≤ (2/α∗) ∫ |∇f|² dµβ. (ii) (Mass gap; unconditional) The transfer matrix T has spectral gap
> ∆phys ≥ c(Nc, β0) > 0, uniformly in Lvol.

Conventions there: S_W = β Σ_P (1 − Re tr U_P / N_c), metric ⟨X,Y⟩ = −2 tr(XY), Dirichlet form
E(f,f) = Σ_ℓ ∫ ‖∇_ℓ f‖² dµ_β (its eq. (27)–(28)), no factor of β or volume. This is the same measure and the
same form as the project's, up to the fixed factor 2n between the two metrics.

Standing of the target (all verified on the cited pages, via the summarising fetch tool):

* It is a non-peer-reviewed author preprint on an AI-preprint server.
* v4 (2026-07-31) retitles it "…: A Conditional Reduction" and states that the LSI needs an unproved
  hypothesis H-XSD and the mass gap additionally H-DOB.
* AIRR `ARR-2026-3TG8KQ8WTF9M4SP7` v2 (2026-12-15), by the same author, says the four-dimensional
  volume-uniform LSI and mass-gap claims "are explicitly retracted".
* AIRR `ARR-2026-1EK8XY3VEJ9J78K0` v1 (2026-12-13), by the same author, already proves the star
  obstruction (see "Prior art" below).

So on 16 December, when `lsi-claim.md` was written, the claim under challenge had been withdrawn by its own
author, who had also published the counterexample mechanism. The project file records all three facts in
its revision trail and in §4; the ledger row BS does not.

### 1. Classical input (Question 1)

**Statement-first, before reading §4.** For Y = z e^X with z = e^{2πi/n}, X traceless skew-Hermitian,

s(z e^X) = (1 − cos(2π/n)) + cos(2π/n) ‖X‖²/2 + sin(2π/n) Im Tr(e^X)/n, and Im Tr(e^X) = O(‖X‖³).

Hence z is a strict local minimum of the one-plaquette function s on SU(n) iff cos(2π/n) > 0, i.e. n ≥ 5;
for n = 4 the quadratic term vanishes and the cubic term −Tr(H³)/(6n) (X = iH) has both signs, so z is a
degenerate saddle; for n = 2, 3 it is a maximum. Multiplying one link by z multiplies its six plaquettes by
z^{±1} and leaves the others unchanged, and the 12 cubes through the link each contain two of the six faces
with opposite orientation, so the Bianchi identity is respected. The total action is a sum of one-plaquette
terms each sitting at a local minimum, so the star is a local minimiser of S with value

A_n = 6(1 − cos(2π/n)) = 12 sin²(π/n)

(not strict: gauge orbits and, on a torus, constant commuting holonomies are flat directions exactly as at
the vacuum). The critical points of Re Tr on SU(n) have eigenangles in {θ, π−θ}; the index-one saddle
between z and 1 has n−1 angles π/(n−2) and one angle π − π/(n−2), giving the one-plaquette barrier

m_n/n, m_n = n cos(2π/n) − (n−2) cos(π/(n−2)) (m_5 = 0.0451, m_10 = 0.6991).

Moving the star link alone through that saddle costs 6 m_n/n. I showed by hand that this configuration is an
index-one critical point of the full lattice action: the Hessian is Σ_p Q_p(curl A) with Q diagonal in
matrix units, the only negative stiffness is in the Cartan direction diag(1,…,1,−(n−1)) on the six star
faces, with |κ₋|/κ₊ = cos(π/(n−2))(n−2)/n < 1, and the Bianchi constraint in the 12 star cubes (octahedron
graph Laplacian, smallest non-zero eigenvalue 4) makes the form positive on the codimension-one subspace
where the six face fluxes are not all equal. So the true mountain-pass height Δ_true satisfies

(m_n + 4 J_n)/n ≤ Δ_true ≤ 6 m_n/n,

the lower bound being the project's (3a) geometry. The numerics below support Δ_true = 6 m_n/n for SU(5)
(evidence, not proof).

**Role of the four adjacent cubes.** Each star face lies in four 3-cubes; each of these contains exactly
one other star face (the four non-coplanar ones) and four non-star faces, and the 16 non-star faces are
distinct when all periods are ≥ 3. If one star face reaches the rim of the well while its partner in a
cube stays within angle g of z, the Bianchi identity forces the four non-star faces of that cube to carry
total angle ≥ δ − g, costing ≥ 4(1 − cos((δ−g)/4)) in trace units. Minimising partner cost plus this gives
J_n per cube. The cubes therefore raise the provable lower bound on the action of the exit collar from
m_n/n to (m_n + 4J_n)/n. They do not change the well, its action, or the test function.

**Is this the known metastability?** Yes. Local stability of plaquettes at non-trivial centre elements for
the fundamental Wilson action with N ≥ 5 is the mechanism of Bachas and Dashen, "Phase transitions and
local minima of the action", Nucl. Phys. B 210 (1982) 583–597 (title and pages taken from the reference
list of the Eriksson 13 Dec paper; original not opened). Greensite and Olejník, "Center Vortices at N > 4
Colors", arXiv:hep-lat/0209138 (abs page opened) state that centre vortices are stable classical solutions
of the Wilson action for any N > 4. The associated first-order bulk transition for SU(5) is Creutz,
"Phase transition in SU(5) lattice gauge theory", Phys. Rev. Lett. 46 (1981) (OSTI record found; page
number unverified). From memory, unverified: the Bhanot–Creutz fundamental–adjoint phase diagram, Z_N
monopole/vortex condensation pictures (Halliday–Schwimmer, Brower–Kessler–Levine), and the strong
hysteresis at the bulk transition for N ≥ 5 reported by Lucini, Teper and Wenger.

### 2. BS(i): the tilt bound (1)

**Statement.** μ = Z^{-1} e^{−βΣ_p s(U_p)} dHaar on a periodic rectangular lattice, periods ≥ 2, G ⊂ U(n)
compact, D₀ = 2n² (the file calls it D; this clashes with the mesh count D_N). For 0 ≤ u < 1 and distinct
plaquettes F: μ exp(uβ Σ_F s) ≤ (1−u)^{−D₀|F|/2}. Constants independent of β, volume, shape.

**Statement-first.** Equivalent to Z(β′ on F)/Z(β) with β′ = (1−u)β. Differentiating in u, the claim is
implied by, and essentially equivalent to, ⟨s_p⟩ ≤ n²/β_p for every plaquette under every inhomogeneous
Wilson measure: an equipartition-type upper bound. Plausible (true value at large β is about
(dim G)/(4β) per plaquette in 4D). Limits: β → 0 trivial; u → 1 right side infinite; a restriction of the
vacuum ball gives only (Cβ)^{…}, i.e. a log β loss per face, so a genuine argument is needed. Chessboard
estimates would give it on even tori.

**Proof check (`lsi-claim.md` §4, first five paragraphs).** I reconstructed it:

1. e^{−βs(U_p)} = e^{−β‖x−y‖²/2} with x, y products of two links, a Gaussian kernel on M_n(ℂ) ≅ ℝ^{2n²}.
   Ratio of Fourier transforms at β(1−u) and β is (1−u)^{−n²} exp(−u|ξ|²/(2β(1−u))) ≤ c := (1−u)^{−n²}.
   Restricting to measures carried by G gives k_{β′} ≤ c k_β as positive kernels on L²(G) (Bochner). ✔
2. Tensor over spatial bonds and project on gauge invariants (the kernel commutes with the gauge action):
   0 ≤ H_j ≤ c^{t_j} H. ✔
3. Z_tilt = Tr Π_j (M_j H_j M_{j+1}); Hölder in Schatten classes gives
   ‖M_j H_j M_{j+1}‖_q ≤ ‖M_j H_j^{1/2}‖_{2q} ‖H_j^{1/2} M_{j+1}‖_{2q}, and
   ‖M_j H_j^{1/2}‖_{2q}^{2q} = Tr (M_j H_j M_j)^q ≤ c^{q t_j} Tr (M_j H M_j)^q = c^{q t_j} Z_j. ✔ (q ≥ 2, H
   Hilbert–Schmidt.)
4. Z_j is the same lattice with the spatial marks of slice j copied to all q slices and no mark using the
   transfer direction; induction on the number of directions used by marks gives Z_j/Z ≤ c^{q s_j}; the
   1/q root cancels the replication. ✔ Terminates in at most three steps.
5. The same proof with one constant per mark gives the mixed form (6) of `star-band.md`. ✔

No step failed. I did not check the cited `wilson-strip-moments.md`.

**Numerical sanity check** (exact character expansion, 2D tori, U(1) and SU(2); the proof is dimension
independent but this is not the 4D statement): 440 cases, all satisfy (1); see "Scripts run".

### 3. BS(ii): the star test (3) and the cube bound (3a) (Question 2)

**Statement-first.** With f a gauge-invariant cutoff of the event "all six faces around a link lie in the
z-well", Var f ≈ μ(well) and E(f) ≲ β² μ(collar), so λ ≤ C β² μ(collar)/μ(well) ≈ e^{−β·(collar excess)}
times entropy factors. I expected an exponent between m_n/n and 6m_n/n, and that controlling the entropy
factors uniformly in volume would be the only real work.

**Step-by-step.**

* Well B = {eigenangles in (−r, r), r = π − π/(n−2), summing to 2π}: open, conjugation invariant, contains
  z. Claims Σcos θ_i ≤ n cos(2π/n) on B̄ and ≤ (n−2)cos(π/(n−2)) on ∂B: checked (tangent-line majorant of
  cosine at b = (2π−t)/(n−1); φ(t) = cos t + (n−1)cos b strictly decreasing on (2π/n, r); the −r boundary
  case loses an extra 2 sin(b_*)(π − b_*)). Equality at the top only at z. ✔ The rim of B passes exactly
  through the index-one saddle of §1, so m_n/n is the exact one-plaquette barrier.
* Test function f = Π_{six faces} min(1, β d_G(U_p, B^c)), faces oriented along the link. Gauge invariant
  because B and d_G are conjugation invariant and each U_p transforms by conjugation. ✔ Lipschitz;
  |∇f|² ≤ 54β² (6β on the centre link, β on each of 18 others). Gradient supported where all six faces are
  in B̄ and one is within 1/β of ∂B. ✔
* Numerator: there Σ_F s ≥ 6s(z) + m_n/n − C/β; Markov with (1) at u = 1 − 1/β gives probability
  ≤ C β^{3D₀} e^{−β(6s(z)+m_n/n)}. This is how the entropy of the collar is controlled uniformly in volume,
  at the price of a power β^{6n²}. ✔
* Denominator: A = {six faces in a small ball at I}, μ(A) ≥ 1/2 for β ≥ β₀(n) by (1). Shifting the link by
  z or z^{-1} maps A into {f = 1}; the two images have equal mass (complex conjugation symmetry); by
  convexity the mean density ratio is ≥ exp(−β s(z) Σ_F Re Tr U_p / n) ≥ e^{−6βs(z)}. I verified
  [s(zU) + s(z̄U)]/2 − s(U) = s(z) Re Tr(U)/n. Hence Var f ≥ μ(zA)μ(A) ≥ e^{−6βs(z)}/4. ✔ (The well is
  softer than the vacuum, stiffness cos(2π/n) instead of 1, so its entropy helps; no determinant ratio
  is needed.)
* (3): α_inv ≤ λ_inv ≤ C_n β^{3D₀+2} e^{−βm_n/n}. ✔
* (3a): d₊(g) = φ(2π/n) − φ(2π/n + g) increasing from 0 to m_n ✔; γ(U) = largest absolute principal
  eigenangle is subadditive ✔; excess of a face in B̄ ≥ d₊(min(γ(z^{-1}U), δ)), including the
  negative-deviation case (second-variation argument, then 2 sin(2π/n)[(n−1) sin(g/(n−1)) − sin g] ≥ 0) ✔;
  Bianchi in each of the four cubes with the two central factors cancelling ✔; four-angle averaging ✔;
  22 marks cost β^{11D₀} ✔. Result: λ_inv ≤ C_n β^{11D₀+2} exp(−β(m_n+4J_n)/n). ✔
* Trajectory: I confirmed in the external Lean file that `WilsonData.running` asserts
  β(N,p)/log(1/mesh_N) → 2·`wilsonOneLoop` uniformly in p, with `wilsonOneLoop` = 11·casimir/(48π²) and
  casimir = 2n² for the normalised trace form. So b = 11n²/(12π²), which is also the textbook one-loop
  value for β = 2n/g². This is a hypothesis (a structure field) of the external construction, not something
  proved here; for the estimate one needs only β/log D → b.

**Constants recomputed** (script `m7_constants.py`, output below).

* ξ_n = b A_n = 11 (sin(π/n)/(π/n))²: ξ_5 = 9.6265 (> 9.6 ✔), ξ_10 = 10.6428 (> 10.64 ✔), increasing to 11.
* m_10 = 0.699134 (> 0.699 ✔), δ_10 = 27π/40 = 2.12058 ✔, Taylor bounds 0.2651 and 0.2637 (> 0.26 ✔),
  1/8 − π²/1536 = 0.11857 ✔, 0.26·0.118·2.12²/0.378 = 0.36478 (> 0.364 ✔), 110·(0.699 + 4·0.364) = 237.05
  > 24π² = 236.8705 ✔, exponent ≥ 237.05/(12π²) = 2.00152 ✔. So 2.0005 is a legitimate value.
* Exact J_10 = 0.42143, so the true exponent of (3a) at n = 10 is 2.2150, not just 2.0015. At n = 9 it is
  1.7223 < 2, so n ≥ 10 is exactly the threshold of formula (3a) (the internal audit says the same).
* η: the infimum of (s(Y) − s(z))/s(z^{-1}Y) over B̄ is about 0.395 at n = 10 (search), so η = 1/4 is safe;
  with the document's upper bounds for r − α my values of cos α − sin α·F are 0.284 (n = 10), 0.359 (11),
  0.354 (12), 0.457 (14), 0.275 (15), all ≥ 1/4. ✔ η·l = 2.05, ξ − (1−η)h = 4.3428. ✔
* Random sampling of B̄ (200 000 points per n, n = 5…20) found no violation of the three angular
  inequalities.

**What the exponent can and cannot be.** Exponents b·(barrier) for the three relevant barriers:

| n | b m_n/n (3) | b(m_n+4J_n)/n (3a) | 6 b m_n/n (single-link saddle) |
| --- | --- | --- | --- |
| 5 | 0.021 | 0.101 | 0.126 |
| 6 | 0.096 | 0.403 | 0.574 |
| 7 | 0.208 | 0.800 | 1.246 |
| 8 | 0.342 | 1.247 | 2.054 |
| 9 | 0.491 | 1.722 | 2.947 |
| 10 | 0.649 | 2.215 | 3.896 |
| 12 | 0.983 | 3.232 | 5.896 |

The last column bounds from above what any test function localised on one star can deliver (Arrhenius
heuristic: no local test can beat the mountain pass, and the single-link saddle is a pass). Consequences:
(a) for 5 ≤ n ≤ 7 the star cannot push the gap below D^{−2} by this mechanism at all; (b) the threshold of
the phenomenon lies in 8 ≤ n ≤ 10, and "n ≥ 10" is an artefact of the provable collar bound; (c) for
n = 5 the well is extremely shallow (total barrier 0.054 against a star action of 4.15), so the bound is
D^{−0.10}.

**Is "beats inverse mesh-count squared" meaningful?** The comparator is the project's own "nominal
diffusive scale". It is natural: stochastic-quantisation time has dimension length², so a continuum
relaxation rate of order (physical mass)² becomes, in the project's normalisation (generator Δ − β∇S·∇,
no division by β), a lattice rate of order β (m a)² ≈ D^{−2} log D. Free-field modes of physical wavelength
relax at exactly that rate. So "gap < D^{−2.0005}" says that for n ≥ 10 the full L² Langevin gap of the bare
measure is set by a lattice artefact and not by the physical scale. Three qualifications:

1. I found nothing in the literature that requires or asserts a Langevin gap ≥ c D^{−2} along a continuum
   trajectory. The rigorous results I could verify are fixed-coupling: Shen–Zhu–Zhu (arXiv:2204.12737,
   strong coupling, |β| < 1/(16(d−1)) in their normalisation) and Piazza–Shen (arXiv:2610.35286, 2D, every
   fixed β, constant depending on β and N). The external 0041v2 itself disclaims any continuum scaling
   (its §7.2 item 2 and §7.3). The comparison therefore refutes no published statement.
2. It is asymptotic to an extreme degree. The proven prefactor is β^{11·2n²+2} = β^{2202} at n = 10; with
   the exact J₁₀ (margin 0.215) the right side of (3a) drops below D^{−2} only when log D > 1.4·10⁵
   (D > 10^{62 000}), and with the document's own bound (margin 0.0015) only when log D > 2.8·10⁷. The
   prefactor is a proof artefact, but the theorem as proved has no content at any lattice that could be
   simulated or that corresponds to a physical scale ratio.
3. The star is a single-link defect. It is metastable only for dynamics that move continuously on the
   group manifold. One heat-bath update of that link removes it with probability close to one, as the file
   itself notes ("A link resampling jump can cross the barrier"). In fact the single-link conditional
   density ∝ exp(β Re Tr(U·staples)/n) with vacuum staples already has secondary maxima at centre elements
   for n ≥ 5, so the obstruction is present in the one-site conditional measures and is not a collective
   effect.

**Errors or gaps found.** None in the mathematics. Presentation: the symbol D is used both for 2n² and for
the mesh count in the same section; (3a) should carry the caveat in item 2 next to the claim.

### 4. The log-Sobolev challenge (Question 3)

Hypothesis-by-hypothesis comparison of the obstruction (3) with 0041v2 Theorem 1.1(i):

| Hypothesis of the external theorem | Obstruction (3)/(3a) | Match? |
| --- | --- | --- |
| Group SU(N_c), any N_c | defining SU(n), n ≥ 5 only | subset: nothing for N_c = 2, 3, 4 |
| Lattice (ℤ/L_vol ℤ)⁴; its Thm 2.1 assumes L_vol divisible by L_RG^{n_max} "for simplicity" | every period ≥ 2 (≥ 3 for (3a)), no divisibility | yes |
| Wilson action β Σ(1 − Re tr U_P/N_c), β = 2N_c/g² | identical | yes |
| β ≥ β₀ sufficiently large | β ≥ β₀(n), β → ∞ | yes, same regime (weak coupling, d = 4) |
| Dirichlet form Σ_ℓ∫‖∇_ℓ f‖² dµ, metric −2tr(XY), no β | same, metric differs by the factor 2n | yes |
| gauge-invariant f | the test function is gauge invariant | yes |
| Conclusion: α_* "depending on N_c and β₀ but not on L_vol" | α_inv ≤ C β^{6n²+2} e^{−βm_n/n} → 0 as β → ∞ | contradiction only if α_* is uniform in β ≥ β₀ |

So everything matches except the reading of the quantifier on β, and that is decisive.

*Literal reading* (one α_* for all β ≥ β₀): refuted by (3) for N_c ≥ 5 at every admissible volume. For
N_c ≤ 4 the project uses (4), which needs β ≥ C L³ while the external Theorem 2.1 implicitly needs
L ≥ L_RG^{n_max(β)} with n_max ∝ β, i.e. β ≲ log L. The two requirements are incompatible, so for the
physically central groups SU(2), SU(3) the project has no counterexample inside the external paper's own
domain. The file concedes this ("may exclude the small boxes in (4)") but its sentence "the literal joint
uniformity … fails at every rank" drops the caveat.

*Rescue attempt.* The external paper itself says the constant depends on the coupling. Verbatim from the
downloaded PDF:

> §7.3: "This scaling would follow if one could track how the LSI constant α∗ depends on β through
> Balaban's RG. Specifically, the terminal-scale LSI constant αterm ≥ (Nc/4) e^{−Mterm} (Theorem 4.1), where
> Mterm = O(1/γ), is exponentially small in 1/γ …"
>
> Appendix A: "Since β0 is fixed in Theorem 1.1, this dependence does not affect the uniformity of α∗ in
> Lvol. It does affect the quantitative value of α∗ (and hence of ∆phys), which decreases as β0 increases"
>
> Remark A.2: "the polymer derivative constant grows with β … does not affect the positivity of α∗, only
> its quantitative value."
>
> §7.2: "Our bound gives mphys ≥ c′ · ΛQCD at each fixed a, but we do not prove uniform bounds as a → 0."

The author writes β₀ where he means the working coupling. The intended theorem is: at each fixed weak
coupling, an LSI uniform in volume with a constant that deteriorates as β grows. Under that reading the
star bound is fully compatible with the theorem; an upper bound e^{−βm_n/n} on a β-dependent constant
contradicts nothing, and the external text even anticipates exponential smallness. None of (3), (3a), (4)
bears on a fixed-β, volume-uniform LSI. I looked for an obstruction to the rescued statement and found
none: at fixed β the star gives a fixed positive upper bound; the winding modes need β ≳ L³; phase
coexistence at the bulk transition concerns one value β_c, presumably below the stated range (expectation,
not checked).

**Conclusion on Question 3.** The obstruction shows that a constant uniform in β is impossible for
N_c ≥ 5. It does not show that the external theorem, as its author evidently meant it, is false. That
theorem fails to be established for a different reason, namely gaps in its proof (catalogued in
`lsi-claim.md` §2, which I did not audit), and its author has withdrawn it. The project's wording
("literal joint uniformity", and "Neither (3) nor (4) rules out the weaker fixed-β conclusion") is
accurate; what is missing is the observation that the literal reading is contradicted by the external
paper's own text, which makes the "refutation" one of a misprint-level quantifier rather than of a claim
anyone defended. The internal audits did not record this.

### 5. SB: `star-band.md` (Question 4)

**Statement in my words.** Fix n ≥ 5 and a retained depth k. For each N > k and period index p let
L = P_p D_N, β = β_{NpN}, μ the bare Wilson law, 𝒜 ≥ 0 the self-adjoint operator of the form
E(f) = μ Σ_links |∇f|² on gauge-invariant L²(μ) (minus the Langevin generator), V the entire level-k field
produced from the parent by the external noisy blocking history, and ℛf = E[f(U) | V] under the joint law.
Hypotheses: (H1) β/log D_N → b uniformly in p; (H2) a realisation in which, given the parent and all seeds
except the last independent group noises, the retained links are independent, each with a density of
log-oscillation bounded uniformly at fixed k, and each prediction reading the parent only within O_k(1)
retained sites. Conclusion: there are c, c′, a > 0 such that for all large N, uniformly in p, some subspace
H ⊂ Ran 1_{(0,D^{−a}]}(𝒜) has dim H ≥ Σ_{j=1}^{⌊c log D⌋} C(⌊c′L⁴⌋, j) and ‖ℛ|_H‖ = o(1); a = 2.0005 is
allowed for n ≥ 10. Constants depend on n and k.

**What V and ℛ are, and what is assumed.** In the external Lean source the one-step kernel is
`density β U V = Σ_t likelihood U t · noise β (prediction U t) V` with
`noise β Q V = Π_b Z^{-1} exp(−β·penalty·price(V_b Q_b^{-1}))` (`YM/RG/Block.lean` 44–67): tags are drawn
with local masses, a prediction Q is formed, and each retained link is Q_b times an independent group noise
with a Wilson-type density. The project's "common-seed realisation" draws the tags from independent
uniforms; the locality lemmas `site_dep`/`connector_dep` (equal windows give equal frames, masses and
connectors) are present in `Cone.lean` as stated. I confirmed these definitions and lemma statements only;
I did not verify the radius bookkeeping, the composition over N − k steps, or the bound
b = κβ_{Np,k+1} ≤ 2κβ̂_{k+1}. Dependency class C as written. Mathematically the theorem needs nothing
specific to that construction: any observation of the form "local function of the parent times independent
noise with bounded likelihood ratios" would do (class B).

**Statement-first attempt.** I expected: (i) local functions d_e that are centred conditionally on all
other links, so that products over separated links are orthogonal both in L² and for the form; (ii) the
posterior probability of a rare local event seen through a channel with likelihood ratios ≤ e^{C} is at
most e^{C} times its prior, so conditional means are small; (iii) a subspace W with small Rayleigh quotient
on every vector is not inside a spectral projection, but if E(f) ≤ ε‖f‖² on W and f ⊥ 1, then
‖(1−P)f‖² ≤ (ε/ε′)‖f‖² for P = 1_{(0,ε′]}, so P is injective on W and PW inherits the small ℛ-norm. The
proof does exactly this.

**Step-by-step.**

* (2) s(Y) − s(z) ≥ η s(z^{-1}Y) on B̄: identity n(s(Y) − s(z)) = cos α Σ(1−cos u_i) + sin α Σ(sin u_i − u_i)
  with Σu_i = 0 ✔; F(u) = (u − sin u)/(1 − cos u) increasing ✔; η = 1/4 for n ≥ 10 ✔ (numbers above).
* (3) compensated functions: v_e = f_e·χ(b S_e(R_e^{-1}U)) lives in the star well, w g_e = v_e(R_eU)·
  (conditional density ratio) lives near the vacuum, supports disjoint because h/b < A. The substitution
  U_e → zU_e gives E_e d_e = 0 for every configuration of the other links ✔ (this exactness is what makes
  everything else work). (4): Pr_e(v_e > 0) ≤ ρ = exp[−β(A − (1−η)h/b)] ✔, E_e|d_e| ≤ 2√ρ ‖d_e‖_{2,e} ✔,
  D⁴ρ → 0 because ξ − (1−η)h > 4 ✔.
* Orthogonality of the products d_F in L² and in the form, for centres with disjoint enlarged stars ✔
  (a centre in the symmetric difference integrates to zero and no differentiated factor reads it).
* (5) ‖ℛf‖² ≤ C_k D⁴ρ ‖f‖² on the whole span: colouring of retained cells so that affected output sets
  are disjoint; extra conditioning on all other links and seeds only increases the projected norm;
  given that information the cell inputs are independent and the channel is a product over cells; in one
  cell E|u| ≤ [Σ_{j≥1} C(B₀,j)(4ρ)^j]^{1/2}‖u‖₂ by (4), orthogonality and Cauchy–Schwarz, and any posterior
  mean is ≤ L_k E|u|; tensor structure over occupied cell sets gives orthogonal images with norm
  ≤ single-cell factor ✔. This genuinely controls arbitrary linear combinations and arbitrary nonlinear
  predictors, which is the non-trivial point.
* (6) mixed tilts ✔ (see §2). (7) μ d_F² ≥ w^j/2: identity s(z) + s(Y) − s(zY) = s(z)s(Y) − sin α Im Tr Y/n
  ✔, quadratic versus cubic near identity ✔, union bound over 6j faces with j = O(log D) ✔.
* (8) and (9): each undifferentiated factor costs ≤ 2w e^{(1−η)βS_i} after shifting ✔; three contributions
  to Γd_e with rates (m_n+4J_n)/n, ηl/b and ρ ✔; tilts 1−1/β on the distinguished 22 or 6 faces and 1−η
  elsewhere give β^{11D₀+2} once and K_n^j with K_n = 2η^{−3D₀} ✔. Form-orthogonality extends the maximum
  to the span ✔.
* §5: for f in the span, f ⊥ 1 exactly, E(f) ≤ D^{−a−σ}‖f‖², hence ‖(1−P)f‖² ≤ D^{a}E(f) ≤ D^{−σ}‖f‖² for
  P = 1_{(0,D^{−a}]}(𝒜); P injective; ‖ℛPf‖ ≤ (‖ℛ|_{span}‖ + D^{−σ/2})‖f‖ and ‖Pf‖ ≥ (1−D^{−σ})^{1/2}‖f‖ ✔.
  The kernel of 𝒜 is the constants (connected compact manifold, positive smooth density), so no mass sits
  at 0 ✔. The subspace is correctly described as lying in the spectral projection without being invariant.

**Dimension count.** dim = number of non-empty subsets of size ≤ ⌊c log D⌋ of a set of ≥ c′L⁴ separated
centres, by linear independence of the d_F (orthogonal, non-zero by (7)) and injectivity of P ✔. It is
superpolynomial in D only once c log D → ∞.

**Concerns.**

1. Vacuity at any finite scale. K_10 = 2·4^{600}, log K_10 = 832, so c < (2.0015 − 2.0005)/832 = 1.2·10⁻⁶
   and ⌊c log D⌋ ≥ 1 needs log D > 8·10⁵. Below that the asserted subspace is {0}. The statement-first
   internal review (`star-band-independent.md`) obtains much better constants (degree one already gives
   L⁴/256 dimensions), which shows this is a proof artefact.
2. Triviality check. The low band is expected to be enormous for a trivial reason: each of ~L⁴ separated
   links carries an independent slow two-level variable, so roughly 2^{c′L⁴} slow product modes exist; the
   logarithmic degree cap is technical. And each such mode lives on an event of probability ≈ D^{−ξ j},
   ξ ≈ 10.6. Invisibility of events of probability D^{−10.6} per site (D^{−6.6} per retained cell) through a
   bounded-likelihood-ratio channel is what one expects.
3. The theorem does not say the retained law has good functional inequalities, and does not relate 𝒜 to
   the physical Hamiltonian. The file states both limitations.

`ym/experiments/star_tensor.py` — what it checks: a finite probability toy in exact rational arithmetic.
Four three-state "centres" (rare state of probability ≤ 1/64, compensated so the local function has mean
zero), two cells of two centres, an observation channel with a joint noisy parity bit and two weak signal
bits, likelihood ratio ≤ 2. It verifies exactly that (a) the centred products are orthogonal, (b) outputs
of non-empty products stay centred, (c) bound·Gram(input) − Gram(output) is positive semidefinite for the
one-cell 3×3 and the two-cell 15×15 matrices with bound L²((1+4r)^B − 1) = 33/64, and (d) a parity control.
It tests the tensorisation inequality of §3 in a toy; it contains no gauge theory, no Wilson measure and no
spectral statement. Output reproduced below.

### 6. Physical meaning (Question 5)

None for the mass gap, and the project says so each time. Precisely:

* The Langevin generator's L² spectral gap is a worst case over all square-integrable observables,
  including indicators of events of probability D^{−10.6}. The physical mass is the gap of the transfer
  matrix. There is no inequality between the two in the direction that would make a small stochastic gap
  imply a small mass, and stars have density D^{−ξ} per site with ξ > 4, so their expected number in a fixed
  physical volume tends to zero: they are irrelevant in the continuum limit, consistent with universality.
* The obstruction is specific to (i) the fundamental-representation Wilson action, (ii) n ≥ 5 (n ≥ 10, or
  perhaps 8, for the D^{−2} comparison), (iii) diffusive dynamics on the group. It disappears for a
  heat-kernel or Manton-type action with a single well (from memory, unverified that these have no centre
  wells for all n), and for heat-bath dynamics. It says nothing about SU(2) or SU(3).
* What it rules out is one proof strategy: a log-Sobolev or Poincaré constant for the bare Wilson Langevin
  dynamics that is uniform in β (n ≥ 5), or that scales like the diffusive rate D^{−2} along the
  asymptotically free trajectory (n ≥ 10). That such a strategy cannot work for the non-unimodal Wilson
  weight is, in my judgement, something an expert in functional inequalities would expect immediately from
  Bachas–Dashen; I did not find it written as a theorem before the Eriksson paper of 13 December 2026. The
  standard remedy is equally standard: work with a restricted class of observables, a weak Poincaré
  inequality, a conditioned or blocked measure, or a heat-bath form. SB is a statement of this type (the
  stars do not reach the blocked field), which is reassuring for the project's own strategy rather than a
  new obstruction.

### 7. Numerical checks (Question 6) — evidence only

Periodic 3⁴ lattice, numpy, single thread (`m7_star_lattice.py`, `m7_string.py`).

* SU(5), SU(10): star action equals 6(1−cos(2π/n)) to 12 digits; gradient zero; lowest Hessian Ritz values
  ≥ −2·10⁻⁷ (finite-difference noise level), i.e. positive semidefinite; single-link Rayleigh quotient
  6cos(2π/n) as predicted; gradient flow from random perturbations of all links returns to the star action
  up to perturbation scale 0.2 (initial excess action up to 270) and reaches the vacuum at scale 0.4.
* SU(3): Hessian at the star has eigenvalue −4.24; flow goes to the vacuum. SU(4): Hessian is zero to
  second order on the star link (quotient 0.000000), flow goes to the vacuum (cubic instability).
* Single-link saddle: action excess over the star equals 6m_n/n (0.054101966 for n = 5, 0.419480210 for
  n = 10); exactly one negative Hessian eigenvalue (−2.51, −6.33) and none in the deflated run; gradient
  flow from the two sides ends at the star and at the vacuum.
* String method (SU(5), 33 images): from the single-link path, and from that path with every link of every
  interior image randomly rotated (σ = 0.004, initial maximum excess 0.074), the relaxed string has maximum
  excess 0.05409–0.05410, ratio 0.9998–0.9999 to 6m_5/5; a third run with a perturbation ten times the
  barrier (σ = 0.01, initial maximum excess 0.51) relaxes to 0.05407, ratio 0.9995. This
  supports Δ_true = 6m_n/n for n = 5, i.e. the upper end of the bracket, but a string method cannot exclude
  a lower pass far from its starting path.
* A first nudged-elastic-band attempt (inside `m7_star_lattice.py`, flag `NEB=1`) failed: the band broke
  into two pieces sitting in the two minima. Its output is kept in `m7_star_lattice_su5.out` item [6] and
  must be disregarded.

### Comparison with internal reviews (read afterwards)

* `lsi-claim-audit.md` checks the same steps of (1), (3), (3a), does the n = 9 versus n = 10 threshold by
  rational arithmetic, and records the Eriksson 13 Dec priority for "the center geometry, the cube
  expression, shift and stochastic bounds on the indicated divisible sides" and the Bachas–Dashen
  mechanism via Greensite–Olejník. Agreement with my findings on every mathematical point. It caught the
  period-two face coincidence (22 − 1_{L₃=2} − 1_{L₄=2}), which I only handled by assuming periods ≥ 3.
* `star-band-audit.md` and `star-band-independent.md` agree with my reading of §§2–5; both make the
  Rayleigh-quotient-versus-spectral-projection point explicitly, and the audit supplies a counterexample
  showing the product-channel hypothesis cannot be weakened to bounded likelihood ratios alone (I did not
  think of that). `star-band-independent.md` gives the sharper exponent ρ_n > 2.20, matching my 2.215.
* Not found in any internal review: (a) the external paper's own statements that α_* depends on β, which
  undercut the "literal uniformity" target; (b) the incompatibility between (4)'s regime β ≳ L³ and the
  external divisibility L ≥ L_RG^{n_max(β)} is mentioned only as "may exclude"; (c) the upper bracket
  6m_n/n and its consequence that the phenomenon's threshold is between n = 8 and n = 10 and that n ≤ 7
  can never beat D^{−2} this way (the external paper has the bracket; the project files do not use it);
  (d) the size of D at which the asymptotic statements acquire content.
* All three internal reviews are by the same model family as the proofs and largely restate the proof
  steps; they are honest about what they did not verify.

## Prior art relevant to novelty (for the literature tracks)

* Eriksson, "Volume-Uniform Exponential Mixing Collapse, Non-Abelian Bianchi Dimensional Jump, and
  Weak-Coupling Large-N Decay for Multi-Plaquette d-Dimensional SU(N) Wilson Lattice Yang–Mills Theory",
  AIRR `ARR-2026-1EK8XY3VEJ9J78K0` v1, 13 Dec 2026 (PDF opened). Contains: m₁(N) identical to m_n (its
  eq. (1)); the function Φ_N(g) whose minimum Δ_cube(N) is, formula for formula, the project's J_n (its
  eq. (12); its Δ₄(5) ≈ 0.218099 equals my m_5 + 4J_5 = 0.218101); the bracket
  β_FΔ_d(N) ≤ ΔS ≤ 2(d−1)β_F m₁(N); Theorem 1.3 with λ₁ ≤ Cβ_F^K exp(−m₁β_F) for L ∈ 4ℤ and
  ≤ Cβ_F^K exp(−Δ_d β_F) for L ∈ 8ℤ, via a chessboard estimate. Its β_F is β/n. The project's (3) and (3a)
  are the same bounds with the divisibility conditions removed by replacing the chessboard estimate with
  the tilt bound (1). `lsi-claim.md` §4 says so; ledger row BS does not. Not in that paper, as far as I
  read (a text search for "asymptotic", "continuum limit", "lattice spacing" found nothing): the
  asymptotic-freedom arithmetic (n ≥ 10) and anything like SB.
* Bachas–Dashen 1982; Greensite–Olejník 2002; Creutz 1981 (see §1).
* Csáki–Fischer 1963 on maximal correlation of product structures is cited by the internal audit for the
  tensorisation step (not opened by me).

## Things the project claims that the proofs do not support

1. Nothing false was found in the theorems themselves. The over-reach is in how the results are labelled.
2. "Challenge to an external log-Sobolev claim": the proofs refute a β-uniform constant for N_c ≥ 5 only.
   They do not refute the external theorem in the fixed-coupling sense its text adopts, and for N_c ≤ 4 not
   even the literal statement within the external paper's volume domain. The target had already been
   retracted by its author.
3. Ledger row BS presents the star and four-cube bounds without attribution. They are a re-derivation,
   under weaker side conditions, of a result published by the external author on 13 Dec 2026. Under the
   project's own taxonomy the novelty entry should read "corollary", not "new"; the genuinely new item in
   BS is the divisibility-free tilt bound (1).
4. "Beats inverse mesh-count squared at n ≥ 10" and "a = 2.0005" are true only asymptotically, with
   thresholds on D of order 10^{10⁵} or worse under the proven constants; STATUS.md line 17 ("many
   directions below the stochastic cutoff D_N^(−2.0005)") gives no hint of this.
5. SB is described as "independently audited"; the audits are by the same model family, and the
   hypotheses on the retained field rest on an external Lean construction that nobody in this chain has
   independently validated (class C).

## Scripts run (commands + outputs)

All under `ym/external-review/fable/scripts/M7/`, run from that directory with
`OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1`. Full outputs are saved next to the scripts as `*.out`.

**1. `python3 ym/experiments/star_tensor.py`** (project script, from the repository root):

```
exact rational star-tensor regression: PASS
cells=2, centers=4, max centers/cell=2; degrees=1..4
center rare-event cap r=1/64; channel L=2; max exact ratio=8809/4608
non-identical center rare probabilities: A=1/64, B=1/80, C=1/64, D=1/96
arbitrary-combination bound L^2*((1+4r)^B-1)=33/64 (<1)
input products: exact diagonal Gram; all nonempty outputs remain centered
one-cell HS and two-cell 15x15 rational PSD checks: PASS
parity control: agreement=2/3; either individual bit gives uniform parity output
```

**2. `python3 m7_constants.py`** (numpy; saved as `m7_constants.out`). Excerpt:

```
              n       A_n=6s(z)             m_n           delta      J_n(exact)        argmin g             b_n            xi_n       b*m/n (3)  b(m+4J)/n (3a) 6b*m/n (saddle)
              5        4.145898        0.045085        0.837758        0.043254        0.544374        2.321944        9.626542        0.020937        0.101283        0.125622
              6        3.000000        0.171573        1.308997        0.137909        0.535096        3.343599       10.030797        0.095612        0.403020        0.573671
              7        2.259061        0.319344        1.615676        0.227963        0.534258        4.551010       10.281010        0.207619        0.800456        1.245717
              8        1.757359        0.460702        1.832596        0.304462        0.536650        5.944176       10.446053        0.342312        1.247199        2.053870
              9        1.403733        0.587618        1.994662        0.368199        0.540275        7.523098       10.560423        0.491190        1.722298        2.947138
             10        1.145898        0.699134        2.120575        0.421435        0.544289        9.287775       10.642843        0.649340        2.215016        3.896038
             12        0.803848        0.881740        2.303835        0.504451        0.552188       13.374396       10.750976        0.982728        3.231636        5.896368
            100        0.011840        1.853024        3.046704        0.899045        0.615654      928.777517       10.996382       17.210467       50.610984      103.262803
m_10 = 0.6991336836591806 (claimed > 0.699)
delta_10 = 2.1205750411731104  27pi/40 = 2.1205750411731104 (claimed > 2.12)
J_10 exact = 0.4214346619074223 (claimed > 0.364)
110*(0.699+4*0.364) = 237.04999999999998  24 pi^2 = 236.8705056261446
exponent with loose bounds 237.05/(12 pi^2) = 2.001515548534681
exponent with exact J_10 = 2.2150158015521226
xi_5 = 9.62654220091719  xi_10 = 10.642843302025867  (claimed > 9.6 and > 10.64)
n=10: Taylor lower bound for d_+(g)/g^2 on [0,1.3] = 0.265054 (claimed > 0.26)
n=11: Taylor lower bound for d_+(g)/g^2 on [0,1.3] = 0.286253 (claimed > 0.26)
n>=12 (a<=pi/6, last term dropped): 0.26369674637573176
0.26*0.118*2.12^2/0.378 = 0.3647835767195768  0.26*h^2 = 0.43940000000000007
n=10: r-alpha=2.12058 (<2.23), F(ub)=0.89273, cos a - sin a F(ub) = 0.28428 (need >= 0.25)
n=12: r-alpha=2.30383 (<2.45), F(ub)=1.02373, cos a - sin a F(ub) = 0.35416 (need >= 0.25)
n=15: r-alpha=2.48105 (<3.14), F(ub)=1.57080, cos a - sin a F(ub) = 0.27465 (need >= 0.25)
eta*l = 2.05   xi_10-(1-eta)h = 4.342843302025866
   n   max viol A   max viol B  max viol d+  eta_n (est)    cos a
   5   -3.286e-07   -2.322e-07   -6.413e-08      0.10779  0.30902
  10   -8.725e-05   -5.619e-05   -2.861e-05      0.39473  0.80902
  20   -6.249e-04   -5.895e-04   -3.516e-04      0.62606  0.95106
loose (document) 2.0015: margin 0.00152; beta^2202 prefactor is beaten only for log D > 2.816e+07 (D > 10^1.223e+07), ignoring C_n
exact J_10: margin 0.21502; beta^2202 prefactor is beaten only for log D > 1.445e+05 (D > 10^6.276e+04), ignoring C_n
star-band K_n = 2*eta^(-3 d0) = 2*4^600: log K_n = 832.47; c < (a_*-a)/log K_n = 1.220e-06; degree >= 1 needs log D > 8.197e+05
```

(J_∞ = 5(1 − cos(π/5)) = 0.954915 by hand, equal to the external paper's Δ_cube(∞).)

**3. `~/.cache/ym-research/ym-venv/bin/python m7_tilt_2d.py`** (mpmath):

```
U(1): 220 cases, all satisfy (1); worst log(lhs)/log(rhs) = 0.58239214  (must be <= 1; Gaussian large-beta value for a full tilt is about (dim G)/D = 1/2)
SU(2): 220 cases, all satisfy (1); worst log(lhs)/log(rhs) = 0.35972858  (must be <= 1; Gaussian large-beta value for a full tilt is about (dim G)/D = 3/8)
mixed tilts (6), SU(2) 2x3 torus, beta=30: 1083.585717 <= 2729529363.0 True
truncation check: last retained coefficient / first, SU(2) beta=150: 3.6048e-35
```

**4. `python3 m7_star_lattice.py N 3`** for N = 3, 4, 10 and `NEB=1 python3 m7_star_lattice.py 5 3`:

```
=== SU(3) on periodic 3^4, 324 links, 2592 real dof ===
[1] star action 9.000000000000   exact 6(1-cos(2pi/n)) = 9.000000000000   |grad|^2 = 2.219e-31
[2] lowest Ritz values of Hessian at star: [-4.23885467 -4.23885462 -4.23885457 -4.23885453]   (cos(2pi/n) = -0.500000; PSD expected iff > 0)
    single-link Rayleigh quotient at star: -2.999999   predicted 6*cos(2pi/n) = -3.000000
[3] perturbation scale 0.02: S_start =   9.96777 (excess +0.96777), after flow S = 0.000000176  |grad|^2 = 1.9e-09  -> vacuum
=== SU(4) on periodic 3^4, 324 links, 4860 real dof ===
[1] star action 6.000000000000   exact 6(1-cos(2pi/n)) = 6.000000000000   |grad|^2 = 0.000e+00
[2] lowest Ritz values of Hessian at star: [-1.66002206e-07 -1.44685383e-07 -4.73152011e-08 -6.55120415e-09]   (cos(2pi/n) = +0.000000; PSD expected iff > 0)
    single-link Rayleigh quotient at star: 0.000000   predicted 6*cos(2pi/n) = 0.000000
[3] perturbation scale 0.02: S_start =   7.42752 (excess +1.42752), after flow S = 0.000000198  |grad|^2 = 1.6e-09  -> vacuum
=== SU(5) on periodic 3^4, 324 links, 7776 real dof ===
[1] star action 4.145898033750   exact 6(1-cos(2pi/n)) = 4.145898033750   |grad|^2 = 7.889e-31
[2] lowest Ritz values of Hessian at star: [-5.86164890e-08 -3.84636515e-08 -8.42099011e-09 -2.64628706e-09]   (cos(2pi/n) = +0.309017; PSD expected iff > 0)
    single-link Rayleigh quotient at star: 1.854101   predicted 6*cos(2pi/n) = 1.854102
[3] perturbation scale 0.02: S_start =   5.93003 (excess +1.78413), after flow S = 4.145898131  |grad|^2 = 9.3e-11  RETURNS to star
[3] perturbation scale 0.20: S_start = 160.62808 (excess +156.48218), after flow S = 4.145913388  |grad|^2 = 1.2e-07  RETURNS to star
[3] perturbation scale 0.40: S_start = 389.39055 (excess +385.24465), after flow S = 0.000000021  |grad|^2 = 7.3e-10  -> vacuum
[4] saddle action 4.200000000000   exact 4.200000000000   barrier above star 0.054101966   6 m_n/n = 0.054101966   |grad|^2 = 2.021e-31
    lowest Ritz values of Hessian at saddle: [-2.512582e+00 -1.711198e-06 -1.431180e-06 -2.231853e-07 -1.699145e-07]   -> 1 negative eigenvalue(s) found
    deflated run (operator restricted to the complement of the negative mode): lowest Ritz values [-9.80438577e-07 -2.81980360e-07 -1.98740577e-07 -3.28137038e-10]  -> second negative direction: none found (threshold 1e-4)
    weight of the negative mode on the star link itself: 0.7323
[5] flow from saddle +1*0.05*negative mode: S_start = 4.197140820, S_end = 4.145898034  |grad|^2 = 9.3e-11 -> star
[5] flow from saddle -1*0.05*negative mode: S_start = 4.196587735, S_end = 0.000000000  |grad|^2 = 9.0e-11 -> vacuum
[6] NEB: … final image actions: [4.14590e+00 4.14590e+00 4.14590e+00 8.72609e-07 …]   <- band broke; DISREGARD
=== SU(10) on periodic 3^4, 324 links, 32076 real dof ===
[1] star action 1.145898033750   exact 6(1-cos(2pi/n)) = 1.145898033750   |grad|^2 = 1.011e-30
[2] lowest Ritz values of Hessian at star: [-1.64807707e-07 -1.07382982e-07 -3.51708232e-08 -9.62411337e-09]   (cos(2pi/n) = +0.809017; PSD expected iff > 0)
[3] perturbation scale 0.20: S_start = 271.63742 (excess +270.49152), after flow S = 1.145928120  |grad|^2 = 2.1e-07  RETURNS to star
[4] saddle action 1.565378243946   exact 1.565378243946   barrier above star 0.419480210   6 m_n/n = 0.419480210   |grad|^2 = 1.011e-31
    lowest Ritz values of Hessian at saddle: [-6.328357e+00 -6.472101e-07 -3.602521e-07 -1.678115e-07 -6.113275e-09]   -> 1 negative eigenvalue(s) found
    deflated run (operator restricted to the complement of the negative mode): lowest Ritz values [-4.01241153e-07 -2.50455705e-07 -4.55406415e-10  2.29871714e-08]  -> second negative direction: none found (threshold 1e-4)
[5] flow from saddle +1*0.05*negative mode: S_start = 1.557267336, S_end = 0.000000000  |grad|^2 = 7.5e-11 -> vacuum
[5] flow from saddle -1*0.05*negative mode: S_start = 1.557718190, S_end = 1.145898034  |grad|^2 = 7.6e-11 -> star
```

The Hessian is a central finite difference of the exact gradient with step 10⁻³; `python3 m7_diag.py 5`
shows the gradient agrees with a finite difference of the action to 8 digits, the Hessian is symmetric to
10⁻¹⁰, and near-zero Ritz values are reliable only to about 10⁻⁵ (an earlier run with step 10⁻⁴ and a
tolerance of 10⁻⁶ miscounted three negative eigenvalues; that output was overwritten).

**5. `python3 m7_string.py 5 SIGMA ITERS [KIND]`**:

```
=== string method SU(5) 3^4, 33 images, sigma=0.0, kind=single, iters=500 ===
star action 4.145898034; single-link saddle excess 6 m_n/n = 0.054101966; initial fine max excess = 0.054092282
it   500: max image excess +0.054089754  (image 5), |grad|^2 there 6.072e-05, S(end images) +0.00e+00 0.00e+00
final: fine-resolution max excess along the string = 0.054089754   vs 6 m_n/n = 0.054101966   ratio 0.999774
=== string method SU(5) 3^4, 33 images, sigma=0.004, kind=spread, iters=1000 ===
after perturbation: max image excess = 0.073769
it  1000: max image excess +0.054097122  (image 5), |grad|^2 there 2.419e-05, S(end images) +0.00e+00 0.00e+00
final: fine-resolution max excess along the string = 0.054097122   vs 6 m_n/n = 0.054101966   ratio 0.999910
       path length 3.4966; largest action jump between consecutive images 0.42963 (a jump comparable to the star action 4.146 would mean the string broke)
=== string method SU(5) 3^4, 33 images, sigma=0.01, kind=single, iters=1250 ===
after perturbation: max image excess = 0.511698
it  1250: max image excess +0.052718049  (image 5), |grad|^2 there 6.113e-03, S(end images) +0.00e+00 0.00e+00
final: fine-resolution max excess along the string = 0.054074749   vs 6 m_n/n = 0.054101966   ratio 0.999497
       path length 3.7727; largest action jump between consecutive images 0.46540 (a jump comparable to the star action 4.146 would mean the string broke)
```

## Coverage limits

* The tilt bound (1) was verified by reconstructing its proof, not by reading the cited
  `wilson-strip-moments.md` or its audit.
* The winding bound (4) was followed only in outline; `lsi-claim.md` §2 (proof-gap analysis of the external
  papers), §3 and §6 were not audited. I did not open 2602.0089, 0052–0057, 0063, 0096 or the other AIRR
  records in the revision trail, so I cannot confirm what the project says about them.
* The hypotheses of SB on the retained field were checked against definitions and three lemma statements in
  the external Lean source only. No Lean was built. Whether the external construction exists as claimed is
  outside this track.
* `bare-star-information.md` §§3–6 not read.
* External web pages other than the two PDFs were read through a summarising fetch tool; statements
  attributed to those pages (version dates of 2602.0041, the 15 Dec retraction wording, arXiv abstracts)
  are second-hand. Bachas–Dashen and Creutz were not opened.
* Numerics are on a 3⁴ lattice with a finite-difference Hessian and prove nothing; the string method
  explores only paths near the single-link one.
* I made no attempt to establish a lower bound on the Langevin gap, so the true rate and the true threshold
  in n remain open (bracket 8 ≤ n ≤ 10).

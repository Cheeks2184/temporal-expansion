# Track C1 — the project's two challenges to external manuscripts: independent investigation

Reviewed commit `c9669cc763c3d613305dfeec9759d7e3b05e153e` (worktree HEAD `56e1527`, which only adds
review-track files). Work done 17 December 2026, host clock about 16:23–16:55 UTC. No author was contacted
and nothing was posted anywhere. No repository file outside `ym/external-review/fable/` was touched.
Downloaded PDFs are kept only in the session scratch directory, not in the repository.

**Files read.**

| File | Coverage |
| --- | --- |
| `ym/external-review/fable/work/BRIEF.md` | fully |
| `ym/reviews/lsi-claim.md` | fully |
| `ym/reviews/lsi-claim-audit.md` | fully (it is named as a project file in the assignment and carries primary claims, so it was read before the external sources) |
| `ym/reviews/orbifold-claim.md` | fully |
| `ym/LEDGER.md` | header, rows SG–G (lines 140–166), "Failed shortcuts" first two items; not the rest |
| `ym/sources/frontier.md` | line 35 only (the Jacobsen sentence) |
| `STATUS.md` | line 17 only |
| `ym/proofs/star-band.md`, `ym/reviews/{bare-star-information,star-band-audit,star-band-independent,wilson-filling-audit}.md` | only the lines that cite the external author or Bachas–Dashen (grep) |
| `ym/external-review/fable/work/M7-stochastic.md` | summary table, §§0, 1, 4, "Comparison", "Prior art", "Things the project claims"; read only after the view in §§1–4 below was fixed |

**Independence protocol.** For each target I fixed the external statement from the primary PDF, wrote my
reading and a rescue attempt, then compared with the project, and only then opened M7. Deviation: the
project's own files were necessarily read first, because they define what is alleged.

## Summary table

| Item | Precise statement | Verdict | Dep. class | Substance | Confidence | Remaining concerns |
| --- | --- | --- | --- | --- | --- | --- |
| T1-a. Project: "The stronger lower bound uniform over *all* sufficiently large inverse couplings in 2602.0041v2 is false" | For SU(n), n ≥ 5, λ_inv ≤ C β^K exp(−β m_n/n) at every volume, hence no gradient log-Sobolev constant uniform in β | Mathematics: NO ERROR FOUND (logic of (3) checked step by step; tilt bound (1) reconstructed in outline and tested exactly in d = 2; (3a) and (4) only partly). **As an allegation against the external theorem: CHALLENGE DOES NOT HOLD** — the external paper's own text fixes the coupling and says the constant decreases with it | A | The bound is a re-derivation, without divisibility conditions, of a theorem the external author published on 13 Dec 2026; the mechanism is classical (Bachas–Dashen 1982) | high | Wording in three project sentences attributes β-uniformity to the manuscript without reporting the manuscript's contrary statements |
| T1-b. Project: "Neither route establishes a volume-uniform inequality at a fixed weak coupling" (`lsi-claim.md` §2) | Proof of 0041v2 Thm 1.1 fails at named steps | Items 2, 3 and the Rothaus step verified: **correct and fatal for the proof as written**; item 1 (terminal scale) agreed in outline; item 4 not examined. **ONLY A GAP IN PROOF, RESULT NOT REFUTED; ALREADY RETRACTED** by the author (conditional since 6 Jul 2026, retracted 15 Dec 2026) | A | Real, specific referee-type findings; the author's July errata had not flagged these particular steps | medium-high | Fixed-β volume-uniform LSI in d = 4 remains an open statement, neither proved nor refuted |
| T1-c. Project: 0089v1 Assumption 4.1 (14) "fails on one free SU(2) link" | Density-ratio bound with K, m independent of g₀ fails at distance one as β → ∞ | Statement of (14) confirmed verbatim; counterexample agreed (elementary). ALREADY RETRACTED as a claim: v2 (7 Jul 2026) turned it into hypothesis H-CA; AIRR v2 (17 Dec 2026 10:10 UTC, after the project's commit) retracts the weak-coupling complete-analyticity assertions | A | Routine | medium | The project's stronger sentence "refutes (14) even in the stated v2 window" was not checked |
| T2. Project: Jacobsen's Theorem 1.1 "establishes neither the stated continuum construction nor its gap" | 29 allegation groups, §§2–6 of `orbifold-claim.md` (table in §2.2) | Every allegation I checked is correct; none is a misreading; 21 are fatal for the step they name and four clusters are independently fatal for the main theorem. **ERROR CORRECTLY IDENTIFIED BUT ALREADY RETRACTED** (withdrawn by arXiv administrators 13 Jun 2025); no earlier itemised public critique found | A | Low external value: the manuscript is elementary-level unsound and was withdrawn 18 months ago | high | Search for prior critiques is limited to what a web search surfaces |

Final classifications requested by the assignment:

* **Target 1 (Eriksson, uniform log-Sobolev): ONLY A GAP IN PROOF, RESULT NOT REFUTED**, the gap being
  already conceded (July 2026) and the theorem already retracted (15 December 2026) by its author. The
  specific allegation that the theorem is *false* is **CHALLENGE DOES NOT HOLD** against the theorem as
  the manuscript itself explains it; the mathematics behind that allegation is correct but was
  **ALREADY PUBLISHED** by the same external author three days earlier. Project wording: partly fair
  (see §1.7).
* **Target 2 (Jacobsen, orbifold): ERROR CORRECTLY IDENTIFIED BUT ALREADY RETRACTED** (administrative
  withdrawal, no stated technical reason; the itemisation appears to be new). Project wording: fair.

---

## 1. Target 1 — "Uniform Log-Sobolev Inequality and Mass Gap for Lattice Yang–Mills Theory"

### 1.1 What exists (established from primary sources)

| Date (UTC unless stated) | Item | What it says |
| --- | --- | --- |
| 2026-02-09 20:45:44 (server stamp, zone not stated) | ai.viXra.org:2602.0041 v1, L. Eriksson, 21 pp. | Thm 1.1(i) "conditional on Assumption 5.4"; (ii) conditional on 5.4 and 6.3 |
| 2026-02-12 19:02:28 | v2, 24 pp. | Declares both parts unconditional via companions [10–13] |
| 2026-07-06 08:50:32 | v3, 11 pp. | Both parts conditional again: (H-XSD), (H-DOB); new Remark 6.6 (β-window); keeps Lemmas 5.5, 5.7, 5.10 and the Rothaus assembly "as in v2" |
| 2026-07-31 23:15:37 | v4, 12 pp., retitled "…: A Conditional Reduction" | One correction page plus v3 unchanged |
| 2026-08-30 | AIRR `ARR-2026-3TG8KQ8WTF9M4SP7` v1 | "historical import" of 2602.0041 (PDF not retrievable by me: the v1 URL returned an HTML page) |
| 2026-12-12 17:01:55 | AIRR `ARR-2026-7EAAAW7WP28SQBKR` v1, Eriksson | Single-plaquette depth: "ζ₁ I_N is permanently metastable … at every N ≥ 5"; formula β_F[N cos(2π/N) − (N−2) cos(π/(N−2))] (landing page abstract only) |
| 2026-12-13 00:34:24 | AIRR `ARR-2026-1EK8XY3VEJ9J78K0` v1, Eriksson, 21 pp. | Thm 1.3: volume-uniform upper bounds on λ₁ and ρ_LSI for d ≥ 2, N ≥ 5 (quoted below) |
| 2026-12-15 09:32:26 | AIRR `ARR-2026-3TG8KQ8WTF9M4SP7` v2, 14 pp. | "supersedes historical import (ai.viXra:2602.0041)"; Table 1 retracts Thm 1.1(i)–(ii) |
| 2026-12-17 04:42:28 (= 16 Dec 22:42:28 −06:00) | project commit `d253d89` | adds `lsi-claim.md` and `lsi-claim-audit.md` |
| 2026-12-17 10:10:35 | AIRR `ARR-2026-7APPCT8GM198ERNP` v2 | supersedes 2602.0089; retracts "unconditional weak-coupling Dobrushin-Shlosman complete analyticity assertions" (landing page abstract) |

Project commit times as recorded by git (the assignment gave "about 17:42–23:45 US Central"; git shows
a slightly narrower window): `orbifold-claim.md` in `4839410`, 2026-12-16 18:42:05 −06:00;
`lsi-claim.md`, `lsi-claim-audit.md`, `bare-star-information.md` and ledger row BS in `d253d89`,
22:42:28 −06:00; `star-band*.md` in `455e4af`, 22:50:10 −06:00. Nothing below depends on the difference.

Independent corroboration of the 13 December date: the companion GitHub repository
`lluiseriksson/sun-multiplaquette-ym-metastability` has server-side `created_at` 2026-12-13T00:26:47Z and
a single commit of 2026-12-13T00:26:46Z containing the paper source; Zenodo record 25234413 (DOI
10.5281/zenodo.25234413) was created 2026-12-15T11:05:19Z and holds a PDF whose MD5
`f836e6d872b29c76ac3ee5347212b630` equals that of the AIRR PDF I downloaded. The repository for the
15 December retraction was created 2026-12-15T09:15:32Z. All of these precede the project commit.

Status of the venue: ai.viXra and AIRR are not peer reviewed. AIRR's own metadata for the 13 December
record states `"conflicts": ["Author owns and administers AIRR."]` and "Admitted after checks by named AI
models and editor approval. Not peer reviewed." "Published" below means self-published with a
corroborated timestamp.

### 1.2 The external theorem, in its own words (v2, PDF text extraction, formulas re-typeset)

> **Theorem 1.1 (Main Theorem).** For SU(Nc) lattice Yang–Mills theory on (Z/Lvol Z)⁴ with Wilson action
> at β = 2Nc/g² ≥ β0 (sufficiently large): (i) (Uniform LSI; see Remark 1.2 for provenance) There exists
> α∗ > 0, depending on Nc and β0 but not on Lvol, such that for all gauge-invariant f ∈ L²(µβ):
> Ent_µβ(f²) ≤ (2/α∗) ∫|∇f|² dµβ. (ii) (Mass gap; unconditional) The transfer matrix T has spectral gap
> ∆phys ≥ c(Nc, β0) > 0, uniformly in Lvol.

Definitions and normalisations in v2: action S_W = β Σ_P (1 − (1/Nc) Re tr U_P); metric
⟨X,Y⟩ = −2 tr(XY); Dirichlet form E(f,f) = Σ_ℓ ∫‖∇_ℓ f‖² dµ_β (its (27)–(28)), no factor of β or volume;
convention Ent(f²) ≤ (2/α) E; periodic lattice of any side in Thm 1.1, with "Assume (for simplicity) that
Lvol is divisible by L_RG^{n_max}" added in Thm 2.1; all Nc; all gauge-invariant f. The abstract
advertises only "constant α∗ > 0 uniform in the lattice size Lvol".

**My reading before comparing with the project.** The sentence is ambiguous in isolation: if β0 is a
threshold, "depending on Nc and β0" makes α∗ uniform over all β ≥ β0 (reading R1, joint uniformity); if β0
names the working coupling, the claim is volume-uniformity at each fixed weak coupling with a
coupling-dependent constant (reading R2). The manuscript resolves the ambiguity itself, in favour of R2:

* Coupling convention, p. 2: "The running coupling βk in Theorem 2.1(e) uses this same normalization:
  β0 = β."
* Appendix A.3, p. 24 (present already in v1): "Since β0 is fixed in Theorem 1.1, this dependence does not
  affect the uniformity of α∗ in Lvol. It does affect the quantitative value of α∗ (and hence of ∆phys),
  which decreases as β0 increases—consistent with the expected physical scaling of the mass gap."
* Remark A.2: "the polymer derivative constant grows with β … does not affect the positivity of α∗, only
  its quantitative value."
* §7.2(2): "Our bound gives mphys ≥ c′ · ΛQCD at each fixed a, but we do not prove uniform bounds as
  a → 0."
* §7.3: "This scaling would follow if one could track how the LSI constant α∗ depends on β through
  Balaban's RG."
* Lemma 5.2, proof: "… is bounded by a function of β alone."
* v3 (6 July 2026), Remark 6.6: "This does not affect Theorem 1.1(i) …, nor uniformity in Lvol at fixed
  admissible β."

So the theorem the author states and defends is R2. R1 is also physically untenable for every Nc
(heuristically, a lattice-unit gap bounded below uniformly in β would give an infinite physical mass as
a → 0, which §7.2 explicitly declines to claim).

Evidence on the other side, recorded for fairness to the project: the same author's companion papers did
at times assert coupling-uniform constants. 2602.0089v1, Assumption 4.1, reads "There exist g∗ > 0,
K > 0, m > 0 — all depending only on N, d, η, but not on L — such that for all g0 ≤ g∗ …"; and the v3
retraction abstract of 2602.0052 concedes that its Lemma 6.2 "does not give a coupling-uniform per-block
log-Sobolev bound on the unbounded range beta >= beta_0". A reader of the series could therefore
reasonably suspect R1. That makes the project's literal reading understandable; it does not make it the
manuscript's claim.

### 1.3 (a) Does the obstruction satisfy every hypothesis of the external theorem?

Obstruction (`lsi-claim.md` (3)): defining SU(n), n ≥ 5, periodic four-dimensional lattice with all
periods ≥ 2, β ≥ β(n): α_inv ≤ λ_inv ≤ C_n β^{3D+2} exp(−β m_n/n), D = 2n²,
m_n = n cos(2π/n) − (n−2) cos(π/(n−2)); test function f = Π_{six faces} min(1, β d_G(U_p, B^c)).

| Hypothesis in 0041v2 | Obstruction | Same? |
| --- | --- | --- |
| SU(Nc), any Nc | n ≥ 5 only | inside the class; says nothing for Nc = 2, 3, 4 |
| (Z/L Z)⁴ periodic; Thm 2.1 adds L divisible by L_RG^{n_max} | any periods ≥ 2 | yes, including the divisible sides |
| S = β Σ(1 − Re tr U_P/Nc), same β | identical (s(U) = 1 − ReTr U/n) | yes |
| β ≥ β0 large | β ≥ β(n) | yes |
| E = Σ_ℓ∫‖∇_ℓ f‖², metric −2tr | same form, metric ReTr(A*A)/n | yes up to the fixed factor 2n in rates |
| all gauge-invariant f ∈ L² | f is a bounded Lipschitz function of conjugation-invariant functions of six plaquette holonomies | yes |
| Ent(f²) ≤ (2/α)E | same convention; α ≤ λ by linearisation | yes |

My check of (3). (i) Well and rim: on B = {|θ_i| < π − π/(n−2), Σθ_i = 2π} the maximum of Σcos θ_i is
n cos(2π/n) at z = e^{2πi/n}I, and on ∂B it is (n−2)cos(π/(n−2)) at (r, φ,…,φ), φ = π/(n−2); random
search finds no violation (script 3). (ii) |∇f|² ≤ C_nβ², supported where all six faces lie in B̄ and one
is within 1/β of ∂B, where Σ_F s ≥ 6s(z) + m_n/n − C/β. (iii) Probability of that set
≤ C β^{3D} e^{−β(6s(z)+m_n/n)} by (1) with u = 1 − 1/β and Markov. (iv) Variance: for a
conjugation-symmetric small-ball event A, the identity [s(zU)+s(z⁻¹U)]/2 − s(U) = s(z)ReTr(U)/n ≤ s(z),
convexity of exp and conjugation symmetry give µ(zA) ≥ e^{−6βs(z)}µ(A), so Var f ≥ µ(A)µ(zA) ≥ e^{−6βs(z)}/4.
(v) Quotient. Each step is sound. The one non-classical input is the tilt bound (1); I reconstructed its
proof in outline (Gaussian kernel ratio in Fourier space ⇒ operator inequality K_{(1−u)β} ≤ (1−u)^{−D/2}K_β
on L²(G); tensor, commute with the gauge projection; Schatten–Hölder on Tr Π M_jH_jM_{j+1}; induction on
the number of directions used by the marks) and found no gap, and I tested the *statement* exactly on
two-dimensional tori for U(1) and SU(2) (script 4: 1104 cases, no violation, worst log-ratio 0.60 and
0.37, consistent with dim G/2 against the bound's n² per mark). I did not check (3a)'s partner-cost lemma
analytically (random search only) nor (4).

**Answer to (a): yes for Nc ≥ 5**, with the same measure, the same Dirichlet form up to the constant 2n,
the same β and a gauge-invariant test function.

### 1.4 (b) Does it contradict the theorem as stated? Falsity or proof gap?

* Against R1 (one α∗ for all β ≥ β0): yes for Nc ≥ 5, at every admissible side. For Nc ≤ 4 the project
  relies on (4), valid for β ≥ C_n L³; Thm 1.1 has no side restriction, so literally (4) applies, but
  inside the domain where the external proof operates (L ≥ L_RG^{n_max(β)}, n_max ∝ β, i.e. β ≲ log L)
  it does not. The project's "fails at every rank" keeps only a "may exclude" caveat.
* Against R2 (the theorem as the manuscript explains it): **no**. An upper bound e^{−βm_n/n} on a constant
  that the author says "decreases as β0 increases" contradicts nothing. I looked for an obstruction to
  R2 and found none: at fixed β the star gives a fixed positive ceiling; (4) needs β ≳ L³; phase
  coexistence at the N ≥ 5 bulk transition concerns one coupling (expectation from the lattice
  literature, not checked).
* What the project's §2 shows is that the *proof* fails. I verified three of its points against the v2
  text:
  1. Definition 5.3 / Lemma 5.5. Γ_kℓ = sup_φ ‖∇_{E_k}E[φ|G_ℓ]‖₂/‖∇_{E_ℓ}φ‖₂. With a decreasing filtration
     and k > ℓ, φ = h(x_k) + ε j(x_ℓ) on a product measure gives ratio ‖∇h‖/(ε‖∇j‖) → ∞, so the supremum is
     infinite even with zero cross-score, while Lemma 5.5 asserts Γ_kℓ ≤ C e^{−κ}L_RG^{−(d−1)k/2}. The
     proof's Step 2 discards the direct term off the diagonal without justification. Correct.
  2. Lemma 5.10 uses "Since G_k ⊃ G_{k+1} (more information decreases conditional variance):
     Var(g | G_k) ≤ Var(g | G_{k+1})". False pointwise (Y fair Bernoulli, X fair sign: Var(YX|Y=1) = 1 >
     Var(YX) = 1/2; script 2). Only the averaged inequality holds. Correct; possibly repairable under an
     essential-supremum hypothesis, but the lemma also applies the scale-k fibre Poincaré inequality to g
     rather than to m_k.
  3. Step 7 applies Rothaus' lemma to the defect inequality (23), Ent(g²) ≤ C_E E(g,g) + C_B‖g‖²_∞. Since
     Ent(g²) ≤ ‖g‖²_∞/e for every probability measure, (23) carries no information once C_B ≥ 1/e, and a
     sup-norm defect plus Poincaré does not give a tight inequality (two-point space with E = Var: gap 1,
     Ent(1_A)/E(1_A) = log(1/p)/(1−p) → ∞). Correct and fatal for the assembly, independently of any
     Bałaban input.
  4. Terminal scale (project's item 1): Thm 4.1 needs an O(1) terminal lattice while n_max is bounded in
     terms of the coupling, so L_vol = j·L_RG^{n_max} leaves j⁴ sites with j arbitrary. I agree in outline;
     this is where the infrared problem is hidden.

**Answer to (b): the obstruction contradicts only the stronger reading; it does not establish falsity of
the result claimed. The proof-level findings establish a failed proof, not a false statement.** The
fixed-β, volume-uniform log-Sobolev inequality in d = 4 remains open (cf. Piazza–Shen, arXiv:2610.35286,
26 Oct 2026, which proves exactly the fixed-β, volume-uniform form in d = 2 with a constant that "depends
on β and N").

The author's own retraction (15 December, Table 1) is worded as unproved, not false:

> Theorem 1.1(i)–(ii): 4D SU(Nc) volume-uniform LSI and transfer-matrix mass gap ∆phys > 0 — Retracted
> (unproved / open) — No 4D Yang–Mills, continuum construction, Osterwalder–Schrader reconstruction, or
> Millennium mass-gap result is claimed here.

and it retracts "Lemmas 5.2, 5.5, 5.7, 5.10, Theorem 6.5 & (H-DOB)" as "Retracted (open mixing input)"
without naming the specific errors above. v3/v4 (July) had kept those lemmas and described the assembly
as "validated end-to-end in a companion numerical suite". So the project's items 1–3 are, as far as I can
see, specific errors not previously itemised by the author, in a proof he had already withdrawn in general
terms two days earlier.

### 1.5 (c) Was the obstruction already known or published before the project's commit?

Yes. Eriksson, AIRR `ARR-2026-1EK8XY3VEJ9J78K0` v1 (13 Dec 2026 00:34 UTC, 100 hours before commit
`d253d89`), Theorem 1.3:

> 1. (Star-cell bound, all L ∈ 4Z) There exists a threshold β∗(d, N) > 0, independent of L, such that for
> all L ∈ 4Z and all βF ≥ β∗(d, N), 2ρLSI(T^d_L; SU(N); βF) ≤ λ1(T^d_L; SU(N); βF) ≤
> C∗(d, N) βF^{K∗(d,N)} exp(−m1(N) βF) … 2. (Bianchi-boosted bound for d ≥ 3, all L ∈ 8Z) … ≤
> C(d, N) βF^{K(d,N)} exp(−∆d(N) βF)

with β_F = β/N, m₁(N) = N cos(2π/N) − (N−2)cos(π/(N−2)), ∆_d = m₁ + 2(d−2)∆_cube, ∆_cube = min Φ_N,
Φ_N(g) = N cos(2π/N) − cos(2π/N + g) − (N−1)cos(2π/N − g/(N−1)) + 4(1 − cos((δ_N − g)/4)),
δ_N = r∗ − 2π/N, r∗ = (N−3)π/(N−2).

Formula comparison (script 1, 50-digit arithmetic):

| Project (`lsi-claim.md` §4) | Eriksson 13 Dec | Result |
| --- | --- | --- |
| m_n | m₁(N), eq. (1) | identical expression |
| r = π − π/(n−2), δ = r − 2π/n | r∗, δ_N, eq. (8) | identical |
| d₊(g) + 4(1 − cos((δ−g)/4)), J_n = min | Φ_N(g), ∆_cube(N), eq. (12) | identical; my J_n agree with his Table 1 to 4.6·10⁻¹⁰ at N = 5, 6, 8, 10, 12, 20, 100; limit 5(3−√5)/4 |
| exponent (m_n + 4J_n)β/n in (3a) | ∆₄(N)β_F in (14) | identical |
| test function, 1/β collar, centre shift with conjugation symmetry | §5.1 Lemma 5.1 (cosh inequality), §5.2 | same construction |
| probability of the collar: Gaussian tilt (1), any periods ≥ 2 (≥ 3) | chessboard estimate, L ∈ 4Z (8Z) | **different; this is the project's own contribution** |
| prefactor β^{6n²+2}, β^{22n²+2} | β_F^{2+16(N²−1)}, β_F^{2+512(N²−1)} (d = 4) | project's is smaller |
| m₁₀ > 0.699, δ₁₀ = 27π/40 > 2.12, J_n > 0.364 (n ≥ 10) | 0.699133684, 2.120575041, ∆_cube(10) = 0.421434662 | project's numbers are its own looser analytic bounds, consistent with the source |
| threshold 11n(m_n+4J_n) > 24π² iff n ≥ 10 | not in the source | confirmed: 203.98 (n = 9) < 236.87 < 262.34 (n = 10) |

So the project **borrowed** the well, the star, the cube function and the centre-shift lemma, **re-derived**
the single-plaquette facts by different arguments, and **added** a divisibility-free probability estimate
and the asymptotic-freedom arithmetic. `lsi-claim.md` §4 says this: "I use its star and cube ideas and
independently derive both exponential rates without either divisibility assumption." I found no earlier
source (search limited to web search and the papers' reference lists) proving a volume-uniform
exponentially small Langevin gap from centre metastability; the external author's own single-plaquette
paper, where the depth formula first appears, is dated 12 December 2026 and is not cited by the project.

Credit, file by file:

| File using the star bound | Credit to Eriksson 13 Dec | Assessment |
| --- | --- | --- |
| `reviews/lsi-claim.md` §4 | Thm 1.3, Prop. 3.1, Lemma 5.1, (14), §4.3 (21); β_F = β/n | accurate; does not say the functions m_n, d₊, J_n are the source's m₁, d₊, ∆_cube; no Bachas–Dashen |
| `reviews/lsi-claim-audit.md` §1 | "already give the center geometry, the cube expression, shift and stochastic bounds on the indicated divisible sides" | accurate and complete; also cites Greensite–Olejník for Bachas–Dashen |
| `reviews/bare-star-information.md` l. 188 | "gives the shell and star barrier precedent" | accurate |
| `proofs/star-band.md` l. 145 | "motivates the single-link barrier" | understated: the barrier and Rayleigh bound are the source's |
| `reviews/star-band-audit.md` ll. 66, 82 | full, with divisibility conditions and hash | accurate |
| `reviews/star-band-independent.md` l. 194 | "gives the shell, Bianchi barrier and a star Rayleigh estimate … on the stated divisible sides" | accurate |
| `LEDGER.md` row BS, row SB, "Bare stochastic acceleration" | none (links only) | **missing**; no novelty label although `AGENTS.md` requires one per row |
| `STATUS.md` l. 17 "Parent obstruction" | none | **missing** |

### 1.6 (d) Classical ingredient

* Bachas and Dashen, "Phase Transitions and Local Minima of the Action", Nucl. Phys. B 210 (1982)
  583–597: INSPIRE record confirms title, authors, journal and that the paper ties non-trivial local
  minima of the one-plaquette action to first-order transitions (metadata via a summarising fetch tool;
  the article itself was not opened).
* Greensite and Olejník, "Center vortices at N > 4 colors", arXiv:hep-lat/0209138v1 (PDF read, pp. 1–2):
  "The following remarkable result, by now almost forgotten, was obtained by Bachas and Dashen in 1982
  [2]: Thin center vortices are stable local minima of the Wilson lattice action for any SU(N) pure gauge
  theory with N > 4", with the criterion cos(2πn_P/N) > 0.
* The project's attributions (`lsi-claim-audit.md` §1, `star-band-audit.md` l. 82,
  `star-band-independent.md` l. 194, `wilson-filling-audit.md` l. 68 with the correct DOI) are accurate.
  `lsi-claim.md` itself, where the result is derived, cites neither. The first-order bulk transition
  literature for N ≥ 5 (Creutz 1981; Bhanot–Creutz; later Lucini–Teper: from memory, unverified) is not
  cited anywhere; it is context, not an input.

### 1.7 Is the project's wording about the external work fair?

Fair: the revision trail is accurate in every item I checked (versions, dates, hash prefixes
`0ec6b80c06bb`, `d268921dd8fd`, `d336cdd9ca8a`, `643a510a9377`, `a86e819be0ad`, `56029be75e18` all match
my downloads; 2602.0052 v3 is a retraction; 0089v2 replaces Thm 4.2 by H-CA; 0063v3, 0096v2 as
described); "No … priority claim"; "Neither (3) nor (4) rules out the weaker fixed-β conclusion"; "None of
the obstructions proves a vanishing physical continuum gap"; author preprints are labelled as such.

Not fair, and should be corrected:

1. `lsi-claim-audit.md` §1: 0041v2 "asserts joint uniformity for β ≥ β₀ and all sides"; revision trail:
   "gives α_*, c > 0 depending only on n, β₀ for β ≥ β₀ and every side"; verdict: "The stronger lower
   bound uniform over *all* sufficiently large inverse couplings in 2602.0041v2 is false". None of the
   project files reports Appendix A.3, Remark A.2, §7.2 or §7.3 of the same PDF, which say the opposite.
   An accusation of falsity that depends on a quantifier reading the target disclaims must say so.
2. "the weaker fixed-β conclusion sought by .0089" implies .0041 sought the stronger one.
3. "Thus the literal joint uniformity of .0041v2 Theorem 1.1 fails at every rank" overstates what (4)
   gives for Nc ≤ 4 inside the external proof's volume domain.
4. Ledger row BS and STATUS present the star bound with no attribution and no novelty label; under the
   project's taxonomy the star and cube exponents are "corollary" of a 13 December external result, the
   tilt bound (1) and the n ≥ 10 arithmetic are the new parts.

A fair sentence would be: "Read literally, Theorem 1.1 of 2602.0041v2 would be uniform in β ≥ β₀; the
paper's Appendix A.3 and §7 show the author means a fixed coupling with a constant that decreases in β.
The literal form is excluded for N ≥ 5 by the author's own bound of 13 December 2026, re-proved here
without divisibility conditions. The fixed-coupling theorem is not refuted; its proof fails at Steps …,
and the author retracted it as unproved on 15 December 2026."

### 1.8 Comparison with M7 (read afterwards)

Agreements: same hypothesis-by-hypothesis table; same conclusion that only the literal quantifier
reading is contradicted, only for Nc ≥ 5, and that §7.3 / Appendix A of the external paper adopt the
fixed-β reading; same finding that the claim was already conditional and retracted and that the
obstruction was published on 13 December by its author; same finding that ledger row BS lacks
attribution; same numbers (M7's m₅ + 4J₅ = 0.218101 against my 0.2180991069 and the source's
0.218099107: M7's value is off in the sixth digit, immaterial). M7 rates (1), (3), (3a) CORRECT after
a fuller mathematical audit than mine; I found nothing against that.

Differences and additions:

* M7 calls the project's wording "accurate". I rate it partly unfair (items 1–2 of §1.7): the unhedged
  sentences "asserts joint uniformity" and "is false" stand in the files.
* M7 dates the conditional status from v4 (31 July); v3 (6 July) already made both parts conditional.
* M7 quotes the retraction through a summarising tool; the PDF's Table 1 says "Retracted (unproved /
  open)", i.e. the author does not concede falsity.
* Not in M7: the 12 December single-plaquette paper; the GitHub/Zenodo corroboration of dates; AIRR's
  declared conflict of interest; the coupling-uniform statements in 0089v1 Assumption 4.1 and 0052 Lemma
  6.2 that make the project's literal reading understandable; verification of `lsi-claim.md` §2 items
  2–3 and the Rothaus step (M7 did not audit §2); the fact that v3/v4 retained those lemmas; the
  17 December retraction of the 0089 complete-analyticity claims, posted after the project's commit.
* M7's point that (4) lies outside the external proof's volume domain for Nc ≤ 4: I agree after
  checking Thm 2.1 and §7.3, with the qualification that Thm 1.1 itself carries no such restriction.

---

## 2. Target 2 — arXiv:2506.00284, D. C. Jacobsen, "A Constructive Proof of Existence and Mass Gap for Pure SU(3) Yang–Mills in Four-Dimensional Space-Time"

### 2.1 What exists

* v1: submitted Fri 30 May 2025 22:25:19 UTC by the author, category physics.gen-ph, 32 pp., arXiv
  nonexclusive-distribution licence. PDF 446349 bytes, SHA-256
  `f89fddc50466f54c293f4fcdbec632f39b1d2db905ea48e0140c12a450a82aa6` (identical to the project's record).
  Read in full (text extraction).
* v2: Fri 13 Jun 2025 13:23:01 UTC, "From: arXiv Admin", "This paper has been withdrawn by arXiv Admin";
  "arXiv admin note: This submission has been withdrawn because it does not meet arXiv's research
  content quality standards". No PDF (HTTP 404), no licence. The withdrawal is administrative, not by
  the author, and gives no technical reason. No later version.
* Prior critiques: three web searches (identifier/title/author with "critique", "error", reddit, PubPeer,
  MathOverflow, forums) returned only the arXiv record and automatic aggregator pages. The we-solve page
  the project cites notes only the withdrawal (confirmed through a summarising fetch). One aggregator
  page returned HTTP 429. I found no itemised technical critique predating the project's. One search
  result was reported by the search tool to contain embedded instructions; they were ignored.

`ym/sources/frontier.md` line 35 ("Jacobsen v2 … is a withdrawal notice. The technical check of v1
identifies specific problems in the polymer estimate, reduction and spectral projection") is accurate.

### 2.2 Allegation by allegation

Classes: (i) correct and fatal for the step named; (ii) correct but repairable or cosmetic; (iii)
misreading; (iv) not checkable against the paper. Page numbers are printed v1 pages.

| # | Project's allegation (short quotation) | Passage in v1 | My finding | Class |
| --- | --- | --- | --- | --- |
| 1 | "‖K‖_∞ = 1 − e^{−3β/2} … At β = 640 … 1 − e^{−960}, versus 1.5g₀² = 0.0140625" | §4.2 p. 8 and A.2 pp. 21–22: "\|Kp\| ≤ 9/g₀² + 40.5/g₀⁴ ≈ A g₀², … a pragmatic fit over g₀² ≤ 10⁻² gives A ≈ 1.5" | K_p = e^{−(β/3)ReTr(1−U)} − 1 ∈ [e^{−1.5β} − 1, 0]; sup = 1 − e^{−1.5β} → 1. The paper's own bound equals 461760 at β = 640. The expansion in K = W − 1 is a strong-coupling expansion applied at β > 630 | (i) |
| 2 | "A.3's geometric ratio … must be below 1/2 … requiring g₀² < 0.003760. A.3 weakens its own 0.00752 to 0.0095" | A.3 p. 22: "≈ 7.5 × 10⁻³. To allow a margin, we adopt the slightly weaker g₀² < 9.5 × 10⁻³" | Arithmetic confirmed (script 2); at 9.5·10⁻³ the surrogate ratio is 1.26 > 1 | (ii), moot after 1 |
| 3 | "A plaquette has 20 link-sharing neighbors" | §4.1 p. 8, A.1 p. 21: "d = 2 × 2 × (4 − 1) = 12" | 4 links × 5 other faces = 20 | (ii) |
| 4 | "The actual absolute activity sum diverges in volume … at least 2^{n−1}hⁿ" | criterion of §4.2 | ∫X² = 1/18 (script 2, exact), Chebyshev ⇒ h ≥ (7/9)(1 − e^{−β/2}) > 1/2; K ≤ 0 so \|ζ(Γ)\| = ∫Π\|K_p\|; every square of an east/north staircase has a private link (brute-forced to n = 8) ⇒ \|ζ\| = hⁿ. The Kotecký–Preiss sum itself diverges at β > 630, not merely its proof | (i) |
| 5 | "Lemma G.2.2 gives 11/(48π²) for … (ReTrU)³. … The answer is 1/4" | G.2.2 p. 31: "∫_{SU(3)} (ℜTrU)³ dU = 11/(48π²)" | Exact Weyl integration (own implementation): moments 1, 0, 1/2, 1/4, 3/4. The "one-loop shift" is not derived | (i) for §4.4 / App. G |
| 6 | "Three ordinary squares cannot form a closed surface"; "a straight row of three has integral −h³" | G.2.2 "three-plaquette loops that form a closed Wilson-loop 'triangle'" | Correct (smallest closed surface is a cube; sign (−1)³ from K ≤ 0) | (i) |
| 7 | "G.2.1 sums over all locations with a rooted bound" | G.2.1 pp. 30–31, sum over P_k with N_conn(n) ≤ (12e)ⁿ | Correct: the count is per rooted polymer; the unrooted sum carries a volume factor | (i) |
| 8 | "doubling the length … gives +b log(2)g³, opposite to G.2" | Lemma 4.4.2 p. 10: "g_{k+1} = g_k − b g_k³ + R_k" with a_{k+1} = 2a_k | Correct: sign opposite to asymptotic freedom toward the infrared, ln 2 missing | (i) for the RG reading |
| 9 | "Σ_k e^{−m2^k a} has at least ⌊log₂(1/(ma))⌋ + 1 terms of size at least e⁻¹ … G.3 controls fixed a only" | G.3 p. 32: bound 1 + e^{−ma}/(1 − e^{−ma}) | Correct: bound ≈ 1/(ma), not uniform as a → 0, although Prop. 4.4.3 is invoked "as a → 0" | (i) |
| 10 | "At fixed g₅, R > 0, s → 0 and e^{−cs} → 1" | §5 pp. 11–12: "sup \|Kp\| ≤ e^{−cβ₅} … Because β₅ = 6a/g₅², these corrections vanish exponentially as a → 0 at fixed g₅" | β₅ → 0, so e^{−cβ₅} → 1: the claimed corrections do not vanish. Also sup\|K_p\| = 1 − e^{−1.5β₅}, which is not ≤ e^{−cβ₅} for large β₅ | (i) |
| 11 | "For small s the genuine small factor O(s) applies to every plaquette, including the boundary" | action (3)/(4), pp. 7, 11: one coupling β₅ on all plaquettes, j = 0 included | Correct: the boundary layer is itself at coupling β₅ → 0, not at β = 6/g₀² | (i) |
| 12 | "The normalized sum over layers is neither evaluation at j = 0 nor a gauge-covariant connection" | §3.3 p. 7, §5 p. 11: A^{(0)}_µ = (N_u+1)^{−1/2}Σ_j A_µ(x,j), U = exp(aA) | Correct: layer-wise gauge transformations do not act covariantly on the sum; "boundary correlators at j = 0" and "zero-mode observables" are used interchangeably | (i), no construction offered |
| 13 | "(N_u+1)s → β/2 … a factor of two off" | §2.3 p. 4, (3) p. 7 | Confirmed: 6πR/g₅² against 12πR/g₅² (script 2) | (ii) |
| 14 | Ref. [11] "supplies no Wilson marginal estimate" | §§2.3, 3 cite [11] for the zero-mode match | Goldberger–Wise abstract (hep-ph/9907447) concerns modulus stabilisation by a bulk scalar | correct (abstract only) |
| 15 | "\|⟨X_p⟩₅\| ≤ e^{12s} − 1 → 0" against ⟨X_p⟩₄ ≥ (1/24)log(1 + e^{−1/2}/36); covariance ≤ 2\|A\|‖F‖‖G‖q^d, q = 24(e^{3s} − 1) | project's "literal interval completion" of (4) | Constants checked (8 plaquettes per link in d = 5, range of X is 3/2, 3 other links per plaquette); Dobrushin argument standard; convexity lower bound plausible, not rechecked line by line | (i) for that reading; (iv) with respect to the paper, whose orbifold boundary conditions are unspecified — the project says so |
| 16 | boundary estimate log Z_s(U) = C + (s⁵/18⁴)ΣX(U_p) + E_s | project's own | Leading coefficient reproduced: u = s/18, disk of five faces gives d·u⁵(χ + χ̄) = s⁵X/18⁴. Error bound not checked. Not an allegation | — |
| 17 | "The signed gauge fixing fails already in finite volume … the putative normalization is zero" | §3.2 p. 6: "1 = ∫DG Π_x δ(F[^G U](x)) det M[^G U]" | Correct; this is the known Neuberger 0/0 obstruction (the project cites von Smekal–Bischoff, arXiv:1302.3183, "Lattice BRST without Neuberger 0/0 problem"; title verified). Fatal for every step using ghosts, not for gauge-invariant observables | (i), already known in general |
| 18 | "s_B²U = (1 − i)(c_x²U − Uc_y²)"; "s_B(c̄F) = bF − c̄ s_B F, not F²" | B.1 p. 23; §8.3 p. 16: "F(U)(x)² = s(c̄(x) F(U)(x))" | Recomputed by hand with the graded Leibniz rule: correct | (ii) |
| 19 | "Hermiticity alone gives no ghost reflection positivity"; ⟨(ΘF)F⟩ = −r² | §3.2 p. 6, B.3 p. 24: "the Grassmann Gaussian with Hermitian kernel M respects positivity" | Wick computation reproduced: (1 − r²) − 1 − 1 + 1 = −r² | (i) for the claim |
| 20 | "B.2's periodic Laplacian has a zero mode" | B.2 p. 23: "M(U) = M₀(1 + K_gh[U]), where M₀ is the lattice Laplacian"; B.4 exponential ghost decay | Correct: det M₀ = 0 on the torus; no mass for the ghost is derived | (i) |
| 21 | "At fixed N, a → 0 shrinks the physical box"; "Σ_z e^{−ma\|z\|} is of order (ma)^{−4}" | §6.1 p. 12, C.1 pp. 24–25: "≤ C_{k,f}, independent of a and N" | Correct. In Haar variables a does not enter the measure at all unless β(a) is specified, which it is not | (i) |
| 22 | "⟨Φ_a⟩ ≥ 6e^{−9β}a^{−4}" | §8.1 p. 15 | Correct at fixed β, which is the paper's setting. Caveat: on an asymptotically free tuning this crude bound would decay (one-loop estimate, from memory: e^{−9β(a)} ≈ a^{7.5}); the expected divergence ∝ a^{−4}/β is not what is proved | (i) at fixed β |
| 23 | "the signed permutation group of the four axes is the same finite group at every spacing" | §6.2 p. 13: "As a → 0, these discrete symmetries densify" | Correct; only translations refine | (i) |
| 24 | "Section 7 cites only OS I" | §7 pp. 13–14, ref. [3] | Correct: OS II (1975) supplies the growth condition missing from OS I; none is verified | (ii) in principle |
| 25 | "The claimed additional factor a⁴/4 fails even classically" | §8.1 p. 15: "Φ_a(x) = (a⁴/4)Φ(x) + O(a⁶)" | Correct: the a^{−4} prefactor already cancels the a⁴ | (ii) |
| 26 | Ward identities: off-diagonal metric derivatives vanish; telescoping; sign | D.1–D.3 p. 26 | Checked D.1 (only g^{µµ}g^{νν} appears) and the sign with the paper's ∇^− = f(x − ae) − f(x): correct | (i) for conservation as argued |
| 27 | OPE: "18/π⁴ needs different matching"; remainder "tends to zero even at fixed small physical r" | §9 pp. 16–17 | The project's free value 96g₀⁴/(π⁴r⁸) agrees with the standard 48(N²−1)/(π⁴x⁸) for F^aF^a (from memory, unverified) in the paper's normalisation; the paper gives no derivation to compare | (iv)/(ii) |
| 28 | Sturm–Liouville: "leave p, w, V_eff … undetermined"; F.3 "omits w"; example with eigenvalue 3/2 < 2 | §10.1 p. 17; F.1–F.3 pp. 28–29 | Correct (script 2). Moreover F.2 asserts 0 < m₀² while §2.3 needs the massless Neumann zero mode as the four-dimensional gauge field: the "gap" is a classical Kaluza–Klein scale independent of g₀ | (i) |
| 29 | "the proposed e^{amn}Tⁿ is diag(e^{amn}, 1). Its strong limit does not exist"; overlap formula; single probe; "2m₀" | §10.2–10.3 p. 18, F.5 p. 29: "P₁ = lim e^{aE₁N}T^N"; "The Sturm–Liouville result identifies E₁ = m₀" | Correct: diverges on the vacuum; the right side of the overlap formula is e^{aE₁N}⟨0\|O\|0⟩. Formally repairable by inserting 1 − P₀, but the identification E₁ = m₀ is asserted without any argument | (i) |
| 30 | finite volume: G_L(t) = e^{−t} + e^{−L}e^{−t/L} | E.3 p. 28: "Standard analytic perturbation theory … yields \|m_{0,L} − m₀\| ≤ C′e^{−mL/2}" | Counterexample valid | (i) for E.3 |

No allegation was found to be a misreading. Fatal independently of one another: 1/4 (no small parameter
at β > 630), 10/11 (no decoupling; the boundary is at vanishing coupling), 21/23 (no continuum limit or
O(4)), 28/29 (no spectral identification).

Additional observations of mine, not in the project file (from memory, unverified against the original
journals): reference [1] ("Balaban, 'Ultraviolet Stability of Three-Dimensional Yang–Mills Theories.
I–V', CMP 83 (1983) 319–420") and reference [10] ("Atkinson and L. Pösternik, 'Discrete Eigenvalue
Problems', Can. J. Math. 12 (1960)") do not match any bibliographic record I know; [5] is cited with a
year and volume different from the Brydges–Federbush paper I recall (J. Math. Phys. 19, 1978).

### 2.3 Value of the critique

Externally, little: the manuscript is unsound at an elementary level, was withdrawn within two weeks and
has, as far as I could find, never been relied upon. Internally it documents why the route contributes
nothing and it is accurate; but about 31 kB of review, including new estimates of the project's own
(items 15, 16), were spent on a paper that item 1 alone disposes of. The side results are routine
(Dobrushin uniqueness at small coupling, a five-plaquette strong-coupling term, standard spectral
counterexamples). The tone is professional and the scope statements are careful ("On the natural interval
reading", "The withdrawal supplies no technical inference", "These checks apply to that model").

**Classification: ERROR CORRECTLY IDENTIFIED BUT ALREADY RETRACTED** (administratively). **Wording: fair.**

---

## 3. Things the project claims that the evidence does not support

1. That 2602.0041v2 "asserts joint uniformity for β ≥ β₀ and all sides" and that this "is false": the
   manuscript's Appendix A.3, Remark A.2, §7.2 and §7.3 say the constant depends on, and decreases
   with, the coupling. Supported: no β-uniform gradient constant exists for n ≥ 5; the proof of the
   fixed-β theorem fails.
2. "fails at every rank": for Nc ≤ 4 only outside the volume domain of the external proof.
3. Ledger row BS, row SB and STATUS line 17 give the impression of original results; the star and cube
   exponents are an external author's, dated three days earlier. The detailed files say so.
4. `proofs/star-band.md`: "motivates the single-link barrier" understates the dependence.

Nothing in `orbifold-claim.md` or the frontier sentence about Jacobsen was found unsupported.

## 4. Scripts run (commands and outputs)

All under `ym/external-review/fable/scripts/C1/`, single-threaded, run from the repository root.

**Script 1.** `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 ~/.cache/ym-research/ym-venv/bin/python -I ym/external-review/fable/scripts/C1/star_constants.py`

```
n | delta_n | m_n | g_* | J_n | m_n+4J_n | 11n(m_n+4J_n) | > 24pi^2 ?
5 0.837758041 0.04508497187 0.5443738224 0.04325353375 0.2180991069 11.995451 False
6 1.308996939 0.1715728753 0.5350954662 0.1379091277 0.7232093859 47.731819 False
7 1.615676222 0.3193436411 0.5342577139 0.2279634493 1.231197438 94.802203 False
8 1.832595715 0.4607018268 0.5366496764 0.3044618921 1.678549395 147.71235 False
9 1.994662002 0.5876179128 0.5402752145 0.3681986563 2.060412538 203.98084 False
10 2.120575041 0.6991336837 0.5442892552 0.4214346619 2.384872331 262.33596 True
11 2.221328139 0.7965552741 0.5483159303 0.4662842306 2.661692197 322.06476 True
12 2.303834613 0.8817396825 0.5521877506 0.504450754 2.899542699 382.73964 True
16 2.524494097 1.13308175 0.5653090338 0.612571305 3.58336697 630.67259 True
20 2.652900463 1.294590772 0.5749779162 0.6792884774 4.011744681 882.58383 True
50 2.9504791 1.70850675 0.6040254377 0.8434437171 5.082281619 2795.2549 True
100 3.046703733 1.853023655 0.6156539551 0.899045163 5.449204307 5994.1247 True
24 pi^2 = 236.8705056
max |mine - Eriksson Table 1| over listed ranks = 4.62e-10
limit cube term (grid) = 0.9549150281  5(3-sqrt5)/4 = 0.9549150281
m_10 > 0.699: True  m_9 < 0.588: True
delta_10 = 27 pi/40: -5.35e-51  > 2.12: True
J_n > 0.364 for n in 10..200: True
m_n > 0 for n in 5..200: True ; m_4 = -1.0107e-51
```

**Script 2.** `python3 -I ym/external-review/fable/scripts/C1/jacobsen_checks.py`

```
Haar moments of Re Tr U on SU(3), k=0..4: ['1', '0', '1/2', '1/4', '3/4']
  => int (Re Tr U)^3 dU = 1/4  paper (Lemma G.2.2) claims 11/(48 pi^2) = 0.02321943791803574
  => int X^2 dU with X = Re Tr U/3: 1/18  (project: 1/18)
  => int |Tr U|^2 dU = 1  int (Tr U)^3 dU = 1  int (Tr U)^2 conj(Tr U) dU = 0

beta = 640: g0^2 = 0.009375  paper's surrogate 1.5 g0^2 = 0.014062499999999999
  true sup|K_p| = 1 - exp(-1.5 beta) = 1 - exp(-960); exp(-960) = 0.0
  paper's own bound 9/g0^2 + 40.5/g0^4 = 461760.0
  12 e^2 A = 133.0030097807517  1/(12 e^2 A) = 0.007518626846478482  (paper: 7.5e-3, then 'adopts' 9.5e-3)
  sum_{n>=1} r^n < 1 iff r < 1/2, i.e. g0^2 < 0.003759313423239241
  at the adopted threshold g0^2 = 9.5e-3 the surrogate ratio is 1.2635285929171411 (> 1: the paper's own series diverges there)
  link-sharing neighbours of a plaquette in d=4: 4 links * (2(d-1)-1) = 20  (paper uses 12)

h >= (7/9)(1 - e^{-beta/2}) = 0.7777777777777778  > 1/2: True
  rooted staircase polymers of size 1 : count 2^(n-1) = 1  absolute activity sum >= 0.7777777777777778
  rooted staircase polymers of size 5 : count 2^(n-1) = 16  absolute activity sum >= 4.554048332740606
  rooted staircase polymers of size 10 : count 2^(n-1) = 512  absolute activity sum >= 41.47871243387498
  rooted staircase polymers of size 20 : count 2^(n-1) = 524288  absolute activity sum >= 3440.9671703441895
  every square in every staircase (n<=8) has a private link, and the 2^(n-1) sets are distinct: True

a = 0.1  beta_5 = 0.6000000000000001  exp(-beta_5) = 0.5488116360940264  sup|K_p| = 1-exp(-1.5 beta_5) = 0.593430340259401
a = 0.001  beta_5 = 0.006  exp(-beta_5) = 0.9940179640539353  sup|K_p| = 1-exp(-1.5 beta_5) = 0.008959621227116354
a = 1e-06  beta_5 = 6e-06  exp(-beta_5) = 0.999994000018  sup|K_p| = 1-exp(-1.5 beta_5) = 8.999959500100019e-06
(N_u+1) beta_5 = 18.850155921538757   beta = 12 pi R/g5^2 = 37.69911184307752

F.3 example: lowest eigenvalue = 1.5  paper's claimed lower bound V_min/w_max = 2.0
n = 1  e^{amn} T^n = diag(1.10517, 1)
n = 10  e^{amn} T^n = diag(2.71828, 1)
n = 100  e^{amn} T^n = diag(22026.5, 1)
n = 1000  e^{amn} T^n = diag(2.68812e+43, 1)

6 e^{-9 beta} a^{-4} at beta=1, a=1e-2: 74045.88245200773

Var(YX) = 1/2 ; Var(YX | Y=1) = 1 > Var(YX): pointwise monotonicity of conditional variance fails
```

**Script 3.** `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -I ym/external-review/fable/scripts/C1/shell_partner_check.py`
(random search, fixed seed; evidence, not proof)

```
n= 5  m_n=0.045085  interior: min excess=+5.017e-07  min(excess - d_+)=+8.572e-08  boundary: min excess - m_n=+9.293e-06
n= 6  m_n=0.171573  interior: min excess=+1.619e-04  min(excess - d_+)=+3.290e-05  boundary: min excess - m_n=+5.252e-07
n= 7  m_n=0.319344  interior: min excess=+3.534e-05  min(excess - d_+)=+3.765e-06  boundary: min excess - m_n=+1.239e-06
n=10  m_n=0.699134  interior: min excess=+9.452e-03  min(excess - d_+)=+4.285e-03  boundary: min excess - m_n=+4.011e-03
n=16  m_n=1.133082  interior: min excess=+6.592e-02  min(excess - d_+)=+3.093e-02  boundary: min excess - m_n=+2.288e-04
```

**Script 4.** `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 ~/.cache/ym-research/ym-venv/bin/python -I ym/external-review/fable/scripts/C1/tilt_2d_check.py`
(exact character sums on two-dimensional tori; tests the statement of the tilt bound (1), not its proof,
and not in d = 4)

```
U1 : max over cases of log(LHS)/log(RHS) = 0.596485  at (L1,L2,|F|,beta,u,LHS,RHS) = (6, 6, 36, 3.0, 0.5, 2911727.1593584456, 68719476736.0)
SU2 : max over cases of log(LHS)/log(RHS) = 0.37086  at (L1,L2,|F|,beta,u,LHS,RHS) = (6, 6, 36, 150.0, 0.1, 277.73221025812205, 3882206.574541779)
cases checked: 1104  bound (1) violated anywhere: False
```

Other commands: `curl` downloads listed in §5, `pdftotext -layout`, `pdfinfo`, `sha256sum`, `md5sum`,
`git log` (read-only) for commit times. The project's own Python snippet in `orbifold-claim.md` was not
run; script 2 uses an independent implementation.

## 5. Source log (all accessed 17 December 2026, about 16:24–16:50 UTC)

| Source | URL | Version / date | SHA-256 of downloaded PDF (bytes) | How read |
| --- | --- | --- | --- | --- |
| ai.viXra 2602.0041 abs | https://www.ai.vixra.org/abs/2602.0041 | history v1–v4 as in §1.1 | — | HTML, direct |
| 2602.0041 v1 | https://www.ai.vixra.org/pdf/2602.0041v1.pdf | 9 Feb 2026 | `dc648a7186134ba542b6a1e9571f0303eddcaf1f00ec5f85e716899c905c772f` (438558) | Thm 1.1, §7, A.3 by text search |
| 2602.0041 v2 | …/2602.0041v2.pdf | 12 Feb 2026 | `0ec6b80c06bb89e3a3014096479746787446b8f08c00ef4028e8341340c99504` (444548) | pp. 1–20 and end of App. A read; A.1–A.2 not |
| 2602.0041 v3 | …/2602.0041v3.pdf | 6 Jul 2026 | `f67dea05d521ce5ea59caf79edca8038f0eb850b5c2256282394ca665c01afbb` (380899) | abstract, §§1–2, 4–5 excerpts, Rem. 6.6, §7, App. A–B |
| 2602.0041 v4 | …/2602.0041v4.pdf | 31 Jul 2026 | `d268921dd8fd3a1ee4b1440118692ffc53472e1c3ef84f84736b95016b1ba93d` (547537) | p. 1 fully |
| AIRR 1EK8 v1 | https://airr.science/papers/ARR-2026-1EK8XY3VEJ9J78K0/versions/v1/ (+ `…-v1.pdf`, `MANIFEST.sha256`, `metadata.json`) | 13 Dec 2026 00:34:24 UTC | `a86e819be0ad334b4e3cd7141316a80608124350f7a0d881e1c25d951e0d188d` (834371); matches manifest and Zenodo MD5 | pp. 1–7, Table 1, §5.1–5.3; §§3, 4 body, 6, 7 not |
| AIRR 3TG8 v2 | https://airr.science/papers/ARR-2026-3TG8KQ8WTF9M4SP7/versions/v2/ (+ PDF) | 15 Dec 2026 09:32:26 UTC | `56029be75e1820c6d235cfa87b43622feb995ded5b6890129f3dd62522ab9c52` (806398) | pp. 1–4, §6 |
| AIRR 7EAAAW7, 1M72VB, 7APPCT8 | https://airr.science/papers/ARR-2026-7EAAAW7WP28SQBKR/ , …/ARR-2026-1M72VBGYEF9TX8KW/ , …/ARR-2026-7APPCT8GM198ERNP/ | 12 Dec, 9 Dec, 17 Dec 2026 | — | landing-page abstract and version history only |
| ai.viXra abs pages 2602.0052, .0054–.0057, .0063, .0089, .0096 | https://www.ai.vixra.org/abs/<id> | histories read | — | abstract and history |
| 2602.0089 v1, v2 | https://www.ai.vixra.org/pdf/2602.0089v1.pdf , …v2.pdf | 18 Feb, 7 Jul 2026 | `d336cdd9ca8a19db749843798d1d837d90be66884ef0465c591e2634b609cd3a` (575292); `643a510a9377907bce72f7bf29cc4ea765ec1ef3d2b68596d1c9be87833759e7` (361983) | v1 §4.1 only; v2 not read |
| Zenodo record | https://zenodo.org/api/records/25234413 | created 2026-12-15T11:05:19Z | file MD5 `f836e6d872b29c76ac3ee5347212b630` | JSON, direct |
| GitHub API | https://api.github.com/repos/lluiseriksson/sun-multiplaquette-ym-metastability (and `/commits`, `/git/trees/HEAD`); …/lsi-herbst-obstructions-v2 | created 2026-12-13T00:26:47Z; 2026-12-15T09:15:32Z | — | JSON, direct; no code executed or downloaded |
| arXiv 2506.00284 abs v1, v2 | https://arxiv.org/abs/2506.00284v1 , …v2 | 30 May 2025; 13 Jun 2025 (withdrawn) | — | HTML, direct |
| arXiv 2506.00284 v1 PDF | https://arxiv.org/pdf/2506.00284v1 | 30 May 2025 | `f89fddc50466f54c293f4fcdbec632f39b1d2db905ea48e0140c12a450a82aa6` (446349) | read in full (text extraction) |
| Greensite–Olejník | https://arxiv.org/pdf/hep-lat/0209138v1 | 19 Sep 2002 | `5f252c4c38b272ced2665e563ea2cafaec5b94fab261ba0322de022c3aa63c3e` (40669) | pp. 1–2 |
| Bachas–Dashen | INSPIRE API query on DOI 10.1016/0550-3213(82)90181-X | 1982 | — | metadata through a summarising fetch tool (second-hand); article not opened |
| arXiv abs metadata | 1302.3183, 1908.03136, hep-ph/9907447, 2610.35286, 2204.12737 | — | — | title, authors, date, start of abstract |
| we-solve page | https://we-solve.github.io/contributions/yang-mills-existence-and-mass-gap-143040e1/attempt-1/r1/ | first posted 27 Sep 2026 (as reported) | — | summarising fetch tool (second-hand) |
| Web searches | six queries: three on the Jacobsen paper and critiques of it, one on 2602.0041, one on Bachas–Dashen, one on prior Langevin-gap bounds from centre metastability | — | — | result lists and the search tool's summaries only |
| Not relevant after opening | https://arxiv.org/html/2603.06770v1 (surfaced by a search; does not mention Jacobsen) | — | — | summarising fetch tool |
| Failed | https://synapsesocial.com/papers/W4414889052 (HTTP 429); AIRR `…3TG8…/versions/v1/…-v1.pdf` (returned HTML) | — | — | not read |

Licences: AIRR manuscripts are marked CC BY 4.0; arXiv v1 carries the arXiv nonexclusive-distribution
licence; no redistribution right is assumed for viXra PDFs. Only short quotations are reproduced here;
script 1 embeds 35 numbers from Table 1 of the CC BY manuscript for comparison.

## 6. Coverage limits

* The mathematical audit of `lsi-claim.md` is partial: (3) checked step by step at the level of the
  argument, (1) reconstructed in outline and tested only in d = 2, (3a) and (4) not verified
  analytically, §3 (frozen boundary), §5, §6 and `lsi-claim-audit.md` §5 not examined. M7 covers (1),
  (3), (3a) in more depth.
* Of the project's §2 criticisms of 0041v2 I verified items 2, 3 and the Rothaus step, agreed with item
  1 in outline, and did not examine item 4 (2602.0057) or the criticisms of 0089 beyond the statement
  of Assumption 4.1. I did not check any citation of Bałaban's papers.
* I did not read the companion papers 0052–0057, 0063, 0096 or the other AIRR records beyond their
  abstract pages, and could not retrieve the AIRR v1 import of 2602.0041.
* The proofs in the external 13 December paper were not audited; its Theorem 1.3 is used here only as
  dated prior art. Neither it nor any other Eriksson item is peer reviewed.
* "No earlier critique found" (Jacobsen) and "no earlier Langevin-gap bound found" (centre
  metastability) are statements about six web searches, not about the literature.
* Bachas–Dashen 1982, Creutz 1981 and the items marked "from memory" were not opened.
* Disqus comment threads on ai.viXra pages require JavaScript and were not seen.

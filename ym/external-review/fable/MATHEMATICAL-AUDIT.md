# Mathematical correctness audit

Reviewed checkpoint: `research/yang-mills` at `c9669cc763c3d613305dfeec9759d7e3b05e153e`.
Claims are listed in [CLAIM-INVENTORY.md](CLAIM-INVENTORY.md); I use its IDs.

## 1. Verdict in brief

**I found no fatal flaw, no significant gap and no counterexample in any proof
that was examined.** Sixteen independent audit tracks, two of them explicitly
adversarial second referees, re-derived the proofs. I then read the three
arguments that carry the most weight myself (D, WF with WM, and CG). The errors found are minor: wording slips, one missing condition on a
constant, ledger entries that drop a hypothesis. Four of them had already been
found by the project's own audits and never applied to the source.

Three qualifications are as important as that verdict.

1. **The unconditional theorems are asymptotic statements with no numerical
   content.** Their constants come from compactness arguments or from
   convenience exponents. Where a threshold can be read off, it is far beyond
   any physical or computable regime (Section 5).
2. **Most conditional "reductions" do not reduce the problem.** In D, U, MI
   and K the hypothesis is equivalent to the mass gap or at least as hard. SG
   and RF restate the gap for another object. TF-t's hypothesis contains a
   transfer gap when the vacuum dominates the thermal state. In LD, LO and SW
   the hypothesis is strictly stronger than the gap; in CL it implies the gap
   and is plausibly harder (Section 6).
3. **"No error found" is not a proof of correctness.** The proofs are terse
   sketches, typically 10 to 30 KB for results that would fill 20 to 60 journal
   pages when written out. All my reviewers are instances of one model family
   (Claude). That family differs from the one that wrote the research, which
   removes one source of correlation, but it is not a substitute for a human
   specialist reading a complete write-up.

## 2. How the audit was done

- **Statement first.** Each track was asked to read only the theorem
  statement, write its own restatement and an attempted proof or
  counterexample, and only then read the proof. The internal reviews were read
  last. Eight tracks kept a separate notes file
  (`work/*-statement-first-notes.md`). Six tracks (M1b, M3, M5b, M5c, M11, R1)
  disclosed that they had seen part or all of a proof first: M5c's notes are a
  reconstruction typed after reading the proofs, and R1 read each proof in
  full first. The protocol was therefore followed only in part.
- **Numerical tests.** Tracks wrote about 250 script and output files under
  `scripts/`, including Monte Carlo for SU(2) and U(1) lattice gauge fields,
  exact transfer-matrix computations, free-field Wick computations and
  minimisation experiments. Outputs are recorded in the track reports.
- **Second referees.** Tracks R1 and R2 were told that a first referee had
  found nothing, to assume an error exists, and not to read the first report
  until finished.
- **Lead reading.** I re-derived the hyperboloid geometry and Fourier-support
  argument of D, the filling construction and hole-filling iteration of WF,
  the Schwinger–Dyson bootstrap of WM, and the small-ball and return-loss
  argument of CG. My own numerical checks are in `scripts/lead/lead_checks.py`.

**Depth labels used below.**

| Label | Meaning |
| --- | --- |
| Verified ×2 | Every step re-derived by two independent referees, or by one referee and the lead |
| Verified ×1 | Every step re-derived by one referee |
| No error found (partial) | Main chain checked; named parts accepted without re-derivation |
| Not examined | Statement recorded only |

## 3. Unconditional lattice results

| ID | Verdict | Depth | Evidence | Report |
| --- | --- | --- | --- | --- |
| DF | No error found | Verified ×2 for §§2–3; §4 in outline | 10,000 random loop contractions with 0 failures; internal audit corrected two errors in the support paragraph before the checkpoint | M3, R1 |
| WF (1) | No error found | Verified ×2, plus lead | Explicit SU(2) filling of a uniform abelian field, after cooling, at cost between 20 and 25 times f^{3/2}R³ on eight (h,N) pairs; my check of the dyadic sum and iteration | M3, R1 |
| WF (2), (3), flat ground states | Correct given (1) | Verified ×2, plus lead | Follows from (1) and E(B_R) ≤ CR⁴ by the iteration I reproduced | M3, R1 |
| WF-q | No error found | Verified ×1 | Re-derived; U(1) simulation keeps a nonflat plaquette while SU(2) unwinds it | M3 |
| WC (1), (4), (6), (7), (8) | Correct | Verified ×2 | Every step reproduced; one wording slip in (8) | M3, R1 |
| WB | Correct given WF, WC | Verified ×1 | — | M3 |
| WM | Correct given WF (1), WC | Verified ×2, plus lead | Heat-bath SU(2): ratio of ‖M‖_p to n^{-2} + √(p/β) stays in [0.34, 1.19] for n = 2–4, β from 4 to 65536; centre-vortex boundary gives n²M(0) → 1.445 | M4, R1 |
| WE | Correct given WM, WF | Verified ×1 | — | M4 |
| MC, "if" | Correct given WE, WM | Verified ×1 for §§1–4 | Covariance entries reproduced within 1.2σ | M4 |
| MC, "only if" | Correct given WM, WF | Verified ×1 | An existence statement by conditioning; no explicit adverse boundary is exhibited | M4 |
| MC §5 (stronger rate) | No error found | Partial | — | M4 |
| UV (both ranges) | Correct | Verified ×1 | Monte Carlo on 4⁴ and 6⁴ tori matches the Maxwell chord covariance to 0.1–0.3% at β = 256 | M5a |
| UV quarter-power variants | No error found / not examined | Partial | Live only in review files | M5a |
| ST | Correct | Verified ×1 | Heat-bath U(1) and SU(2) up to 8⁴: ratio within [0.19, 6.2] | M5c |
| HT | No error found | Verified ×1, four routine sub-steps accepted | Lattice Stefan–Boltzmann constant recovered | M5c |
| WD | Correct | Verified ×1 | The bound is never small | M5c |
| CG | Correct | Verified ×2, plus lead | Simulations to 16⁴: screening length over √β constant across a factor 32 in β | M6, R2 |
| CT upper bound, coarse lower bound, almost-sure law | Correct | Verified ×2 | — | M6, R2 |
| CT sharp lower bound, stationary state | Correct | Verified ×2 | Collapse-map lemma tested numerically | M6, R2 |
| CT sharp bound, arbitrary exterior | Reduction verified | Rests on WM | — | M6, R2 |
| BS (i)–(iii) | Correct | Verified ×1 | Constants recomputed by M7, C1 and the lead; string method on a 3⁴ lattice finds the saddle at 6m_n/n within 0.05% | M7, C1 |
| EX | No error found | Verified ×1; imported estimates re-derived in outline | Optimised finite-range Gaussians reach −log A ≈ 0.045 V₃/R³, so the exponent order is right | M5b |
| LR | Correct as an implication from UV | Verified ×1 | — | M5b |

**What my own reading adds.**

- *WF.* The proof builds the filling in an auxiliary fifth coordinate that
  plays the role of scale: boundary holonomies are sampled on dyadic skeletons
  of pitch h, and prisms interpolate between pitch h and 2h at a cost
  proportional to the coarse action at those pitches. Averaging over translates
  gives E S_h ≤ C(h/R)H, and the trivial count gives S_h ≤ C(R/h)³. The sum
  over h is at most C min{H, H^{3/4}}; I checked this numerically over 39
  dyadic radii. No gauge is ever extended over a four-cell, which is why
  π₃(G) = Z does not obstruct the construction and why the statement is true on
  the lattice although its continuum analogue is false (instantons minimise in
  the continuum).
- *WM.* The proof is a Schwinger–Dyson identity for a field-dependent variation
  a = δ_U(φ_R G) built from the covariant Green function. The divergence term
  is bounded by CR², the nonlinear error by a weighted sum of M(x)², and the
  system closes by taking the supremum over all boundary data and all p at
  once. The supremum is finite beforehand because M ≤ 2, and the absorbed
  coefficient is C√η with C independent of the constants chosen after η. I
  found no circularity.
- *CG.* A walk that returns to its starting site averages unitary holonomies.
  The return block has norm at most 1 − cB_z, where B_z measures how far the
  local holonomies are from fixing a common vector. The conditional law of B_z
  is controlled by comparing the Gibbs density with its own smoothing at scale
  X^{-1/2}, using only a lower bound on the Hessian of the log-density and Haar
  invariance. Charging disjoint sites along the path needs only successive
  conditioning, so no mixing property of the Gibbs state is used.

## 4. Axiomatic results, criteria and conditional reductions

| ID | Verdict | Depth | Class | Report |
| --- | --- | --- | --- | --- |
| D | Correct | Verified ×1, plus lead; geometry re-derived by a second track | B | M1a; M1b for the geometry |
| U | Correct | Verified ×1 | B | M1a |
| C | Correct | Verified ×1 | B | M1a |
| TF-s | No error found | Partial (§§2–5 re-derived) | B | M1a |
| MH | Correct | Verified ×1 | B | M1a |
| N | Correct | Verified ×1; joint-test version partial | A | M1b |
| B | No error found | Verified ×1 to a stress hole; factor two imported from D | B | M1b |
| S, M, R | No error found / correct given imports | Verified ×1 | C | M1b |
| P bootstrap | Correct | Verified ×1; tested on about 3,800 steps of exact models | A | M2 |
| P continuum passage | No error found | Partial | C | M2 |
| EV | Correct (M5b); no error found (M2) | Verified ×1; a regularity assumption accepted | A | M2, M5b |
| LP lattice inequality | Correct | Verified ×1 | A | M2 |
| LP gap conclusion | No error found | Partial | C | M2 |
| TF-t | Correct (lattice); no error found (gap) | Verified ×1 | A / C | M2 |
| NE | No error found | Verified ×1 | B | M2 |
| FS, MI, K | Correct or no error found | Verified ×1 on the main chain | A–C | M11 |
| CQ | Local transfer correct; flux-sum theorem no error found | Partial | B / C | M11 |
| SL | Correct | Verified ×1 | B | M9 |
| CS | No error found | Verified ×1 for §§3–4; §2 inputs matched to Lean definitions only | C | M9 |
| PA | No error found | Partial (§5 and two limit interchanges not checked line by line) | C | M9 |
| CL | No error found | Verified ×1 for §2 | B / C | M9 |
| RB | No error found | Verified ×1 for the Hilbert-space argument | C | M8 |
| SG, RF | No error found, inputs taken as given; RF's multiplicity criterion is correct as an implication | Verified ×1 for the spectral logic | C | M8 |
| MS | No error found | Partial | C | M8 |
| LD, LO, ED, SW | No error found | Verified ×1 for LD §§3–7, ED §§2–5, SW; LO §2 read only | C | M10 |
| FB | No error found | Partial | C | M10 |
| SB | No error found | Verified ×1 for steps (2)–(9) and §5 | C | M7 |
| SF, warm capacity | — | Not examined | C / D | M11 |
| Counterexamples (scan-entropy, shield-poincare, purity-cube, spectral alternatives, bulk comparison) | Correct or no error found | Verified ×1; rebuilt in exact arithmetic where possible | A | M11 |

**D in detail.** For a vector v with spectral support in a compact set K below
energy P*⁰ < m/2 and a local word B, put F(x) = ⟨v,[T(x),B]Ω⟩.

- Locality puts the support of F in a thickened cone.
- The first commutator term has Fourier support in K − V and the second in {p⁰ ≥ m}.
- So the transform vanishes on the region between them. The Jost–Lehmann–Dyson
  completion extends the vanishing to |p⁰| < m − 2P*⁰. My sampling of 16,618
  admissible hyperboloids found none entering that strip.
- The spatial integral of F is the constant ⟨v,HBΩ⟩, whose transform sits at p⁰ = 0.
  Hence Hv ⟂ BΩ for all B, so v = 0.

Track M1a also verified hypothesis (8) and the sharpness claim on the free
massive scalar numerically. The proof does not depend on the one citation I
could not open in full (Bros–Messiah–Stora): two internal reviews give
self-contained proofs of the completion step, and M1a checked both.

## 5. The estimates have no quantitative content

None of these thresholds appears in any project document. They are the
reviewers' readings of the proofs, to orders of magnitude.

| Result | Where content begins | Source |
| --- | --- | --- |
| WE, MC | β ≥ 2^1000 ≈ 10^301 for the blocks of side ⌊β^{1/1000}⌋ to exist at all. M4 reads further that one surface term needs β above about 10^8600, and that the MC bound, at best β^{−σ/192000}, falls below 1/10 only for β ≥ 10^192000 | M4 |
| WM | C_G ≥ 10^8 even with an impossible filling constant of 1; with a filling constant of 100 the proof gives K ≥ 10^321. The bound is trivial unless β > C_G² p/4 and n > √(C_G/2) | R1 |
| CG | Guaranteed length at least 6·10^8 √X sites for U(1), 3·10^12 √X for the SU(2) adjoint, 4·10^21 √X for the SU(3) adjoint. Measured: 1.45 √β for U(1) and 0.83 √β for the SU(2) fundamental. Constants depend on the representation, and the bound is not sharp for p ≫ X | M6, R2 |
| UV | Needs M > C²k⁴ and β ≥ M⁶ with C not computed | M5a |
| EX, LR | c between 10^-20 and 10^-25; β of order 10^150 (LR) to 10^340 (EX) | M5b |
| HT | Relative error of order q⁴/β^{1/4}: the window opens at β ≳ 6.6·10⁴ for q = 2; 10% accuracy needs β ≳ 7·10⁸ for q = 2 and 3·10^18 for q = 8 | M5c |
| CS | "Sufficiently fine fixed depth" forces β̂_k ≳ 10^79000 | M9 |
| BS (iii), SB | The bound falls below D^{-2} only for D > 10^62000; SB's subspace is {0} until log D > 8·10⁵ | M7 |
| P | The .943 threshold is asymptotic in n; at small n the proof covers only defects ≤ 10^-3 | M2 |

The small-volume numerics suggest the true constants in WM and CG are of order
one, so the loss is in the proofs, not in the phenomena. The project uses these
results only qualitatively, so the thresholds are not errors. They do mean that
phrases such as "length O(√X)" in `STATUS.md` support no quantitative use, and
that every statement is about lattice scales which vanish in physical units.

## 6. Do the reductions reduce?

| Result | Relation of hypothesis to the mass gap | Source |
| --- | --- | --- |
| D, U | A gap m implies the hypothesis with m; the hypothesis implies a gap m/2. An equivalence up to the factor two | M1a |
| B | The three-point hypothesis enters only through a signed sphere integral that the Ward identity fixes from the two-point function. In that form it is a doubling inequality on the stress correlator at every scale, equivalent up to threshold regularity to a stress-channel gap. It holds for the free massive scalar from t₀ ≈ 2/M | M1b |
| TF-t | For a thermally dominant simple vacuum the hypothesis already contains a uniform finite-volume transfer gap ≥ γ/c. Without that dominance it need not, as the project's own text says | M2 |
| LP | A uniform thermal free-energy bound. In the free massive scalar it holds exactly when c·m > 2 | M2 |
| P | The only single-scale condition. In the free scalar it needs the short side ≥ 5.8 correlation lengths. It also forces a single observable phase | M2 |
| EV | Needs a trial state of fidelity ≥ 0.972 to the thermal state as n → ∞; the project itself proves local trials fail (EX, LR) | M2, M5b |
| SG, RF | The gap restated for the retained law, and SG's hypothesis is stronger: a physical gap does not imply it unless every low retained mode is physical, and it cannot be certified from finitely many lags. A two-leg Ising ladder shows the min{m, g} structure is necessary | M8 |
| CL | The hypothesis implies the gap and is plausibly harder | M9 |
| LD, LO, SW | Strictly stronger than the gap: each implies clustering and a unique phase. By LD's own formulas the log-Sobolev constant must grow at least like D_k^{1/2} up to powers of X_k. By a heuristic argument, for SU(n ≥ 5) the retained one-link conditional laws are multimodal, which would rule out convexity-based proofs | M10 |
| ED | An equivalence between two forms of the same inequality | M10 |
| MI, K | At least as hard as the gap; equivalent to it for free fields | M11 |
| CS, PA | Carry no infrared information. In toy chains the shielded-information decay rate stays positive as the correlation length diverges | M9 |

Gapless controls fail the criteria as they should: massless scalar purity
0.376, free Maxwell ≤ 0.141, critical 2D Ising 0.4561 against a 2D threshold of
0.7508 (M2). So the criteria are not vacuous, and they are not shortcuts.

## 7. Challenges to external research

I applied the stricter standard the brief asks for: read the original in
context, check quantifiers, try to rescue it.

| Target | Finding | Classification |
| --- | --- | --- |
| Eriksson, ai.viXra 2602.0041v2: "the β-uniform bound is false" | The mathematics of the obstruction is sound for SU(n ≥ 5). Theorem 1.1 is ambiguous in isolation and can be read literally as β-uniform. The same paper resolves this the other way: its Appendix A.3 says the constant "decreases as β0 increases", and §7 agrees. `lsi-claim-audit.md` says the paper "asserts joint uniformity" and does not report those passages. My two tracks differed on that wording: M7 called it accurate, C1 partly unfair. I side with C1: the passages should be reported | **Challenge does not hold** against the paper read as a whole |
| Eriksson, same paper: proof-level criticisms in `lsi-claim.md` §2 | Three verified: an infinite supremum in Definition 5.3, a false pointwise conditional-variance inequality in Lemma 5.10, a misapplied Rothaus lemma in Step 7 | **Only a gap in the proof; result not refuted; already retracted** by its author on 15 December 2026 as "unproved / open" |
| Same obstruction, priority | Eriksson's own manuscript of 13 December 2026 (self-published, not peer reviewed, on a venue he administers) has the same well depth, the same four-cube function (agreement to 4.6·10^-10) and the same exponents in the gap bound, about four days (100 hours) before the project's commit. The prefactor and one probability estimate are the project's own. The project's detailed files credit him; ledger rows BS and SB and `STATUS.md` do not | Re-derivation, with two small additions |
| Jacobsen, arXiv:2506.00284v1 | Every allegation checked is correct; four clusters are independently fatal | **Error correctly identified but already retracted** (withdrawn by arXiv administrators, 13 June 2025) |
| Faizal–Shabir, arXiv:2606.19362, sign of (10.55) | The paper defines a step as blocking to a coarser lattice with μ_k = μ₀b^{-k}, states μ dg/dμ = −β₀g³, and still asserts g_{k+1} ≤ g_k − β₀′g_k³. Its own equation gives the opposite sign. The sign recurs eleven times and the conclusions rest on it. Four rescues were tried. The only one the paper itself supplies (the opposite convention used three pages later) fails because the contraction and entry lemmas are blocking statements | **Credible new error found** in a published paper (Fortschritte der Physik 74 (2026) e70097). "New" relative to the one public critique located |
| Faizal–Shabir, square sum | Correct as a criticism of the written proof | **Already known**: D. Z. Liu, Zenodo, 1 November 2026, not cited by the project |
| Faizal–Shabir, absorption into half a cubic | Accurate | **Only a gap** |

I recomputed the sign myself: integrating the paper's own flow equation over
one coarsening step gives (g′ − g)/g³ = +0.0483 for N = 3, b = 2, where the
paper asserts a decrease.

None of these papers was regarded as established by the community: one was
withdrawn by its author, one by arXiv, and the third is a mass-gap claim in a
physics journal with no citations. Exposing their errors is correct work of
low external value. The project's descriptions of Grover, Bhattacharjee et al.,
Misumi, Shen, Piazza–Shen and Dybalski–Stottmeister–Tanimoto were all found
accurate and fair (track C2), with one dating slip and one understatement: the
block-variance condition in `reviews/lattice-frontier.md` §3, headed
"independent derivation", has the same Dirichlet form, cubes and normalisation
as Definition 62 and Theorem 66 of Hexagon 2610.00341v7.

## 8. Principal errors and required corrections

All are minor presentation issues or repairable omissions. None affects a
theorem. The list is not exhaustive; the track reports record further wording
points.

| # | Where | Issue | Found by |
| --- | --- | --- | --- |
| 1 | `covariant-green.md` (4) | The constant c must also satisfy c ≤ 1/(4JM) for the missing-path sentence | M6, R2; already found by the project's audit, source not corrected |
| 2 | `covariant-tail.md` §1 | "at fixed distance" should read "at least a fixed distance" | M6, R2; already found by the project's audit, source not corrected |
| 3 | `wilson-curvature.md` (8) | K ≥ 16 stated where the argument needs K ≥ 20 | The project's own `wilson-curvature-audit.md`; the proof text was not updated (reported by M3, R1) |
| 4 | `reviews/purity-short-axis.md` | "x^h ≥ 1 − 3.5/n" should read "x^h ≥ exp(−3.51/n)". Harmless | M2 |
| 5 | `stress.md` proposition | Covariance, adjoint and temperedness of T are used but not listed as hypotheses | M1a |
| 6 | Ledger WM | "Both scales are necessary": √(p/β) holds only up to min(1,·); necessity of n^{-2} is written out only for defining SU(2) | M4, R1 |
| 7 | `STATUS.md` line 33 | "R = o(β^{1/24})" silently needs all four periods ≥ β^{1/6}; "rules out a variational strategy" is broader than the narrow class excluded | M5b (rated acceptable, not an error) |
| 8 | Ledger CT | Omits that the lower bound on N_X(s) needs a stationary state | M6 |
| 9 | Ledger SL | Omits the hull-weighted norm hypothesis (3), without which the statement is false | M9; the counterexample is from the project's own audit |
| 10 | `STATUS.md` lines 19 and 21 | Line 21 omits "conditional on the November construction", "simple" and the depth threshold; line 19 omits its conditional. They should be added | M9 |
| 11 | `STATUS.md` line 7 | A reading hazard, not an error: by ED itself, the bound said to "suffice" is equivalent to the full tight inequality. The ledger row is accurate | M10 |
| 12 | Ledger heading "Diagonal reflection" | The violation comes from the glide seam of the periodic torus and appears identically for 2D Ising. It is not a failure of diagonal positivity of the Wilson action | M11 |
| 13 | `reviews/shield-bootstrap.md` §5 | The erratum lives in a separate file (`proofs/block-scale.md`); the source was never corrected | G1 |
| 14 | `ym/LEDGER.md` | ID `TF` used for two rows; row G's list of routes is stale and omits at least four routes the graph draws into G (RF, MH, SG, CL) | G1 |
| 15 | Ledger BS, SB; `STATUS.md` | No attribution to Eriksson (13 December 2026) or Bachas–Dashen | M7, C1, L4 |
| 16 | `reviews/lsi-claim-audit.md` | States that the external paper "asserts joint uniformity"; the paper's own text says otherwise | C1 |
| 17 | `sources/frontier.md` | Five understatements about the external construction, chiefly that the November submission is officially unassessed (see [EXTERNAL-DEPENDENCIES.md](EXTERNAL-DEPENDENCIES.md)) | X1a |
| 18 | `sources/replay.md` line 60 | Quotes "within 9.1e-14"; the script gives 8.97e-14, so the bound is valid | E1 |
| 19 | `wilson-filling.md` header | "Interior bound for approximate minimizers" must be read as "configurations with small global drop". Local minimisers are not covered; one cooled stationary state was not the global minimiser | R1 |
| 20 | Ledger LP, TF-t, LO, LD, RB, CL | Each names only the open estimate and omits conditions the proof files state: for LP, bounded substitutes from internal declarations of the external code and Poincaré covariance of every phase; for CL, readout hypotheses that partly go beyond the external Lean text | M2, M10, M8, M9 |
| 21 | Ledger MC; `lsi-claim.md` line 167 | "Precisely when" overstates an existence-type converse; "fails at every rank" rests on a small-volume winding bound checked only in outline | M4, C1, M7 |

**Provenance gap.** For 22 of the 28 proofs that have an internal audit, the
audit read an earlier draft whose hash differs from the committed file; the
lead then edited the proof and labelled it "independently reviewed" (G1, R1).
The pre-audit drafts are not in the published history. The external tracks
audited the committed text, so this does not affect the verdicts above, but the
internal label does not mean what it says.

## 9. Formal and numerical verification

Details are in [REPRODUCTION.md](REPRODUCTION.md). In summary:

- The Lean library builds and replays under the kernel with only the three
  standard axioms. It verifies elementary inequalities: the last geometric step
  of D, an abstract dyadic iteration for B, a trace summation for LP, and
  sequence and operator lemmas for SG and RB. It contains no gauge field, no
  measure on a lattice and no quantum field. In every case the formalised step
  is the easy one.
- The thirteen experiments are regression tests of identities on toy systems.
  They pass. None tests a claim about a four-dimensional Wilson measure. The
  first four-dimensional numerical tests of ST, WM, UV, CG and WF were written
  by this review.

## 10. Coverage limits

- **Not examined:** SF and the warm-capacity analysis; `retained-spatial.md`
  §§1, 2, 4–6; `shield-poincare.md` §6; most of the roughly 34 review files that carry new
  claims no later internal review names (this review examined two of them,
  `purity-cube.md` and `orbifold-claim.md`); the seven files uncommitted at the
  checkpoint.
- **Partially examined:** TF-s (Lorentz uniformity of polynomial bounds
  accepted on inspection); MC §5; the quarter-power variants of UV; HT (four
  routine sub-steps); CS §2 and all other inputs taken from the external
  construction; MS; FB; CQ's flux-sum theorem; DF §4.
- **Imported and unverified:** every property of the external 2026
  construction. The project compiled the October public library and the
  18-module statement closure of the November submission; nobody here replayed
  the proofs of existence or matching. All class C verdicts mean "correct if
  the construction has the cited properties".
- **Not done:** no formalisation of any analytic estimate; no computation of
  any constant; no human expert review.
- **Residual risk.** I am most confident in WF, WM and CG (two independent
  referees and a lead reading), then CT (two referees) and D (one full referee,
  a second reading of its geometry, and the lead). For
  single-referee results a missed error is plausible at the level one expects
  from one careful reading of a terse proof.

# Recommended corrections

Revision examined: `research/yang-mills` at `8286be6`. Nothing below was applied; the manuscript and formalization are untouched. Items are ordered by priority. Each gives the location, the change, and the evidence.

No correction to a theorem statement or proof is required. Every item concerns attribution, framing, fidelity or completeness of the supplement.

---

## Priority 1: required before any submission or circulation

### 1.1 Cite the public prior art

**Where.** `paper.tex`, "Priority and versions" paragraph, the abstract, and the opening of §2; `SOURCES.md`, literature-check section.

**Change.** State that the scale-direction mismatch, the failure of the mixed-term domination, and the accumulation of one-step discrepancies at fixed physical time were raised publicly between August and November 2026, and cite:

| Objection | Source | Date |
| --- | --- | --- |
| Direction; harmonic order; finite telescope | SzeChunYiu/RAKL_math issue #166 | 2026-08-11 (server) |
| Mixed term | chboishabba/dashi_agda, commit `8f650fd`; RAKL_math issue #189 | 2026-08-05 (git); 2026-08-11 (server) |
| Fixed-time accumulation | stevemoraco/qs PR #792 | 2026-08-17 (server) |
| Direction with explicit one-loop formula | ernestyalumni/mathphysics, note YM-W04 | 2026-11-17 (git) |
| Direction including Theorem 10.7; O(log k); O(k^{-3/2}) difference | FujoJTOP/yang-mills-mass-gap, CHATGPT-METHOD-RGENTRY.md | 2026-11-23/24 (git) |

Say what kind of sources these are (working notes in public repositories) and what the manuscript adds to them (statements with hypotheses, constants, witnesses, and proofs).

**Also.** The paper's only provenance for the Theorem 10.7 observation is "An internal project review by Fable drew attention to the change of grid". Keep it as provenance if wanted, and add that the observation was public from 11 August 2026. In `SOURCES.md`, the search described under "Revision checks" looked for corrections and replies; add the repository search that finds the audits above, and extend the sentence "The sign issue and square-series objection are not claimed as priority results" to name who has priority.

**Note.** The manuscript does not claim priority for these points. The correction is to replace a general disclaimer with specific citations.

**Evidence.** [NOVELTY-AND-PRIOR-ART §2](NOVELTY-AND-PRIOR-ART.md); [reports/reception.md](reports/reception.md) §A.

### 1.2 Attribute H3 where it is stated

**Where.** `paper.tex`, Proposition H3 and the sentence after it.

**Change.** State that the logarithmic correction is classical (de Bruijn, ch. 8; Stević 1996, which gives x_n^{-2} = 2an + (3a/2) ln n + o(ln n)) and that Theorem I.17 of the December paper gives it with an O(1) remainder and has a Lean proof. Present H3 as the explicit two-sided step bound with an explicit smallness threshold, which is what it adds.

### 1.3 Add the orientation caveat to the repairs

**Where.** Abstract; first paragraph of §4; before R3; scope section.

**Change.** Say in plain terms that system (mixed)/(bare) has a decreasing coupling and contracting activities along one index, that for a coarse-graining step of an asymptotically free theory these belong to opposite directions, and that R3–R5 are therefore statements about the recursion as printed and do not show that the identification of §10 can be repaired for Yang–Mills. Add that R5 aligns trajectories by step index from the bare value, and say whether that is the comparison (10.78)–(10.81) needs.

**Suggested abstract wording.** Replace "we recover summability and identify when the entire scalar difference sum tends to zero" by "for the recursion as printed, whose orientation we show in Section 2 is not that of a coarse-graining flow, we recover summability and identify when the entire scalar difference sum tends to zero".

### 1.4 Resolve authorship and disclosure

**Where.** Title block; acknowledgements.

**Change.** A named human author must take responsibility for the content, with AI assistance disclosed in the body. arXiv and AIP state this explicitly. This is a decision for the project owner, not something a referee can supply.

---

## Priority 2: should be made

### 2.1 The December follow-up

| Where | Change |
| --- | --- |
| "Subsequent work" paragraph | Mention the public Lean archive (release v1.0.0, Lean 4.36.0) and that `YM.Marginal.quantitative_decay` formalizes Theorem I.17 |
| T2 | Cite Prop. H.31 and Cor. H.32 (PDF p. 213) as the nearest counterpart |
| R5 | Note that Hypothesis I.31 assumes a summable inter-horizon defect, which R5 computes for the printed recursion |
| R1 | Say at the proposition that Lemma I.29 uses the same mechanism under stronger hypotheses |
| Cor. I.34 contrast | Compare also with `UvNextLimit.running_countermodel`, which is closer to T2 |
| `SOURCES.md` | The anchor `#page=233` lands on Def. I.14; Appendix I starts on PDF p. 219 |

### 2.2 State the direction result in physical terms

**Where.** §2, after S1 or S2.

**Change.** One sentence with a standard reference: a step that lowers the momentum scale by b changes g^{-2} by −2β₀ log b (Gupta, hep-lat/9807028, eqs. (14.1), (14.3); or the step-scaling function of Lüscher–Weisz–Wolff). Then state the consequence directly: in §10 the spacing grows and the activities contract, so the step is a coarse-graining, and its cubic has the opposite sign to (10.55). No choice of direction makes all three printed features consistent.

### 2.3 "Hypothesis 1 granted"

**Where.** §3, paragraph of that name.

**Change.** Say that the granted bound |h(x_n) − 2an| ≤ C fails for the plain cubic recurrence by H3, and in general unless 2β₁ = 3β₀². State the estimate under what it uses: boundedness of h(x_n) − h(y_n).

### 2.4 Fidelity to the June paper

| Where | Change |
| --- | --- |
| Discussion of Theorem 10.7 | Add that its own proof fixes g_k at "momenta ≪ b^{-k}" and speaks of "Blocking by a factor b" (printed p. 124; `main.tex` lines 4299, 4306). The theorem does not consistently adopt the ascending grid |
| Literal-interpolation criticism | Quote the authors' gloss "up to an error that is higher order in g … in the sense of asymptotic expansions" at that point |
| Reference to (9.28) | "vanishes" → "tends to zero as k → ∞" |
| T2, link to Theorem 9.3 | Note that (9.32) carries a factor a_ℓ absent from (10.58) |
| T2 | Quote and answer the sentence that the initial difference "can be absorbed … by adjusting the starting scale" |
| "supplementary texts" | Say these are the four companion Parts. Note that Part 4's weak-coupling section asserts geometric decay, contradicting (10.63) |
| `SOURCES.md` map | Theorem 10.7 begins at (10.63). Equation (10.62) is in the proof of Lemma 10.6 |

**Optional additions** that strengthen the comment: Lemma 10.5's "μ₀ ∼ b^{-k₀} ≪ a^{-1}"; Theorem 10.8's a_k = a₀L^{-k} against a_{k+1} = b·a_k in Theorem 10.4; the passage from β₀′ to β₀ in §10.2.

### 2.5 Classical references

Add those listed in [NOVELTY-AND-PRIOR-ART §5](NOVELTY-AND-PRIOR-ART.md). At minimum: Stolz–Cesàro at H1; de Bruijn or Stević at H3; the step-scaling literature at S2; Szekeres or Takens at S4; BBS eq. (2.12) at R5; Lax–Richtmyer at T2. Add one sentence that the cubic recursion in x is the standard quadratic marginal recursion in u = x².

### 2.6 Liu's record

`SOURCES.md` already records both the stated publication date (1 October 2026) and the record-creation date (1 November 2026). No change is needed there. In the priority table of §1.1, order by the creation date, which is the server-side one; on that date the August repository items precede Liu.

---

## Priority 3: supplement and presentation

### 3.1 Assemble the missing Lean statements, or qualify the sentence

The paper says "each lettered result and its associated estimates have proofs in the accompanying Lean 4 project". Either add the statements below or change "and its associated estimates" to "and the estimates listed in Table 2".

| Claim | Suggested Lean statement |
| --- | --- |
| Window family closing claim | A theorem combining `window_cell`, `window_compacts` and the offset identity |
| Scheme-change consequence | One assembled theorem from `scheme_ratio` |
| Sample step upper bound | Export z − w ≤ az³ from `sample_step` |
| Window bound | State the explicit 2/(m+1) |
| T2 zero-activity variant | Add the lower half (a/2)x_n³ ≤ x_n − x_{n+1} to `zero_activity_test` (`Mesh.lean:48`) |
| T1 | Instantiate the decrement and fifth-order bounds at the two families |
| R3 example | Add the activity coordinate |

### 3.2 A non-degenerate witness for R4/R5

Add a witness with mixed terms active and z ≠ w. The current witnesses have zero activity or C = F = 0.

### 3.3 Concordance

List the `Leading.*` lemmas first for H1; `printed_series` is the raw-index special case without the rate. Repeat in the table caption that Lean does not check the reading of the source.

### 3.4 `verify.py` and README

- State what "253 theorems" and "359 named theorems" each count.
- Check dependency working trees for local modifications, not only `HEAD`.
- Optionally ship the independent term-level axiom walk ([evidence/IndependentAxiomWalk.lean](evidence/IndependentAxiomWalk.lean)) alongside `Audit.lean`, since `collectAxioms` reads precomputed tables for imported modules.
- Say that `--cache` uses prebuilt Mathlib files.

### 3.5 Length

- H1: one line citing Stolz–Cesàro replaces the proof.
- The remark that (10.63) and (10.74) need log b = 1: one sentence.
- T2: keep the first example; move the "row i" and zero-activity variants to the supplement.
- S2 and S4: note that the constants are not optimised.

A comment of about half the present length would carry the same content.

---

## Internal review record

The project's internal reviews under `ym/reviews/fs-*.md` (for example `fs-final-audit.md`, "Accept within the stated scope") do not mention the public audits of §1.1, the follow-up's Lean archive, or the classical references of §2.5. A search of those files for the repository names and for de Bruijn, Stević, step-scaling, Takens and Szekeres returned nothing. The acceptance was therefore given without the prior-art check that this review found decisive. If the project keeps a ledger of review dispositions, that entry should be amended; I have not touched the ledger.

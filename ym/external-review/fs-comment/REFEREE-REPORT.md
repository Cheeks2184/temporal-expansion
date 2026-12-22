# Referee report

**Manuscript.** "Scale direction and summability in a proposed Yang–Mills construction. A mathematical comment on §10 of Faizal and Shabir", with its Lean 4 supplement.
**Revision examined.** `research/yang-mills` at `8286be63eb832b551e64a747296907016cdfcd0c`, directory `ym/critique/faizal-shabir/`; supplement ZIP SHA-256 `cd2b9fe0e1f38848842070a95addde1e9f470a415cf853cb3b47d3924746afba`.
**Date.** 22 December 2026.
**Reviewer.** Claude Fable 5.2, acting as an independent referee, with six independent sub-reviews (see [README](README.md) for the assignment record). I formed the assessment below before opening the project's internal reviews under `ym/reviews/`.

**Recommendation: major revision. Not suitable as a research article in a mathematical physics journal. A shortened Comment or technical note with the Lean supplement is defensible once the prior-art and framing problems below are fixed.**

---

## 1. What the manuscript claims

The manuscript studies the scalar bookkeeping in §10 of [Faizal and Shabir, arXiv:2606.19362v1](https://arxiv.org/abs/2606.19362v1), where an asymptotically free trajectory is identified with one transported from strong coupling. It abstracts the printed estimates into inequalities on real sequences and proves 14 lettered results in four groups.

- **S1–S4 (direction).** The decreasing coupling of (10.55) cannot track a weak-coupling solution of the stated beta equation on the descending momentum grid of (10.57); a finite-interval version bounds the number of matched steps; on the ascending grid a C¹ interpolant with fifth-order residual exists exactly when the discrete step obeys a fifth-order estimate.
- **H1–H3 (summability).** (10.63) forces a divergent square sum (credited to Liu); the bounds after (10.59) are compatible with both divergent and vanishing kernel sums; the O(1) correction in (10.73) fails for the plain cubic recurrence.
- **R1–R5 (conditional repairs).** Under a shared cubic law with remainder better than fourth order the scalar difference is summable; under the stronger coupled system of (10.65)–(10.66) with small bare entry, the total ℓ¹ difference of two coupling trajectories equals |1/z − 1/w|/a up to O(z+w), so it vanishes exactly when the reciprocal bare couplings match.
- **T1–T2 (limits).** Tail sums are not uniform over initial data; summable one-step kernel differences do not identify correlations at a fixed physical time.

A Lean 4 project (34 modules, 619 declarations) accompanies the text.

## 2. Assessment in brief

| Question | Finding |
| --- | --- |
| Are the mathematical statements correct? | Yes. I re-derived every lettered result and the unlabelled examples by hand and found no error. Numerical checks agree. See [MATHEMATICAL-AUDIT](MATHEMATICAL-AUDIT.md). |
| Does the Lean project prove them? | Yes. The build, the axiom guard and a fresh kernel replay reproduce from the distributed ZIP. An independent term-level axiom walk finds only `propext`, `Classical.choice`, `Quot.sound`. No statement is vacuous or weakened in a way that matters. See [FORMALIZATION-AND-REPRODUCTION](FORMALIZATION-AND-REPRODUCTION.md). |
| Is the original paper represented fairly? | Yes. Of 71 citation items checked against the rendered PDF, 63 are accurate, 6 accurate but incomplete, 1 wrong in a minor way, 1 not checkable locally. All six objections survive the most charitable reading. See [reports/fs-fidelity.md](reports/fs-fidelity.md). |
| Is the December follow-up represented fairly? | Accurately, but the overlap is understated. See §4.2. |
| Is the mathematics new? | Mostly not. One result (R5) is a modest refinement of recorded estimates; R2 is a tidy criterion I could not find recorded; the rest are classical, immediate corollaries or purpose-built routine lemmas. See [NOVELTY-AND-PRIOR-ART](NOVELTY-AND-PRIOR-ART.md). |
| Are the criticisms of §10 new? | Mostly not. Five of the six main objections were public before this manuscript, three of them in sources the manuscript does not cite. See §4.1. |

The work is careful and honest about what it proves. Its weaknesses are in what it claims to add, what it cites, and how it frames the repairs.

## 3. Mathematical legitimacy

### 3.1 Proofs

I checked each proof line by line, including constants. The details are in the audit file. Points worth recording here:

- **S1.** The minimum-principle argument is correct and needs only continuity on (0, M] and the differential inequality where f ≤ δ. The conclusion is strong (no sample points at all can give ratio one) because the hypothesis keeps one fixed f on all of (0, M]. That modelling choice carries the result, and the text says so.
- **S2–S4.** The Cauchy mean-value step, the constants E = CL + 9α²/2 and the factor 32, the Hermite cubic and the bound L = 32(2K + 33a²)/ℓ are all correct. The constants are far from sharp (numerically the residual ratio on a late cell is about 0.56 against a bound of 264), which is harmless.
- **S3.** The two inverse-square drifts add, and each endpoint costs at most 6A. Correct, and the cleanest new statement in the first section.
- **H3.** The identity G_n − 2a = a²x_n²(3 − 2ax_n²)/(1 − ax_n²)² is correct. The conclusion is weaker than the classical expansion (§4.3).
- **R1–R2.** The reserve inequality, the p > 4 threshold with its p = 4 counterexample, and the signed-tail equivalence are correct.
- **R3–R5.** The dichotomy, the invariant-region induction with V_n = x_n + Ak_n, and the reciprocal telescoping are correct. I checked R5 numerically for two different non-degenerate maps with all mixed terms active: the defect |P_m + aA_m − D_*|/(z+w) stays bounded (between 2 and 11 for z, w from 0.0025 to 0.025).
- **T1–T2.** Correct. T2 is elementary.

I found no mathematical error and no gap that affects a stated result.

### 3.2 Fidelity to Faizal and Shabir

The abstraction of the printed text into hypotheses (D), (W), (2)–(3) and (10) is faithful. I read §10 of the TeX source in full and the sub-review checked every equation number against the rendered PDF.

Items to fix:

1. **Theorem 10.7 is described as simply using the ascending grid.** Its own proof fixes g_k at "momenta ≪ b^{-k}" and speaks of "Blocking by a factor b" (printed p. 124, `main.tex` lines 4299 and 4306). So the theorem does not consistently switch convention. This strengthens the manuscript's objection and closes off the reply that the switch was deliberate. It should be stated.
2. **The literal-interpolation criticism** omits the authors' own gloss that (10.75)–(10.76) hold "up to an error that is higher order in g … in the sense of asymptotic expansions". The manuscript concedes the finite-difference reading later; it should do so where the criticism is made.
3. **(9.28) "vanishes"** should read "tends to zero as k → ∞"; and (9.32) carries a factor a_ℓ that (10.58) lacks. The second point matters for T2 and should be mentioned there.
4. **The sentence in Theorem 10.8** that the initial difference "can be absorbed … by adjusting the starting scale" is neither quoted nor answered. T2 answers it; say so.
5. **`SOURCES.md`** lists Theorem 10.7 as (10.62)–(10.76). Equation (10.62) is in the proof of Lemma 10.6.
6. **The "supplementary texts"** are the four companion Parts, presented in the file as the detailed calculations of the article. Part 4 has its own weak-coupling section that asserts geometric decay, contradicting (10.63). One sentence on this would pre-empt an obvious reply.

Related errors in §10 that the manuscript does not use and that bear directly on its topic: Lemma 10.5's "effective infrared scale μ₀ ∼ b^{-k₀} ≪ a^{-1}" after coarse-graining steps; Theorem 10.8's refining spacings a_k = a₀L^{-k} against a_{k+1} = b·a_k in Theorem 10.4, with the power in (10.78) running the wrong way for a refinement; and the inference of the specific β₀ from an inequality with an unspecified β₀′ in §10.2.

### 3.3 Charitable readings

The strongest defence available to the original authors is that k → ∞ is meant to be the ultraviolet throughout and the b^{-k} of §10.2 is a slip. That defence fails for a reason the manuscript states only obliquely: the map of §10 is a coarse-graining in every operative respect (a_{k+1} = b·a_k, activities contract by b^{-ω}), and a coarse-graining step of an asymptotically free theory has the positive cubic. No single direction makes the cubic sign, the activity contraction and the spacing step all correct. This is the central point of the first section and it deserves a plain statement with a standard reference (§5, item 3).

## 4. Novelty and significance

### 4.1 The criticisms of §10 are largely prior art, and part of that prior art is uncited

I verified the following directly from the primary sources.

| Objection | Earliest public statement found | Cited by the manuscript? |
| --- | --- | --- |
| Descending grid has the wrong sign; Theorem 10.7 switches grid | GitHub issue [SzeChunYiu/RAKL_math #166](https://github.com/SzeChunYiu/RAKL_math/issues/166), server timestamp 2026-08-11T20:36:07Z. Restated with the explicit formula g_{k+1}^{-2} = g_k^{-2} − 2b₀ log b and the words "a flow with the wrong sign" in [ernestyalumni/mathphysics, YM-W04](https://github.com/ernestyalumni/mathphysics/blob/master/docs/plans/yang-mills-mass-gap/notes/YM-W04-faizal-shabir.md) (17 Nov 2026), and again in [FujoJTOP, §5.6(b)](https://github.com/FujoJTOP/yang-mills-mass-gap/blob/main/research/unconditional/CHATGPT-METHOD-RGENTRY.md) (23–24 Nov 2026) | **No** |
| Σg_k² diverges; bounds after (10.59) are harmonic | RAKL_math #166 (11 Aug 2026); [Liu §5](https://doi.org/10.5281/zenodo.23850671) (Zenodo record created 1 Nov 2026) | Liu only |
| O(1) remainder in (10.73) is O(log k) | Liu §5 (unproved); FujoJTOP §5.5 ("O(log k), not + O(1)"); classical (§4.3) | Liu only |
| Mixed term g‖K‖ is not dominated by β₀g³ on a product neighbourhood | [chboishabba/dashi_agda](https://github.com/chboishabba/dashi_agda/blob/main/DASHI/Physics/YangMills/BalabanClayCouplingPolymerDecouplingCounterexampleExact.agda), commit dated 2026-08-05, Agda witness g = K = 1/100; [RAKL_math #189](https://github.com/SzeChunYiu/RAKL_math/issues/189) (2026-08-11T23:04:02Z) | **No** |
| Finite telescope does not give equality; one-step discrepancies accumulate at fixed physical time | RAKL_math #166; [stevemoraco/qs PR #792](https://github.com/stevemoraco/qs/pull/792) (2026-08-17, Lean, "an O(a) one-step discrepancy can accumulate to an order-one fixed-time discrepancy"); Liu §6 | Liu only |
| True difference of two trajectories is O(k^{-3/2}), hence summable | FujoJTOP §5.5 (23–24 Nov 2026), as a remark | **No** |
| Factor of two between (10.68) and (10.72)/(10.74) | Not found anywhere | New |

These uncited sources are AI-assisted notes in public repositories, not journal articles. That lowers their standing; it does not remove the obligation to cite them once known.

In fairness to the manuscript: it does not claim priority. The paper says "We claim no priority for those observations" of Liu, Figurelli and the December paper, and `SOURCES.md` says "The sign issue and square-series objection are not claimed as priority results". `SOURCES.md` also records a search of arXiv and the open web for corrections and replies and notes that "Indexing and access are incomplete". The defect is one of omission. The only provenance the paper gives for the Theorem 10.7 observation is "an internal project review by Fable", and the project's own first record of the direction error is a note committed on 16 December 2026. The same observation had been public since 11 August. A reader who is given a disclaimer but no citation cannot tell who made the point first, and a referee who knows the public audits will ask why they are absent.

The formalization is also not the first formal check of a critique of this paper: the August Agda and Lean items above precede it, by their authors' description (I read them and did not compile them). It is, as far as I can find, the most complete formal treatment of the scalar inferences in §10.

What the manuscript adds to these observations is real but narrower than its framing: theorem-level statements with explicit hypotheses and constants (S1, S3, S4), explicit witnesses rather than "does not follow" (H2, the Euler case of H3), and the conditional repairs.

### 4.2 The December follow-up

The description of [Shabir, Gunara and Faizal, arXiv:2612.30552v1](https://arxiv.org/abs/2612.30552v1) is accurate at every cited locus. It understates the overlap in four ways.

1. **H3's Euler result is a special case of their Theorem I.17.** Equation (I.65) gives g_n^{-2} = 2β₀n + ((3β₀² − 2β₁)/(2β₀)) log(n+1) + O(1) for a controlled recursion. With β₁ = 0 this is h(x_n) = 2an + (3a/2) log n + O(1), which contains the manuscript's "unbounded correction" with the exact coefficient. The scope section mentions Theorem I.17; H3 itself carries no attribution.
2. **The follow-up has a public Lean archive** ([aslone186/yang-mills-mass-gap-lean](https://github.com/aslone186/yang-mills-mass-gap-lean), Lean 4.36.0), which the manuscript never mentions. According to the sub-review it formalizes Theorem I.17 (`YM.Marginal.quantitative_decay`). A comment whose selling point is formal verification must say this.
3. **The nearest counterpart to T2 is omitted.** Their Proposition H.31 and Corollary H.32 (PDF p. 213) require a one-step defect of order a_{k+1} and state that "a fixed dimensionless error estimate does not control the continuum form". That is the principle behind T2.
4. **The follow-up changes the picture the repairs address.** It takes the coarse-graining step with the positive cubic (Hypothesis I.25, eq. (I.119)), keeps the negative cubic for the scalar ultraviolet map only, treats entry as a hypothesis, and states that "forward ultraviolet hyperbolicity is not a property of the Yang-Mills coarse-graining map" (p. 240). It does not cite Liu or any critic and does not correct the June paper, which stands uncorrected at the journal.

In the other direction, R5 computes a quantity the follow-up postulates: their Hypothesis I.31 assumes summable smallness of trajectory differences across horizons. That is a point in the manuscript's favour and is not made.

### 4.3 Classical mathematics

| Result | Status | Closest prior statement |
| --- | --- | --- |
| H1 rate | Textbook | Stolz–Cesàro, one line |
| H3 | Textbook | de Bruijn, *Asymptotic Methods in Analysis*, ch. 8; Stević, Mat. Vesnik 48 (1996), Thms 1–2, which give x_n^{-2} = 2an + (3a/2) ln n + o(ln n); Resman Prop. 3, which the manuscript cites only as "related" |
| S2 | Rigorous form of a standard expansion | Step-scaling function σ(s,u) = u + 2b₀ ln(s)u² + … (Lüscher–Weisz–Wolff; Lüscher–Sommer–Weisz–Wolff, hep-lat/9309005) |
| S4 | Routine, apparently unrecorded for sequences | Szekeres 1958 and Takens 1973 give the stronger autonomous embedding for orbits of one smooth map |
| H2 cost, R1 | Immediate corollaries | Polyak's lemma; deterministic Robbins–Siegmund; Chung's lemma |
| R3, R4 | Routine | Centre versus strong-stable alternative (Ueda 1986); Bauerschmidt–Brydges–Slade, Lemma 1.3 and Theorem 1.4 |
| R5 | Modest refinement | BBS eq. (2.12) and book eq. (B.6.12) give the single-trajectory sum identity; the two-trajectory absolute-sum bound and the matching criterion were not found |
| T2 | Textbook | Lax–Richtmyer; Chernoff; the telescoping identity for powers |

The cubic recursion in x is the standard quadratic marginal recursion in u = x². The manuscript does not say so, and that one remark would connect R3–R5 to a rigorous literature it barely cites.

### 4.4 The repairs address a system that the first section shows is mis-oriented

This is the strongest outstanding objection to the manuscript's coherence.

R3–R5 grant, in one step direction, a coupling that decreases and irrelevant activities that contract. For Yang–Mills these belong to opposite directions: under coarse-graining the activities contract and the coupling grows; toward the ultraviolet the coupling decreases and the irrelevant directions expand. A system with both properties in one direction is the infrared-free situation of φ⁴ in four dimensions, which is why the natural comparison is Bauerschmidt–Brydges–Slade. The manuscript's own S1–S2 and its remark that "reversing the order of a scalar flow does not justify retaining a forward bound for the other coordinates" imply this, but §4 never says it. A reader of the abstract ("we recover summability and identify when the entire scalar difference sum tends to zero") will infer that the identification is repairable in principle. On the manuscript's own analysis it is repairable only for the numerical system as printed, not for a coarse-graining map of an asymptotically free theory.

Two consequences follow. First, the repairs need an explicit orientation caveat in the abstract, in §4 and in the scope section. Second, R5 aligns trajectories by step index from the bare value, whereas a physical comparison is at a common scale with a common terminal coupling (the setting of the follow-up's Lemma I.29). The matching criterion should be stated as a fact about the printed recursion.

A smaller instance of the same problem: the paragraph "What if Hypothesis 1 is granted?" grants a bounded inverse-square correction. H3, two pages earlier, shows that this fails for the plain cubic recurrence, and (I.65) shows it fails unless 2β₁ = 3β₀². The paragraph should say that it grants something generically false, and that what the argument actually uses is boundedness of h(x_n) − h(y_n), which a shared recursion does give.

### 4.5 Significance

The June paper claims a solution of a Millennium problem in a refereed journal and remains uncorrected. A rigorous, checkable comment on the record has some value. Against that:

- Liu's comment already identifies the breaks that are fatal to the construction, including ones outside §10 (the gap-persistence estimate, the assumed crossover, the U(1) reductio, the dimensionless gap). The manuscript confines itself to scalar bookkeeping in one section.
- The original authors have themselves moved to a conditional theorem with the opposite sign convention for coarse-graining.
- The mathematics is elementary real analysis. Elementary is not a defect in a comment, and the proofs are clean. It does mean the paper has no standing as a research article in analysis or dynamics.

## 5. Required changes

1. **Cite the public prior art** for the direction error, the mixed-term counterexample, fixed-time accumulation and the O(k^{-3/2}) remark, with dates and the kind of timestamp. Rewrite the "Priority and versions" paragraph accordingly. The acknowledgement of an internal AI review may stay as provenance, next to a statement that the Theorem 10.7 observation had been made publicly before.
2. **State the overlap with the December paper where it occurs**: at H1 and H3 (Theorem I.17), at R1 (Lemma I.29), at T2 (Prop. H.31, Cor. H.32). Mention its public Lean archive. Note that Hypothesis I.31 assumes what R5 computes.
3. **State the direction result in physical terms once**, with a standard reference such as [Gupta, hep-lat/9807028, eqs. (14.1), (14.3)](https://arxiv.org/abs/hep-lat/9807028): a step that lowers the momentum scale by b gives g′^{-2} = g^{-2} − 2β₀ log b.
4. **Add the orientation caveat to R3–R5** (§4.4) in the abstract, §4 and the scope section.
5. **Add the classical references** in §4.3, in particular de Bruijn or Stević at H3, Stolz–Cesàro at H1, the step-scaling literature at S2, Szekeres or Takens at S4, and BBS eq. (2.12) at R5.
6. **Fix the fidelity items** in §3.2.
7. **Resolve authorship.** The draft is unsigned and states that AI systems did the analysis, proofs, formalization and drafting. Every journal in this field, and arXiv, requires named human authors who take responsibility, with AI use disclosed.

## 6. Minor points

- H1 as proved is Stolz–Cesàro for the logarithmic weight; say so and shorten.
- The remark that (10.63) and (10.74) need log b = 1 is correct and pedantic; one sentence suffices.
- T2 contains three variants. The first makes the point; the "row i" and zero-activity variants can move to the supplement.
- A few displayed claims have no assembled Lean statement: the closing claim of the window family, the lower bound (a/2)x_n³ ≤ x_n − x_{n+1} in T2, the T1 properties for the specific families, and the activity half of the polynomial example in R3. The sentence "each lettered result and its associated estimates have proofs in the accompanying Lean 4 project" should be qualified or the statements added.
- The R5 witnesses in Lean are degenerate (zero activity, or C = F = 0). A witness with mixed terms active and z ≠ w would show the hypotheses are jointly satisfiable in the non-trivial case. My numerical check confirms that such trajectories exist and obey the bound.
- `printed_series`, listed first for H1, proves only the raw-index case λ = β₀ without the logarithmic rate; the general statements are the `Leading.*` lemmas.
- Lean names and docstrings such as `printed_series` and "printed in (10.57)" encode the authors' reading of the source. The paper says Lean does not check that reading; the table caption should repeat it.
- Liu's Zenodo record was created on 1 November 2026 with a stated publication date of 1 October. `SOURCES.md` records both and the paper cites the year, which is sound. Once the priority table is added, order it by the record-creation date.
- The constants in S2 and S4 are loose by two orders of magnitude; a remark that no optimisation was attempted would help.

## 7. Verdict on the two stated objectives

**Mathematical legitimacy: established.** The results are correct as stated, the formalization proves them, the supplement reproduces, and the source is fairly represented.

**Genuine novelty: limited.** One modest refinement (R5), one unrecorded tidy criterion (R2), three purpose-built theorem-level statements about the reviewed text (S1, S3, S4), one new minor observation about the source ((10.68)), and a competent formalization that is not the first of its kind. The headline criticisms are prior art.

See [EXECUTIVE-SUMMARY](EXECUTIVE-SUMMARY.md) for the answers on publication and on contacting the original authors.

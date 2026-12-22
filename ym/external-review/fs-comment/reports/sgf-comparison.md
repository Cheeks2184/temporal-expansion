# Referee comparison: the Comment (rev. `8286be6`) against Shabir–Gunara–Faizal, arXiv:2612.30552v1

Date of review: 22 December 2026. Role: independent adversarial referee. Scope: what the December follow-up already contains that overlaps with the manuscript, and what the manuscript contributes beyond it. I did not judge whether the follow-up's programme succeeds and did no web literature search.

Evidence labels used throughout:

- **[V]** verified by reading the cited text (follow-up PDF, its TeX source, or its Lean archive).
- **[I]** my inference from verified text; the follow-up does not state it.
- **[NF]** searched for and not found.

Page convention: "PDF p." is the page of the 536-page arXiv PDF. The printed folio is PDF page − 1 throughout the body and appendices (e.g. printed "– 64 –" is PDF p. 65).

---

## 0. Provenance and method

| Item | Detail |
| --- | --- |
| Manuscript files read in full | `ym/critique/faizal-shabir/paper.tex` (665 lines), `SOURCES.md` (67 lines), `README.md` (72 lines) |
| Follow-up PDF | `scratchpad/src/sgf.pdf`, 536 pages, SHA-256 `c442abb24ad0dd18b10e872b7a8c220e69abd75ac9e430b47d66b4e5bdf38586`. This matches the hash recorded in `SOURCES.md`. First-page stamp: "arXiv:2612.30552v1 [hep-th] 18 Dec 2026". |
| Follow-up TeX | `scratchpad/src/sgf-tex/main.tex`, 28,794 lines |
| Read in full | Abstract and introduction; §3; §4; §8; §9 ("Formal verification in Lean"); §10; **all of Appendix I** |
| Read in part | §6.2; Appendix A; Appendix B; Appendix H (summary, H.29–H.32); Appendix J (summary, Thm J.5); Appendix K (K.39–K.41); Appendices N and O |
| Grepped | The remaining text, for: Liu, Figurelli, Zenodo, erratum, corrigendum, retraction, first reciprocals of the coupling, dichotomy, interpolation, beta-function ODE, Trotter, Chernoff, power-difference bounds |
| Follow-up Lean archive | Downloaded from the URL printed in the follow-up's §9: `https://github.com/aslone186/yang-mills-mass-gap-lean/releases/tag/v1.0.0`, asset `Yang-Mills.Mass.Gap.Lean.Code.zip`, 149,428,251 bytes, SHA-256 `9823b58b2e788c9ce8f56d095c032837ce427bb02f69a735c6ca8348b0b6850e`, 15,232 files. This was a direct fetch of an artefact the paper cites, not a literature search. **Nothing was built or executed.** I read statements only. |
| Not read, as instructed | `ym/reviews/`, `ym/external-review/`, other git branches |
| Repository | Not modified. No commits. |

Limits of this review:

- I did not compile the follow-up's Lean code, so "machine-checked" below means "the archive contains a Lean theorem with this statement and the paper says it compiles", not that I confirmed compilation.
- I did not verify the follow-up's proofs.
- `SOURCES.md` statements about INSPIRE, Crossref and arXiv version history could not be checked without a web search.
- Appendices C–G, L, M and P were grepped, not read. A statement there that uses different vocabulary from my search terms could have been missed.

---

## 1. Verification of every statement the manuscript makes about the follow-up

### 1.1 Locus check against rendered PDF numbering

| Cited locus | Where it actually is | Verdict |
| --- | --- | --- |
| "p. 64" (`SOURCES` anchor `#page=65`) | Printed folio 64 = PDF p. 65, in Appendix B | ACCURATE |
| "Appendix I" (`SOURCES` anchor `#page=233`) | Appendix I begins on PDF p. 219. PDF p. 233 is where Def. I.14 sits. | **INCOMPLETE**: the anchor lands on Def. I.14, not on the start of the appendix. The link text says "Appendix I … for the controlled scalar recursion", so the target is defensible, but a reader following it skips 14 pages, including the guide on p. 220. |
| Def. I.14, (I.55) | PDF p. 233 | ACCURATE |
| Thm. I.17, (I.65)–(I.68) | PDF p. 234 | ACCURATE. Same anchor `#page=233` is used for the theorem, which is one page later. Minor. |
| Hyp. I.25–I.26, (I.119)–(I.124) (`#page=240`) | Hyp. I.25 on PDF pp. 240–241, Hyp. I.26 on p. 241 | ACCURATE |
| Lemma I.29 (`#page=244`) | PDF p. 244 | ACCURATE |
| (I.161) | PDF p. 245, inside the proof of Lemma I.29 | ACCURATE (no anchor given) |
| Cor. I.34 (`#page=249`) | PDF p. 249 | ACCURATE |
| Authors, title, date | Shabir, Gunara, Faizal; "Spectral Convergence and Continuum Gap Persistence in Yang–Mills Theory"; 18 Dec 2026 | ACCURATE |
| PDF SHA-256 in `SOURCES.md` | Matches | ACCURATE |

### 1.2 Sentence-by-sentence check of the manuscript's claims

**(a) "Priority and versions", `paper.tex` l.64–65.** "A subsequent work … explicitly distinguishes scalar ultraviolet evolution from coarsening and gives logarithmic growth of the square sum under stronger hypotheses. … We claim no priority for those observations."

- Follow-up, PDF p. 231 [V]: "The scalar recursion below is indexed toward the ultraviolet, decreasing the spacing by L^{-1}. It is an abstract one-dimensional recursion; the Yang-Mills construction later in this section instead runs the exact coarse-graining map from a cutoff to a fixed physical scale on a finite horizon."
- Follow-up, (I.68), PDF p. 234 [V]: Σ_{j<n} g_j² = (1/(2β0)) log(n+1) + O(1).
- Verdict: **ACCURATE**. "Stronger hypotheses" is correct: Def. I.14 fixes a quintic coefficient with a g⁷ remainder and Thm. I.17 needs "sufficiently small g_0".

**(b) "Subsequent work", sentence 1.** "The December paper [p. 64 and App. I] treats the earlier programme's critical continuum conclusions as inputs requiring justification."

- Follow-up, PDF p. 65 (folio 64), Appendix B [V]: "A recent sequence of papers proposes a related reflection-positive programme based on a fixed-spacing strong-coupling gap, multiscale renormalization, continuum reconstruction, and universality [r31–r35]. The present reduction retains gauge invariance, reflection positivity, locality, and spectral control as organizing principles, but does not use the programme-critical continuum conclusions of those papers as established inputs. Those conclusions are represented below by explicit hypotheses and are proved only if the later sections discharge them."
- Verdict: **ACCURATE**. The paraphrase is fair and, if anything, restrained.

**(c) Sentence 2.** "Its Definition I.14 and Theorem I.17, (I.55) and (I.65)–(I.68), use a specified fifth-order coefficient with seventh-order remainder, and give a logarithmic term in the inverse square and a logarithmically growing square sum."

- (I.55) [V]: g_{n+1} = g_n − β0 g_n³ + β1 g_n⁵ + R_n, |R_n| ≤ C_R g_n⁷.
- (I.65) [V]: 1/g_n² = 2β0 n + ((3β0² − 2β1)/(2β0)) log(n+1) + O(1).
- (I.68) [V]: as above.
- Verdict: **ACCURATE**.

**(d) Sentence 3.** "Hypotheses I.25–I.26, (I.119)–(I.124), distinguish a positive cubic in the step from cutoff to physical scale from the negative cubic of the scalar ultraviolet map."

- Hyp. I.25, PDF p. 240 [V]: "the map runs from the cutoff toward the physical scale: u_{k+1,N} = u_{k,N} + β0 u_{k,N}³ + β1^cg u_{k,N}⁵ + R^β_{k,N}(x_{k,N}; u_{k,N})" (I.119).
- Hyp. I.26, PDF p. 241 [V]: "If the scalar ultraviolet map … is σ(u) = u − β0u³ + β1^uv u⁵ + O(u⁷), its scalar inverse is σ^{-1}(u) = u + β0u³ + (3β0² − β1^uv)u⁵ + O(u⁷)" with β1^cg = 3β0² − β1^uv (I.124).
- Verdict: **ACCURATE**.

**(e) Sentence 4.** "They include the logarithm of the block factor and distinguish the scalar inverse from an inverse of the full map."

- (I.123) [V]: β0 = b0(G) log L, b0 = 11 C_2(G)/(3(4π)²).
- After (I.124) [V]: "This relation concerns the marginal scalar coordinate, not an inverse of the full renormalization map." Hyp. I.25 [V]: "No inverse on the irrelevant Banach space is assumed."
- Verdict: **ACCURATE**.

**(f) Sentence 5.** "Lemma I.29 compares backward solutions with a common terminal coupling under additional envelope and derivative estimates."

- Lemma I.29, PDF p. 244 [V]: for each candidate sector sequence x there is a unique backward solution with u_{N,N} = u_phys, and max_k (u^+_{k,N})^{-3} |u_{k,N} − ũ_{k,N}| ≤ C_m L_βx S_4(N) ‖x − x̃‖_ε (I.148).
- Verdict: **ACCURATE but INCOMPLETE**. The sentence does not say what is being compared or what is concluded. Two things are missing that bear directly on the manuscript's R1, R3 and the "Hypothesis 1 granted" paragraph:
  1. The two solutions share the terminal coupling and differ only in the sector input x. They are not two trajectories with different couplings.
  2. The conclusion is a *cubic-weighted* sup bound obtained from an inverse-square near-isometry: Ψ′(Y) = 1 + (2β1^cg − 3β0²)u⁴ + O(u⁶) (I.157), "the order-u² terms cancel". This is the same mechanism as R1.

**(g) Sentence 6.** "Corollary I.34 uses separately assigned Hamiltonians to distinguish coordinate control from a uniform heat bound."

- Cor. I.34, PDF p. 249 [V]: on C² with vacuum (1,0), H^(1)_N = diag(0,1) and H^(0)_N = diag(0, g_N⁴) are placed on the same coordinate rows. Only the first satisfies ‖e^{-tH}P^⊥‖ ≤ Ce^{-mt} (I.180). "Neither choice is identified with the transfer operator of a tuned Wilson action."
- Verdict: **ACCURATE**.

**(h) Sentence 7.** "In T2 the one-step matrices themselves satisfy the comparison and refinement tests."

- This describes the manuscript, and the implied contrast with Cor. I.34 is fair for the printed corollary.
- Verdict: **ACCURATE, with a qualification the manuscript does not make**. The follow-up's Lean archive contains a closer variant than the printed corollary: `UvNextLimit.lean`, `inter_horizon` and `running_countermodel` [V]. There the gapless two-level family satisfies an inter-horizon comparison ‖heat(e_n) t − heat(e_{n+1}) t‖ ≤ T·(g_n⁴ + g_{n+1}⁴) on t ∈ [0,T] with summable defect, and still has no uniform decay rate. That is a different statement from T2 (it concerns consecutive horizons of one family, not one-step kernels of two semigroups), but it is the same moral with a comparison test actually satisfied.

**(i) Sentence 8.** "We evaluate neither the discharge of those hypotheses nor the conclusions of that separate paper." Verdict: **ACCURATE** as a scope statement.

**(j) "What if Hypothesis 1 is granted?", l.321.** "The inverse-square comparison is also used in [Eq. (I.161)]."

- (I.161), PDF p. 245 [V]: |u − ũ| = |Y − Ỹ| u²ũ²/(u+ũ) ≤ (u^+)³ |Y − Ỹ|, with Y = u^{-2}.
- The manuscript's identity is |x_n − y_n| = |h(x_n) − h(y_n)| x²y²/(x+y). These are the same identity.
- Verdict: **ACCURATE**.

**(k) `SOURCES.md` bullet.** Each clause repeats (a)–(j). "Theorem I.17 gives logarithmic growth of the square sum with a more precise step expansion" is ACCURATE. "We do not treat this work as an erratum" is ACCURATE: the follow-up nowhere presents itself as one (see 2(i)). The contribution paragraph's "R5 … does not require a common terminal condition" is ACCURATE as a contrast with Lemma I.29.

**(l) `README.md`.** "The December follow-up treats both scalar directions and logarithmic accumulation in Appendix I." **ACCURATE**.

### 1.3 Summary of non-ACCURATE verdicts

No statement is WRONG or MISLEADING. Three are INCOMPLETE:

1. The `SOURCES.md` "Appendix I" anchor points at PDF p. 233 (Def. I.14). The appendix starts on p. 219.
2. The description of Lemma I.29 omits its content: common terminal coupling with differing sector inputs, and a cubic-weighted bound from an inverse-square near-isometry.
3. The contrast drawn with Cor. I.34 is right for the printed corollary but does not mention the closer Lean variant with a satisfied inter-horizon comparison.

The larger incompleteness is by omission of whole loci. That is treated in §4.

---

## 2. What the follow-up contains

### 2(i) Treatment of the June paper and of its critics

- **Citations.** The June paper is reference r35 (Faizal & Shabir, Fortschr. Phys. 74 (2026) e70097, arXiv:2606.19362). It is cited only inside the block [r31–r35], twice [V]:
  - Introduction, PDF p. 5: "Earlier work of the authors pursued a reflection-positive construction starting at fixed-spacing strong coupling [r31–r35]. Here the open estimates extend along a tuned Wilson family…"
  - Appendix B, PDF p. 65: the "programme-critical continuum conclusions" passage quoted in 1.2(b).
- **Acknowledgement of error, correction, retraction.** None [NF]. The words erratum, corrigendum, retraction, withdraw and correction (in that sense) do not occur. No specific equation, lemma or section of the June paper is named.
- **Critics.** Neither Liu nor Figurelli is cited or named [NF], nor is Zenodo, in 124 bibliography items. I found no reply to any critic.
- **De facto retreat.** The follow-up presents the result as conditional [V]:
  - Abstract, PDF p. 1: "We give a conditional mass-gap theorem … Establishing the uniform Wilson estimates and constructing and identifying the renormalized local fields remain open."
  - Appendix A, PDF p. 47: "three dynamical estimates whose proofs remain outstanding".
  - §8, PDF p. 37: "A fixed-spacing strong-coupling gap supplies neither the entry into the matching window nor an estimate for the tuned terminal action."
  - Appendix N, PDF pp. 377–380: "does not establish overlap with the strong-coupling domain"; "the asymptotically free continuum trajectory begins outside that region".

  Reading these as an implicit withdrawal of the June continuum claim is my inference [I]. The follow-up does not say so.

### 2(ii) Direction of the RG map, sign of the cubic, log b, entry into a weak-coupling domain

- **Direction and sign** [V]. The coarse-graining step, cutoff to physical scale, has **+β0u³** (I.119), and main-text (3.6) says "In the coarse-graining direction". The abstract scalar ultraviolet recursion has **−β0g³** (I.55). §3.2, PDF p. 11: "The scale index k increases from the cutoff toward a fixed physical scale."
- **log b** [V]. β0 = b0 log L in both orientations: (I.74)–(I.75) in Cor. I.18 and (I.123) in Hyp. I.26.
- **Scalar inverse versus full inverse** [V]. (I.124) is stated for "the marginal scalar coordinate, not an inverse of the full renormalization map". Def. I.10: "Such a step may be the inverse of a locally invertible scalar coarse-graining coordinate; no inverse of the full renormalization transformation is asserted." §3.3, PDF pp. 13–14: "It requires no inverse for the full map on the irrelevant Banach space."
- **Status of forward ultraviolet contraction** [V]. PDF p. 240: "The preceding theorems prove assertions about their stated scalar and Banach-space recursions. Their forward ultraviolet hyperbolicity is not a property of the Yang-Mills coarse-graining map. The hypotheses below pose a different, finite-horizon mixed boundary problem in the coarse-graining direction…" Before Thm. I.21, PDF p. 235: "Its terminology does not identify these blocks with the relevant and irrelevant sectors of a Yang-Mills map oriented toward the ultraviolet."
- **Entry into a contracting weak-coupling domain.** There is no entry lemma [NF]. The June paper's "entry" is replaced by:
  - a finite-horizon mixed boundary-value problem with cutoff irrelevant data and terminal relevant and marginal data;
  - admissibility of the cutoff data as a hypothesis, Hyp. I.28: ‖K_0‖/ε_0 + ‖r_phys‖/ε_N ≤ δ0, and "The inequalities apply from k = 0 without absorbing an uncontrolled initial segment" [V];
  - entry into the matching window as a hypothesis (Hyp. 4.2 / J.33), with overlap with the strong-coupling domain declared open (App. N) [V].
- **Self-test** [V]. After (I.124) the follow-up requires v(u)²/u² → 1 for a candidate coordinate and reports that a periodic SU(2) 16⁴→8⁴ step "fails the estimate already at the leading order" (Lean `YM.Reject137.floor`). The crosswalk scope note for Thm. I.33 reads: "A normalized conditional trajectory. The uniform beta inequality is an assumption. The CP135 fixed-box trial fails it."

### 2(iii) Specific items asked about

| Item | What the follow-up has | Evidence |
| --- | --- | --- |
| Divergence of Σ g_k² | **Proved** with rate: Σ_{j<n} g_j² = (1/(2β0)) log(n+1) + O(1), for a controlled recursion (Def. I.14) with small g_0. In the coarse-graining orientation the guide says "the sum of the squared couplings grows with the horizon, whereas the sum of the fourth powers stays bounded" (PDF p. 220). | [V] (I.68); Lemma I.27 |
| Log correction in g_k^{-2} | **Proved** with exact coefficient: (I.65). One-step form (I.59): y_{n+1} − y_n = 2β0 + (3β0² − 2β1)/y_n + η_n, |η_n| ≤ C/y_n². Coarse-graining form Thm. I.33 (I.174): u_{0,N}^{-2} = 2b0 log(a_phys/a_cut,N) + O(log log). Thm. 4.1 / J.5 uses the same reciprocal recursion. | [V] |
| Summability or smallness of \|g_k − g_k′\| | Only Lemma I.29: same terminal coupling, different sector inputs, sup bound weighted by (u^+)^{-3} with factor S_4(N). Across horizons it is **assumed**, Hyp. I.31: max_k \|u_{k+1,N+1} − u_{k,N}\|/(u^+_{k,N})³ ≤ d_N, Σ d_N < ∞, labelled "additional model-dependent assumptions". | [V] |
| A formula Σ\|g_k − g_k′\| ≈ \|1/g_0 − 1/g_0′\|/(β0 log b) | **Not present.** | [NF] |
| First reciprocals 1/g | **Not used anywhere.** Only inverse squares appear. | [NF] in TeX and in 3,108 Lean modules |
| Bare coupling, tuning, common terminal coupling | The bare coupling is tuned so that the terminal coupling equals a fixed u_phys. Lemma I.27 gives a fixed envelope: S_4(N) ≤ u_phys⁴ + u_phys²/β0 uniformly in N. Hyp. I.31 states bare transversality with mismatch normalised by (u^+_{0,N})^{-3}. | [V] |
| Activity recursion: additive or multiplicative | **Additive**: K_{k+1,N} = B_{k,N} K_{k,N} + G_{k,N}(x;u) (I.121), with ‖G(0;u)‖ ≤ C_0 ε_k, ε_k = (u^+)^p, p > 2 (Hyp. I.28). Conclusion ‖r‖ + ‖K‖ ≤ C u^p (I.175). Abstract analogue: Thm. I.21 (I.98). No multiplicative recursion of the form k_{n+1} ≤ (q + C(x² + k))k. | [V]; multiplicative form [NF] |
| Dichotomy or invariant-region lemma (‖K‖ ≲ g⁴ or ‖K‖ ≤ g) | **Not present.** The word "dichotomy" does not occur. Bounds of type ‖K‖ ≤ Cg^p come from a contraction on a weighted space with the entry condition assumed. | [NF] |
| Interpolation by a differentiable function obeying the beta ODE to O(g⁵) | **Not present.** The follow-up works with discrete maps only. | [NF] |
| Fixed physical time versus one-step kernel differences | Present in a different form. Prop. H.31 / Cor. H.32, PDF p. 213: ‖T_{k+1} − J_k^* T_k^{b_k} J_k‖ ≤ ε_k gives form defect ε_k/a_{k+1}; "A fixed dimensionless error estimate does not control the continuum form"; needs ε_k^min = O(a_{k+1}) and sup Σ ε_k^min/a_{k+1} < ∞. §3.2, PDF p. 13: "A fixed dimensionless precision would yield an increasing physical error at small spacing." Hyp. I.31 requires semigroup matrix-data differences ≤ C_test d_N "uniformly on compact physical-time intervals". §6.2 (6.5)–(6.7) frames identification through matrix elements at each fixed physical time, as a hypothesis. Cor. I.34 is a two-level example. | [V] |
| ‖A^J − B^J‖ ≤ J‖A − B‖; Trotter; Chernoff | **Not present.** Lie–Trotter appears once in an unrelated heat-kernel context. No power-difference lemma in the Lean archive. | [NF] |
| Two-semigroup example | Cor. I.34 (gapped and gapless on the same coordinates). In Lean also `running_countermodel` and `hidden_mode_countermodel`. These are not two semigroups with close one-step kernels at a common lattice step. | [V] |
| Order of limits, uniformity in initial data | Uniformity in volume, cutoff, horizon and scale is **required by hypothesis** (Hyp. I.26: "uniformly in volume, cutoff, horizon, scale, and all controlled sector coordinates"). Thm. I.17 is stated for "sufficiently small g_0"; the Lean statement fixes ε before the sequence. Thm. I.33: "the asymptotic constant may depend on the fixed target". App. A: "Spatial-volume and cutoff limits must be taken in the order specified by the state construction." No counterexample to non-uniform tails. | [V]; counterexample [NF] |
| Scheme comparison and universality | Prop. B.21, PDF p. 64: "A Lipschitz estimate without the factor a^ω proves continuity of cutoff theories in the scheme parameter, not universality of the continuum limit." Thm. K.39, Cor. K.40, Remark K.41, PDF p. 315. App. N, PDF p. 382: "Universality is logically downstream from existence" and "requires … a contraction estimate on the difference between matched trajectories". | [V] |

### 2(iv) The "Formal verification in Lean" section (§9, PDF pp. 38–41)

- **Versions** [V]. Lean 4.36.0 (`lean-toolchain`: `leanprover/lean4:v4.36.0`). Mathlib revision `fc4f59e577feb1a4956671bc04ac18aaaf8cd842` from `lake-manifest.json`. The manuscript uses Lean 4.32.0 and Mathlib `81a5d257c8e4`.
- **Public code** [V]. Yes: `https://github.com/aslone186/yang-mills-mass-gap-lean/releases/tag/v1.0.0`, published 2026-12-18. The repository root holds only a README; the code is the release zip.
- **What is formalised** [V, as claimed in §9 and consistent with the archive's crosswalk].
  - Principal declarations in `Joint146.lean`, namespace `YM.OrderedRay.Endpoint`: `conditional_yang_mills146` (Thm. B.32) and `matched_spectrum146` (Thm. M.36). Both are conditional statements.
  - Register: 474 of 474 numbered results paired with declarations (172 theorems, 119 lemmas, 86 propositions, 97 corollaries); 120 definitions and 33 hypotheses inventoried separately; 3,107 local modules; axioms limited to `propext`, `Classical.choice`, `Quot.sound`.
  - The paper's own caveat: "Comparing the precise hypotheses, quantifiers and conclusions with the prose requires mathematical review".
- **Statements relevant to the manuscript** [V, read in the archive].

| Follow-up result | Lean declaration | Content |
| --- | --- | --- |
| Lemma I.16 | `YM.Marginal.reciprocal_increment` | y_{n+1} − y_n = 2β + (3β² − 2b)/y_n + η_n, \|η_n\| ≤ D/y_n², β ≤ increment ≤ 3β, for g_0 ≤ ε |
| Thm. I.17 | `YM.Marginal.quantitative_decay` | For g_0 ≤ ε: strict decrease, g → 0, \|1/g_n² − 2βn − ((3β² − 2b)/(2β)) log(n+1)\| ≤ K, Σ g^p < ∞ for p > 2, \|Σ_{j<n} g_j² − (1/(2β)) log(n+1)\| ≤ K |
| Lemma I.27 | `YM.Envelope.fixed_envelope` | Fixed envelope and uniform fourth-power sum |
| Lemma I.29 | `YM.Envelope.marginal_response` | `normM (Γ x) (Γ z) ≤ 32 * Lx * fourth * normS (x − z)` |
| Cor. I.34 | `YM.I34.coordinate_nonimplication` | Gapless family with gap g_n⁴ on the same running coupling; no uniform decay |
| (related) | `UvNextLimit.running_countermodel`, `inter_horizon` | Inter-horizon heat comparison holds with summable defect; no eventual common rate |
| Prop. H.31 | `YM.Blocking.transfer_kernel_defect`, `transfer_kernel_form_gap` | One-step kernel defect to form defect |
| Cor. H.32 | `YM.Blocking.minimal_transfer_defect`, `transfer_defect_bigO`, `accumulated_charge_bound` | (∃B, eventually ε/τ ≤ B) ⇔ ε = O(τ); accumulated bound |

- **Coincidence with the manuscript's 14 results.**
  - `quantitative_decay` **subsumes the Euler half of H3**. Put b = 0 and R = 0 in `Controlled`: it yields 1/g_n² − 2βn = (3β/2) log(n+1) + O(1) for g_0 ≤ ε, which is stronger than the manuscript's "h(x_n) − 2an → +∞" [I, from the verified statement]. The manuscript's version has an explicit threshold (a x_0² ≤ 1/2) and explicit two-sided constants, where the follow-up has an unspecified ε.
  - `quantitative_decay` **gives the rate half of H1 in a stronger form under stronger hypotheses** (O(1) error instead of a ratio limit; controlled recursion with small g_0 instead of the leading law alone).
  - No formalised statement in the archive coincides with or subsumes S1, S2 (as a differential-inequality statement), S3, S4, H2, R1, R2, R3, R4, R5, T1 or T2 [NF by grep of all 3,108 modules for power-difference lemmas, first-reciprocal comparisons, Hermite or interpolant constructions, and non-summability statements; the single `¬ Summable` hit is in `GreenDomain.lean` and unrelated].

---

## 3. Overlap matrix

Classification: **IN** = already in follow-up; **PART** = partially anticipated; **NOT** = not in follow-up.

| # | Manuscript result | Closest follow-up statement | Class | What differs |
| --- | --- | --- | --- | --- |
| S1 | Fixed-scale comparison; a decreasing coupling cannot track the stated flow (no ratio tracking) | (I.119) versus (I.55); p. 231 and p. 240 passages | **PART** | The follow-up *adopts* the corrected sign assignment by convention and hypothesis. It has no continuous f, no statement that the June assignment is inconsistent, and no obstruction theorem. |
| S2 | Both signs of a continuous-flow step, with explicit constants (E, 32E) | Hyp. I.26, (I.124), PDF p. 241 | **PART** | The follow-up states the sign reversal under scalar inversion, with log L and the fifth-order coefficient, for a discrete analytic map and asymptotically. It is not derived from a differential inequality and has no explicit constants. The manuscript's accompanying remark that reversal does not transfer bounds on other coordinates is **IN** ("not an inverse of the full renormalization map"). |
| S3 | (2c + Bℓ)m ≤ 12A; moving windows | None | **NOT** | No window-counting bound found. |
| S4 | C¹ Hermite interpolation ⇔ fifth-order step condition; alternating-offset counterexample | None | **NOT** | No interpolation of a discrete coupling by a differentiable function anywhere. |
| H1 | Σ x_n² diverges on every tail; sum/log m → 1/(2λ); "(10.63), (10.74) need log b = 1" | Thm. I.17 (I.68), PDF p. 234; Lean `quantitative_decay`; (I.74), (I.123) | **PART** | Divergence is credited by the manuscript to Liu. The rate is in the follow-up in a *stronger* form (O(1) error) under *stronger* hypotheses (Def. I.14, small g_0). The manuscript needs only the leading law, works on every tail and gives a ratio limit. The follow-up carries log L consistently but never says the June equations omit it. |
| H2a | The bounds after (10.59) are too permissive (tests of the comparison) | None. Indirectly: p > 2 weights, and "the sum of the squared couplings grows" (PDF p. 220) | **NOT** | The follow-up avoids the problem by construction and does not diagnose it. |
| H2b | Cost of iterating: P_m → 0, m·P_m → d/(1−q), (1/log m)ΣP_j → d/(1−q) | Lemma I.20 (Green bound ≤ ε_n/(θ − q)), Thm. I.21 | **NOT** | The follow-up has upper bounds for an additive recursion only. No exact rate, no lower bound, no logarithmic accumulation of the iterated product. |
| H3a | Fifth-order bound ⇒ G_n → 2a and the leading law | Lemma I.16 (I.59)–(I.60); Thm. I.17 (I.65)–(I.66) | **PART** | Follow-up is sharper under stronger hypotheses (specified β1, g⁷ remainder, small g_0). The manuscript assumes only a fifth-order magnitude bound. |
| H3b | Euler recurrence: a²x_n² ≤ G_n − 2a ≤ 12a²x_n², so h(x_n) − 2an → +∞ | Thm. I.17 (I.65) with β1 = 0, R = 0; Lean `quantitative_decay` | **IN** (stronger form) | The follow-up gives the exact coefficient (3a/2)·log(n+1) + O(1) and it is in the Lean archive. The manuscript adds an explicit smallness threshold and explicit two-sided step constants. It adds no new conclusion. |
| H3c | 1/4-normalisation remark on (10.68) | Hyp. I.25: "A coordinate normalized as a squared coupling is not substituted for u in the cubic beta recursion." | **NOT** | Tangential only. The follow-up does not discuss the June normalisation. |
| Φ_d, Ψ | Analytic test maps Φ_d(x,k) = (w, dw²), Ψ(x,k) = (x − ax³ + axk, x²) | Hyp. I.26, I.28; self-test `YM.Reject137.floor` | **NOT** | The follow-up's hypotheses exclude such maps by fiat (sector-uniform u⁷ remainder, p > 2). No counter-models to the June inference are given. |
| Hyp. 1 granted | Bounded inverse-square corrections for two sequences ⇒ \|x_n − y_n\| ≤ (C+D)w_n³ | Proof of Lemma I.29, (I.159)–(I.161), PDF p. 245 | **IN** (mechanism) | Acknowledged by the manuscript. **Undercut**: see §3.1 item 1. |
| R1 | Σ(n+1)\|e_n\| < ∞ ⇒ Σ\|D_n\| < ∞; \|r_n\| ≤ Cx^p with p > 4 suffices; p = 4 fails | Lemma I.29 (I.148), (I.157); Thm. I.17 + (I.161) | **PART** | Same mechanism (inverse-square near-isometry, then cubic conversion). The follow-up needs a C¹ step with \|∂_u R\| ≤ L u⁶, \|R\| ≤ C u⁷, a finite horizon, a common terminal value and the coarse-graining orientation. The manuscript treats arbitrary pairs with magnitude bounds only, covers 4 < p ≤ 5, has the sharp p = 4 counterexample and the weighted criterion. Note [I]: for two controlled recursions with the same β0, Thm. I.17 and (I.161) give \|g_n − g_n′\| = O(n^{-3/2} log n) in two lines, hence summability. The follow-up does not state this. |
| R2 | Signed-tail "iff" criterion | None | **NOT** | |
| R3 | Dichotomy: eventually \|r_n\| ≤ 3Cx⁵, or Σ\|x_n\| < ∞; conditional repair of (10.59) | None | **NOT** | No dichotomy or invariant-region argument. See §3.1 item 2 for the orientation caveat. |
| R4 | Small bare entry k_0 ≤ Dz² ⇒ k_n ≤ x_n and k_n/x_n⁴ contracts | Thm. I.21 (I.98), PDF p. 237; Hyp. I.28; Thm. I.33 (I.175), PDF p. 248 | **PART** | Follow-up: additive forcing assumed O(g^p), p > 2; entry ‖K_0‖ ≲ ε_0 assumed; feedback into the scalar remainder assumed away by sector-uniform bounds; conclusion ‖K‖ ≤ M g^p. Manuscript: multiplicative system, quadratic entry, derives k ≤ x and the k/x⁴ contraction and then the leading law. Different systems; neither implies the other. |
| R5 | \|P_m + aA_m − D_*\| ≤ B_*(z+w), D_* = \|1/z − 1/w\|; A_∞ → 0 iff D_* → 0 | Hyp. I.31 (assumed defect); Thm. 4.1 / J.5 ("Their inverse squares differ by O(d_N)") | **NOT** | No first reciprocals, no bare-coupling criterion, no formula for the summed difference. The follow-up compares at a common physical scale with a common terminal coupling; R5 aligns by step index from the bare value. |
| T1 | Non-uniform tails: x^{(m)}_n = (m² + n)^{-1/2}, y = (m² + m + n)^{-1/2} | Hyp. I.26, I.28 ("from k = 0 without absorbing an uncontrolled initial segment") | **NOT** (counterexample); moral **PART** | The follow-up builds uniformity into its hypotheses. It gives no example showing that pointwise control is insufficient. |
| T2 | Two-state semigroups with ‖P_{1,n} − P_{2,n}‖ ≤ τ_n and fixed-time correlations e^{-1} versus e^{-2}; ‖A^J − B^J‖ ≤ J‖A − B‖; remark on FS Thm. 9.3 | Prop. H.31 / Cor. H.32, PDF p. 213; §3.2, PDF p. 13; Hyp. I.31; Cor. I.34; Lean `running_countermodel` | **NOT** as stated; moral **PART** | The follow-up states the scaling principle (the one-step defect must be O(a) with Σ ε/a finite) and has two-level non-implication examples. It has no power-difference inequality, no example with two semigroups whose one-step kernels are close, and no reference to FS Thm. 9.3. |

### 3.1 Where the follow-up contradicts or undercuts the manuscript

I found **no mathematical contradiction**. Cross-checks I ran [I]: R1 against (I.65) with different β1 (the difference is O(n^{-3/2} log n), summable, consistent with R1 at p = 5); the Euler coefficient in H3 against (I.65) (3a/2, consistent with the manuscript's two-sided bound); R5 against the integral estimate from (I.65) (consistent to leading order).

Three places where the follow-up undercuts the *framing*:

1. **"Hypothesis 1 granted" grants something the follow-up shows is generically false.** The paragraph grants |h(x_n) − 2an| ≤ C. By (I.65), a controlled recursion has h(g_n) − 2β0 n = ((3β0² − 2β1)/(2β0)) log(n+1) + O(1), which is bounded only if 2β1 = 3β0². The manuscript's H3 shows unboundedness for Euler only. The paragraph's *conclusion* survives for two sequences with the same β0 and β1, because the logarithms cancel in the difference, but the hypothesis as granted is not the natural one. The manuscript cites (I.161) here and not (I.65).

2. **R3–R5 keep the June orientation, which the follow-up disclaims.** In (mixed) and (bare) the coupling decreases while the activities contract along the same index, starting from a bare entry, indefinitely. The follow-up says this "forward ultraviolet hyperbolicity is not a property of the Yang-Mills coarse-graining map" (PDF p. 240) and puts +β0u³ on the direction in which K contracts. This does not touch the mathematics of R3–R5. It does bear on the physical availability of the "conditional repair", and the manuscript only hints at it ("Reversing the order of a scalar flow does not justify retaining a forward bound…"; "grant (mixed) separately, in the same coordinates and direction"). A reader who has seen the follow-up will ask why the repair is stated in a frame the original authors have since abandoned.

3. **Alignment of the two trajectories.** R5's criterion aligns trajectories by step index from the bare coupling. The follow-up compares at a common physical scale with a common terminal coupling (Lemma I.29, Thm. 4.1). The `SOURCES.md` contribution paragraph notes that R5 "does not require a common terminal condition", which is true, but the paper does not explain why index alignment is the relevant comparison for (10.78)–(10.81).

---

## 4. Does the "Subsequent work" paragraph describe the overlap fairly and sufficiently?

**Fair: yes. Sufficient: no. It understates the overlap; it does not overstate it.**

What is right about it:

- Every factual statement is accurate against the rendered PDF (§1).
- It claims no priority for the direction distinction or the logarithmic growth.
- It does not use the follow-up as support for its own conclusions and declines to evaluate it.
- It correctly identifies the single strongest technical overlap, (I.161), at the place where it is used.

Where it falls short, in order of importance:

1. **H3's Euler result is contained in Thm. I.17 and this is not said where H3 is stated.** The paragraph mentions "a logarithmic term in the inverse square" in general terms, 250 lines after H3. The "unbounded correction" for the exact Euler recurrence is a special case of (I.65), with the exact coefficient, in a paper by the authors being criticised, and it is in their Lean archive. A reader of H3 would not learn this. H3b should carry an in-place citation and be presented as an elementary self-contained version with explicit constants.

2. **The nearest counterpart to T2 is omitted.** Prop. H.31 and Cor. H.32, with the §3.2 sentence "A fixed dimensionless precision would yield an increasing physical error at small spacing", state the scaling principle behind T2. The paragraph cites only Cor. I.34. A referee who knows the follow-up will regard H.31–H.32 as the obvious comparison and find it missing.

3. **Other omitted loci** that a careful reader would expect:
   - Lemma I.16 (I.59), the one-step inverse-square expansion, for H3a.
   - Thm. I.21, Hyp. I.28 and Thm. I.33, the follow-up's version of activity control (additive, p > 2, assumed entry), for R4.
   - Hyp. I.31, where smallness of trajectory differences across horizons is *assumed*, for R5. This helps the manuscript: the quantity R5 computes is one the follow-up postulates.
   - Prop. B.21, Thm. K.39 to Remark K.41 and App. N on scheme comparison and universality, for the (10.78)–(10.81) discussion.

4. **The follow-up's public Lean formalisation is not mentioned anywhere**, neither in "Subsequent work", nor in the manuscript's own formal-verification section, nor in the README. Both projects formalise statements about the same cubic recursion, and `YM.Marginal.quantitative_decay` overlaps H1 and H3. A formal-verification section that is silent on a 3,107-module public formalisation by the criticised authors, released four days before this review, will look uninformed.

5. **The orientation of R3–R5 is not addressed** (§3.1 item 2). One sentence would do.

6. **Two facts about the follow-up that help the manuscript are left out.** It cites neither Liu nor Figurelli nor any critic, and it does not acknowledge any error in §10 of the June paper; its abstract now presents the result as conditional with the Wilson estimates open. Stating the first two is a matter of record, not a judgement of the programme. Without them a reader may assume the follow-up supersedes the Comment. It does not: none of S3, S4, H2, R2, R3, R5, T1 or T2 appears there, and nowhere does the follow-up tie its changes to specific June equations.

Does it overstate anything? One phrase is slightly generous to the follow-up: "treats the earlier programme's critical continuum conclusions as inputs requiring justification" could be read as the follow-up engaging with those conclusions one by one. It makes a single generic statement and names none of them.

### Recommended edits

- Add in-place citations: at H1 (rate) to Thm. I.17 (I.68); at H3 to Lemma I.16 and Thm. I.17 (I.65), stating plainly that the Euler case follows from (I.65) with β1 = 0; at R1 to Lemma I.29 (I.148), (I.157); at T2 to Prop. H.31 / Cor. H.32.
- In "Hypothesis 1 granted", cite (I.65) alongside (I.161) and say that the granted bound holds only when 2β1 = 3β0², while the difference estimate needs only equal coefficients.
- Add one sentence on the follow-up's Lean archive (URL, version, the declaration matching Thm. I.17) to the formal-verification section.
- Add one sentence on orientation to the remark after R5.
- Add one sentence of record: the follow-up cites the June paper only in a block citation, names no critic and identifies no specific correction.
- Fix the `SOURCES.md` "Appendix I" anchor (`#page=219`), or relabel the link "Definition I.14".

### What the manuscript contributes beyond the follow-up

Verified absent from the follow-up's text and Lean archive:

- S1 as an obstruction statement about the June assignment; S3; S4.
- H2, including the exact rate m·P_m → d/(1−q).
- The test maps Φ_d and Ψ.
- R1's threshold and generality (p > 4, magnitude bounds only, sharp at p = 4); R2.
- R3's dichotomy; R4 for the multiplicative system with quadratic entry; R5 and its first-reciprocal criterion.
- T1 and T2 as explicit counterexamples; the power-difference inequality.
- Every link to specific equations of §10 of the June paper, (10.59)–(10.81), and to FS Thm. 9.3. The follow-up names none of them.

Contained in the follow-up, so not a contribution: the Euler unbounded correction (H3b), the logarithmic rate of the square sum under controlled hypotheses, the sign reversal under scalar inversion with log L, the scalar-versus-full-inverse distinction, and the inverse-square difference identity.

---

## 5. Could not be found or verified

- Any citation of, or reply to, Liu, Figurelli or other critics in the follow-up: not found.
- Any acknowledgement of a specific error in the June paper: not found.
- Any use of first reciprocals 1/g, any dichotomy lemma, any differentiable interpolation of the coupling, any ‖A^J − B^J‖ ≤ J‖A − B‖ or Chernoff-type statement: not found in the TeX or in the Lean archive.
- Compilation of the follow-up's Lean code: not attempted.
- `SOURCES.md` statements about INSPIRE, Crossref and arXiv version history: not checked (no web search permitted).
- Appendices C–G, L, M and P of the follow-up were grepped, not read in full.

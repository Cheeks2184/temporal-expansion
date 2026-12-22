# Reception and prior-art report: Faizal–Shabir Yang–Mills construction and the §10 critique

Search date: 22 December 2026. Referee: independent literature/reception search (subagent).
Not read, by instruction: anything under `ym/reviews/` or `ym/external-review/`, and other git branches.

Conventions used below

- **[READ]** = I fetched the item today and the statement is taken from its text or API metadata.
- **[INFER]** = my inference from what I read.
- **[NOT ACCESSIBLE]** = the source refused automated access; nothing can be said either way.
- **[NONE]** = the search ran and returned nothing relevant.
- The manuscript's six criticisms are numbered (1) scale direction, (2) Σg_k² convergence, (3) non-summable
  comparison bounds after (10.59), (4) O(1) correction to g_k^{-2} and the (10.68) factor-of-two normalisation,
  (5) mixed remainder g‖K‖ vs β0 g³, (6) one-step sums / (10.81) do not identify fixed-physical-time Schwinger functions.
- Timestamp reliability: GitHub issue/PR `created_at` and Zenodo `created` are server-side. Git commit dates and
  Zenodo `publication_date` are author-supplied and can be set arbitrarily. I mark which kind each date is.

---

## 0. Headline findings

1. **The scale-direction error (1) was stated publicly before 22 Dec 2026.** Earliest found: GitHub issue
   SzeChunYiu/RAKL_math #166, server timestamp **2026-08-11T20:36:07Z**. It was restated independently on
   17 Nov 2026 (ernestyalumni/mathphysics, with the explicit one-loop formula and the words "wrong sign"),
   confirmed 21 Nov 2026 (a second reviewer in the same repo) and again 23–24 Nov 2026 (FujoJTOP, including
   the Theorem 10.7 convention switch). Neither Liu nor Figurelli raises it. Every instance is an AI-assisted
   note in a public GitHub repository; none is a journal article, arXiv preprint or Zenodo record.
2. **(5) was raised with a self-described machine-checked Agda counterexample on 5 Aug 2026** (git commit date,
   author-supplied) in chboishabba/dashi_agda, with an invariant-cone conditional repair; and independently in
   RAKL_math #189 (11 Aug 2026, server timestamp) and stevemoraco/qs PR #868 (18 Aug 2026, server timestamp, Lean).
3. **(6) was raised and claimed Lean-verified on 17 Aug 2026** (stevemoraco/qs PR #792, server timestamp).
4. **(2)/(3) predate Liu.** RAKL_math #166 (11 Aug 2026) states the harmonic-order obstruction; Liu's Zenodo record
   was created 1 Nov 2026 (server-side), whatever its stated publication date of 1 Oct 2026.
5. **The (10.68) factor-of-two / quarter normalisation part of (4) was found nowhere.** The logarithmic-correction
   part of (4) was stated by FujoJTOP on 23–24 Nov 2026 ("O(log k), not O(1)").
6. **Conditional repairs and formal verification by others exist** (Agda and Lean, August 2026). What I did not find
   elsewhere: the iff criterion on Σ|g_k − g_k'| in terms of reciprocal bare couplings, a formalization of the
   scale-direction obstruction, or a formalization of the harmonic/logarithmic-cost statements.
7. **The manuscript's `SOURCES.md` and priority paragraph cite none of these GitHub audits.** Its factual claims that I
   could test are all confirmed (section 7). Its omission is the main correction I recommend.
8. **Journal and arXiv status: no correction, comment, reply, expression of concern or retraction** for any of the
   five journal papers; both arXiv items are still v1; the December paper neither corrects nor supersedes the June work;
   no author response to any critic was found.
9. **Liu's companion manuscript is not public** anywhere I could search.
10. **Coverage is sparse and non-traditional.** No discussion was found on Hacker News, Stack Exchange/MathOverflow,
    Not Even Wrong, Wikipedia, arXiv trackbacks, or in the press. PubPeer, Reddit, Google Scholar, and the Wiley and
    World Scientific article pages could not be checked.

---

## A. Public criticism, comment and discussion

### A.1 Chronological table

| Date (kind) | Author / venue | URL | (1) | (2) | (3) | (4) | (5) | (6) | Other |
|---|---|---|---|---|---|---|---|---|---|
| 2026-06-27 (page text) | pith.science machine review ("grok-4.3", "not reviewed by a person") | https://pith.science/paper/2606.19362 | – | – | – | – | – | – | no per-scale defect bound / accumulation over O(log 1/a) scales |
| 2026-08-05 (git commit) | chboishabba/dashi_agda (DASHI; ChatGPT-assisted), Agda | https://github.com/chboishabba/dashi_agda/blob/main/DASHI/Physics/YangMills/BalabanClayCouplingPolymerDecouplingCounterexampleExact.agda | – | – | – | – | **yes** | partial | cone repair; telescoping needs strict budget; scope audit of all five papers |
| 2026-08-11 13:04Z (server) | SzeChunYiu/RAKL_math issues #69, #92, #93; PR #97 | https://github.com/SzeChunYiu/RAKL_math/issues/93 | – | – | – | – | – | – | Lemma A.10 induction; Thm 5.4 Δ_k ≥ 0 does not give the bound; β_K → β_* not ∞; fixed-physical-time gap normalisation |
| 2026-08-11 19:47Z (server) | RAKL_math PR #157 | https://github.com/SzeChunYiu/RAKL_math/pull/157 | – | – | – | – | – | – | Thm 5.3 eq. (5.11) false (n ρ^{n-1} ≤ ρ^{n-1}/(1−ρ)) |
| **2026-08-11 20:36Z (server)** | **RAKL_math issue #166**; PR #168 | https://github.com/SzeChunYiu/RAKL_math/issues/166 | **yes (first found)** | **yes** | **yes** | – | – | partial | |
| 2026-08-11 22:08Z (server) | RAKL_math issue #177 | https://github.com/SzeChunYiu/RAKL_math/issues/177 | – | – | – | – | – | partial | finite telescope ≠ vanishing; Lemma F.10 endpoint |
| 2026-08-11 23:04Z (server) | RAKL_math issue #189; PR #193 | https://github.com/SzeChunYiu/RAKL_math/issues/189 | – | – | – | – | **yes** | – | additive (10.34)/(10.39) vs multiplicative (10.65)–(10.66) |
| 2026-08-13 (server) | stevemoraco/qs PR #348, Lean | https://github.com/stevemoraco/qs/pull/348 | – | – | – | – | – | – | finite countermodels for gap transport (Thm 5.4) |
| **2026-08-17 (server)** | stevemoraco/qs PR #792, Lean | https://github.com/stevemoraco/qs/pull/792 | – | – | – | – | – | **yes** | |
| 2026-08-17 (server) | stevemoraco/qs PR #834, Lean | https://github.com/stevemoraco/qs/pull/834 | – | – | (repair) | – | – | (repair) | "conditional repair of the Faizal–Shabir AF/IR telescope" |
| 2026-08-18 (server) | stevemoraco/qs PR #868, Lean | https://github.com/stevemoraco/qs/pull/868 | – | – | – | – | **yes (repair)** | – | parabolic cone for Thm 10.4 |
| 2026-08-19/20 (server) | stevemoraco/qs PRs #912, #939, Lean | https://github.com/stevemoraco/qs/pull/912 , https://github.com/stevemoraco/qs/pull/939 | – | – | – | adjacent | – | (repair) | fixed-scale matching; two-loop scheme constant in the inverse-square coordinate |
| 2026-09-14 (Zenodo) | R. Figurelli, Zenodo 22759416 | https://doi.org/10.5281/zenodo.22759416 | – | – | – | – | – | principle only | Thm 5.4, 5.6, 11.1, 7.3/7.4 |
| 2026-09-14 (git) | Joe-Simo/yang-mills-mass-gap | https://github.com/Joe-Simo/yang-mills-mass-gap/blob/main/research/audits/U002_transfer_limit_audit.md | – | – | – | – | – | – | Thm 11.1 (11.3) lower vs (11.5) upper bound |
| 2026-09-16 (git) | grandchallenge/MATHFORGE | https://github.com/grandchallenge/MATHFORGE/blob/main/sources/YM-001/YM_D006_D009_EXTERNAL_SOURCE_AUDIT.md | – | – | – | – | – | – | "Fatal direction error in the displayed spectral step" (Thm 11.1) |
| 2026-09-25 (Zenodo) | Salomé, Zenodo 22958859 | https://doi.org/10.5281/zenodo.22958859 | – | – | – | – | – | – | neutral: "a published claim whose standing the community has not yet settled" |
| 2026-09-30 (git) | arthurpetron/ym_mass_gap_sheaf | https://github.com/arthurpetron/ym_mass_gap_sheaf/blob/main/audits/AUDIT-SOURCE-ORBIT-AND-RG-STEP-2026-09-30.md | – | – | – | – | – | – | (5.23), (11.3)/(11.5), Thm 5.6, App. D |
| 2026-10-02 (file header; repo created 2026-11-18) | Qamarbajwa/yang-mills-lean4 | https://github.com/Qamarbajwa/yang-mills-lean4/blob/main/literature/CLAIM-AUDIT-FAIZAL-SHABIR-2026.md | – | – | – | – | – | – | dimensionless-gap triviality, crossover, OS1; "CLAIM_REJECTED" |
| 2026-11-01 (Zenodo `created`; stated publication 2026-10-01) | D. Z. Liu, Zenodo 23850671 | https://doi.org/10.5281/zenodo.23850671 | – | **yes** | **yes** | partial | – | partial | Thm 5.4; crossover assumed; U(1) reductio; dimensionless gap |
| 2026-11-06 (Zenodo) | A. Chai, Zenodo 24020505 | https://doi.org/10.5281/zenodo.24020505 | – | – | – | – | – | – | "Proof not assessed here" |
| **2026-11-17 13:19Z (git)** | ernestyalumni/mathphysics, YM-W04 (author line "strategist, Claude Opus 5.5") | https://github.com/ernestyalumni/mathphysics/blob/master/docs/plans/yang-mills-mass-gap/notes/YM-W04-faizal-shabir.md | **yes** | – | – | – | – | – | a_{k+1} = b a_k vs a_k = b^{-k} a_0 |
| 2026-11-19 (Zenodo) | Junhu Park, Zenodo 24363112 | https://doi.org/10.5281/zenodo.24363112 | – | – | – | – | – | – | strong-coupling Thm 3.3: Ursell bound (3.18), (B.39) |
| 2026-11-21 (git) | ernestyalumni/mathphysics, YM-O03 (Codex reviewer) | https://github.com/ernestyalumni/mathphysics/blob/master/docs/plans/yang-mills-mass-gap/notes/YM-O03-codex-review-2026-11-21.md | **yes (confirms)** | – | – | – | – | – | Thm 11.1 counterexample |
| 2026-11-22 (Zenodo) | Rajabu, Zenodo 24436257 | https://doi.org/10.5281/zenodo.24436257 | – | – | – | – | – | – | neutral: "β⋆ is not given explicitly" |
| **2026-11-23/24 (file header / git)** | FujoJTOP/yang-mills-mass-gap | https://github.com/FujoJTOP/yang-mills-mass-gap/blob/main/research/unconditional/CHATGPT-METHOD-RGENTRY.md | **yes** | **yes** | **yes** | **log part** | – | – | Lemma 10.5; Thm 10.8/F.10 same-bare-action premise; ε_k name collision |
| 2026-11-27 (git) | FujoJTOP, HT7-FAIZAL.md | https://github.com/FujoJTOP/yang-mills-mass-gap/blob/main/research/v3/species/HT7-FAIZAL.md | – | – | – | – | – | – | (7.12) vs F.8; (A.6) is an assumption |
| Nov–Dec 2026 (Zenodo) | Medina Zerpa (three records) | via OpenAlex citing list of 10.1002/prop.70097 | – | – | – | – | – | – | "still subject to scrutiny" |
| 2026-12-14 (git) | dashi_agda, Lean 4 | https://github.com/chboishabba/dashi_agda/blob/main/Artifacts/ym-terminal-frontier/GapBudgetCounterexample.lean | – | – | – | – | – | – | Thm 5.6 (5.43)–(5.47) |
| 2026-12-21 (git) | Jehu-Lara/yang-mills | https://github.com/Jehu-Lara/yang-mills/blob/main/history/AUDITORIA_V.md | – | – | – | – | – | – | Thm 11.1; App. D; (D.49) x+ε ≤ x e^ε fails |

Further items that mention the paper without analysing §10 (all git-dated, all [READ]): dougdotcon/tamesis-research-archive
(Jul–Aug 2026, status tracking), ShantiDraconis/M-Core (2026-10-22, listing), KirtusJ/Millennium-Prize-Problems
(2026-11-23, abstract-only review; U(1) objection), StevenHrovat/gravity (2026-11-21, excluded as unvetted),
fsantibanezleal/CAOS_RESEARCH (2026-11-24, "unverified claim"), JeremyHennessy/Quantum-index (2026-12-03, could not
access the proof), altair-veyr/su2-3d-lattice-gap (2026-12-09), Kuprel/quantum (Dec 2026; notes the a_{k+1} = b·a_k vs
a_k = b^{−k}·a_0 mismatch between Theorems 5.4/11.1 and the continuum limit), OpenRSI-Foundation commons pages,
jpbruneton/open_quantum_problems (2026-12-21; 2612.30552 "screened and not used"),
JoseClaudioSJr/yang-mills-mass-gap-lean PR #46 (2026-12-21; adds 2612.30552 to related work).

### A.2 Quotes for the items that bear on (1)–(6)

**RAKL_math issue #166** [READ], created 2026-08-11T20:36:07Z, state open, 0 comments, repo public (created the same day, 0 stars).
Title: "[YM-S1c1a] Repair AF/IR continuum identification summability and scale orientation".

- (1): "The first AF discussion defines `mu_k = mu_0 b^{-k}` while taking `g_k` decreasing and compares this with
  `mu dg/dmu = -beta_0 g^3`; later Theorem 10.7 instead uses `mu_k = mu_0 b^{k}`, which has the orientation compatible
  with the displayed negative beta function. This is at least a local representation inconsistency unless an explicit
  reindexing is supplied."
- (1): "For `mu_{k+1}/mu_k=b^{-1}<1`, a negative continuum beta function predicts increasing coupling toward smaller
  `mu`, not a decreasing `g_k`".
- (2)/(3): "(10.58)-(10.59) bounds `|g_j-g'_j|` by `C(g_j^2+g_j'^2)`… But Theorem 10.7 later states
  `g_j ~ const/sqrt(j)`, so the displayed quadratic envelope is harmonic-order rather than summable".
- (6), partial: "`D_{k+1} <= D_k + C epsilon_k`… does not by itself imply `D_K -> 0`".
- Caveat [READ]: PR #168 treats the orientation point as a "plausible source-internal reindexing repair… not escalated
  to a no-go claim". It is flagged as an inconsistency, not as a theorem that the descending grid cannot carry the law.

**RAKL_math issue #189 / PR #193** [READ], 2026-08-11T23:04Z / 23:15Z.
- (5): "`K_{k+1}=qK_k+c g_k^2`, `g_{k+1}=g_k-beta g_k^3+a g_k K_k`… slaved graph `K=A g^2`, `A=c/(1-q)`, so the allowed
  mixed term contributes `aA g^3` and can shift the cubic marginal coefficient". Cites Bauerschmidt–Brydges–Slade
  arXiv:1211.2477 as the analogue.

**chboishabba/dashi_agda** [READ file contents; I did not type-check them].
- (5): `BalabanClayCouplingPolymerDecouplingCounterexampleExact.agda`, commit 8f650fd630 "Add exact counterexample to
  uncoupled RG remainder control", author and committer date 2026-08-05. Witness g = K = 1/100, β = 1, R = gK: the mixed
  remainder is 100 times the one-loop decrement and g' − g = 99/1,000,000 > 0. Text: "a g-dependent cone such as
  K <= eta g^2… is mathematically necessary"; status field `independentPolydiscDoesNotEnsureMonotonicityLevel = machineChecked`.
- Conditional repairs: `BalabanClayCoupledRGInvariantConeExact.agda`, `BalabanClayCoupledPolymerFlowRemainderExact.agda`
  (cone K ≤ ηg² gives |R| ≤ (β/2) g³).
- `BalabanClayTransferGapDefectTelescopingExact.agda` (summable defects need a strict budget) and
  `BalabanClayMirShabirScopeAuditExact.agda` (scope audit of all five papers).

**stevemoraco/qs** [READ PR bodies only; all listed PRs are open and unmerged, and code search of the repo returns
nothing, so I did not see or check the Lean sources].
- PR #792, 2026-08-17T01:38:13Z, "Verify YM FS physical-time identification firewall". (6): "additive
  `d_(k+1) <= d_k + eps_k` does not force vanishing… fixed-physical-time accumulation of one-slice discrepancies; exact
  finite witness that an `O(a)` one-step discrepancy can accumulate to an order-one fixed-time discrepancy".
- PR #868, 2026-08-18T07:44:38Z, "Verify YM C217 parabolic AF cone firewall": Theorem 10.4 repair with mixed feedback
  cubic on K = A g² and the condition `2 c1 c3 < beta (1-theta)`.
- PR #834, 2026-08-17T16:42:16Z: "finite algebra behind a conditional repair of the Faizal--Shabir AF/IR telescope".
- PR #939, 2026-08-20T21:31:11Z: "inverse-square coordinate changes by a finite scheme constant at leading order".
  This is adjacent to (4) but is about scheme change, not the logarithmic correction or (10.68).
- About 45 such PRs between 13 and 21 Aug 2026.

**ernestyalumni/mathphysics, YM-W04** [READ], commit 2026-11-17T13:19:13Z (git date), repo has 83 stars.
- (1): "**The weak-coupling section reverses asymptotic freedom.**… g_{k+1} = g_k − β₀g_k³ + R_k… For an asymptotically
  free theory the coupling *grows* under coarse-graining: to one loop, g_{k+1}^{−2} = g_k^{−2} − 2b₀ log b. A coupling
  that decreases towards the infrared is infrared freedom, the behaviour of φ⁴₄, not of Yang–Mills. So the claimed
  meeting… rests on a flow with the wrong sign." (cites main.tex:3857–3866, pp. 109–110).
- YM-O03 (2026-11-21): "**One-loop sign, W04:17.** Confirmed for the direction actually called coarse-graining at
  3855–3862. With μ dg/dμ=−b₀g³ and μ' = μ/b, one gets g'=g+b₀ log(b)g³+O(g⁵). A decreasing g has the UV sign when
  following a refining sequence."

**FujoJTOP/yang-mills-mass-gap, CHATGPT-METHOD-RGENTRY.md** [READ], file header 2026-11-23, commit 2026-11-24T04:27:38Z.
- (2) and (4, log part), §5.5: "(10.72)… `Σ|ε_k| < ∞`… false as written… `h_k = h_{k₀} + 2β₀ log b (k−k₀) + O(log k)`,
  not `+ O(1)`".
- (3) and a repair remark: "The true difference between two trajectories with different initial data is `O(k^{-3/2})`
  (the linearized flow gives `δg ∼ k^{-3/2}`), which is summable; the paper's stated bound
  `|g_j − g_j'| ≤ C(g_j² + g_j'²)`… not summable… **repairable but real** error".
- (1), §5.6(b): "**Scale-direction inconsistency [V].** Section 10.1 and the interpolation paragraph in §10.2 use…
  `μ_k = μ₀ b^{-k}`… while Theorem 10.7 uses `μ_k = μ₀ b^k`… In the IR direction, AF says `g` should **increase**.
  The paper mixes the two conventions."

**D. Z. Liu, Zenodo 23850671** [READ in full].
- (2): Σ g_k² diverges given (10.63). (3): |g_j − g_j'| ≤ C(g_j² + g_j'²) is only O(1/j); (10.72)–(10.73) unsupported.
- (4), partial: the finite remainder in (10.73) is not proved. The logarithmic coefficient and (10.68) are not discussed.
- (6), partial: (10.81) gives a finite bound, not zero. Fixed-physical-time accumulation is not developed.
- (1): **not raised.** Liu writes "Along a one-loop asymptotically free blocking trajectory with a_k = a_0 b^{−k}"
  without flagging the orientation.
- (5): not raised.

**R. Figurelli, Zenodo 22759416** — see section C.

### A.3 Direct answers

- **Was (1) raised publicly before 22 Dec 2026?** Yes. First found 11 Aug 2026 (server timestamp), then 17 Nov,
  21 Nov and 23–24 Nov 2026. The Theorem 10.7 grid switch is noted on 11 Aug and 23–24 Nov.
- **Was the (10.68) factor-of-two / quarter normalisation raised?** [NONE]. Targeted code searches for "10.68" in
  RAKL_math, qs and globally returned nothing relevant; it is absent from Liu, Figurelli, FujoJTOP and ernestyalumni.
  [INFER] This point appears to be new.
- **Was (5) raised?** Yes: 5 Aug (Agda, git date), 11 Aug (server), 18 Aug 2026 (Lean, server).
- **Conditional repairs by others?** Yes: invariant cone K ≤ ηg² (DASHI, qs #868); "AF/IR telescope" repair
  (qs #834, #912); the δg ~ k^{-3/2} summability remark (FujoJTOP).
- **Formal verification of a critique by others?** Yes, Agda and Lean 4. No Coq or Isabelle item was found.
- **Not found elsewhere** [INFER from the absence of hits]: the iff criterion (Σ|g_k − g_k'| → 0 exactly when the
  reciprocal bare couplings match), a theorem-level statement that the cubic law cannot hold on the descending grid,
  and formal proofs of the harmonic-divergence and logarithmic-cost statements.

### A.4 Venues with no discussion found, and venues that could not be checked

[NONE] after the queries in section 8:
- Hacker News (Algolia API). Fifteen hits for "2606.19362" were tokenisation false positives.
- physics.stackexchange, MathOverflow, math.stackexchange (Stack Exchange API). Answer 874677 on physics.SE does not
  mention the paper.
- Not Even Wrong. The post "The Yang-Mills Publicity Stunt", 11 Nov 2026,
  https://www.math.columbia.edu/~woit/wordpress/?p=15986, concerns the OpenAI construction and does not mention
  Faizal or Shabir.
- arXiv trackbacks: https://arxiv.org/tb/2606.19362 and https://arxiv.org/tb/2612.30552 have no entries.
- arXiv listings: no Comment or Reply; no listing under "Dylan Z. Liu".
- alphaXiv page for 2606.19362: 131 views, no comments.
- Wikipedia, "Yang–Mills existence and mass gap" (last edited 22 Dec 2026 03:26 UTC): no mention of Faizal, Shabir or
  Fortschritte der Physik. It reports an OpenAI existence proof announced 26 Oct 2026 and says "The mass gap problem
  remains unproven."
- Yang–Mills working group, https://github.com/yang-mills-group/YM: code search for "Faizal" returns 0;
  `docs/assessment-1.pdf` (10 Nov 2026) does not mention the paper.
- Press, X, Bluesky, Mastodon, YouTube: web search returned nothing. These platforms are poorly indexed, so this is
  weak evidence of absence.

[NOT ACCESSIBLE]:
- PubPeer (HTTP 403, Cloudflare).
- Reddit (HTTP 403 to direct requests; the search tool reports the domain as not accessible).
- Google Scholar (not queried programmatically; substitutes were OpenAlex, INSPIRE, Crossref, Semantic Scholar, the
  last of which rate-limited the arXiv-id lookup).
- Wiley Online Library article page and World Scientific article pages (HTTP 403 via three different clients).
  A correction notice shown only on those pages and not deposited with Crossref would have been missed.
- The Wikipedia page "Mir_Faizal" returned 404.

---

## B. D. Z. Liu

### B.1 The Comment record [READ, Zenodo API]

- Record 23850671, concept DOI 10.5281/zenodo.23850670, https://doi.org/10.5281/zenodo.23850671.
- `created` 2026-11-01T01:24:13Z (server-side). `publication_date` 2026-10-01 (author-supplied).
- Single version (index 0, is_last true); record revision 4 (metadata edits, not new versions).
- Resource type Preprint; CC-BY-4.0; one file `comment.pdf`, 342,989 bytes, md5 76bf8f1b85c1def5c32040633e920ec5.
- No journal field and no related identifiers. 49 views, 22 downloads. Creator "Liu, dylan z.", no affiliation.
- [INFER] The stated publication date is not reliable. The same owner account has 186 records uploaded between August
  and December 2026 across many unrelated fields, with publication dates set well before creation (one record created
  2026-10-25 carries publication date 2021-06-27). The defensible public date is 1 Nov 2026.
- Journal submission or publication: [NONE] in any metadata, on arXiv, in Crossref or in OpenAlex.

### B.2 The companion manuscript

- Title: "Scale indeterminacy at the marginal threshold of a renormalization-group flow, and what a third-order flow
  equation determines" (Liu's reference [16], described as a 2026 manuscript).
- [NONE] Zenodo title search; not among the owner's 186 titles or descriptions; not on arXiv; no web hits.
  **Status: not public.**
- What is known of it comes only from two sentences of Liu's §5 [READ]: "Along a one-loop asymptotically free blocking
  trajectory with a_k = a_0 b^{−k} the marginal direction transports discrepancies with the kernel (L_j/L_n)²,
  L_k = ln(1/a_kΛ), so that α = 2 and the residual is c_g/(4β0 ln b) [16]. Because the residual depends on b, two
  admissible blockings reach different limits unless the O(g²) terms cancel. The residual is an undetermined rescaling
  of Λ, since δg^{−2} is conserved along the flow…". Liu also states Chung's lemma in the form "D_n → c/α at s = 1".

### B.3 Comparison with the manuscript's criterion

- [READ] Liu's statement concerns a discrepancy transported under marginal contraction with O(g²) forcing. Its limit is
  a non-zero constant, read as an undetermined rescaling of Λ, with "δg^{−2} conserved".
- [READ] The manuscript's R5 is a criterion on the total Σ|g_k − g_k'| for two trajectories of a shared cubic law, in
  terms of whether the reciprocals of the bare couplings match.
- [INFER] The two are compatible and related: conservation of δ(g^{-2}) at leading order is the mechanism behind both.
  Liu's public text gives no criterion for vanishing discrepancy and no statement about Σ|g_k − g_k'|. I cannot say
  whether the unpublished companion contains one. A priority statement should therefore be limited to "not in Liu's
  public Comment".

### B.4 Related Liu records [READ; downloaded and searched for "Chung", "scale indeterminacy", "Faizal": no hits]

- 23970218, "The one-loop coefficient in Bałaban's coupling constant flow for four-dimensional lattice gauge theory"
  (created 2026-11-05). States g_{j+1}^{-2} = g_j^{-2} − β_{j+1}(g_0,…,g_j), citing Bałaban's (0.18), (0.20), and
  "the sign and the universality of the logarithmic growth of g_j^{-2} towards the ultraviolet". Relevant to F.
- 24126904 (infinite volume and Euclidean symmetry for continuum limits), 24126866 (gauge-invariant observables and
  Bałaban's large-field renormalization), 24126809 (Wilson fermions in Bałaban's RG), 23970365 (half-space gradient
  flows and reflection positivity), 23850893 and 24059299 (area law, 3D central U(1)), 23440253 (compact U(1)
  flux sector).

---

## C. Figurelli §V

[READ: abstract, §§I–VI, AI declaration.] Record dated 14 Sep 2026, https://doi.org/10.5281/zenodo.22759416.

§V, "Adversarial Audit of a 2026 Claimed Construction", covers four things only:
1. Theorem 5.4: Δ_k ≥ 0 does not give e^{a_{k+1}Δ_k} ≤ e^{a_{k+1}}; geometric growth of a_k gives no uniform bound.
2. Theorem 5.6: summability of defects is not a positive residual budget.
3. Theorem 11.1: loss of the coarse/fine temporal factor a_k/a_{k+1} = 1/b; "equal physical time" mismatch.
4. The clustering route, Theorems 7.3/7.4: graph distance versus physical time.

It does not discuss §10, equations (10.55)–(10.81), the direction of asymptotic freedom, Σg², or Theorem 10.8.

**Does it anticipate (6)?** Only as a general principle. §II Lemma 1 and the "C2.EPT equal-physical-time sentinel"
say that an error ε in transfer units becomes an energy error ε/(baq). Figurelli applies this to gap transport, not to
the identification of Schwinger functions through (10.81). [INFER] It is fair to cite Figurelli for the principle and
not for the §10 application.

The record carries an extensive generative-AI-use disclosure; no AI system is credited as an author.

---

## D. Journal and arXiv status

### D.1 Fortschritte der Physik paper [READ, Crossref and OpenAlex APIs]

- doi:10.1002/prop.70097. Received 2025-10-09, accepted 2026-03-17, published online 2026-04-20. Type journal-article.
- `update-to` and `updated-by`: none. Crossref `filter=updates:10.1002/prop.70097`: 0 results.
- OpenAlex: is_retracted false; cited_by 10.
- INSPIRE recid 3165984: 1 citation, 0 non-self (the citing record is the December paper).
- [NOT ACCESSIBLE] The Wiley page itself, so an on-page editor's note cannot be excluded.

### D.2 IJGMMP parts [READ]

- Vol. 24, issues 01–04, article numbers 2650111–2650114; online 2026-02-05; print dates Jan–Feb 2027.
- 0 Crossref updates each; OpenAlex is_retracted false; cited_by 3–4 each.
- INSPIRE recids 3124503, 3124506, 3124507, 3124508: 1 citation each, 0 non-self.
- [NOT ACCESSIBLE] The World Scientific pages.

### D.3 arXiv [READ, arXiv API and abstract pages]

- 2606.19362: v1 only, 9 Jun 2026 22:15 UTC, submitter Arshid Shabir, primary hep-lat, cross-list hep-th. Journal-ref
  Fortsch. Phys. 74 (2026) 4, e70097. The comment field says the detailed calculations appeared in IJGMMP 2650111–4
  and are included.
- 2612.30552: v1 only, 18 Dec 2026 11:39 UTC, submitter Bobby Eka Gunara, hep-th only, comment "536 pages and comments
  are welcome".

### D.4 The December paper's self-description [READ, greps of the text]

- "Earlier work of the authors pursued a reflection-positive construction starting at fixed-spacing strong coupling
  [15–19]. Here the open estimates extend along a tuned Wilson family…"
- Abstract: "conditional mass-gap theorem… Establishing the uniform Wilson estimates and constructing and identifying
  the renormalized local fields remain open."
- Acknowledgments: "developed through iterative discussions with AI tools… the present working revision includes open
  arguments… thank Samuel L. Braunstein and Zhi-Wei Wang for their comments on the earlier version".
- §9 "Formal verification in Lean" (Lean 4.36.0; repository https://github.com/aslone186/yang-mills-mass-gap-lean).
- It does not mention Liu or Figurelli, and does not use the words erratum, correction or supersede.
- [INFER] The move from an unconditional claim to a conditional theorem with named open estimates reads as a retreat,
  but the authors do not say so and the June paper's claims stand formally uncorrected.

### D.5 Author response

- [NONE] No reply to Liu, Figurelli or any GitHub audit was found.
- The authors' Lean repository (created 2026-12-18, release v1.0.0, 0 issues, 0 stars) has a one-paragraph README and
  no response to critics.

### D.6 Does each journal publish Comments? [READ, Crossref title queries; INFER about policy]

- Fortschritte der Physik: no formal "Comment on [paper]" or "Reply" items found. Only regular articles titled
  "A comment on…" (2014, 2018), one "Reply to a Review" (2000), errata from 1981–86, and 0 retractions. [INFER] No
  visible Comment article type; a critique would likely go in as a regular article or a letter to the editor.
- IJGMMP: does publish Comments (10.1142/s0219887826502798, 2026; 10.1142/s0219887825501014, 2025) and errata.
- J. Math. Phys.: an active Comment/Reply channel; 38 of the top 40 hits since 2015 are such items (for example
  10.1063/5.0275357 and 10.1063/5.0300329, both 2026).
- Lett. Math. Phys., Ann. Henri Poincaré, Commun. Math. Phys.: 0 title-prefixed Comment items found.
- SciPost Physics: regular papers titled "Comment on…" exist; on-page commenting is hosted at https://scipost.org/comments.
- [NOT ACCESSIBLE] Springer's LMP submission guidelines (redirect to a login page).

---

## E. Precedents: AI-assisted or formalized critiques, and journal handling

### E.1 Formalization used to find or confirm an error in published physics or mathematics [READ]

- J. Tooby-Smith, "Formalizing the stability of the two Higgs doublet model potential into Lean: identifying an error
  in the literature", arXiv:2603.08139v2 (9 Mar 2026; hep-ph, cs.LO; no journal-ref at the time of reading).
  The closest precedent for a Lean-backed correction of a physics paper.
- Zhao and Yu, "Formalizing CHSH Rigidity in Lean 4", arXiv:2604.03884 (reports a gap in a prior argument).
- Tan, Guo and Chen, arXiv:2612.13173, "Containing error propagation across quantum algorithm papers: from rebuilding
  proofs to formalization" (8 Dec 2026).
- Lu and Shao, arXiv:2611.20084 (reflection positivity of lattice chiral fermions).
- [NONE] I found no journal-published "Lean-verified Comment" in a mathematical-physics journal.

### E.2 Yang–Mills specifically, 2025–26 [READ]

- OpenAI's Lean construction (submitted 27–28 Oct 2026) and the working group's "Validation of the OpenAI Yang–Mills
  construction", 10 Nov 2026, https://github.com/yang-mills-group/YM/blob/main/docs/assessment-1.pdf: "It does not
  prove that the infinite-volume limit is unique or that there is a mass gap".
- Audits of that construction: Zeng (Zenodo 24210208, 14 Nov 2026); a Medium essay "Why Lean Approved It, Yet the Mass
  Gap Eludes It"; https://github.com/hairer/humanise-yang-mills and
  https://github.com/scottnarmstrong/yang-mills-informalization (both linked from the Not Even Wrong post).
- Novickis, "A machine-checked proof of the strong-coupling mass gap in U(1) lattice gauge theory",
  doi:10.5281/zenodo.20547755. Also solidSF, Zenodo 24095336.
- The Faizal–Shabir audits in A.1: DASHI (Agda, then Lean), stevemoraco/qs (Lean), Qamarbajwa/yang-mills-lean4,
  Jehu-Lara (includes a `Reposo.lean`).

### E.3 AI-authorship and disclosure policies

- arXiv moderation policy [READ]: generative AI "should not be listed as an author"; significant use must be reported.
  It states no rule specific to Comment submissions. Press reports (TechCrunch, 16 May 2026) describe one-year bans for
  unchecked LLM output.
- AIP Publishing (J. Math. Phys.) [READ]: "AI tools cannot be a coauthor"; "AI use should be disclosed when it has the
  potential to affect the findings or conclusions of an article"; describe the use in Methods.
- Springer Nature and Wiley AI policies: **not re-read today** (pages blocked). From memory only, and therefore
  unverified: both bar AI systems from authorship and require disclosure of substantive use.
- [INFER] A comment whose analysis was substantially AI-produced needs a named human author who takes responsibility,
  with the AI role disclosed in the body. Figurelli's record and the December paper's acknowledgments are examples of
  disclosure in this literature.

---

## F. References for the direction of the flow

1. **R. Gupta, "Introduction to Lattice QCD", arXiv:hep-lat/9807028, §14.1** [READ]. "The term asymptotic freedom implies
   that the running coupling g → 0 as the momentum scale of the probe µ → ∞… µ ∂g/∂µ = −β(g) = −(β0 g³ + β1 g⁵ + …)
   (14.1) where β(g) is positive for non-abelian gauge groups. In this case g = 0 is a UV stable fixed point". Eq. (14.3):
   1/(2β0 g²(µ2)) − 1/(2β0 g²(µ1)) = log(µ2/µ1). With µ2 = µ1/b this is g'^{-2} = g^{-2} − 2β0 log b.
   The cleanest citable source for the exact formula.
2. **Yang–Mills working group, "Validation of the OpenAI Yang–Mills construction" (10 Nov 2026), §7.4 and Theorem 7.2**
   [READ], https://github.com/yang-mills-group/YM/blob/main/docs/assessment-1.pdf. "Integrating out fluctuations below
   a length r changes the coefficient of the curvature-squared term… Its inverse square root… is a running coupling.
   Asymptotic freedom means that it tends to zero as r ↓ 0." Theorem 7.2: log(1/r) g_W(r)² → 1/(2b0) as r ↓ 0, with
   b0 = 11C_g/(48π²). Appendix: β_{N,p}/log(a_N^{-1}) → b* = 2b0. Not peer-reviewed; a repository document.
3. **Lüscher, Sommer, Weisz, Wolff, arXiv:hep-lat/9309005, eqs (3.21)–(3.24)** [READ; PDF text extraction was garbled, so
   check the equations against the published version, Nucl. Phys. B413 (1994) 481 — journal reference given from memory]. The step-scaling function
   σ(s,u) = ḡ²(sL) with u = ḡ²(L) "tells us what happens to the coupling if the box size is changed by a factor s";
   b0 = 11(4π)^{-2}. The original definition is Lüscher–Weisz–Wolff, Nucl. Phys. B359 (1991) 221 (not read today).
4. **T. Bałaban, Commun. Math. Phys. 109 (1987) 249–301, doi:10.1007/BF01215223, eqs (0.18), (0.20)**.
   g_{j+1}^{-2} = g_j^{-2} − β_{j+1}(g_0,…,g_j). **Read second-hand only**, as quoted in Liu's Zenodo 23970218
   (Project Euclid and Springer were not accessible). Verify against the original before citing equation numbers.
5. **Textbooks: Montvay–Münster; Creutz; Rothe; Wilson–Kogut; Gawędzki–Kupiainen.** Not accessed today. Recalled from
   memory as stating the same direction; unverified, with no page or equation numbers I can vouch for.

Also read: S. Chatterjee, arXiv:1803.01950, has only the qualitative statement that β → ∞ like log(1/ε) as the lattice
spacing ε → 0. The Bauerschmidt–Brydges–Slade reference cited in the manuscript (and by RAKL_math) is the right
analogue for the marginal-flow lemma but concerns φ⁴, where the sign is the opposite one.

---

## 7. Test of the manuscript's `SOURCES.md` claims

| Claim | Result |
|---|---|
| Liu record: publication date 1 Oct 2026, creation 1 Nov 2026 | Confirmed (Zenodo API) |
| Liu companion not located | Confirmed |
| arXiv 2606.19362 has only v1 | Confirmed |
| Crossref online date 20 April 2026, zero updates | Confirmed |
| INSPIRE 3165984 citing records = the December paper | Confirmed (1 citation, 0 non-self) |
| "No directly identified correction or reply" | Confirmed for Crossref, OpenAlex, arXiv, INSPIRE; publisher pages not accessible |
| Sign issue and square-series objection "not claimed as priority results" | Appropriate, and necessary: both were public by 11 Aug 2026 |
| Prior-art coverage | **Incomplete.** No GitHub audit is cited. `grep` of `paper.tex`, `README.md`, `CROSSWALK.md` and `SOURCES.md` for dashi, agda, ernestyalumni, FujoJTOP and github found only the Elan link |

Recommended changes [INFER]:
1. Cite RAKL_math #166 and #189, DASHI, stevemoraco/qs #792 and #868, ernestyalumni YM-W04 and FujoJTOP in the
   "Priority and versions" paragraph, with their dates and timestamp kind.
2. Do not describe the formalization as the first formal check of a critique of this paper. Restrict any novelty claim
   to the specific results not found elsewhere (A.3).
3. Credit the invariant-cone repair for (5) to DASHI and qs #868; the manuscript's own statement that shrinking a
   polydisc does not suffice is the same observation.
4. Date Liu's Comment by its creation date, 1 Nov 2026, or give both dates.
5. If Figurelli is cited for (6), cite the general equal-physical-time principle only.

Files inspected in the repository: `ym/critique/faizal-shabir/paper.tex`
(priority paragraph near lines 64–65; R5 near line 469; BBS citation near line 498; Theorem 10.7 grid credit near
line 614) and `ym/critique/faizal-shabir/SOURCES.md`.

---

## 8. Queries run

The Hacker News and Stack Exchange query strings are verbatim. The Crossref, GitHub and web-search lists are
reconstructed from working notes after a context reset; they give the substance of what was run and may not be
character-exact or complete.

APIs (curl, generic client name; no personal details sent):
- Crossref: works by DOI for 10.1002/prop.70097 and the four IJGMMP DOIs; `filter=updates:<doi>`; title queries
  "Comment on", "Reply to", "Erratum", "Retraction" restricted by ISSN to FdP, IJGMMP, JMP, LMP, AHP, CMP, SciPost Phys.
- OpenAlex: works by DOI; `cites:` listing for the FdP paper and each IJGMMP part.
- INSPIRE: records by arXiv id and DOI; citation counts and citing records.
- arXiv API: `id_list=2606.19362,2612.30552`; author "Dylan Z. Liu"; the companion title; "Comment on"/"Reply" with
  Faizal or Shabir; trackback pages for both ids.
- Zenodo: record 23850671 and 22759416; all records of owner 1239289; title search for the companion; records citing
  the DOIs; full-text downloads of each citing record.
- Hacker News (Algolia): "Faizal Yang-Mills", "Faizal Shabir", "prop.70097", "Reflection-Positive Construction
  Yang-Mills", "2612.30552", "2606.19362", "Fortschritte der Physik Yang-Mills".
- Stack Exchange API (physics, mathoverflow.net, math): "Faizal Shabir", "Faizal Yang-Mills mass gap", "2606.19362",
  "Reflection-Positive Construction Yang-Mills".
- Semantic Scholar: paper by arXiv id (HTTP 429).
- GitHub code search (authenticated CLI and MCP search): "Faizal Shabir", "2606.19362", "prop.70097", "Faizal Shabir
  Yang-Mills", "Faizal mass gap", "2612.30552", "Shabir Gunara Faizal", "10.68" with Faizal, "Theorem 10.7" with Faizal,
  "asymptotic freedom" with Faizal, repo-scoped searches in RAKL_math, qs, dashi_agda, yang-mills-group/YM; issue and
  PR search for "Faizal" and "Faizal-Shabir". Ninety-eight matching files were downloaded and read or grepped.

Web search: the paper title; "Faizal Shabir Yang-Mills mass gap" with each of criticism, comment, erratum, retraction,
PubPeer, reddit, blog, Not Even Wrong, Clay; "prop.70097"; "2606.19362"; "2612.30552"; "Dylan Z. Liu" with Yang-Mills;
the companion title in quotes; "Figurelli Yang-Mills"; "Lean" with "comment on" and "error in the literature";
"formal verification" with "Yang-Mills" 2026; arXiv and publisher AI-authorship policy pages.

Pages fetched: arXiv abstract and trackback pages; alphaXiv; pith.science; Not Even Wrong post and site search;
Wikipedia article; arXiv moderation policy; AIP AI policy; the working-group assessment PDF; the references in F.

Blocked: PubPeer, Reddit, Wiley Online Library, World Scientific, Project Euclid, Springer LMP guidelines,
nsm.buffalo.edu (DNS failure), Wikipedia "Mir_Faizal" (404).

## 9. Limits of this search

- The decisive prior art sits in GitHub issues, PRs and notes written by AI-agent workflows. I read issue and PR bodies
  and file contents. I did not compile any Agda or Lean file, and for stevemoraco/qs I saw no source at all, only PR
  descriptions of unmerged branches. "Machine-checked" and "kernel-checked" are those authors' labels.
- GitHub code search indexes default branches only, and not every repository. Other audits may exist on unindexed
  branches or in private repositories.
- Dates marked "git" are author-supplied. The earliest date for (1) rests on a server-side timestamp and is solid. The
  5 Aug 2026 date for the Agda counterexample to (5) rests on a commit date; the server-dated lower bound for (5) is
  11 Aug 2026 (RAKL_math #189).
- Absence of discussion on social platforms is weakly supported because those platforms are poorly indexed.

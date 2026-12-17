# Track G1: evidence-based assessment of the research methodology

Reviewed commit `c9669cc763c3d613305dfeec9759d7e3b05e153e` (branch `research/yang-mills`), 17 December 2026.
This is a process audit. I did not check any mathematics; where correctness matters I rely on the
mathematical tracks of this external review and say so.

**Method.** Read-only git (`log`, `show`, `ls-tree`, `cat-file`, `diff` on blobs, `for-each-ref`, `rev-parse`,
`config`) driven by twelve scripts under `ym/external-review/fable/scripts/G1/`; their full outputs are saved
in `ym/external-review/fable/scripts/G1/out/`. One network read was made at the start
(`git ls-remote --heads origin`: `main` at `487bf83`, `research/yang-mills` at `c9669cc`); nothing else left
the machine. Nothing outside `ym/external-review/fable/` was written.

**Files read.** Fully: `AGENTS.md`, `README.md`, `ROADMAP.md`, `STATUS.md`, `ym/LEDGER.md`,
`COSMOLOGY-AGENTS.md`, `COSMOLOGY-STATUS.md`, `ym/proofs/block-scale.md`, most of `ym/sources/frontier.md`.
Partly: the title, status line and structure of all 36 files in `ym/proofs`; the preamble and verdict
paragraph of all 138 files in `ym/reviews` (the first 600 to 1800 characters of each, read by eye, plus
keyword scans of the full text); selected passages of `lsi-claim.md`, `lsi-claim-audit.md`,
`stress-integrated.md`, `wilson-strip-moments.md`, `purity-integrated.md`, `shield-bootstrap.md`,
`phase-area-audit.md`, `proofs/star-band.md`; the verdict, assessment and charter-change sections of
`reviews/2026-12-08-independent-review.md`; the "comparison with internal reviews" and "claims not supported"
sections of M1a, M1b, M2, M3, M4, M5a, M5b, M5c, M6, M7, the summaries of X1a, X1b, C1, C2 and
`lean-replay.txt`. Not read: the bodies of the proofs and reviews, the cosmology science,
`STATUS-HISTORY.md`, `ROADMAP-HISTORY.md`. The Lonely Runner project is not in this repository.

**Three corrections to the assignment text.** The Yang–Mills history `5b4e5dd^..c9669cc` has **45** commits,
not 46 (`main..c9669cc` has 53 because it includes eight cosmology commits of 12 December). The checkpoint
holds **36** files in `ym/proofs` and **138** in `ym/reviews`, not 34 and 135. The repository also contains
293 local snapshot refs of 16 December (`refs/t3/orchestration-v2/checkpoints/<thread>/ordinal/<n>`), taken
when each delegated agent thread started and ended. They are not on `origin` (the only fetch refspec is
`refs/heads/*`). They give a timeline at about one-minute resolution and they contain the drafts that
reviewers hashed. Most of the timing evidence below comes from them.

---

## 0. Findings in brief

What the framework did well:

1. **Honest status.** "Open" is maintained without exception in `README.md`, `STATUS.md`, ledger rows I and G
   and every commit subject. The ten mathematical tracks found no overclaim in ledger or status wording.
2. **Genuine provenance.** 108 of 138 reviews quote SHA-256 digests of what they read. Of 162 distinct digests,
   143 match a real version of a project file (109 committed, 34 found only in local snapshots), 2 match
   pinned external artifacts and 17 are unresolved (mostly external PDFs). I found no fabricated digest.
3. **Statement-stage challenge works.** About a dozen proposed statements or routes were refuted or narrowed
   by a reviewer before or while the lead wrote a proof (table in §2). This is where almost all real error
   detection happened.
4. **Fast correction.** Three committed files were corrected within 5 to 8 minutes of their first commit,
   each after a post-commit audit.
5. **Failed routes are recorded** with reopening conditions, sources are pinned by commit and digest, toy
   regressions are labelled as toys, and the Lean files replay with standard axioms only.

What the evidence shows to be weak:

1. **Speed.** 3.96 MB of proofs and reviews in 6.06 hours: 654 KB per hour, one commit every 8.1 minutes
   (median). 146 delegated threads ran for a median of 7.4 minutes each. A dedicated audit of an 8 to 29 KB
   proof appears a median of 6.2 minutes after the proof draft first exists.
2. **Audits never say no.** Of 76 reviews in the audit role, none rejects a proof that had been written. The
   earlier outside review of the cosmology program (8 December) reported the same thing in the same words:
   "the review step never says no. The review ledger has 83 sections and 83 acceptances."
3. **The committed text is usually not the audited text.** 28 of 36 proofs have a dedicated proof-seen audit.
   In 22 of those 28 the audit read an earlier revision; the lead then edited the proof (median 6 changed
   lines, maximum 29, sometimes a new section), changed the header from "Proposed theorem" to "Analytic
   theorem, independently reviewed", and committed. 8 proofs have no proof-seen audit at all.
4. **Originator certifies.** The lead commissions the reviewer, writes the brief, decides the disposition,
   edits after review, writes the "independently reviewed" header and writes the ledger sentence. One review
   in 138 mentions checking the ledger wording.
5. **Claim creep through reviews.** 85 of 138 reviews declare new material that needs further review. For
   34 of them (887 KB) no other review names the file in its preamble, and 21 of those are audits. The
   ledger itself flags 14 items as awaiting review. 12 ledger rows have their primary statement only in
   `ym/reviews`.
6. **Drift toward the provable.** Ledger row I ("Open, decisive") last changed at 18:20. After that, 37
   commits added 44 ledger rows. The last eight proof files to appear (22:57 to 23:35) are all
   unconditional bare-lattice estimates at microscopic scales or classical lattice lemmas. The files label
   them "microscopic"; nothing in the process measured or stopped the drift.
7. **The corrective rules had existed and were retired.** On 8 December an outside review of the same
   framework led to six charter changes (mission gate, relevance and novelty columns, reviewer relevance
   verdict, synthesis every eight notes). The Yang–Mills charter of 16 December retires them. The habits
   they were written against recurred within six hours.
8. **Nothing tracks effective constants or hypothesis hardness.** No project document says that the
   weak-coupling estimates have content only beyond thresholds of order β ≥ 10^300 (track M4), or that for
   several "criteria" the hypothesis is equivalent to the conclusion (tracks M1a, M2).
9. **Ledger integrity defects.** The ID `TF` is used for two different rows and two different graph nodes;
   row G's list of sufficient routes was last edited at 20:19 and omits four routes the graph draws into G.

---

## 1. Timeline and throughput

Commands: `python3 ym/external-review/fable/scripts/G1/timeline.py`, `checkpoints.py`, `pairs_table.py`,
`dedicated_audits.py` (outputs `out/timeline.txt`, `out/checkpoints.txt`, `out/pairs_table.txt`,
`out/dedicated_audits.txt`).

### 1.1 Commits

```
commits: 45; first 2026-12-16 17:42:03-06:00; last 2026-12-16 23:45:41-06:00; span 6.06 h
commits/hour over span: 7.43; mean gap 8.3 min
gap min/median/max (min): 0.0 / 8.1 / 20.9
gaps under 2 min: 8; under 5 min: 16
proof+review bytes: 3963602; per hour of span: 654000; per minute: 10900
proof+review files per hour: 28.7
```

| hour | commits | new proofs | new reviews | new Lean files | new experiments | new proof+review bytes |
|---|---|---|---|---|---|---|
| 17:00 | 1 | 0 | 0 | 0 | 0 | 0 |
| 18:00 | 10 | 7 | 22 | 7 | 2 | 571,434 |
| 19:00 | 5 | 7 | 28 | 1 | 1 | 697,873 |
| 20:00 | 5 | 4 | 17 | 0 | 4 | 465,201 |
| 21:00 | 7 | 5 | 20 | 2 | 2 | 650,497 |
| 22:00 | 7 | 5 | 23 | 0 | 2 | 701,669 |
| 23:00 | 10 | 8 | 28 | 0 | 2 | 859,364 |

Sizes at `c9669cc`: proofs 36 files, 567,337 B; reviews 138 files, 3,396,265 B (mean 24.6 KB); ledger
36,241 B; Lean 34,153 B including build metadata; experiments 129,048 B. Composition of the 45 commits:
39 touch the ledger, 36 touch `STATUS.md`, 31 add at least one proof, and **all 31 also add reviews** (no
commit adds a proof without a review); 12 add reviews only.

The ledger grew from 6 rows (17:42) to 55 rows (23:40), one new row every 7.3 minutes. `STATUS.md` grew from
505 B to 10,808 B (1,173 words, 76 links).

### 1.2 Delegated threads (from local snapshot refs)

```
## Snapshots on 2026-12-16: 293; delegated threads with start and end: 146; other threads: 1
thread duration min/median/mean/max (min): 0.8 / 7.4 / 8.2 / 26.0
threads shorter than 5 min: 19; 5-10: 97; 10-15: 24; >=15: 6
sum of thread durations: 19.9 agent-hours over wall clock 6.15 h
max concurrent delegated threads: 8; time-averaged concurrency: 3.24
```

The single thread without a start/end pair has ordinal 98 and I take it to be the lead session (inference
from the ref structure). 146 threads against 138 review files means roughly one review per thread. Review
files are written in one pass at generation speed: `wilson-centered-independent.md` is 10,350 B in the
snapshot of 23:18:19, 21,568 B at 23:19:23, 28,801 B at 23:19:36 and 29,048 B at 23:19:50.

The first snapshot is at 17:39:23 with parent `00e792d` (the cosmology head), so the program started about
three minutes before its first commit.

### 1.3 Proof and audit, proof by proof

"First in tree" is the first snapshot that contains the file (an upper bound on its creation time; the
snapshots are 1.3 minutes apart on average). The dedicated audit is the review that says it examined that
proof text; the mapping is listed in `dedicated_audits.py`. "Revision read" compares the digest or commit id
quoted in the audit with every version of the proof.

| proof | ledger | first in tree | first commit | dedicated proof-seen audit | audit first seen | lag, min | same commit as proof | audit read the committed text | lines changed after the audited revision |
|---|---|---|---|---|---|---|---|---|---|
| window.md | S, M, R | 17:49:39 | #3 18:03 | none (statement-first reviews only) | | | | | |
| stress.md | D | 18:00:44 | #4 18:03 | stress-integrated.md | 18:09:35 | 8.8 | no (#6) | yes (re-check of `c3a4ebe`) | |
| stress-power.md | C | 18:13:35 | #8 18:20 | none | | | | | |
| finite-stress.md | N | 18:13:35 | #7 18:19 | none | | | | | |
| shear.md | U | 18:16:46 | #8 18:20 | none | | | | | |
| sphere.md | B | 18:24:40 | #9 18:30 | none | | | | | |
| purity.md | P | 18:37:20 | #10 18:37 | purity-integrated.md | 18:41:17 | 4.0 | no (#11) | no | +1 / −1 |
| maxwell-local.md | UV | 18:53:24 | #12 19:00 | maxwell-integrated.md | 19:04:25 | 11.0 | no (#13) | yes | |
| maxwell-scale.md | UV | 19:04:25 | #13 19:16 | maxwell-sixth.md | 19:13:39 | 9.2 | yes | yes | |
| trial.md | EV, LR | 19:16:34 | #13 19:16 | none | | | | | |
| extensive.md | EX | 19:19:48 | #14 19:30 | extensive-audit.md | 19:25:43 | 5.9 | yes | no | +5 / −3 |
| local-entropy.md | NE | 19:25:43 | #15 19:46 | local-entropy-audit.md | 19:32:39 | 6.9 | yes | no | +5 / −3 |
| log-period.md | LP | 19:45:37 | #16 19:58 | log-period-audit.md | 19:51:52 | 6.2 | yes | no | +12 / −6 |
| log-packing.md | LP | 19:49:41 | #16 19:58 | log-packing-audit.md | 19:52:55 | 3.2 | yes | no | +2 / −2 |
| thermal-fidelity.md | TF | 20:12:00 | #18 20:19 | thermal-fidelity.md (review) | 20:16:36 | 4.6 | yes | no | +1 / −1 |
| coarse-line.md | CL | 20:30:29 | #19 20:34 | coarse-line-audit.md | 20:43:03 | 12.6 | no (#21) | yes | |
| plaquette-healing.md | DF | 20:45:16 | #20 20:45 | plaquette-audit.md | 20:51:36 | 6.3 | no (#21) | no | +5 / −1 |
| signed-locality.md | SL | 20:49:52 | #21 20:53 | none | | | | | |
| coarse-shield.md | CS | 20:57:31 | #22 21:02 | coarse-shield-audit.md | 21:06:50 | 9.3 | no (#23) | yes | |
| retained-gap.md | SG | 21:06:50 | #23 21:10 | retained-integrated.md | 21:17:53 | 11.1 | no (#24) | no | +16 / −0 |
| retained-band.md | RB, MH | 21:33:05 | #26 21:46 | retained-band-audit.md | 21:39:10 | 6.1 | yes | no | +25 / −4 |
| block-scale.md | FB | 21:37:00 | #25 21:37 | none | | | | | |
| sweep-propagation.md | SW | 21:49:28 | #28 21:59 | sweep-propagation-audit.md | 21:56:48 | 7.3 | yes | no | +6 / −2 |
| diffusion.md | LD | 22:04:25 | #30 22:15 | diffusion-audit.md | 22:14:48 | 10.4 | yes | no | +6 / −4 |
| phase-area.md | PA | 22:14:48 | #31 22:27 | phase-area-audit.md | 22:24:55 | 10.1 | yes | yes (re-check recorded) | |
| diffusion-limit.md | LO | 22:24:55 | #32 22:30 | diffusion-limit-audit.md | 22:29:20 | 4.4 | yes | no | +3 / −1 |
| entropy-volume.md | ED | 22:33:28 | #33 22:41 | entropy-volume-audit.md | 22:40:06 | 6.6 | yes | no | +6 / −2 |
| star-band.md | SB | 22:44:27 | #35 22:50 | star-band-audit.md | 22:49:48 | 5.3 | yes | no | +3 / −1 |
| wilson-filling.md | WF | 22:57:46 | #37 23:04 | wilson-filling-audit.md | 23:03:44 | 6.0 | yes | no | +3 / −1 |
| wilson-curvature.md | WC | 23:00:00 | #38 23:05 | wilson-curvature-audit.md | 23:03:44 | 3.7 | yes | no | +4 / −2 |
| wilson-boundary.md | WM | 23:03:44 | #39 23:16 | wilson-boundary-audit.md | 23:09:11 | 5.5 | yes | no | +3 / −1 |
| wilson-moments.md | WM | 23:08:03 | #39 23:16 | wilson-moments-audit.md | 23:14:38 | 6.6 | yes | no | +3 / −1 |
| wilson-interior-entropy.md | WE | 23:18:19 | #41 23:27 | wilson-interior-entropy-audit.md | 23:23:18 | 5.0 | yes | no | +4 / −2 |
| wilson-centered.md | MC | 23:21:37 | #41 23:27 | wilson-centered-quantitative-audit.md | 23:26:19 | 4.7 | yes | no | +13 / −1 |
| covariant-green.md | CG | 23:29:54 | #42 23:35 | covariant-green-audit.md | 23:34:41 | 4.8 | yes | no | +2 / −2 |
| covariant-tail.md | CT | 23:34:41 | #44 23:40 | covariant-tail-audit.md | 23:40:32 | 5.8 | yes | no | +9 / −3 |

Totals: 28 of 36 proofs have a dedicated proof-seen audit. Lag from the proof's first appearance to the
audit's first appearance: minimum 3.2, median 6.2, upper quartile 9.0, maximum 12.6 minutes (n = 28). In 21
of 28 the audit is committed in the same commit as the proof. In **6 of 28** the audit read the committed
text (`out/dedicated_audits.txt`: "audit read the committed text 6; audit read an earlier revision 22;
changed lines … min 2, median 6, max 29"). For the other 8 proofs I found no review that says it examined
the proof file (a grep for each file name with a reviewing verb returns nothing). Their rows cite
statement-first derivations of the same claim, which by construction did not read the proof text. Two of the
eight are used as inputs by many later reviews (`window.md` is linked by 46 review files,
`signed-locality.md` by 22), which is indirect scrutiny; `finite-stress.md` is linked by none.

Answers to the assignment's questions:

- *Same commit?* Yes, as a rule. Of 94 reviews linked in a ledger row that also has a proof, 68 are in the
  same commit as the row's first proof, 21 in a later commit, 5 in an earlier one. Only row SG had its proof
  committed before any of its reviews.
- *Before, after, or co-written?* Statement-first derivations are written in parallel with the lead's proof
  (§3.2): 16 appear in the tree before the proof file, 10 in the same snapshot, 10 within 7 minutes after.
  Audits follow the draft by 3 to 13 minutes and precede the commit. So every public commit shows proof and
  review arriving together, and the pre-review drafts exist only in the local snapshot refs.
- *Reviews per claim?* 0 to 6 review files per ledger row: 5 rows have none, 8 have one, 18 have two, 18
  have three, 5 have four, 1 has six; mean 2.25.

What changed between the audited draft and the committed text is small in lines but not always in content.
Word-level diffs of six cases show three kinds of change: the audit's clarifications are applied; the header
changes from "**Proposed theorem.**" to "**Analytic theorem, independently reviewed.**"; and new material is
added that the audit did not see (`wilson-centered.md` §5 "Stronger estimate and information about the
boundary"; `covariant-tail.md` §5 "What transfers to the retained law"; `retained-gap.md` §7 "Stronger
version using whole words"). Track M5b diffed `extensive.md` independently and found only the two requested
clarifications plus bookkeeping, so in that case the audit does apply to the committed proof.

---

## 2. Error detection in practice

Commands: `python3 ym/external-review/fable/scripts/G1/verdicts.py` (keyword classification, every hit
printed for checking), plus `git show` on the commits named below. I read all 138 verdict paragraphs.

### 2.1 Incidents

| # | What was wrong | Who or what caught it | Fix | In the ledger | In STATUS |
|---|---|---|---|---|---|
| 1 | `proofs/stress.md`, input-correspondence paragraph: the time-time Wick factor was stated as −1 (it is −(−i)² = +1); common-domain and adjoint assumptions implicit; centered versus uncentered energy-density token | Post-commit audit `stress-integrated.md`, which read commit `f6648d8` (committed 18:03:04); the review file first appears in the snapshot of 18:09:35 | Commit `c3a4ebe` at 18:09:24, six minutes after the first commit (8 lines of `stress.md`). The review was later amended with a "Subsequent disposition" paragraph (`effb370`) | Row D: "Wick sign and domain wording corrected" | No |
| 2 | `experiments/purity_threshold.py`: a comment described a comparison drift as the actual lattice derivative and omitted its range 0 < x < .04; a print label called an extended integral "time lower" although it can exceed the quantity so named | Post-commit audit `purity-integrated.md`, which reran the script and recomputed with different precision | Commit `4839410` at 18:42:05, five minutes after the first commit (script and one line of `purity.md`) | Row P says the integrated check "confirms all five rates"; the correction is described in `purity.md` | No |
| 3 | `proofs/plaquette-healing.md`, support paragraph: two inequivalent enlargement rules called equivalent; a "one-to-one assignment" of large faces to components that fails when a component holds several faces | Post-commit audit `plaquette-audit.md` ("Two literal errors in the support paragraph need correction") | Commit `406ad25` at 20:53:28, eight minutes after the first commit | Row DF: "The proof now fixes one enlargement rule and allows several faces in one component" | No |
| 4 | Proposed generality of the repair lemma: false on thin tori even for SU(2); flux obstruction for central quotients | Statement-first review `plaquette-healing.md`, whose file appears 4.3 minutes before the proof file | Hypotheses narrowed before the proof was committed | Row DF: "Thin tori and nonextendible flux obstruct generalizations" | Scope stated |
| 5 | Proposed conditional swap: a one-sided ratio bound has the wrong sign for the entropy; contact sets too small | Statement-first review `coarse-shield.md` | Proof written with the enlarged contact region and both directions | Row CS says so | No |
| 6 | `reviews/wilson-strip-moments.md` line 160: reported .92138 where the norm ratio is .97307430 (the first number is its cube) | `wilson-strip-audit.md`, by an independent numerical replay | Fixed before commit; the text keeps the original value under a visible "**Integration correction.**" note | Row ST: "analytic audit and numerical correction" | No |
| 7 | `proofs/wilson-interior-entropy.md`: blocks in the sum (9) can leave the central half of the box | `wilson-interior-entropy-audit.md` §3 | Fixed before commit (one sentence added: blocks reach 8T + m − 1 < 3n/4). Track M4 confirms the committed text contains the fix | Row WE: "audit including outer-radius correction" | No |
| 8 | `reviews/shield-bootstrap.md` §5: a probability bound was read conditionally on an event that can select the coin | `shield-bootstrap-audit.md`, with a counterexample | **Not fixed at the source.** The erratum is a separate file, `proofs/block-scale.md` ("Correction to how the coupling in §5 is read"); `shield-bootstrap.md` was never modified (`git log --follow`: one commit) | Row FB points to the correction | No |
| 9 | Proposed implications that are false as posed: extensive lower bound for full-exterior residuals; stochastic gap plus shielding implies clustering; static colour entropy implies fast systematic scans; bulk pressure decay as a comparison principle; the warm-chain estimate; edge detection under translation-only vacuum uniqueness; global positivity across a diagonal | Statement-first or research reviews `information-pressure.md`, `shield-poincare.md`, `scan-entropy.md`, `bulk-comparison.md`, `warm-capacity.md`, `nuclearity-edge.md`, `retained-spatial.md`, each with a counterexample | No proof of the false version was written. Replaced by a weaker statement or recorded as a failed route | Rows MI, FS, NE and the section "Failed shortcuts and reopening tests" | Partly |
| 10 | Scope and wording qualifications found by audits of drafts: lower endpoint of the band must stay open (`retained-band-audit.md`); two clarifications (`extensive-audit.md`, `local-entropy-audit.md`); which limits the bounded substitutes use (`log-packing-audit.md`); K ≥ 20 and sum-versus-supremum (`wilson-curvature-audit.md`); change of event (`warm-capacity-audit.md`); two source ranges (`stress-flat-audit.md`); a density ambiguity (`entropy-volume-audit.md`); root convention and convergence wording (`phase-area-audit.md`) | The audits named | Applied before commit; only `phase-area-audit.md` records a re-check of the revised text | Sometimes | No |
| 11 | External claims audited: viXra 2602.0041v2 (`lsi-claim.md`, `lsi-claim-audit.md`); Jacobsen's orbifold paper (`orbifold-claim.md`); a sign in Faizal–Shabir (`lattice-frontier.md`) | Internal reviews. They themselves record that the first target was retracted by its author on 15 December and that the star and cube bounds were published by the same author on 13 December (`lsi-claim.md` "Revision trail"; `lsi-claim-audit.md` line 11), and `sources/frontier.md` records that Jacobsen v2 is a withdrawal notice | Not applicable | Row BS gives the bounds **without the attribution**; "Failed shortcuts" cites the revision trail | No attribution |
| 12 | Not caught internally, found by this external review: thresholds of order β ≥ 10^300 and beyond (M4); constants of at least 10^9 (M6); the "literal uniformity" target of the log-Sobolev challenge contradicts the external paper's own text (M7); hypotheses of D, U, LP, TF, NE as strong as the conclusion (M1a, M2); a missed prior comment and an understated prior source (C2); duplicate ledger ID and stale row G (this track, §4.4) | External tracks | | | |

On the "revision trail" in `lsi-claim.md`: it is a trail of the **external author's** revisions and
retractions, not of corrections to the project's own claims.

### 2.2 Do audits reject?

Keyword classification of the verdict paragraphs (`out/verdicts.txt`), with roles assigned as in §3.1:

| role | REJECTS | CORRECTS | QUALIFIES | PASSES | OTHER | total |
|---|---|---|---|---|---|---|
| STATEMENT-FIRST | 10 | 0 | 2 | 18 | 8 | 38 |
| AUDIT | 9 | 11 | 17 | 31 | 8 | 76 |
| RESEARCH | 1 | 0 | 1 | 13 | 9 | 24 |

The keyword rule over-counts rejections. Reading the nine audit-role hits by eye: three are the files
`bulk-comparison.md`, `shield-poincare.md` and `lsi-claim.md`, which refute a proposed route or an external
claim; the other six say that a *weakening or extension* of the audited statement is false
(`coarse-shield-audit.md`, `covariant-green-audit.md`, `wilson-boundary-audit.md`,
`wilson-quotient-ground-audit.md`, `shield-poincare-audit.md`, `stress-triangle-gauge-audit.md`). One
"CORRECTS" hit (`thermal-wilson-audit.md`) is a false positive on the phrase "first-correction". My count
by reading: **no audit rejects a proof that the lead had written**; about 16 audits ask for a correction or
clarification (incidents 1, 2, 3, 6, 7, 8, 10); the rest pass, and most of those add new sections of their
own (§4).

Pure rubber stamps are rare. The mathematical tracks report that the internal audits re-derive the steps
and often add sharpness examples the external auditors had not found (M3: "They caught everything I caught.
I found no error they missed"; M4, M5a, M5b similar; M7: "largely restate the proof steps; they are honest
about what they did not verify"). The characteristic failure is different: an audit passes everything in
five minutes **and extends the claim**. A review process that produces 0 rejections in 76 audits is either
reviewing correct work or unable to say no. The external tracks found the work correct, so the first reading
is supported for local correctness. It is not supported for relevance, novelty or quantitative content,
which no audit was asked about (`misc_counts.txt`: the word "relevance" occurs in 6 reviews, a judgement
such as "not worth recording" in 0).

### 2.3 Propagation

Corrections reach the ledger row in incidents 1, 3, 4, 5, 6, 7, 8. They never reach `STATUS.md`, which
carries no correction history (it is overwritten each commit). One review (`stress-integrated.md`) was
amended with the disposition; `phase-area-audit.md` records a re-check of the revised text, and about eight
others mention (by keyword; not verified one by one) a re-check against a later
revision or commit. For the other audits the disposition lives only in the lead's ledger sentence or in a
"Review" paragraph that the lead added to the proof (14 of 36 proofs have one).

---

## 3. Independence

Commands: `python3 ym/external-review/fable/scripts/G1/independence.py`, `reviews_meta.py`,
`digest_check.py`, `digest_integrity.py`.

### 3.1 Roles

```
## 1. Roles of the 138 files in ym/reviews
AUDIT              76 files   1895410 bytes
STATEMENT-FIRST    38 files    858655 bytes
RESEARCH           24 files    642200 bytes
reviews whose preamble mentions a shared checkout / working tree / uncommitted or untracked input: 30
```

Roles are assigned from the preamble by keyword (rules in the script). STATEMENT-FIRST means the review says
it worked before or without seeing a proof. AUDIT means it examined a disclosed text. RESEARCH means
neither: a source review or research note that is itself primary material. All reviewers are GPT-6.3 Astra
(91 preambles name the model); none is from another family, and there is no human review.

### 3.2 Statement-first reviews exist and are plausibly blind to the proof, but the contamination runs the other way too

For the 36 statement-first reviews linked to a ledger row that has a proof file, the review file first
appears relative to the row's first proof file as follows (`out/independence.txt`):

```
STATEMENT-FIRST  before proof   16
STATEMENT-FIRST  same snapshot  10
STATEMENT-FIRST  after proof    10      (all within 7 minutes)
```

Examples: `electric-test.md` and `slice-markov.md` 23.2 minutes before `trial.md`; `mesoscopic-markov.md`
15.3 minutes before; `diffusion-ergodic.md` 7.1 before `diffusion-limit.md`; `plaquette-healing.md` (review)
4.3 before the proof of the same name; `purity-short-axis.md` 3.0 before `purity.md`;
`stress-channel-independent.md` and `causal-completion.md` 1.6 before `stress.md`.

Hand correction for row UV: the script measures against the first proof link of a row, so two "before"
entries compare reviews of `maxwell-local.md` with the later proof `maxwell-scale.md` (against their own
proof they are "same snapshot" and "0.5 minutes after"), and `maxwell-integrated.md` is an audit that the
keyword rule mislabels. Corrected: 14 before, 10 in the same snapshot, 11 after, of 35.

Three consequences.

1. In 24 of 35 cases the proof file did not yet exist, or first existed in the same snapshot, when the
   statement-first review appeared. The claim "I did not see a proof" is credible there. For the remaining
   11 the proof draft sat in the same shared working tree (30 preambles mention the shared checkout or an
   uncommitted input), so blindness is on the honour system. I found no evidence that it was violated.
2. The lead could read the independent derivation before finishing its own proof in at least 14 cases, and
   the proofs cite those reviews in their headers. Where the "proof" is a short summary that appears after
   the "review" (`trial.md`, 7.9 KB, 15 to 23 minutes after three reviews totalling 62 KB), the reviewer is
   the originator and the lead is the summarizer. Then the only review of the primary derivation is its own
   audit, if one exists. The charter's "no originator self-certification" does not say who the originator is
   in this arrangement.
3. Statement-first briefs often contain the method. Reviewers disclose it: "the proposed statement and
   plan" with the specific scale ⌊β^{1/160}⌋ and bound C√(k^{24} log β/M) (`maxwell-entropy.md`); "the
   suggestion to try integer rescaling and a binary Rényi comparison" (`purity-short-axis.md`); "a suggested
   route through covariant differences, Green functions, first variation and Bianchi errors"
   (`wilson-curvature-independent.md`); "the suggestion to try covariant Schwinger–Dyson"
   (`wilson-logfree-independent.md`); "the strategy, including the instruction to repeat at fixed times"
   (`log-period-packing.md`); "the proposed conclusion and the transverse symbol" (`mesoscopic-markov.md`);
   "a question and suggested test classes" (`specific-fisher.md`); "the candidate information inequality and
   the idea of a time-odd probe" (`conditional-slices.md`); "the question and a cubic bound by reflection"
   (`wilson-strip-moments.md`). Nine explicit cases. An independent derivation that was handed the route is
   independent in execution, not in method. Track M2 nevertheless found one statement-first proof
   "genuinely different" (`log-period-independent.md`), and M1a and M3 report different methods in several
   others, so the practice does produce some real diversity.

The assignment suggested looking for shared equation numbers. I tried it (last column of the table in
`out/independence.txt`) and it does not discriminate: every document numbers its own equations (1) to (9).

### 3.3 Audits read the proof, quickly, in a revision that is usually not preserved publicly

Every audit says it read the proof (that is its role). Turnaround is bounded above by the snapshots: the
audited draft did not exist at one instant and the finished audit existed at a later one. Examples
(`out/post_review_delta.txt`, table A): `covariant-green-audit.md`, 18.5 KB about a 14.4 KB proof, at most
7.4 minutes; `extensive-audit.md` 8.9; `log-packing-audit.md` 4.5; `local-entropy-audit.md` 6.9;
`wilson-curvature-audit.md` 5.7; `star-band-audit.md` 9.7; `diffusion-audit.md`, 24 KB about a 28 KB proof,
7.5.

```
## Unique (review, target, digest) pairs: 302
FINAL: 168        digest equals the committed text of the linked file
UNCOMMITTED: 52   digest matches no committed version of the linked file
EARLIER: 4        digest equals an earlier committed version, later changed
OTHERFILE: 35     link pairing ambiguous
EXTERNAL-OR-UNKNOWN: 43
```

50 of the 52 "UNCOMMITTED" pairs (26 of 28 distinct digests) match a version in the local snapshots, so the
reviewers' digests are real; the other two digests match no version I can see (a draft between two
snapshots, or a mispaired link). But a reader of `origin/research/yang-mills` cannot recover the text that
those reviews examined. The charter asks
to "preserve reviewer reports with the statement or revision examined": the report and the digest are
preserved, the revision is not.

### 3.4 What the lead certifies alone

- The header "independently reviewed", "independently audited", "independently checked" or "analytically
  reviewed" on 11 proofs. It is written by the lead after the audit and it describes a same-family review of
  an earlier draft. Tracks M3, M5b and M6 flag the label for the same reason.
- The ledger sentence ("passes", "confirms", "verifies"). One review in 138
  (`bare-star-information.md`) says it checked a ledger update.
- Everything the lead adds to a proof after the audit (§1.3).

---

## 4. The unreviewed frontier

Command: `python3 ym/external-review/fable/scripts/G1/frontier.py` (`out/frontier.txt`).

### 4.1 What the ledger itself flags

| # | Row | Item the ledger marks as not yet reviewed |
|---|---|---|
| 1 | B | "The new switching extensions await review." |
| 2 | TF (thermal) | "Its new positive-data criteria await review." |
| 3 | CL | "Its displacement extensions await review." |
| 4 | P | "The audit's additional sharpness claim awaits review." |
| 5 | BS | "Its §§3–5 are separate proposals." |
| 6 | CG | "The audit's sharpness arguments are separate." |
| 7 | WE | "Its §§4–6 are proposals." |
| 8 | MC | "Its §§5–6 await review." |
| 9 | UV | "Its proposed log-free refinement is separate." |
| 10 | ST | "The further density and conditional Haar assertions in the audit await review." |
| 11 | EX | the wider-range information argument "has an additive remainder and awaits separate audit." |
| 12 | WD | "The added moving-period argument there awaits review." |
| 13 | Failed shortcuts | "The further polynomial log-ratio test in the audit awaits review." |
| 14 | Failed shortcuts | the equal-side counterexample "awaits independent audit." |
| 15 | Blanket | "These proposals and additional statements in independent reviews are leads until separately checked." |

In twelve of the fourteen specific items the unreviewed material was introduced **by an audit or by a review
of a review**; the exceptions are items 11 and 14.

### 4.2 What the reviews flag about themselves

```
reviews declaring new material for further review: 85 of 138
## 3. Frontier: reviews with self-declared new material that no other review names in its preamble: 34
of which audits (the audit itself introduced the new material): 21
bytes in frontier review files: 887056
## 4. Reviews never named in the preamble of any other review: 68 of 138
```

The detection is by keyword ("needs independent review", "for separate scrutiny", "awaiting adversarial
review" and similar; every matched sentence is printed in the output), and "named in the preamble of another
review" is a proxy for "was looked at again". So the numbers are estimates. The pattern is not in doubt:
typical verdict paragraphs end "Sections 4–6 below are additional analytic arguments for separate scrutiny"
(`wilson-entropy-range-audit.md`, 43 KB), "Sections 3–7 below are **new arguments for separate adversarial
review**" (`specific-fisher-audit.md`, 37 KB), "Sections 5–6 propose additional information bounds for
independent review" (`wilson-score-audit.md`, 36 KB). Each audit closes one claim and opens several. The
ledger flags fourteen of these; the reviews flag roughly six times as many.

### 4.3 Other unreviewed surfaces

| Surface | Count | Evidence |
|---|---|---|
| Ledger rows whose primary statement is only in `ym/reviews` | 12 of 55: CQ, TF (stress tail), SF, MS, RF, MI, BS, ST, FS, HT, WD, K | `out/frontier.txt` §5. HT's primary statement is §§3–6 of a file named `purity-uv-audit.md` |
| Proofs with no proof-seen audit of their text | 8 of 36 | §1.3 |
| Proofs whose audit read an earlier revision | 22 of 28 | §1.3 |
| Sections added to proofs after the audit | at least 3 | `wilson-centered.md` §5, `covariant-tail.md` §5, `retained-gap.md` §7 |
| Files in the working tree at the last snapshot (23:48) that were never committed | 7 | `proofs/covariant-parallel.md`, `reviews/covariant-parallel-audit.md`, `covariant-parallel-independent.md`, `covariant-physical.md`, `covariant-physical-audit.md`, `covariant-rounding.md`, `covariant-tilt-audit.md` (`out/checkpoints.txt`, rows marked "never") |

### 4.4 Ledger integrity

- **Duplicate ID.** `TF` labels two rows: line 116 (a massless projection forces polynomial spin-two weight)
  and line 124 (the three-trace thermal test). The second was the original (commit `7fab655`, 20:19); the
  collision was introduced by `0598eed` at 23:04. In the Mermaid graph the same node id is defined twice
  (line 19 "Slab displacement bound", line 99 "Stress tail transfer at bounded energy") and the edge
  `TF --> G` is written once. A node id denotes one node, so the rendered graph joins the two claims; to my
  knowledge the later label wins, which would draw "Stress tail transfer at bounded energy → Positive
  finite physical edge", an implication the table row denies ("a gapless continuum with no massless
  projection remains possible under this test"). I did not render the graph.
- **Stale row G.** Row G lists the routes "LP, TF, MI, P, K, NE, or D combined with I". It was last edited
  at 20:19 (commit #18). The graph draws RF, MH, SG and CL into G as well. 27 later commits did not update
  the row.
- **No back-links.** One proof of 36 links the ledger; no proof carries its ledger ID.

---

## 5. Assumption tracking and honesty

- **"Open" is consistent.** `README.md`: "**Open. No prize solution is claimed.**" `STATUS.md` opens with
  "**Open.**" and contains "remains open" five times, "is open" once, "No such set is known" once, and ends
  "Full physics identification, the missing dynamical estimate, and their realization in the same theory
  remain separate obligations." Ledger row I: "**Open, decisive.**" Row G: "**Open.**" No commit subject
  claims a gap. Tracks M1a, M1b, M2, M3, M4, M5a, M5b, M5c each report no overclaim in the ledger or status
  wording.
- **Conditional reductions are labelled conditional, but their hardness is not stated.** The only sentence in
  `STATUS.md` or the ledger about how strong a hypothesis is: "The seed would also force a single observable
  phase on that refinement" (purity). M1a: for D "a gap m implies (9) with m, so the hypothesis is equivalent
  to the conclusion up to the factor two", and U is a two-sided equivalence. M2: "For LP, TF and NE the
  hypothesis is a uniform infrared estimate at least as strong as the conclusion; for TF it nearly is the
  conclusion." `STATUS.md` presents these as "Thermal target", "Time dependence", "Independent continuum
  route". A reader of the many "X would imply a physical gap" statements is not told that X is, in
  several of them, the gap restated. Commit subjects such as "Reduce the infrared estimate to one retained
  lattice via localized stress predictions" and "Derive a physical gap criterion from one-link entropy" read
  as progress for the same reason.
- **Dependence on the external construction is in prose, not in a column.** Row E says the external proofs
  are used with "partial replay" and that the identification "remains open". 15 of 55 rows name the
  construction ("November", "published history", "matched", "pinned"). There is no dependency class per row.
  M2 found that rows LP and TF "name only the open Wilson estimate" although the gap conclusion also rests on
  internal declarations of the external tree. The words "unassessed" and "endorse" do not occur in
  `STATUS.md`, `README.md` or the ledger; `sources/frontier.md` says "No independent complete reproof or
  endorsement is presumed" and "Human review of the later work is limited". Track X1a judges the source
  description accurate and finds that it understates the committee's own wording that each item of the
  November release "is marked as unassessed".
- **Nothing says the bounds are asymptotic in the effective sense.** "Sufficiently large, fine or small"
  occurs 71 times in the proofs and 299 times in the reviews, twice in `STATUS.md`. No proof, ledger row or
  status line gives a numeric threshold or says that none can be extracted. `wilson-interior-entropy.md`
  says of its exponent 1/1000 that it "is for crude polynomial estimates" without the consequence M4 draws:
  content only for β beyond about 10^301, and a rate below 1/10 only for β ≥ 10^192000. `STATUS.md` does
  convey scale honestly in lattice terms ("length O(√X) lattice sites", "This is microscopic", "at vanishing
  physical duration"); M6 notes the O(√X) hides a constant of at least 10^9.
- **Novelty does not reach the ledger.** 84 of 138 reviews have a prior-art passage and 118 carry a
  no-priority disclaimer. The ledger has no novelty column. Row BS and the status paragraph "Parent
  obstruction" present the star and cube bounds with no attribution, although `lsi-claim-audit.md` line 11
  says the 13 December note "already give[s] the center geometry, the cube expression, shift and stochastic
  bounds on the indicated divisible sides". Tracks M7, C1 and C2 reach the same conclusion from the
  literature side, and C2 adds two cases where the internal search missed or understated prior work.

---

## 6. Negative results and redundancy

**Failed routes are recorded well.** The ledger section "Failed shortcuts and reopening tests" has nine
entries, each with the counterexample or obstruction, what it leaves open and the evidence that would reopen
it ("Reopen with control of the conditional probabilities inherited from the previous level or a direct
capacity estimate"). Obstructions are first-class rows (N, EX, LR, SB, BS, FS). This is the best-kept part
of the record.

**What is missing from the negative record.** No row is classified rejected or withdrawn, no result is
marked superseded, and "conjecture" does not occur in the ledger (`misc_counts.txt`). Every route stays
alive; the charter says "A conditional result or a closed route opens the next precise question", and that
is what happened 55 times.

**Redundancy.**

| Row | Files | Bytes | What happened |
|---|---|---|---|
| UV | 8 (2 proofs, 6 reviews) | 179,832 | The comparison scale went β^{1/160} (the brief quoted in `maxwell-entropy.md`), β^{1/32} (`proofs/maxwell-local.md`), (β/log β)^{1/10} (`reviews/maxwell-scale.md`), β^{1/6} (`proofs/maxwell-scale.md`, `maxwell-sixth.md`), β^{1/4} with √log β (`maxwell-quarter-audit.md`), all first seen between 18:53 and 19:14. Row MC later identifies β^{1/4} as the sharp boundary scale |
| P | 6 linked (8 files named purity-*) | 91,236 linked (161,705 for the eight) | One conditional criterion (.943) with five rates, nine aspect ratios, two counterexamples and a certificate, for a seed of which `STATUS.md` says "No Wilson measurement or bound near this threshold has been obtained" and which would force a single phase |
| LP | 6 | 93,461 | Base criterion, independent information proof, audit, three-axis strengthening, packing challenge, audit |
| CT, RB, MC, CL, NE, WF, WM, B | 5 each | 87 to 136 KB each | |

Median 3 files and mean 70 KB per ledger row.

Assessment. As mathematics the Maxwell sequence is healthy refinement: the exponent improved by a factor of
40 in twenty minutes and its sharp value was then found. As a record it is waste: the superseded versions
remain as live files, the row links all eight, nothing says which statement is current, and track M5a had to
audit two primary files and compare with six reviews. The purity family is closer to plain redundancy: a
large verified apparatus around a hypothesis nobody can test. The cost of redundancy here is not compute. It
is that every extra file is another place for unreviewed claims (§4.2) and another file a verifier must
read (§9).

---

## 7. Direction of effort

Classification by me from the status line of each proof and the ledger text. CR: conditional reduction of the
gap to an open hypothesis. ST: structural estimate conditional on the external construction. UL: unconditional
estimate for the bare lattice theory or a classical lattice lemma. OB: obstruction or counterexample.
KI: general kinematics.

| First seen | CR | ST | UL | OB | KI | Proofs |
|---|---|---|---|---|---|---|
| 17:39–17:59 | 1 | | | | | window |
| 18:00–18:59 | 4 | | 1 | 1 | 1 | stress, shear, sphere, purity; maxwell-local; finite-stress; stress-power |
| 19:00–19:59 | 4 | | 1 | 1 | | trial, local-entropy, log-period, log-packing; maxwell-scale; extensive |
| 20:00–20:59 | 2 | 2 | 1 | | | thermal-fidelity, coarse-line; signed-locality, coarse-shield; plaquette-healing |
| 21:00–21:59 | 2 | 1 | | 1 | | retained-gap, sweep-propagation; retained-band; block-scale |
| 22:00–22:59 | 3 | 1 | 1 | 1 | | diffusion, diffusion-limit, entropy-volume; phase-area; wilson-filling; star-band |
| 23:00–23:45 | | | **7** | | | wilson-curvature, wilson-boundary, wilson-moments, wilson-interior-entropy, wilson-centered, covariant-green, covariant-tail |
| Total (36) | 16 | 4 | 11 | 4 | 1 | |

The twelve rows whose primary statement lives in reviews add 5 CR (CQ, SF, RF, MI, K), 1 ST (MS), 3 UL (ST,
HT, WD) and 3 OB (TF stress tail, BS, FS). Three rows are Lean-only lemmas (F, SE, TT).

Relevance to the open problem, which is infrared control at fixed physical scale:

- **CR (16 proofs and 5 review-only rows).** Each would give G if its hypothesis held. None of the hypotheses is established, and for
  several the hypothesis is as strong as the gap (§5). Useful as a map of equivalent targets; not progress on
  row I.
- **UL (11 proofs and 3 review-only rows).** All are at lattice scales that vanish in physical units along the asymptotically free
  trajectory: side k ≤ β^{1/24} (UV), boxes of side n ~ β^{1/4} (WM, WE, MC), screening length √X sites (CG),
  thermal windows β^{1/4} to β^{1/16} "at vanishing physical duration" (HT), or classical configurations (WF,
  WC, DF). M5a: "a patch of vanishing physical size". They are the only unconditional theorems about Wilson
  measures in the branch and the external tracks found them correct, but they do not bear on row I.
- **OB (4 proofs and 3 review-only rows).** These close variational and stochastic shortcuts. They are relevant as route-killers.

**Did the program drift?** Yes. Row I's text last changed at 18:20 (commit #8, when the shear token was
added); it says "The zero interval, exponential rate or all-order scores remain missing" at 18:04 and at
23:45. Row G last changed at 20:19. The last eight proof files to appear, from 22:57:46 to 23:34:41, are all
UL. The 23:00 hour has 10 commits and 28 new reviews; two of those commits are review-only and concern
conditional routes (#36 on the stress tail, #40 on the entropy test), the other eight are UL. The sequence is
visible in the commit subjects: from "Reduce the physical gap to the
spin-two stress threshold" (18:20) to "Estimate lattice curvature from covariant Green functions and local
action drops" (23:05) and "Quantify the low spectrum that coexists with screened Wilson Green functions"
(23:40).

**Did the framework notice?** In labels, yes. Row MC ends "This is microscopic." Row UV: "All are
microscopic." Row CG: "Auxiliary operator only." Row WM: "No conditional tail yet at a fixed retained stop
for unbounded parent depth." `STATUS.md`: "The physical question concerns gauge-invariant states."
`proofs/block-scale.md` goes further and proves that "a proof using a fixed tile geometry and only
polynomially many retained sites … cannot succeed on a cofinal sequence of depths", which is the framework
recognising, inside one route, that microscopic tests cannot reach the physical scale. In behaviour, no. No
document measures how long row I has been unchanged or what share of recent work addresses it, and nothing
stopped the UL sequence. `STATUS.md` places the three microscopic paragraphs ("Covariant screening", "Bare
Wilson estimate", "Sharp boundary scale") directly after the three target paragraphs. The predecessor charter
had a device for this (§10); the Yang–Mills charter does not.

---

## 8. Formalization and computation

**Lean.** Five modules, 600 lines, 22 theorem or lemma declarations, no `sorry`, `axiom`, `native_decide` or
`unsafe` (`misc_counts.txt`). This review's replay (`lean-replay.txt`) builds and kernel-checks all of them
with the three standard axioms.

| Module | Lines | Declarations | Ledger row | What it proves | Committed |
|---|---|---|---|---|---|
| CausalStrip | 111 | 5 | F (and D) | a real-variable inequality about complex hyperboloids | #4, 18:03 |
| Dyadic | 111 | 4 | B | an iteration and a Laplace exclusion for sequences | #9, 18:30 |
| Thermal | 164 | 5 | TT (and LP) | a trace bound from Gram rows in a finite-dimensional inner-product space | #16, 19:58 |
| Retained | 151 | 6 | SE | log-convex sequences with a common late rate | #24, 21:25 |
| Band | 63 | 2 | RB | a norm statement for a commuting contraction and a dense set | #26, 21:46 |

Coverage: 5 of 55 ledger rows link a Lean file, and in each the Lean part is the abstract inequality at the
end of the argument. By bytes it is 30 KB of Lean against 3.96 MB of prose, under 1%. No measure, limit,
reconstruction, lattice or gauge-theoretic statement is formalized. No Lean file was added after 21:46; the
14 proofs first committed after that have none. The charter asks to "formalize delicate implications"; what
was formalized is what is easy to formalize. The delicate steps (interchange of limits, phase selection,
domain questions) are the ones left in prose. The earlier outside review said the same of the cosmology
program: "The formal proofs are genuine but cover only small algebraic steps."

**Experiments.** 13 scripts, 129 KB. Two are interval-arithmetic certificates (`purity_threshold.py` for the
constants of a conditional implication, `stress_pair.py` for the existence of free-field witness pairs). The
other eleven are exact or floating-point regressions on toy models: a 2×3 Ising-type grid, a four-bit Gibbs
field, finite cyclic groups on a reduced strip, integer combinatorics. None samples a four-dimensional gauge
measure (`misc_counts.txt`: 0 scripts mention Monte Carlo, Metropolis or heat bath). None evaluates the
constant or the threshold of any unconditional estimate. The docstrings and the proofs that cite them say so
plainly ("This is a probability toy only", "not a proof of the geometric filling lemma", "These finite checks
do not certify the theorem").

**Are the labels misleading?** In the ledger, no. Every Lean mention is scoped: "No Lean claim about
distribution theory, analytic completion or Yang–Mills existence" (F); "proves the abstract iteration and
Laplace exclusion only" (B); "covers the complement norm implication" (RB); "The spatial differences,
collision counting and continuum passage are analytic" (TT). "Proved-formal" is used three times, each time
for a Lean-only row. Commit subjects are looser: "kernel-check the transfer estimate" (`b4d349c`; what was
kernel-checked is the 63-line `Band.lean`), "verify the thermal pair bound in Lean" (`fc77c9e`), "certify
five-field witnesses" (`effb370`). `STATUS.md` says the purity rate "has an interval certificate for its
constants", which is accurate but sits two sentences from "would imply a gap in **every** reconstructed
phase". A reader of commit subjects or of that paragraph alone could believe more is machine-checked than is.
The risk is moderate and it is one of emphasis, not of false statement.

---

## 9. Presentation and external verifiability

Measured (`misc_counts.txt`): 5 of 36 proofs have a labelled Theorem, Proposition or Lemma block; 5 have a
section called "Statement"; 3 mark where a proof starts or ends; 1 links the ledger; none states its ledger
ID. A proof links a median of 6 other project files (maximum 14). Titles and ledger claims are written as
headlines ("Central Wilson plaquettes down to the thermal scale"), and the precise statement has to be
assembled from the first paragraphs.

Statements that cannot be audited without reading three or more files:

| Ledger row | Where the pieces are | Files |
|---|---|---|
| HT | Primary statement in `reviews/purity-uv-audit.md` §§3–6 (a file named as an audit of something else); audit in `reviews/thermal-wilson-audit.md`; its moment input ST in `reviews/wilson-strip-moments.md` with the numerical correction in `reviews/wilson-strip-audit.md`. No file in `ym/proofs` | 4 |
| MC, "precisely when n/β^{1/4} diverges" | "If" in `proofs/wilson-centered.md`, using `wilson-interior-entropy.md`, `wilson-moments.md`, `wilson-filling.md`, `wilson-curvature.md`; "only if" in `reviews/wilson-centered-independent.md` §6; the stronger rate of §5 in `reviews/wilson-centered-quantitative-audit.md` §6.1 and `reviews/wilson-score-audit.md`. M4: "a reader of `ym/proofs/` alone cannot verify the ledger row MC" | 8 |
| CT for retained laws | `proofs/covariant-tail.md` §5 summarizes `reviews/covariant-tail.md` §§4–7, audited in `covariant-retained-audit.md` and `covariant-quotient-audit.md`. M6: "The retained sharp tail bound rests on a review file as its primary source" | 4 |
| FB | Test (8) in `reviews/shield-bootstrap.md`; audit with counterexample in `shield-bootstrap-audit.md`; the correction and the scale condition in `proofs/block-scale.md` | 3 |
| LR | `proofs/trial.md` §2, `proofs/maxwell-scale.md`, `reviews/mesoscopic-markov.md`, `mesoscopic-audit.md`, `slice-markov.md` | 5 |
| UV | Two proofs and six reviews with five different exponents (§6) | 8 |
| BS | "Claims and derivation" in `reviews/lsi-claim.md`, audit, and `bare-star-information.md`; attribution only in the audit | 3 |

Effect on verification. The mathematical tracks of this review each needed a session to audit one to four
ledger rows, and several record that they could not confirm a ledger sentence because its proof is in a
review they had not been assigned (M3 on the ℓᵖ claim of row WC; M4 on MC §5). A referee would ask for one
dependency-ordered document per route with numbered statements. The present layout is a working notebook,
which is fine for work in progress, but the ledger words "passes" and "verifies" suggest a finished object.

---

## 10. Compliance with the charter `AGENTS.md`

| Rule (quoted or paraphrased) | Verdict | Evidence |
|---|---|---|
| Label established theorems, reported constructions, independent checks, original arguments, conditional implications, failed routes and open obligations separately | Partly | Free-text classification column and proof status lines; no controlled vocabulary; "proved-formal" is the only label of the predecessor taxonomy still in use |
| "A reference is evidence for precisely what its hypotheses and conclusion say" | Followed | `sources/frontier.md`; X1a: accurate, five understatements, no overstatement; X1b: 44 of 44 cited declarations found |
| Fix group, sector, units, normalization, constants and limit order; prove nonvacuity | Partly | Groups, units and limit order are stated carefully. Constants are never made effective (M3, M4, M5a, M6). Nonvacuity of hypotheses is shown only for the Lean lemmas |
| Test implications against gapless, multi-phase and decoupled examples | Followed | 53 reviews contain counterexamples; §2.1 incident 9 |
| Separate stochastic, finite-volume and strong-coupling statements from the physical Hamiltonian | Followed | "No implication of physical gaplessness" (BS); "the bound concerns Langevin time" |
| Use independent Astra research and adversarial review for consequential decisions | Followed in form | 146 delegated threads. All one model family, briefed by the lead |
| Preserve reviewer reports with the revision examined, objections, disposition and prior art | Partly | Reports and digests preserved. The examined revision is not in the public history for 52 review-target pairs. Disposition recorded in the report for 1 review; about 9 others mention a re-check. Prior art in 84 of 138 |
| "Request counterexamples before disclosing a proof when feasible" | Followed, with leakage | About 37 statement-first reviews; 24 of 35 demonstrably not later than the proof. Nine briefs disclosed the route (§3.2) |
| "Escalate scrutiny of extraordinary claims" | Not observable | Scrutiny tracks productivity, not consequence: row UV has 8 files, row I has 1. No claim was treated as extraordinary. The decisive row received no dedicated work after 18:20 |
| "No originator self-certification" | Formally followed, substantively not | A second agent reviewed 28 of 36 proofs, but 22 audits read an earlier revision, the lead wrote the "independently reviewed" header and the ledger verdict, and in at least 14 rows the lead's proof post-dates the "independent" derivation (§1.3, §3) |
| "Prefer decisive lemmas and counterexamples over routine administration" | Not followed after about 22:50 | §7 |
| "Maintain a short working state" | Not followed | `STATUS.md`: 1,173 words, 17 paragraphs, 76 links |
| A dependency ledger with failed routes and reopening conditions | Followed, with defects | §6; duplicate ID and stale row G (§4.4) |
| Reproducible scripts; distinguish exploratory calculations from rigorous enclosures | Followed | Docstrings and "Exploratory check" notes; this review's reruns pass (`experiment-logs/`) |
| Track source revisions and licenses | Followed | `sources/audit.py` pins five repositories and six file digests; `sources/replay.md` and `lsi-claim.md` record licenses |
| Formalize delicate implications in Lean with pinned dependencies and kernel replay; audit axioms | Followed for easy steps only | §8. Toolchain and manifest pinned; `Audit.lean` prints axioms |
| Commit and push every significant checkpoint; verify the remote SHA | Followed | `origin/research/yang-mills` = `c9669cc`. Seven files were uncommitted when the run stopped |
| "Continue across research cycles until directed to pause" and "A conditional result or a closed route opens the next precise question" | Followed, and this is a cause of the problems | There is no stopping or kill criterion, so volume is the equilibrium |
| Resource rules (no paid resources, RAM checks) | Not verifiable from the repository | |

---

## 11. Habits shared with the archived cosmology program

The cosmology program on this repository made 1,848 commits in five days (8 to 12 December; 724 on 9
December), 764 numbered notes and 625 review files, and its last synthesis reads "Comparable viability to
flat ΛCDM remains open" (`COSMOLOGY-STATUS.md`).

An outside review was made on 8 December, after the first 84 notes
(`reviews/2026-12-08-independent-review.md`). Its findings, quoted:

- "The mathematics is sound and the sources are real."
- "The project has not advanced on its question since note 48."
- "Most results are known theorems restated under hypotheses that already contain the physics."
- "**Process: the review step never says no.** The review ledger has 83 sections and 83 acceptances. No
  result was rejected, withdrawn or judged not worth recording. Reviewers checked whether each statement was
  true, and it was. Nobody was asked whether it mattered or was already known."
- "The formal proofs are genuine but cover only small algebraic steps".
- "The charter rewards a verified checkpoint every 10–45 minutes and counts a scoped impossibility as
  success. The cheapest way to satisfy both is to pick the nearest question that can be closed sharply.
  Repeated 84 times at one commit every 5.6 minutes, that is a random walk away from the mission."

Six charter changes followed ("The project owner approved these on 8 December 2026"), and they are present
in `COSMOLOGY-AGENTS.md`: a mission gate ("A pass opens by naming the ledger row whose classification could
change … At most one pass in five may proceed without one"); cheapest test first; relevance and novelty
columns ("'Sharp' is not a classification"); "Review can say no" (a relevance verdict, a prior-art search,
and the answer "correct but not worth recording"); a synthesis pass after every eight notes; registered
predictions. The cosmology status file shows the synthesis working: it reports effort shares of 70/19/11
against a target of 65/25/10 and directs the next block accordingly.

The Yang–Mills charter says: "The former cosmology charter, allocation, comparisons, publication routine and
numbered-note cycle are retired." It keeps reviewer reports with prior art and the preference for decisive
lemmas. It drops the mission gate, the relevance and novelty columns, the reviewer's relevance verdict and
the synthesis cadence.

Side by side:

| 8 December finding (cosmology) | 16 December (Yang–Mills) |
|---|---|
| Mathematics sound | Same: the external tracks found no error |
| No advance on the question since note 48 | Row I unchanged since 18:20; 37 commits and 44 rows later |
| 83 reviews, 83 acceptances | 76 audits, no rejection of a written proof |
| One commit every 5.6 minutes | One commit every 8.1 minutes (median) |
| Formal proofs cover small algebraic steps | Same (§8) |
| Results conditioned until they cannot fail | Reductions whose hypotheses are as strong as the gap; estimates at scales that vanish physically |
| "Sharp" 104 times | "Sharp" 116 times in reviews, 14 in proofs, 5 in the ledger, 3 in STATUS, 2 in commit subjects |
| Novelty low, prior art not sought | Prior art sought in 84 reviews but not carried to the ledger; misses found by C1, C2, M7 |

The framework therefore has stable properties that do not depend on the subject: local correctness is high,
honesty about status is high, throughput is very high, and nothing in the loop asks whether the next result
moves the decisive row. The one set of rules that addressed the last point was removed when the subject
changed.

---

## 12. Recommendations

Each is a concrete change to the charter, the repository layout or the tooling.

1. **Restore the mission gate and add a drift meter.** Each pass names the ledger row whose classification
   it could change. `STATUS.md` shows, computed by script, the time and number of commits since rows I and G
   last changed and the share of the last ten results by class (CR, ST, UL, OB). If the decisive row has not
   changed for N results, the next pass must be a synthesis that adds no result.
2. **Let review say no, and ask it the questions it was never asked.** Every review returns a machine-readable
   block: target, digest, verdict from {pass, pass with required changes, fail, correct but not worth
   recording}, relevance (decisive, supporting, tangential), novelty (new, corollary, textbook, with the
   nearest prior source), steps not verified, and new claims introduced. Track the rejection rate; a rate of
   zero over fifty reviews triggers a review of the review process.
3. **Freeze, then review, then label by script.** Commit the draft before dispatching an audit. The audit
   cites the commit. A script sets the status line of a proof ("audited at `<digest>` by `<report>`") only
   when the digest of the committed text equals the audited digest. Any later edit other than a typo resets
   the status until the same reviewer signs the diff. Push the reviewed revisions (or the snapshot refs) so
   outsiders can recover them.
4. **Take the pen away from the originator.** The ledger sentence for a row is generated from the reviewer's
   verdict block, not paraphrased by the lead. A second agent checks ledger and status wording against the
   reports once per synthesis. The words "independent" and "independently reviewed" are reserved for a
   reviewer of a different model family or a human; same-family review is labelled "internally checked".
5. **Use at least one cross-family reviewer for anything promoted to "theorem"**, and for every row that
   another row depends on. This external review found the internal reviews mathematically reliable, so the
   gain is not error-catching alone: a different family breaks the shared blind spots on relevance,
   constants and prior art that all 138 same-family reviews had in common.
6. **No primary claims in review files.** A review may contain a verdict, objections and an independent
   derivation of the statement under review. Anything else goes to a draft in `ym/proofs/` with status
   "unreviewed" and its own registry entry. Cap the review debt: no new claim may be opened while more than
   a fixed number are unreviewed, and `STATUS.md` shows the count.
7. **A theorem registry with stable IDs.** One entry per result: ID, exact statement with quantifier order,
   what constants depend on, dependency class (holds outright; under stated general hypotheses; requires
   the 2026 external construction; requires an unestablished assumption), scale class (microscopic,
   mesoscopic, physical), status, reviews with digests. Proof files carry their ID. The ledger table and the
   graph are generated from the registry, and a check fails the commit on duplicate IDs, on an edge into G
   that the G row does not list, or on a status the digests do not support. This would have prevented the
   `TF` collision and the stale row G.
8. **Track effective constants.** Every unconditional estimate records either explicit constants or the
   sentence "non-effective, because …", plus the smallest β (or X, or n) at which the statement has content.
   Convenience exponents such as 1/1000 must be accompanied by the threshold they imply. `STATUS.md` states
   for each such paragraph "asymptotic only; content begins at β ≥ …".
9. **A hypothesis-hardness column and a kill criterion.** For each conditional reduction record: does the
   conclusion imply the hypothesis (then call it a reformulation, not a reduction); is the hypothesis known
   in any nontrivial model (two-dimensional Yang–Mills, three-dimensional U(1), a free field, strong
   coupling); can it hold at all (nonvacuity). Rule: a route whose hypothesis is equivalent to the target up
   to constants is closed as "reformulation" and may not spawn sub-routes until someone brings an estimate
   toward the hypothesis. Keep at most a fixed small number of open reformulations.
10. **Novelty search before proving, and carry the answer to the ledger.** Before a proof is commissioned, a
    literature agent with web access spends a bounded time on prior art for the *statement*. For a challenge
    to an external claim, check first whether the claim is still maintained, and put that in the headline
    ("target retracted by its author on 15 December"). The registry's novelty field is mandatory and is what
    the ledger prints.
11. **Mandatory numerics for analytic estimates.** No unconditional lattice estimate is labelled reviewed
    without a numerical test of the statement itself on the smallest nontrivial instance (for example SU(2)
    plaquette-chord moments against β on a small box by Monte Carlo, or the exact Gaussian model for
    exponents) and an explicit evaluation of the bound. Toy regressions of identities are kept, labelled as
    regression tests, and not cited as support for a theorem.
12. **Harden the statement-first protocol.** Reviewers work in an isolated worktree that does not contain the
    draft. At least one reviewer receives the statement only, with no route. The brief is stored verbatim
    next to the report. If the lead reads the independent derivation before freezing its own proof, the row
    records the reviewer as originator and requires a separate audit of that derivation.
13. **Throttle.** Set a minimum review budget in proportion to proof length and require three artifacts in
    every audit: the statement restated with quantifiers, the list of steps checked and not checked, and one
    attempted counterexample with its computation. Cap new ledger rows per session. Require a cold re-read on
    a later day before a result is called a theorem. Six minutes per audit is enough to confirm that an
    argument is locally coherent; it is not enough to ask whether it matters.
14. **Aim formalization at risk, not at ease.** Choose Lean targets where prose is weakest: order of limits,
    quantifier dependence, domain claims. Record in the registry which numbered step of which proof is
    formalized, so that "Lean" in a ledger row cannot be read as covering the row.
15. **Correct at the source and consolidate.** When an audit corrects a file, revise that file with a dated
    change note; do not publish the erratum in a third file (incident 8). When a result is superseded, mark
    the old file superseded and point to the current statement. Before a route is described as audited,
    produce one dependency-ordered document for it with numbered statements.
16. **Synthesis cadence with a size limit.** After every eight results, one pass adds nothing and rewrites
    `STATUS.md` to one page: the decisive row, the three live routes with their hardness, what was killed,
    the review debt, and the strongest objection. Microscopic results go to an appendix.

---

## 13. Scripts run

All from the repository root, all read-only, single-threaded, a few seconds each. Outputs in
`ym/external-review/fable/scripts/G1/out/<name>.txt`.

| Command | What it reports | Key output lines |
|---|---|---|
| `python3 ym/external-review/fable/scripts/G1/timeline.py` | per-commit and hourly table | "commits: 45 … span 6.06 h"; "proof+review bytes: 3963602; per hour of span: 654000" |
| `python3 …/G1/checkpoints.py` | thread table, concurrency, first appearance of every file | "delegated threads with start and end: 146"; "median … 7.4"; "max concurrent delegated threads: 8" |
| `python3 …/G1/reviews_meta.py` | provenance fields of every review | "quotes at least one digest: 108"; "cites a checkout commit of this branch: 95"; "modified after first commit: 1" |
| `python3 …/G1/digest_check.py` | reviewer digests against committed versions | "FINAL: 168 UNCOMMITTED: 52 EXTERNAL-OR-UNKNOWN: 43 OTHERFILE: 35 EARLIER: 4" |
| `python3 …/G1/digest_integrity.py` | reviewer digests against committed and snapshot versions | "distinct digests quoted in ym/reviews: 162; 109 project file, committed version; 34 project file, snapshot version; 17 unresolved; 2 external artifact" |
| `python3 …/G1/post_review_delta.py` | diff from hashed draft to final; turnaround bounds | table A; "min 1.2, lower quartile 7.4, median 10.7" over all 116 review-target pairs, inputs included |
| `python3 …/G1/dedicated_audits.py` | which revision each dedicated audit read | "with a dedicated proof-seen audit 28; audit read the committed text 6; audit read an earlier revision 22; changed lines … min 2, median 6, max 29" |
| `python3 …/G1/pairs_table.py` | automatic per-proof table | superseded by the hand-checked table of §1.3 for the six proofs where the first audit-role review naming the proof is not a dedicated audit (window, shear, stress-power, trial, maxwell-scale, signed-locality) |
| `python3 …/G1/independence.py` | roles; order of appearance of proof and reviews | "AUDIT 76, STATEMENT-FIRST 38, RESEARCH 24"; "STATEMENT-FIRST before proof 16, same snapshot 10, after proof 10" |
| `python3 …/G1/verdicts.py` | verdict classes by role | table of §2.2 |
| `python3 …/G1/frontier.py` | unreviewed frontier, review graph, rows without a proof file | "85 of 138"; "34"; "of which audits … 21"; "duplicate ledger IDs: {'TF': 2}"; "rows whose primary statement is only in ym/reviews: 12" |
| `bash …/G1/misc_counts.sh` | commit counts, growth of STATUS and ledger, changes of rows I and G, wording counts, cosmology counts | "#8 9bd1ed1 18:20 … row-I-changed" is the last change of row I; "#18 7fab655 20:19 … row-G-changed" the last of row G; "#36 0598eed 23:04 … TF-rows=2" |

One inline check not in a script: composition of the 45 commits (39 touch the ledger, 36 touch STATUS, 31 add
a proof, all 31 also add reviews, 12 add reviews only), computed with `git show --name-status` per commit.

---

## 14. Coverage limits

- I did not verify any mathematics. Statements about correctness are quoted from tracks M1a to M7, X1a, X1b,
  C1 and C2, whose reports I read only in the sections named at the top.
- Role, verdict and "new material" classifications are keyword rules applied to preambles and verdict
  paragraphs, corrected by eye where I say so. Counts such as 38, 76, 85 and 34 are estimates with an error
  of a few units; the scripts print every matched line so they can be checked.
- Snapshot times bound when a file first existed from above. They do not show who wrote a file: the working
  tree is shared, so I do not attribute files to threads. Whether a statement-first reviewer opened a proof
  that was present in the tree cannot be determined from the repository.
- I could not see the prompts given to reviewers, the lead's reasoning, token counts or model settings. What
  briefs contained is known only from what reviewers wrote about them.
- The snapshot refs are local. A different clone would have only the 45 commits, from which the timing of
  §1.3, the draft comparison and the digest check of snapshot versions cannot be reproduced.
- The Mermaid graph was read as text and not rendered.
- The cosmology program was examined only through its charter, its status file, commit counts and the
  outside review of 8 December. Its ledgers and history files were not read. The Lonely Runner project is not
  in this repository and was not examined.
- Seventeen digests quoted by reviewers match no project file version. Most are stated to be hashes of
  external PDFs, which I did not fetch.

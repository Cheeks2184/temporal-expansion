# Independent review of the Yang–Mills research branch

Reviewer: Claude (Fable 5.2), acting as an independent referee. Date:
17 December 2026.

**Reviewed checkpoint:** branch `research/yang-mills` at commit
`c9669cc763c3d613305dfeec9759d7e3b05e153e` (16 December 2026, 23:45 −0600).
The review branch `t3/yang-mills-independent-review` was fast-forwarded to that
commit; every later commit on it adds files under `ym/external-review/fable/`
only. No research file was modified. Nothing was pushed, published or sent to
anyone.

The Lean replay left a git-ignored build directory `ym/formal/.lake/` in the
review worktree; it is not part of any commit.

Seven files in the research worktree were uncommitted at the time
(`ym/proofs/covariant-parallel.md` and six reviews). They postdate the
checkpoint and are not covered.

## Start here

| Document | Contents |
| --- | --- |
| [EXECUTIVE-SUMMARY.md](EXECUTIVE-SUMMARY.md) | Findings for a non-specialist, and answers to the six closing questions |
| [RESULTS-TABLE.md](RESULTS-TABLE.md) | One row per result: correctness, novelty, significance, publication potential, confidence, concerns |
| [CLAIM-INVENTORY.md](CLAIM-INVENTORY.md) | Every claim with hypotheses, conclusion, dependencies and scope |
| [MATHEMATICAL-AUDIT.md](MATHEMATICAL-AUDIT.md) | Correctness audit, errors found, thresholds, challenges to external papers |
| [NOVELTY-REVIEW.md](NOVELTY-REVIEW.md) | Novelty classification with the closest prior work |
| [LITERATURE.md](LITERATURE.md) | Search record: sources, verified bibliography, 243 logged search rows, access limits |
| [EXTERNAL-DEPENDENCIES.md](EXTERNAL-DEPENDENCIES.md) | Status of the 2026 external construction and which results need it |
| [PUBLICATION-CANDIDATES.md](PUBLICATION-CANDIDATES.md) | Four candidate papers with titles, abstracts, obligations and venues; AI disclosure |
| [YANG-MILLS-PROGRESS.md](YANG-MILLS-PROGRESS.md) | Progress toward the Millennium problem |
| [METHODOLOGY-REVIEW.md](METHODOLOGY-REVIEW.md) | Assessment of the autonomous research framework |
| [REPRODUCTION.md](REPRODUCTION.md) | Lean replay, experiment reruns, independent numerical tests |
| [RESEARCH-HANDOFF.md](RESEARCH-HANDOFF.md) | What to correct, whom to credit, exact statements of the best result, open obligations, framework changes, and how to develop the first paper |

## Supporting material

`work/` holds the reports of the 27 review tracks. Each records what was read,
what was run and what was not examined. The E1 report was written up by the
lead from the worker's returned results. `work/V1-factcheck.md` is an
independent fact-check of the top-level documents against these reports; its
corrections have been applied.

| Track | Report | Scope |
| --- | --- | --- |
| M1a | `work/M1a-stress.md` | Stress-tensor spectral reductions (D, U, C, TF-s, MH) |
| M1b | `work/M1b-obstruction-bootstrap.md` | Finite-data obstruction, sphere bootstrap, window criterion (N, B, S, M, R) |
| M2 | `work/M2-thermal-purity.md` | Thermal, purity and partition-function criteria (P, EV, LP, TF-t, NE) |
| M3 | `work/M3-wilson-geometry.md` | Deterministic Wilson geometry (DF, WF, WC, WB) |
| M4 | `work/M4-wilson-probability.md` | Wilson moments, entropy, Maxwell limit (WM, WE, MC) |
| M5a | `work/M5a-maxwell.md` | Wilson-to-Maxwell comparison on tori (UV) |
| M5b | `work/M5b-trial-obstruction.md` | Trial-state overlap obstructions (EX, LR, EV) |
| M5c | `work/M5c-strip-thermal.md` | Strip moments and thermal counting (ST, HT, WD) |
| M6 | `work/M6-covariant.md` | Covariant Green kernel and low modes (CG, CT) |
| M7 | `work/M7-stochastic.md` | Stochastic obstructions (BS, SB) and the log-Sobolev challenge |
| M8 | `work/M8-retained.md` | Retained-grid reductions (SG, RB, RF, MS) |
| M9 | `work/M9-information.md` | Conditional information and localisation (SL, CS, PA, CL) |
| M10 | `work/M10-diffusion-entropy.md` | Diffusion and entropy routes (LD, LO, ED, SW, FB) |
| M11 | `work/M11-counterexamples-misc.md` | Counterexamples and review-only claims (FS, CQ, MI, K) |
| R1 | `work/R1-adversarial-wilson.md` | Adversarial second referee: DF, WF, WC, WM |
| R2 | `work/R2-adversarial-covariant.md` | Adversarial second referee: CG, CT |
| X1a | `work/X1a-external-status.md` | Status of the external constructions, from primary sources |
| X1b | `work/X1b-lean-correspondence.md` | How the project cites the external Lean code |
| C1 | `work/C1-challenges-eriksson-jacobsen.md` | Challenges to two external manuscripts |
| C2 | `work/C2-challenges-lattice.md` | Faizal–Shabir and other 2026 lattice manuscripts |
| G1 | `work/G1-methodology.md` | Process analysis from the Git history |
| E1 | `work/E1-experiments.md`, `work/experiment-logs/` | Reruns of the 13 project experiments |
| L1–L5 | `literature/L*.md` | Literature and novelty searches |
| Lead | `work/lean-replay.txt`, `scripts/lead/` | Lean replay and the lead reviewer's own checks |

`scripts/<track>/` holds every script the tracks wrote, with outputs. The
briefs given to the tracks are `work/BRIEF.md` and `work/LIT-BRIEF.md`.

## How to read the verdicts

- "No error found" and "verified" describe what AI reviewers re-derived. They
  are not certificates of correctness. No human mathematician took part.
- "Potentially novel" means a bounded search found no prior statement.
- All reviewers belong to one model family, different from the one that wrote
  the research. Their agreement with one another is weaker evidence than their
  number suggests; the adversarial referees, the numerical tests and the lead's
  own reading are the checks that do not rest on agreement.

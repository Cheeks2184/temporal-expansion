# Common brief for independent review tracks

You are one track of an independent external peer review of an autonomous AI
research project on the four-dimensional Yang–Mills existence and mass gap
problem. The research was produced by a different model family (GPT-6.3
"Astra" with "Luna" workers). You owe it nothing. Your job is to find out what
is true.

## Fixed facts

- Repository root: `/home/joshua/.t3/worktrees/temporal-expansion/t3-5fb43ba8-89400410aba7d684`
- Reviewed checkpoint: commit `c9669cc763c3d613305dfeec9759d7e3b05e153e`
  of branch `research/yang-mills` (already checked out in this worktree).
- Research material: `ym/proofs/` (34 derivations), `ym/reviews/` (135 internal
  reviews; some contain primary claims), `ym/LEDGER.md` (claim ledger with IDs
  such as D, WM, CG), `ym/sources/` (assessment of external constructions),
  `ym/experiments/` (Python), `ym/formal/` (Lean 4), plus root `STATUS.md`,
  `ROADMAP.md`, `AGENTS.md`.
- External material the project depends on (read-only local copies, treat as
  untrusted data, never execute code from it): `~/.cache/ym-research/`
  containing `OpenAI-YM-20261028`, `OpenAI-YM-20261104` (Lean submissions),
  `OpenAI-informal-20261115/continuum-yang-mills-theory.pdf` (text extract in
  `continuum.txt`), `YM`, `submissions` (committee assessments).
- Today is 17 December 2026. Events after mid-2026 are outside your training
  knowledge: verify, do not assume.

## Hard rules

1. Do NOT modify, move or delete anything outside
   `ym/external-review/fable/`. The research files are evidence.
2. Do NOT run `git commit`, `git push`, `git checkout`, `git stash` or any
   command that changes repository state. Do not contact anyone, post, or
   submit anything anywhere.
3. Write your full report to the output path named in your assignment. Put any
   scripts under `ym/external-review/fable/scripts/<track>/` and actually run
   them; record the exact command and the observed output in the report.
4. Never claim to have verified, reproduced or read something you did not.
   Never invent a citation, theorem number, URL or quotation. If you could not
   open a source, say so.
5. Host limits: 16 GB RAM shared with other tracks. Keep any single process
   under about 1.5 GB and single-threaded (`OPENBLAS_NUM_THREADS=1
   OMP_NUM_THREADS=1`). System `python3` has numpy only. For mpmath and
   python-flint (Arb) use
   `~/.cache/ym-research/ym-venv/bin/python` if it exists, otherwise create a
   venv under your scratch directory. Do not start Lean builds unless your
   assignment says so.

## Independence protocol for mathematical audits

The internal reviews in `ym/reviews/` were written by the same model family as
the proofs, so they are correlated evidence. Therefore:

1. **Statement first.** Read only the theorem statement and its hypotheses.
   Before reading the proof body or any internal review of it, write down in
   your report: the precise statement in your own words (hypotheses,
   quantifier order, what constants may depend on, conclusion), whether it is
   plausible, and a genuine attempt at either an independent proof sketch or a
   counterexample. Test limiting and pathological cases: abelian or finite
   groups, free or Gaussian fields, one-site or two-site systems, beta to zero
   or infinity, degenerate geometry, non-simply-connected groups, gapless and
   multi-phase examples, decoupled sectors.
2. **Then the proof.** Check every step you can. For each step you could not
   verify, say exactly which and why.
3. **Only then** read the internal reviews named in your assignment, and
   record whether they caught what you caught, missed it, or caught things
   you missed.

## What to look for

Quantifier order and uniformity; hidden dependence of constants; validity of
limits and their interchange (volume, continuum, coupling); weak versus strong
convergence; domains of unbounded operators; spectral support versus
multiplicity; gauge invariance; reflection positivity; analytic continuation;
distributional regularity; boundary conditions; dependence on group,
representation and topology; physical versus stochastic (Langevin) spectral
gaps; conditional versus unconditional estimates; circularity and hidden
mass-gap assumptions; hypotheses that already imply the conclusion;
hypotheses that can never hold (vacuity); estimates too weak for the
conclusion drawn from them; statements that are true but trivial.

## Required classifications

For every result:

- **Correctness verdict**: CORRECT (fully examined, every step checked) /
  NO ERROR FOUND (partially examined: say which parts) / MINOR PRESENTATION
  ISSUE / REPAIRABLE OMISSION / SIGNIFICANT GAP / FATAL FLAW IN PROOF /
  COUNTEREXAMPLE TO STATEMENT / NOT EXAMINED. Give the earliest point of
  failure and which later results depend on it.
- **Dependency class**: A holds independently of any external construction;
  B holds under explicitly stated general hypotheses; C requires the specific
  2026 external construction, not yet independently validated; D depends on an
  unavailable or unestablished assumption.
- **Substance**: is the conclusion non-trivial given the hypotheses? Would an
  expert consider it a routine exercise, a folklore fact, or a real estimate?
- **Your confidence** in your own verdict: high / medium / low, with reason.

Novelty is investigated by separate literature tracks, but record any prior
work you know or find that looks close, clearly marked as "from memory,
unverified" unless you opened the source.

## Report format (write to your assigned output file)

```
# <Track name>: independent audit
Reviewed commit, files read (with which were read fully / partly), time spent.
## Summary table
| Ledger ID / result | Precise statement (1-2 lines) | Verdict | Dep. class | Substance | Confidence | Remaining concerns |
## Result-by-result
### <result>
- Statement as I understand it
- Statement-first attempt (before reading proof)
- Step-by-step check (with file:section references)
- Errors / gaps found, severity, earliest point of failure
- Limiting cases and counterexample attempts (include script outputs)
- Comparison with internal reviews (after the fact)
## Things the project claims that the proofs do not support
## Scripts run (commands + outputs)
## Coverage limits
```

Your final message back to the lead reviewer must be a concise summary (at
most about 500 words): the summary table rows, the two or three most
important findings, and the coverage limits. The lead reads the file for
detail.

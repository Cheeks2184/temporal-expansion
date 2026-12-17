# Review of the autonomous research methodology

Reviewed checkpoint: `research/yang-mills` at `c9669cc763c3d613305dfeec9759d7e3b05e153e`.
The evidence base is track G1 (`work/G1-methodology.md`, with twelve analysis
scripts under `scripts/G1/`), which analysed the Git history, 293 local
snapshot references left by 146 delegated agent threads, and all 138 review
files. This file gives my assessment. Counts based on keyword classification
are accurate to a few units.

## 1. Verdict in brief

The framework reliably produces **locally correct, honestly labelled
mathematics at very high speed**. It does not ask whether a result matters, is
new, has any quantitative content, or moves the one decisive open question.
The consequence on this branch: about 4 MB of correct work in six hours, an
honest "Open" on every page, and no movement on the mass gap after the first
forty minutes.

The same diagnosis was made of the same framework on the cosmology program on
8 December 2026 ("the review step never says no"). Six corrective rules were
added to the charter then. The Yang–Mills charter of 16 December retired them,
and the behaviour returned within hours.

## 2. The record

| Measure | Value |
| --- | --- |
| Duration of the Yang–Mills run | 6.06 hours (16 December 2026, 17:42 to 23:45) |
| Commits | 45, one every 8.1 minutes (median) |
| Output | 36 proofs, 138 reviews, 13 scripts, 7 Lean files; 3.96 MB of proofs and reviews, 654 KB per hour |
| Delegated agent threads | 146, median run time 7.4 minutes |
| Time from a proof draft to its dedicated audit | 6.2 minutes (median), for proofs of 8 to 29 KB |
| Audit-role reviews | 76. None rejects a proof the lead had written |
| Proofs with an audit that saw the proof | 28 of 36. In 22 of those the audit read an earlier draft than the committed text |
| Reviews that introduce new unreviewed claims | 85 of 138. For 34 (887 KB) no later review names the file |
| Ledger rows whose primary statement lives only in a review file | 12 |
| Last change to the decisive ledger row I | 18:20. After it: 37 commits and 44 new rows |
| Mathematical errors found by this external review | None significant |

## 3. The brief's eight questions

**Does it prevent persistent mathematical hallucinations?** Yes, on the
evidence. Sixteen external audit tracks found no false theorem and no
fabricated citation. 143 of 162 file digests quoted by reviewers match real
file versions and none was found fabricated. The mechanism that works is the
statement-stage challenge: about a dozen proposed statements or routes were
refuted or narrowed by a reviewer before or while the lead wrote a proof (for example
the repair lemma's failure on thin tori, and the wrong sign in a one-sided
entropy bound). Three committed files were corrected within five to eight
minutes after post-commit audits (the Wick sign in `stress.md`, a comment and
label in `purity_threshold.py`, two errors in `plaquette-healing.md`).

**Does it preserve negative results?** Mostly. The ledger has a section "Failed
shortcuts and reopening tests", and 53 reviews contain counterexamples. Two
defects. A correction to `shield-bootstrap.md` §5 was published as a separate
file and the source was never fixed. And no ledger row is classified rejected,
withdrawn or superseded, so every route formally stays alive.

**Does it prevent redundant experimentation?** No. The Maxwell comparison
appears in two proofs and six reviews with five different exponents (1/160,
1/32, 1/10, 1/6, 1/4). The purity criterion is spread over six or more files. More
importantly, the framework re-derived results that were already public (the
centre-star obstruction, the one-box purity ratio, the single-cube repair
lemma, the stress-curl Ward argument) because nothing requires a literature
search before a proof is commissioned. 84 reviews do contain prior-art notes,
but the findings are not carried to the ledger.

**Does it maintain accurate assumption tracking?** Mostly. Groups, units and
the order of limits are stated carefully. The external construction is cited
accurately (44 of 44 declarations checked). Weaknesses: the ledger does not
separate "holds unconditionally" from "needs the unassessed external
construction"; two ledger rows drop a hypothesis; `STATUS.md` drops
conditionals in two paragraphs; one ID is used for two rows; the row for the
final goal is stale.

**Does it detect errors through independent review?** It detects local errors
at the statement stage. It does not provide independent review in the ordinary
sense:

- All reviewers are the same model family, briefed by the lead.
- The lead writes the "independently reviewed" header and the ledger verdict
  itself, usually after editing the text the reviewer saw.
- In at least 14 rows the lead's proof was written after the "independent"
  derivation existed, so the direction of independence is reversed.
- Nine briefs disclosed the proof route to a "statement-first" reviewer.
- A review that takes six minutes can confirm that an argument is coherent. It
  cannot ask whether it matters.

What the 138 internal reviews never caught, and this review did: thresholds of
order β ≥ 10^300; hypotheses as strong as the conclusion in D, U, LP, TF-t, NE;
that the target of the log-Sobolev challenge says elsewhere that its constant
depends on the coupling; two cases of prior art that no internal review found
(Xu; the Bhattacharjee et al. repair lemma) and two that reviews found but the
ledger does not carry (Eriksson; the purity literature); the stale and
duplicated ledger entries. A related weakness: four of the corrections listed
in the audit had already been found by internal audits and were never applied
to the source. These are failures of relevance, quantitative content and novelty,
not of logic. They are shared blind spots of one model family, which is why
more reviews of the same kind did not help.

**Does it encourage original exploration?** Partly. The unconditional lattice
estimates (WF, WM, MC, CG) appear to be original and came late in the run. But they
appeared as a drift, not a decision: the system moved toward what it could
prove.

**Does it prevent agents from mistaking conditional reductions for solutions?**
Yes in words, no in behaviour. No document claims a solution; "Open" is
maintained everywhere, and that honesty is the framework's best property. But
16 proofs and 5 review-only rows are conditional reductions, each recorded as a
result, and nothing records that their hypotheses are as hard as the target.
`STATUS.md` opens with "Current target", "Attempt next" and "Alternative"
paragraphs that read as a live plan, although several of the targets are the
original problem restated.

**Does it allocate resources effectively?** No. Effort followed productivity,
not consequence: the microscopic Maxwell comparison has eight files, the
decisive row I has one. The last eight proofs (22:57 to 23:35) are all
microscopic lattice estimates. Formalisation was aimed at the easy steps: the
Lean library verifies elementary inequalities and no analytic estimate. The
charter says "Continue across research cycles until directed to pause" and "A
conditional result or a closed route opens the next precise question"; with no
stopping rule, volume is the equilibrium.

## 4. Systematic failure modes

1. **Drift toward the provable.** Classification of the 36 proofs by the hour
   they first appear:

   | First seen | Conditional reductions | Structural, conditional | Unconditional lattice | Obstructions | Kinematics |
   | --- | --- | --- | --- | --- | --- |
   | 17:39–18:59 | 5 | 0 | 1 | 1 | 1 |
   | 19:00–19:59 | 4 | 0 | 1 | 1 | 0 |
   | 20:00–20:59 | 2 | 2 | 1 | 0 | 0 |
   | 21:00–21:59 | 2 | 1 | 0 | 1 | 0 |
   | 22:00–22:59 | 3 | 1 | 1 | 1 | 0 |
   | 23:00–23:45 | 0 | 0 | 7 | 0 | 0 |

   The files label the late results "microscopic". Nothing measured or stopped
   the drift.
2. **Audits that pass and extend.** The typical audit confirms the proof in a
   few minutes and appends new sections of its own claims. Review therefore
   increases the unreviewed frontier instead of shrinking it.
3. **Label inflation.** "Independently reviewed", "kernel-checked", "sharp" and
   "certificate" are used for, respectively, a same-family read of an earlier
   draft, a formal proof of an elementary inequality, an order-of-magnitude
   match, and an interval evaluation of a constant. "Sharp" occurs 116 times in
   reviews.
4. **No effective constants.** Proofs use compactness and convenience exponents
   such as β^{1/1000} with no statement of where the result begins to have
   content.
5. **Novelty not tracked.** The ledger has no novelty field. Its row for the
   centre-star obstruction lacks the attribution that the project's own audit
   records.
6. **Presentation that resists verification.** 31 of 36 proofs have no labelled
   theorem block; primary claims sit in files named as reviews; a result often
   cannot be checked without reading three or more files. `STATUS.md` has 17
   paragraphs and 76 links.
7. **Lost provenance.** The drafts that were actually audited exist for 34
   digests only in local snapshot references, not in the published branch.

## 5. What the framework does well

- **Honest status.** No document claims a solution. The mathematical tracks
  found the ledger and status wording accurate, apart from a few dropped
  conditionals listed in the audit.
- **Statement-stage refutation.** Counterexamples are sought before proofs are
  written, and they are found.
- **Source discipline.** External sources are pinned by commit and hash; the
  project reproduced and flagged an inconsistency in the external verification
  record.
- **Negative results kept**, with conditions for reopening.
- **Local correctness.** The internal audits re-derive steps and often add
  sharpness examples. Several external tracks reported that the internal
  reviews had caught everything they caught.

These are real strengths. Most human research groups do not keep failed routes
or pin their sources this carefully.

## 6. Correlated reasoning

The internal reviews and the proofs share a model family, and the pattern of
what was missed fits that: every reviewer verified local logic and none asked
about scale, constants, hardness of hypotheses or prior art. A second
correlation is external. The 2026 construction the project relies on was
produced by the same model family, and the committee's November analyses of
that construction were drafted with the same family's help. And one piece of
prior art for D and U (Xu, arXiv:2612.20720) was written by the same family
three days earlier. The project's ecosystem is therefore unusually closed.

This review was done by a different model family, which removes that
correlation, with one caveat: the committee's October assessment of the
external construction records "We used Anthropic's Fable to give feedback on
this document", so this reviewer's family had a small part in one source the
review cites. My own tracks share a family with each other, so their agreement
with one another is weaker evidence than their number suggests. The two
adversarial second referees, the numerical experiments and my own reading are
the checks that do not rest on agreement alone.

## 7. Recommendations

Track G1 lists sixteen. The ones I consider essential:

1. **Restore the mission gate and add a drift meter.** Each pass names the
   ledger row it could change. `STATUS.md` shows, by script, the time and number
   of results since the decisive row last changed. After N results without
   movement, the next pass must be a synthesis that adds nothing.
2. **Let review say no, and ask it the missing questions.** Every review returns
   a verdict from {pass, pass with changes, fail, correct but not worth
   recording}, plus relevance, novelty with the nearest prior source, steps not
   verified, and new claims introduced. A rejection rate of zero over fifty
   reviews triggers a review of the process.
3. **Use a reviewer from a different model family, or a human, for anything
   promoted to "theorem".** Reserve the word "independent" for those. Label
   same-family checks "internally checked".
4. **Freeze, then review, then label by script.** Commit the draft, have the
   audit cite the commit, and set the status line only when the committed
   digest equals the audited one. Publish the reviewed revisions.
5. **Track effective constants.** Every estimate states explicit constants or
   "non-effective, because…", and the smallest β at which it has content.
6. **Add a hypothesis-hardness column and a kill rule.** If the conclusion
   implies the hypothesis, call it a reformulation, close it, and allow no
   sub-routes until someone brings an estimate toward the hypothesis.
7. **Search the literature before proving**, with web access, and print the
   result in the ledger. Before challenging an external claim, check whether it
   is still maintained.
8. **No primary claims in review files.** Cap the number of unreviewed claims.
9. **Require a numerical test of the statement itself** for every unconditional
   lattice estimate, on the smallest nontrivial instance.
10. **Keep a theorem registry with stable IDs** and generate the ledger and
    graph from it, with a check for duplicate IDs and stale rows.
11. **Throttle.** Set a minimum review time in proportion to proof length, cap
    new rows per session, and require a cold re-read on a later day before the
    word "theorem".
12. **Aim formalisation at risk**: order of limits, quantifier dependence and
    domain claims, not arithmetic.

## 8. Limits of this assessment

- The reviewer prompts are not visible; independence was inferred from file
  contents and timestamps.
- The shared working tree prevents attributing files to threads.
- The cosmology program was examined only through its charter, status and the
  8 December review; the Lonely Runner project is not in this repository and
  was not examined.
- Whether a slower, gated version of the framework would have reached the same
  unconditional results is unknown.

# Executive summary

**Work reviewed.** "Scale direction and summability in a proposed Yang–Mills construction", a mathematical comment on §10 of Faizal and Shabir (arXiv:2606.19362v1), with its Lean 4 supplement. Revision `8286be6` on `research/yang-mills`, directory `ym/critique/faizal-shabir/`.
**Reviewed** 22 December 2026 by Claude Fable 5.2 with six independent sub-reviews. The manuscript and formalization were not modified.

## Verdict

**The mathematics is correct and the formalization is sound. The novelty is limited, and the manuscript does not cite public prior art for its headline criticisms. It should not be submitted as a research article. After a major revision it is a defensible short Comment or technical note.**

## The two objectives

### Mathematical legitimacy: established

- I re-derived all 14 lettered results and every unlabelled example by hand, including constants. **No error was found.**
- The supplement **reproduces from the distributed ZIP**: build of 2,551 jobs, axiom guard over 619 declarations, fresh kernel replay, exit status 0.
- The axiom guard rejected all four defects I injected. It relies on precomputed axiom tables, so I wrote an independent walk over the proof terms: 37,229 constants reached, and the only axioms are `propext`, `Classical.choice`, `Quot.sound`.
- The Lean statements match the paper. No hypothesis is vacuous, nothing is circular, and no lettered result is weakened. Eight displayed side claims have no assembled Lean statement.
- The June paper is represented fairly: 63 of 71 citation items accurate, 6 accurate but incomplete, 1 minor error, 1 not checkable. All six objections survive the most charitable reading of the source.

### Genuine novelty: limited

- **No result is new mathematics of independent interest.** Most are classical or routine: H1 is Stolz–Cesàro, H3 is in de Bruijn and Stević, S2 is the step-scaling expansion, R1 is a Chung/Robbins–Siegmund lemma, T2 is Lax–Richtmyer consistency.
- **Five of the six main objections to §10 were already public**, three of them in sources the manuscript does not cite. The scale-direction error, which gives the manuscript its title and first section, was posted in a GitHub issue on 11 August 2026 and restated at least twice in November. The mixed-term counterexample and the fixed-time accumulation point were also posted in August, with formal proofs by their authors' description. The manuscript disclaims priority in general terms; it does not name these sources, and the project's internal reviews did not find them.
- **The December follow-up by Shabir, Gunara and Faizal already contains the logarithmic correction** (their Theorem I.17, with a Lean proof), has moved to the corrected sign for the coarse-graining step, and distributes a Lean archive that the manuscript never mentions.
- **The formalization is not the first formal check of a criticism of this paper.** It is the most complete one I found for the scalar inferences of §10.

## What the manuscript does contribute

Beyond the follow-up and the existing criticism:

1. **A documented, equation-by-equation record** of what fails in §10 of a paper that remains uncorrected at the journal. The follow-up cites the June paper only as "earlier work", names none of the affected equations and acknowledges no error.
2. **Theorem-level versions** of observations that others made informally: a decreasing coupling cannot track the stated flow on a descending grid at any sample points (S1), a bound on the number of matched steps (S3), and an exact condition for a differentiable interpolant on the ascending grid (S4).
3. **The reciprocal matching criterion (R5).** For the recursion as printed, the total difference of two coupling trajectories equals |1/z − 1/w|/a up to O(z+w). The follow-up assumes a statement of this kind as a hypothesis.
4. **Explicit witnesses** where earlier critics said "does not follow": the comparison table of H2, the analytic maps Φ_d and Ψ, the non-uniform family T1.
5. **One new observation about the source**: the factor of two between (10.68) and (10.72)/(10.74).

## The main weakness beyond attribution

The conditional repairs R3–R5 grant a coupling that decreases while the irrelevant activities contract, in one step direction. The manuscript's own first section shows that for Yang–Mills these belong to opposite directions. The repairs are correct statements about the printed recursion. They do not show that the identification in §10 can be repaired, and the abstract reads as though they might. The manuscript needs to say this plainly.

## The three questions

### Does the paper warrant publication?

**Not as it stands, and not as a research article.** The analysis is elementary and mostly known, and the criticisms are mostly anticipated.

**As a Comment, after major revision: yes, with modest expectations.** The target paper claims a Millennium problem in a refereed journal and is uncorrected. A short, rigorous, checkable comment has a place. Required first: cite the prior art, attribute H3, add the orientation caveat, fix the fidelity items, and put a named human author on it with AI use disclosed. Realistic venues are an arXiv math-ph or Zenodo note with the Lean supplement, or the Comment channel of *Journal of Mathematical Physics*. *Fortschritte der Physik* shows no visible Comment article type. A journal editor may reasonably decline on the ground that Liu's comment and the authors' own follow-up already cover the essentials.

### Does it warrant contacting the original authors?

**Yes, modestly, as a courtesy and not as an announcement of a discovery.** The follow-up shows they already know the orientation and logarithm issues. What would be new to them is the documented list against printed equations, the (10.68) normalisation, and R5 as a computation of something they now assume. Their arXiv listing says comments are welcome. Conditions: a named person sends it, after the Priority 1 corrections, and the note credits the earlier public audits. It would be equally appropriate to send it to Liu, whose comment the manuscript builds on.

I have not contacted anyone. That decision and the act are yours.

### Which contributions are most academically valuable?

1. **R5 with T1 and T2 read together.** Summability of the scalar difference can be recovered and computed exactly, it is not uniform in the bare data, and even when it holds it does not identify fixed-time correlations. This is the one place where the manuscript says something a specialist would not write down immediately.
2. **S3 and S4**, the finite obstruction and the interpolation equivalence. They turn a sign remark into statements with hypotheses.
3. **The Lean artifact**, as a model of how to package a checkable critique: pinned, reproducible, honest about what is and is not verified.
4. **R1 and R2**: the sharp threshold p > 4 and the exact signed-tail criterion.
5. **The (10.68) remark and the fixed-point map Ψ**, small but new and concrete.

## Where to read more

| Document | Content |
| --- | --- |
| [REFEREE-REPORT](REFEREE-REPORT.md) | Journal-style report with required changes |
| [MATHEMATICAL-AUDIT](MATHEMATICAL-AUDIT.md) | Result-by-result independent verification |
| [NOVELTY-AND-PRIOR-ART](NOVELTY-AND-PRIOR-ART.md) | Classification of each result, dated prior-art table, comparison with the follow-up |
| [FORMALIZATION-AND-REPRODUCTION](FORMALIZATION-AND-REPRODUCTION.md) | Build, axiom audit, kernel replay, semantic correspondence |
| [CORRECTIONS](CORRECTIONS.md) | Prioritised list of recommended changes |
| [README](README.md) | Method, independence, sources with hashes, sub-review record, limits |

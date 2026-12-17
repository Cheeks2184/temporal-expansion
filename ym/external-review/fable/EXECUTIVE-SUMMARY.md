# Executive summary

**Independent review of the autonomous Yang–Mills research project**

- Repository: `github.com/Cheeks2184/temporal-expansion`, branch `research/yang-mills`
- Reviewed checkpoint: commit `c9669cc763c3d613305dfeec9759d7e3b05e153e` (16 December 2026, 23:45 −0600)
- Research produced by: GPT-6.3 Astra and its research agents
- Review produced by: Claude (Fable 5.2), 17 December 2026, with 27 independent review tracks
- Review branch: `t3/yang-mills-independent-review`; all review material is under `ym/external-review/fable/`. No research file was modified. Nothing was pushed or published.

## Bottom line

1. **The mathematics is correct as far as this review could determine.** In
   about 50 results examined I found no false theorem, no fatal gap and no
   fabricated citation. The errors are minor.
2. **The project has not made progress toward proving the Yang–Mills mass
   gap.** It says so itself. Its many "reductions" replace the problem with
   conditions that are as hard as the problem.
3. **It has produced some mathematics that appears to be new**: estimates for
   lattice gauge theory at weak coupling that hold whatever the boundary
   conditions, and decay estimates for a related random operator. These are
   correct on two independent readings, of real interest to specialists, and
   unrelated to the difficulty of the Millennium problem.
4. **Those results could become one to three research papers**, but only after
   the proofs are written out in full and checked by a human expert. None is
   ready to submit.
5. **Several results were already public**, some only days earlier and one
   written by the same AI model family. Two are not cited at all and two are
   credited only in part.
6. **The research framework is honest and locally reliable, and it drifts.**
   It never claims a solution, and it has no mechanism that asks whether a
   result matters, is new, or moves the central question.

## What was reviewed and how

The checkpoint contains 36 derivations, 138 internal review files, 13 numerical
scripts and 7 formal-proof files, about 4 MB in all, written in six hours on
16 December 2026.

I split the work into 27 independent tracks. Sixteen audited the mathematics:
each read a theorem statement first, tried to prove or break it, then read the
proof, and only at the end read the project's own reviews. Two of these were
adversarial second referees told to assume an error exists. Five searched the
literature (243 logged search rows). Four examined the external constructions and
the project's challenges to other authors. One reran the project's experiments,
one analysed the research process from the Git history, and I replayed the
formal proofs. I then read the three most important arguments myself.

## Background in plain terms

**The problem.** The Yang–Mills Millennium Prize Problem asks for two things:
a mathematically rigorous construction of the quantum field theory that
underlies the strong nuclear force, and a proof that its lightest particle has
positive mass (the "mass gap").

**The lattice.** The standard approach replaces space-time by a grid. The
strength of the interaction is set by a number β; "weak coupling" means β is
large. The real theory is recovered by letting the grid spacing shrink to zero
while β grows. One grid step then represents a physical distance that shrinks
exponentially fast in β.

**The 2026 external construction.** In October and November 2026 OpenAI
submitted computer-checked proofs claiming the first half, existence, to a
five-member committee hosted at KITP. Nobody claims the mass gap. The earlier submission has
a favourable assessment by the committee. The later one, which this project
builds on, was released marked "unassessed" and "not an endorsement"
([EXTERNAL-DEPENDENCIES.md](EXTERNAL-DEPENDENCIES.md)).

**The hard part.** The mass gap concerns distances of ordinary physical size,
which correspond to an astronomically large number of grid steps when β is
large. Existing rigorous methods control either very short distances or very
strong interactions. The gap needs neither; it needs long distances where a
weak bare interaction has become effectively strong.

## What the project produced

| Kind of result | Examples | Verdict |
| --- | --- | --- |
| Estimates for the lattice theory at weak coupling, with no unproved assumption | A plaquette bound uniform in boundary conditions (WM); a "filling" inequality and the fact that lowest-energy lattice fields are flat (WF); a Gaussian limit for local fluctuations (MC, UV); decay of a random Green function (CG) | Correct on two readings. Apparently new. Valid only at distances that shrink to zero in physical units, and only for β beyond thresholds such as 10^300 |
| "If X, then there is a mass gap" | A single stress-tensor measurement (D); a "purity" test on one box (P); about twenty others | Correct implications. In every case X is unproved and as hard as the gap, or harder |
| "This shortcut cannot work" | Short-range trial states fail (EX); a stochastic-dynamics route fails for larger gauge groups (BS) | Correct. Modest value; some already known |
| Challenges to other authors' claims | Three manuscripts | Two targets were already withdrawn; one challenge reads its target more strongly than the paper as a whole supports; one sign error in a published paper is credible |

The full list is in [CLAIM-INVENTORY.md](CLAIM-INVENTORY.md) and the complete
table in [RESULTS-TABLE.md](RESULTS-TABLE.md).

## Main findings

### Correctness ([MATHEMATICAL-AUDIT.md](MATHEMATICAL-AUDIT.md))

- No significant error was found. The 21 corrections listed are wording slips,
  one missing condition on a constant, and ledger or status entries that omit
  a hypothesis. Four had already been found by the project's own audits and
  never applied.
- The strongest lattice results (WF, WM, CG) each passed two independent
  referees and my own reading, and agree with small computer simulations
  written for this review. The stress-tensor result D passed one full referee,
  a partial second reading and my own.
- The estimates carry no usable numbers. One theorem's constant is at least
  10^8 by its own proof; another cannot say anything until β exceeds 10^301,
  and by one track's reading not until far beyond that. Simulations suggest the true constants are ordinary, so the weakness
  is in the proofs.
- The proofs are terse sketches. "No error found" by AI reviewers is not the
  same as verified by a specialist.

### Novelty ([NOVELTY-REVIEW.md](NOVELTY-REVIEW.md), [LITERATURE.md](LITERATURE.md))

- Apparently new: the boundary-uniform lattice estimates and the Green-function
  decay. No earlier statement was found, within stated limits on access to
  older journals.
- Already public before the project:
  - the stress-tensor argument, in a preprint of 13 December 2026 on
    supersymmetric Yang–Mills theory, itself written by the same AI model
    family. Not cited by the project.
  - the one-box purity test. The method is in five manuscripts from September
    to November 2026, and the same ratio on the same box is in two of them.
    The project credits three of these and claims no priority; it omits the
    others.
  - the stochastic obstruction, self-published by another author on
    13 December; the underlying fact dates from 1982. The project's detailed
    files credit him; its ledger and status page do not.
  - the core of a plaquette-repair lemma (30 October 2026). Not cited.
- Most conditional results are standard tools applied to the external
  construction.

### Publication ([PUBLICATION-CANDIDATES.md](PUBLICATION-CANDIDATES.md))

| Candidate | Rating | Status |
| --- | --- | --- |
| Paper 1: interior regularity for 4D lattice Yang–Mills at weak coupling (WF, WC, WM) | B: strong specialist-journal candidate, conditional on full write-up and human verification | Not ready |
| Paper 2: local Gaussian limit and the thermal boundary scale (UV, MC, EX) | B−/C+, conditional | Not ready; depends on Paper 1 |
| Paper 3: decay and low modes of covariant Laplacians in a gauge field (CG, CT) | C: publishable incremental contribution | Not ready |
| Note 4: a stress-tensor criterion for the gap (D, U) | C: short note | Could be drafted directly; overlap with earlier preprint must be stated |
| Everything else | D or E | — |

Nothing is rated A (major). None of these papers is about the mass gap, and
none should mention the Millennium problem in its title.

### Challenges to existing research ([MATHEMATICAL-AUDIT.md](MATHEMATICAL-AUDIT.md) §7)

- **One credible new error**: in a mass-gap paper published in *Fortschritte
  der Physik* (Faizal and Shabir, 2026), the key recursion has the wrong sign
  for the direction of scale it is stated for. I confirmed the computation. A
  second objection to the same paper had already been published by someone
  else and is not credited.
- **One challenge does not hold as stated**: the project says a claimed
  "uniform" inequality is false. The target theorem can be read that way in
  isolation, but the same paper says elsewhere that its constant depends on
  the coupling, and the project did not report those passages. The author had
  already retracted the paper and self-published the same obstruction.
- **One correct critique of a paper already withdrawn** eighteen months ago.

None of the three targets was regarded as established work.

### Progress toward the problem ([YANG-MILLS-PROGRESS.md](YANG-MILLS-PROGRESS.md))

None toward a proof. The shortest chain to a solution in the project's own
ledger is: an unvalidated external construction, two correct lemmas, and then
the whole problem in the form of one unproved inequality. The project's own
estimates all concern distances that vanish in the continuum limit.

### Methodology ([METHODOLOGY-REVIEW.md](METHODOLOGY-REVIEW.md))

- Strengths: honest status throughout; errors caught before proofs are written;
  sources pinned; failed routes recorded.
- Weaknesses: 76 internal audits and not one rejection; audits written in a
  median of six minutes; "independently reviewed" labels applied by the
  originator to text edited after review; no check of novelty, of usable
  constants, or of whether a hypothesis is as hard as the goal; steady drift
  toward whatever is provable.
- The same diagnosis was made of this framework on 8 December 2026 and
  corrective rules were adopted. The Yang–Mills charter dropped them.

## Answers to the six questions

**1. Has this project produced any genuinely new mathematics?**
Probably yes, in a limited area. The boundary-uniform plaquette bound with its
filling inequality, the local Gaussian limit with its sharp boundary scale, and
the annealed decay of the covariant Green function were not found in the
literature. "Probably" because the search had access limits and no specialist
was consulted.

**2. Has it produced anything that merits serious academic attention?**
Yes: the weak-coupling lattice results merit a specialist's reading. The rest
does not, as it stands.

**3. Could anything here reasonably become a published research paper?**
Yes, with substantial human work. One paper on interior regularity at weak
coupling is a realistic candidate for a good specialist journal. A second on
the Gaussian limit and a third on covariant Laplacians are plausible. A short
note on the stress-tensor criterion is possible.

**4. Has it exposed any credible errors in existing research?**
One: a sign error in the renormalisation recursion of a published 2026 paper
claiming the mass gap. Its other challenges concern papers already withdrawn,
and one of them reads its target more strongly than the paper as a whole
supports.

**5. Has it made meaningful progress toward the Yang–Mills mass gap?**
No. It has produced an accurate map of equivalent formulations and closed a few
side routes. The central difficulty is untouched.

**6. What should the principal investigator do next?**
In this order:

1. **Stop the open-ended run.** More hours in the present mode will produce
   more correct lemmas of the same kind.
2. **Consolidate Paper 1.** Have the system write WF, WC and WM as one
   self-contained manuscript with numbered statements, complete proofs,
   explicit dependence of constants, and the missing citations.
3. **Get a human specialist to read it** before anything else is done with it.
   A probabilist or mathematical physicist who works on lattice gauge theory is
   the right reader. This is the single most valuable next step.
4. **Fix attribution now**, in the repository: cite the earlier work for the
   stress-tensor argument and the repair lemma, carry the existing credits for
   the purity test and the stochastic obstruction into the ledger, and report
   the passages of the retracted external paper that limit its claim.
5. **State the limits in the project's own documents**: the external
   construction it relies on is unassessed; the estimates are asymptotic only;
   the reductions are reformulations.
6. **If autonomous research continues, change the framework first**: restore
   the rule that every pass must name the decisive question it could move; let
   reviewers reject; use a reviewer from a different model family or a human
   before calling anything a theorem; search the literature before proving.
7. **Do not present any of this as progress on the Millennium problem**, and do
   not submit or post anything without a human author who can vouch for every
   step.

## Limits of this review

- All reviewers were AI systems of one family (different from the family that
  wrote the research). No human mathematician took part.
- Two groups of results (ledger row SF and the warm-capacity analysis) were not
  examined. Of about 34 internal review files flagged as carrying new claims
  that no later review names, this review examined two.
- The proofs of the external construction were not compiled or checked by
  anyone here. The project compiled only its public statement files.
- The committee's October assessment of the external construction records that
  it used Anthropic's Fable for feedback on that document. The model family
  doing this review therefore had a small part in one source it cites.
- Older journals were largely inaccessible to the literature search.
- The review covers one checkpoint. Seven newer uncommitted files existed in
  the research worktree and are outside it.

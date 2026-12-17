# Consolidated results table

Reviewed checkpoint: `research/yang-mills` at `c9669cc763c3d613305dfeec9759d7e3b05e153e`.
IDs are defined in [CLAIM-INVENTORY.md](CLAIM-INVENTORY.md). Evidence for each
column is in [MATHEMATICAL-AUDIT.md](MATHEMATICAL-AUDIT.md),
[NOVELTY-REVIEW.md](NOVELTY-REVIEW.md) and
[PUBLICATION-CANDIDATES.md](PUBLICATION-CANDIDATES.md).

**Reading the columns.**
- *Correctness*: "Verified ×2" means every step was re-derived by two
  independent referees or by one referee and the lead; "×1" by one referee;
  "partial" names a main chain checked with parts accepted. None of these is a
  proof of correctness.
- *Novelty*: the brief's scale. "Potentially novel" means a bounded search
  found no prior statement.
- *Significance*: for the result's own field. Significance for the mass gap is
  nil for every row except where stated.
- *Publication potential*: A major; B strong specialist-journal candidate;
  C publishable incremental; D note needing development; E correct but
  insufficiently novel or significant; F unsuitable.
- *Confidence*: my confidence in the row as a whole.

## Unconditional lattice results (independent of any external construction)

| Result | Correctness | Novelty | Significance | Publication potential | Confidence | Remaining concerns |
| --- | --- | --- | --- | --- | --- | --- |
| **WF** filling inequality C·min{H, H^{3/4}}; flat ground states for simply connected G | No error found; verified ×2 plus lead | Potentially novel | Moderate: a new tool and a clean classification of lattice ground states | B, conditional (Paper 1) | Medium–high | Non-effective constants; one section of the repair lemma checked in outline; optimality of 3/4 unknown |
| **WC** lattice small-energy regularity | Correct; verified ×2 | Incremental extension | Moderate as a tool | B, conditional (Paper 1) | High | One slip in (8); Bałaban's papers not read for precedent |
| **WM** boundary-uniform plaquette moments C(n^{-2} + √(p/β)) | Correct given WF, WC; verified ×2 plus lead | Potentially novel | Moderate to high in rigorous lattice gauge theory | B, conditional (Paper 1) | Medium–high | C_G ≥ 10^8 at best; asymptotic only; necessity of n^{-2} written for SU(2) only |
| **DF** local repair of large plaquettes | No error found; verified ×2 in the main sections | Incremental extension | Low (supporting) | Part of Paper 1 | Medium–high | Single-cube SU(2) core is in Bhattacharjee et al., uncited |
| **MC** boundary-uniform Maxwell limit iff n ≫ β^{1/4} (with WE) | Correct given WM; verified ×1 | Potentially novel | Moderate | B−/C+, conditional (Paper 2) | Medium | Content begins near β = 10^301; converse lives in a review file and is an existence statement; rate extremely weak |
| **UV** Wilson-to-Maxwell total variation on tori | Correct; verified ×1 | Potentially novel (expected by experts) | Moderate | Part of Paper 2 | Medium–high | Asymptotic; constant not computed; quarter-power variants unverified |
| **EX, LR** overlap obstruction for finite-range trial densities | No error found; verified ×1 | Potentially novel | Low to moderate | D alone; better inside Paper 2 | Medium | Narrow excluded class; β of order 10^150 to 10^340 |
| **ST** thin-rectangle fourth moment | Correct; verified ×1 | Incremental extension | Low | E | Medium–high | Gaussian-domination lineage not cited |
| **HT** lattice Stefan–Boltzmann law in a microscopic window | No error found; verified ×1 | Incremental extension | Low | D | Medium | Needs β ≳ 10^5 to 10^18; counts unconstrained modes |
| **WD** coupling-response bound | Correct; verified ×1 | Immediate corollary | Low | E | Medium–high | The bound is never small |
| **CG** annealed decay of the covariant Green kernel, length O(√β) | Correct; verified ×2 plus lead | Potentially novel | Moderate in random operators | C (Paper 3) | High for correctness, medium for novelty | Certified constant numerically empty and dependent on the representation; Brydges–Fröhlich–Seiler and Bałaban not read in full |
| **CT** Lifshitz-type tail; no spectral gap | Correct; verified ×2 | Incremental extension; the β-uniform lower bound potentially novel | Moderate | C (Paper 3) | High / medium | Lower bound needs a stationary state |
| **BS** centre-star obstruction to a β-uniform Langevin gap, SU(n ≥ 5) | Correct; verified ×1 | Known result plus incremental extension | Low | E | High | Self-published by Eriksson about four days earlier; classical input from 1982; ledger lacks attribution |
| Counterexamples (scan-entropy, shield-poincare, purity-cube) | Correct or no error found; verified ×1 | Potentially novel (minor) | Low | E | Medium | Engineered examples |

## General results in axiomatic field theory (need no external construction)

| Result | Correctness | Novelty | Significance | Publication potential | Confidence | Remaining concerns |
| --- | --- | --- | --- | --- | --- | --- |
| **D** stress-channel hole (0,m) implies gap m/2 | Correct; verified ×1 plus lead; geometry re-derived by a second track | Potentially novel | Modest: a clean sharp statement, folklore in content | C (short note) | High for correctness, medium for novelty | An equivalence, not a reduction; Xu (13 Dec 2026) uncited; Łopuszański 1974 unread |
| **U** shear channel, d ≤ m₂ ≤ 2d | Correct; verified ×1 | Incremental extension | Modest | With D | Medium–high | Same as D |
| **TF-s** massless projection forces polynomial spin-two weight | No error found; partial | Potentially novel | Low to modest | D | Medium–low | Not fully verified; thin literature search |
| **B** compact-sphere Ward bootstrap | No error found; verified ×1 | Potentially novel (routine) | Low | D/E | Medium | Hypothesis close to the conclusion |
| **C**, **MH** | Correct; verified ×1 | Immediate corollaries | Low | E | High | — |
| **N** finite stress data cannot detect a gap | Correct; verified ×1 | Immediate corollary | Low | E | High | Refutes an inference nobody proposes |

## Finite-volume and thermal criteria (hypotheses open)

| Result | Correctness | Novelty | Significance | Publication potential | Confidence | Remaining concerns |
| --- | --- | --- | --- | --- | --- | --- |
| **P** one-box purity ≥ .943 implies a gap | Lattice bootstrap correct (verified ×1, tested on exact models); continuum step no error found | Incremental extension | Low to modest | E | Medium–high | Same ratio in two earlier 4D manuscripts and one 3D, and the method in five; threshold asymptotic in n; continuum step needs the external construction |
| **LP** log-period trace criterion | Lattice inequality correct; gap conclusion no error found | Potentially novel | Modest | D | Medium | Hypothesis is a uniform free-energy bound; continuum step class C |
| **TF-t** three-trace fidelity | Correct | Known identity; routine bound | Low | E | High | For a thermally dominant non-degenerate vacuum the hypothesis contains a uniform transfer gap |
| **EV** variational certificate | Correct; verified ×1, a regularity assumption accepted | Immediate corollary | Low | E | High | The project's own EX, LR exclude local trials |
| **NE** local pressure criterion | No error found | Incremental extension | Low | E | Medium | No lattice-to-continuum bridge |
| **FS, MI, K, CQ** | Correct or no error found | Known or routine | Low | E | Medium | MI, K at least as hard as the gap |

## Reductions conditional on the unassessed external construction

| Result | Correctness | Novelty | Significance | Publication potential | Confidence | Remaining concerns |
| --- | --- | --- | --- | --- | --- | --- |
| **RB** low band lives on one retained grid | No error found; verified ×1 | Potentially novel | Modest: the one structural statement | D (needs axiomatising) | Medium–low | All inputs from an unvalidated construction; one project-specific input at highest risk |
| **SG, RF** one-grid contraction or multiplicity implies a gap | No error found; inputs taken as given | Incremental extension | Low | E | Medium–high | The gap restated for the retained law; SG's hypothesis is stronger and cannot be certified from finitely many lags; skeleton in two earlier manuscripts |
| **CS** conditional information decays through a shell | No error found; verified ×1 | Incremental extension | Low | E | Medium | Depth threshold β̂ ≳ 10^79000; carries no infrared information |
| **PA, SL, MS** | No error found (PA and MS partial) | Incremental extensions | Low | E | Medium | Supporting only |
| **CL** information per length implies a gap | No error found | Potentially novel (routine) | Low | E | Medium | Hypothesis plausibly harder than the gap |
| **LD, LO, SW, FB** functional inequalities imply a gap | No error found | Incremental extensions | Low | E | Medium | Hypotheses strictly stronger than the gap |
| **ED** o(volume) log-Sobolev defect tightens | No error found; verified ×1 | Potentially novel (routine) | Low to modest | D as a general lemma | Medium | Must be separated from the construction |
| **SB** slow stochastic modes invisible after blocking | No error found; verified ×1 | Potentially novel (routine) | Low | E | Medium | Subspace is trivial until log D > 8·10⁵ |
| **S, M, R** window criterion | Correct given imports | Immediate corollaries | Low | E | High | Standard moment theory |
| **SF**, warm capacity | Not examined | — | — | — | — | — |

## Challenges to external work

| Result | Correctness | Novelty | Significance | Publication potential | Confidence | Remaining concerns |
| --- | --- | --- | --- | --- | --- | --- |
| Eriksson: "β-uniform log-Sobolev bound is false" | Mathematics sound; the challenge does not hold against the paper read as a whole | Already self-published by the target's author | None | F as a refutation | High | The project's audit reads Theorem 1.1 literally and does not report the paper's contrary passages |
| Eriksson: gaps in the proof | Three verified | Paper already retracted | Low | E | Medium–high | — |
| Jacobsen (arXiv:2506.00284v1) | Allegations checked are correct | Paper withdrawn in June 2025 | Low | E | High | — |
| Faizal–Shabir (10.55), sign and scale direction | Credible error in a published paper | Not in the one earlier public critique | Low | D/E as a comment | Medium–high | Only §10 read; the square-sum point was already public (Liu, 1 Nov 2026) |

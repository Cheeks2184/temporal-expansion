# Novelty review

Reviewed checkpoint: `research/yang-mills` at `c9669cc763c3d613305dfeec9759d7e3b05e153e`.
The search record is in [LITERATURE.md](LITERATURE.md) (243 logged search rows, with
verified bibliographies and access limits). The full side-by-side comparisons
are in `literature/L1` to `L5`. This file gives the verdicts.

## 1. Verdict in brief

- **Nothing here is established as new.** Every "potentially novel" label below
  means that a bounded search on one day found no prior statement. Several
  older journals could be read only as abstracts.
- **The best candidates for genuine novelty are the unconditional lattice
  estimates:** the boundary-uniform plaquette moment bound WM with its filling
  inequality WF, the local Maxwell limit MC and UV, and the annealed Green
  kernel decay CG. Each is new as a theorem and unsurprising as physics.
- **Four clusters have close prior art from the weeks before the project.**
  Two are not cited at all: the stress-tensor criterion (Xu, 13 December 2026)
  and the plaquette repair lemma (Bhattacharjee et al., 30 October 2026). One
  is credited in the detailed files but not in the ledger: the centre-star
  obstruction (Eriksson, 13 December 2026, and Bachas–Dashen 1982). One is
  credited in part: the one-box purity criterion (OpenAI, Grover,
  Bhattacharjee et al., Maloney, September to November 2026).
- **The conditional reductions are mostly standard machinery** applied to the
  external construction.

A recurring feature of the 2026 literature matters for every novelty claim. The
nearest prior art is often a non-refereed, AI-assisted manuscript posted within
the preceding three months, sometimes written by the same model family as the
project. Independent rediscovery by the same model, given similar prompts, is a
plausible explanation for the overlaps; I cannot distinguish it from reuse.

## 2. Classification

Labels are those required by the brief. "Confidence" is confidence in the
novelty class.

### Unconditional lattice results

| ID | Closest verified prior work | What remains new | Class | Confidence |
| --- | --- | --- | --- | --- |
| DF | Bhattacharjee–Bhattacharya–Lockwood (30 Oct 2026), Lemma 132: SU(2), one cube, small boundary plaquettes extend inside. Not cited by the project | General simply connected G, arbitrary unions of boxes, support bookkeeping | Incremental extension | Medium |
| WF (1), H^{3/4} filling | The same lemma in the linear, small-energy regime; continuum Luckhaus-type lemma (Caniato–Parise, arXiv:2410.15540); Petrache–Rivière for weak connections | The nonlinear bound with exponent 3/4 for unrestricted rough boundary links, and the decay it gives | Potentially novel result | Medium |
| WF, flat ground states | Lattice lore: "no locally stable solutions" for the Wilson action (García Pérez et al. 1994); instantons "fall through the lattice" (Creutz 2011, abstract only). No theorem found | The theorem that every field on Z⁴ that no finite modification improves is flat, for simply connected G. Local minima in the usual sense need not be flat | Potentially novel result | Medium |
| WF-q | Flux and twist sectors ('t Hooft 1981; Borgs 1984, abstracts) | The Z⁴ ground-state formulation | Immediate corollary of known mathematics (folklore; no written source found) | Low–medium |
| WC | Uhlenbeck 1982; Tao–Tian; Bałaban (abstracts only) | A lattice, gauge-free, almost-minimiser form of small-energy regularity | Incremental extension | Medium |
| WM | Preprints 202611.1282 v2, Thm 34 (periodic) and Thm 35 (arbitrary exterior, box average); Faria da Veiga–O'Carroll, Thm 4; Chatterjee 2016, Thm 8.1 | One prescribed plaquette, all moments, the sharp scales n^{-2} + √(p/β), arbitrary boundary data | Potentially novel result | Medium–high |
| WE, MC | Misumi arXiv:2612.00849, Lemma 9; Rajasekaran–Yakir–Zhou arXiv:2603.24555, Prop. 4; Chatterjee arXiv:2401.10507 | A total-variation limit to massless lattice Maxwell theory, uniform in the boundary, with the exact threshold n ≫ β^{1/4} | Potentially novel result | Medium |
| UV | The same sources; the face-moment input matches Thm 34 above | Total-variation Maxwell comparison on a torus with a rate | Potentially novel result (expected by experts) | Medium |
| ST | Infrared bounds (Fröhlich–Simon–Spencer; Borgs–Seiler, abstracts); Chatterjee 2020, Lemma 12.3 | The order of the fourth moment on a periodic time circle | Incremental extension | Medium |
| HT | Lattice perturbation theory at finite temperature (Karsch 2001); Chatterjee 2016 and Brennecke 2025 for the bulk term | Rigorous asymptotics in a microscopic window | Incremental extension | Medium |
| WD | Not searched | — | Immediate corollary (given ST); class from the mathematical track | Medium |
| CG | Scalar analogue: Kosygina–Mountford–Zerner 2011, Thm 1; Mountford–Mourrat 2013; David–Gloria–Mayboroda 2023, Thm 3. Gauge side: Kassel–Lévy Prop. 2.16 (Kato inequality); Simon–Yaffe 1982 (rate e^{−Cβ} per link); Garban–Sepúlveda 2021 | The theorem: nonabelian and Wilson-action abelian case, Gibbsian links, uniform in β, volume, boundary and Gibbs state, all moments | Potentially novel result | Medium |
| CG, that √β is the true order | Csikor–Fodor–Heitger 1998; Capitani's review (lattice tadpole constant 0.15493) | The proof file gives an upper bound on the length only. A matching lower bound is claimed in an unaudited review file; if correct it would be potentially novel | Known result (in physics, non-rigorous) | High for the physics precedent; low for the rigorous claim |
| CT, upper tail and coarse lower bound | Nakamura 2000 (two papers); Ueki 2016 | d = 4 lattice, matrix-valued links, conditional small-ball input | Incremental extension | Medium–high |
| CT, sharp β-uniform lower bound | None found | Cost log(1/(βs)) per link as β → ∞ | Potentially novel result | Medium |
| CT, almost-sure box law | Biskup–König 2001 (scalar, abstract) | Nothing beyond the tails | Immediate corollary (given the tails) | Medium–high |
| BS, the centre well | Bachas–Dashen 1982 as quoted in Greensite–Olejník 2002; exact depth in Eriksson, AIRR, 1 and 12 Dec 2026 | Nothing | Known result | High |
| BS, the gap bound and no β-uniform log-Sobolev constant | Eriksson, AIRR, 13 Dec 2026, Thm 1.3 (sides in 4Z, 8Z); Piazza–Shen arXiv:2610.35286 §7 | Divisibility removed; the arithmetic for n ≥ 10 | Incremental extension | High |
| BS, tilt bound | Chessboard estimates; Faria da Veiga–O'Carroll Thm 4 (even sides) | Parity-free form for arbitrary plaquette sets | Incremental extension | Medium |
| EX, LR | Greensite–Olejník arXiv:0707.2860, eq. (6); Cao–Sheffield arXiv:2406.19321 §8; the Rozanov criterion | An exponential-in-volume affinity bound against all range-R Markov fields | Potentially novel result | Medium |

### Axiomatic results

| ID | Closest verified prior work | What remains new | Class | Confidence |
| --- | --- | --- | --- | --- |
| D | Ezawa–Swieca 1967; Borchers 2002, Thm 4.1; Xu arXiv:2612.20720 §6; Karateev 2020, eq. (6.11); Dybalski 2010, Thm 6.3 | The vacuum-channel-only hypothesis, the Jost–Lehmann–Dyson crossing step to arbitrary low-energy bras, the sharp constant 1/2, no particle assumption | Potentially novel result | Medium |
| U | Xu 2026 §6, App. D.1, E.1; Karateev and Karateev–Kuhn–Penedones (spin-two form-factor normalisation) | D's completion step applied to the curl of the momentum density; the two-sided bound | Incremental extension | Medium |
| MH | Borchers 2002 (additivity of the spectrum, citing Wightman 1964); Bachmann–Dybalski–Naaijkens Prop. 5.3 | Only the handling of unbounded fields | Immediate corollary of known mathematics | High |
| C | Cappelli–Friedan–Latorre 1991 (abstract only); Karateev 2020 | The specific monotone quantity | Immediate corollary of known mathematics | Medium–high |
| TF-s | Borchers 2002, Cor. 4.2; Xu App. D.3 (a different mechanism) | The quantitative transfer and power lower bound | Potentially novel result | Low–medium |
| N | Tchakaloff-type theorems (via Lasserre); Mihajlovic arXiv:2611.11534 §58 | Both witnesses being local theories with canonical stress | Immediate corollary of known mathematics | High |
| B | Finite-size criteria of Simon–Lieb type (secondary); Xu §6 and App. E.2 (a quadratic stress-Ward iteration) | The Euclidean sphere-flux form with explicit constant | Potentially novel result (conditional, routine) | Medium |
| R, S, M | Lasserre Prop. 3.2 (localising matrices); Cho et al. 2025; Mihajlovic Thm 51.2 | Packaging for the Wilson-limit words | Immediate corollary of known mathematics | High |

### Criteria and conditional reductions

| ID | Closest verified prior work | What remains new | Class | Confidence |
| --- | --- | --- | --- | --- |
| P | OpenAI O(4) preprint (23 Sep 2026), Prop. 2.2; OpenAI Haldane-gap preprint (24 Sep), Prop. 4.3; Grover §III; Bhattacharjee et al. v2, Thm 15; Maloney, Thm 4 (28 Nov); Sussman–Alpöge (3D) | A larger admissible defect, −log P < 0.0594 (2.8 times Maloney's, 243 times Bhattacharjee's), by steps n → n+1 in Rényi order; asymptotic in n | Incremental extension | Medium–high |
| EV | Eckart-type bound; Hangleiter et al., Lemma 2 | Nothing | Immediate corollary of known mathematics | High |
| LP | Borgs–Imbrie, Thm A; Kuwahara–Alhambra–Anshu, eq. (26); Bhattacharjee Thm F. Forward direction only | A converse with a diverging trace at time c log L; the packing proof | Potentially novel result | Medium |
| TF-t, the identity | Zanardi et al. 2007, eq. (6) | — | Known result | High |
| TF-t, the bound | Bhattacharjee Lemmas 14–15 | A convexity defect in place of Z − 1; elementary | Potentially novel result (routine) | Medium |
| NE | Buchholz–Wichmann 1986 §4; Buchholz–Junglas 1989, Prop. 2.4 | A proof with a rate, and the direction "small local pressure implies gap" | Incremental extension | Medium |
| CL | Wolf et al., eq. (5); textbook clustering implies gap | The per-unit-length information bound | Potentially novel result (routine) | Low–medium |
| SG | OpenAI O(4) §8, Prop. 9.1, Thm 9.2; Jarvis, ChatGPT and J. G. George (Zenodo, 7–8 Oct 2026), Lemma 6.3: gap ≥ min(coarse rate, unresolved rate), with the same counterexample | A concrete instance with a derived unresolved-sector rate | Incremental extension | Low–medium |
| RB | Lang–Liegener–Thiemann; OpenAI O(4) §8 | Exact band equality below an explicit g_k | Potentially novel result | Low–medium |
| CS | Hammersley–Clifford; Bertini–Cirillo–Olivieri; Dimock's exposition of Bałaban | The conditional-information form for a blocked gauge law | Incremental extension | Medium–low |
| PA | van Enter–Fernández–Sokal Prop. 2.62; Chazottes–Redig Thm 3.1 | No quasilocality or translation invariance needed; a moment for every cut | Incremental extension | Medium |
| SL | Fröhlich–Imbrie 1984 (duplicate system with sparse singular regions) | A forced signed sum as input | Incremental extension | Medium |
| ED | Wang arXiv:1305.4460 (abstract); Rothaus; Miclo | The o(volume) threshold with the same constant | Potentially novel result (routine) | Medium–low |
| LD, SW | Shen–Zhu–Zhu, Cor. 1.6 and 4.11 (Poincaré plus finite propagation gives exponential decay at strong coupling); Kastoryano–Eisert; Caputo–Parisi; Blanca–Rafid | Rare unbounded-range factors; the physical-gap step rests on the external construction | Incremental extension | Medium |
| SB | Maximal-correlation tensorisation (Witsenhausen 1975, via secondary sources) | The application to the external blocking channel | Potentially novel result (routine) | Medium |
| CQ | Not searched; 't Hooft flux sectors and one-form gauging are the mathematical track's recollection | The bookkeeping for this construction | Known result (physics), re-derived; class from the mathematical track | Medium |
| scan-entropy and shield-poincare counterexamples | Blanca–Rafid arXiv:2609.05750 for scan-entropy (positive direction only); none found for shield-poincare | The examples | Potentially novel result (minor) | Low |

## 3. The four attribution problems

These are the places where a reader of the project's ledger would be misled
about originality.

1. **D and U versus Xu.** K. Xu's arXiv:2612.20720, a conditional paper on
   N = 1 supersymmetric Yang–Mills theory, was posted on 13 December 2026,
   three days before the project's first commit of `stress.md`. The
   paper states that its text "was written entirely by GPT" and acknowledges
   GPT-6.3. It contains the
   curl of the stress tensor as a local generator of translations, the remark
   that null-orbit amplitudes drop out, the same Lorentz-averaging treatment of
   the null orbit as `stress-power.md`, and the conclusion of a gap in the
   whole vacuum sector. Its hypothesis is stronger than D's (a hole in all
   low-energy matrix elements), so it needs no analytic completion and has no
   factor two. What remains D's own is the vacuum-channel hypothesis, the
   completion step and the sharp constant. The project does not cite Xu. Any
   write-up must.
2. **P versus the 2026 purity-bootstrap literature.** The idea of deducing a
   gap from the purity of a finite-volume Gibbs state comes from OpenAI's
   Haldane-gap proof (September 2026). The same one-box ratio on the same
   box was public for gauge tori in three manuscripts before the project, two
   of them four-dimensional (Bhattacharjee et al., Maloney) and one
   three-dimensional (Sussman–Alpöge). `purity.md` cites Grover, Ospina and
   Bhattacharjee et al. and claims no priority; it omits the two OpenAI
   preprints, Maloney and Sussman–Alpöge. One of my tracks rated the credit
   partly adequate and another adequate with two omissions. Only the threshold
   is new.
3. **BS versus Eriksson and Bachas–Dashen.** The local minimum is from 1982.
   The exponentially small Langevin gap, with the same exponents, was
   self-published by Eriksson on 13 December 2026 (not peer reviewed, on a
   venue he administers). The prefactor and one probability estimate are the
   project's own. The project's detailed files say "I use its
   star and cube ideas"; the ledger and `STATUS.md` carry no attribution.
4. **DF versus Bhattacharjee et al.** The single-cube SU(2) core of the repair
   lemma was public six weeks earlier and is not cited, although other project
   reviews cite neighbouring propositions of the same manuscript.

Smaller omissions: the Maxwell files omit Misumi's Lemma 9 and
Rajasekaran–Yakir–Zhou; the strip-moment files omit the infrared-bound
literature; SG omits Jarvis, ChatGPT and George; the Faizal–Shabir square-sum
objection omits Liu's comment. A fifth overlap sits in a review file, not a
ledger row: the block-variance condition in `reviews/lattice-frontier.md` §3,
headed "independent derivation", has the same Dirichlet form, cubes and
normalisation as Definition 62 and Theorem 66 of Hexagon 2610.00341v7, which
the project calls "close prior art".

## 4. How a specialist would probably judge these

These are my paraphrases of the literature tracks' assessments. No specialist
was consulted.

- **WF, WC, WM, MC, UV.** The scaling is what the weak-coupling Gaussian
  picture predicts. Proving it uniformly in the boundary, pointwise and in
  total variation, appears not to have been done. If the proofs hold up when
  written out, this is a real contribution to the rigorous study of lattice
  gauge theory, in the line of Chatterjee's work on the free energy.
- **CG, CT.** New as theorems, unsurprising as physics (the √β length is the
  one-loop tadpole mass), fairly routine in technique. The β-uniform lower
  tail bound is the one non-routine idea.
- **D, U.** New as a stated theorem, routine in method, folklore in physical
  content. A lemma or a short note, and it must cite Xu.
- **EX, LR.** The mechanism is textbook. The quantitative statement is new,
  for a narrow class of trial states.
- **Everything else.** Known, or the expected application of standard tools.


## 5. Limits of this review

- Each verdict rests on about 30 to 60 logged search rows by one track on one
  day. WD and CQ were not searched at all.
- Project Euclid, Springer and Elsevier were largely inaccessible; Bałaban's
  papers, where a precedent for DF, WC or CG is most likely, were seen as
  abstracts only.
- Łopuszański (Commun. Math. Phys. 38 (1974) 317), the closest-titled paper to
  D, was not opened. A search-engine excerpt of its first page, seen by the
  lead, indicates that it assumes a mass gap and asks which tensor fields can
  serve as an energy-momentum tensor, which is the converse direction to D. The
  full text still needs to be read before any submission.
- The non-refereed 2026 manuscripts were read for their statements, not
  audited, and unindexed repositories were not searched.
- No specialist was consulted. Folklore that lives in seminars and referee
  reports is invisible to a search.

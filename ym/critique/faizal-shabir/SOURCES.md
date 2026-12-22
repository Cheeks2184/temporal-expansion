# Sources, scope and attribution

**Search date: 22 December 2026.** The target is the main article in [Faizal and Shabir, arXiv:2606.19362v1](https://arxiv.org/abs/2606.19362v1), submitted on 9 June 2026. Its PDF contains four companion Parts that reuse equation numbers. The article's printed pages are two less than the PDF page numbers in §10. All checks below are about that version.

## Source map

| Main article | PDF page and location | What was checked |
| --- | --- | --- |
| Theorems 9.3 and 9.4 | [102–105](https://arxiv.org/pdf/2606.19362v1#page=102), (9.28), (9.32), (9.34)–(9.35) and §9.2 | The factor in (9.32) is the spacing. Subtraction on [p. 104](https://arxiv.org/pdf/2606.19362v1#page=104) leaves a terminal difference. See RAKL #172 below. We do not decide the validity of these theorems. |
| Hypothesis 1 | [110–111](https://arxiv.org/pdf/2606.19362v1#page=110), (10.3)–(10.4) and following discussion through (10.7) | Additive bound, asserted exponential decay and bounded inverse-square error. The reference **momentum** decreases with the step index. |
| Theorem 10.4 | [116–119](https://arxiv.org/pdf/2606.19362v1#page=116), (10.34)–(10.42) | Cubic coefficient, mixed error, normalization of the squared field strength, coarsening of lattice spacing and whole-product decrement. |
| Lemma 10.5 | [119–120](https://arxiv.org/pdf/2606.19362v1#page=119), (10.44)–(10.47) | Quadratic and cubic entry orders, with the activity and coupling taken at a common index. |
| §10.2 | [122](https://arxiv.org/pdf/2606.19362v1#page=122), (10.55)–(10.57) | Decrement, explicit square-sum claim, the interval $[\mu_{k+1},\mu_k)$, differential sign and same-scale matching. |
| Identification argument | [123](https://arxiv.org/pdf/2606.19362v1#page=123), (10.58)–(10.59) and next two paragraphs | Polymer norm, comparison by sums of squares, additive activity difference, passage to equal Schwinger functions. |
| Theorem 10.7 | [125–127](https://arxiv.org/pdf/2606.19362v1#page=125), (10.63)–(10.76) | (10.62) belongs to the proof of Lemma 10.6. Ascending grid and half-open cells, time reparametrization, multiplicative activity law, factor $1/4$ in (10.68), claimed summable errors and finite difference. |
| Theorem 10.8 | [128–129](https://arxiv.org/pdf/2606.19362v1#page=128), (10.77)–(10.81) | Separate argument, refining mesh, direction of the displayed power, vacuum annihilation and finite telescope. |

The proof of Theorem 10.7 itself mentions low external momenta and blocking on printed p. 124 (source lines 4299 and 4306). We distinguish the finite difference interpretation around (10.75) from a derivative of the staircase. A decrement using a primed constant in §10.2 alone cannot fix the unprimed asymptotic coefficient. Compare the spacing after (10.38) with the refining spacing in Theorem 10.8. Part 4's exponential claims (lines 20418 and 21085) conflict with (10.63) **if** applied with the same variables and index. We do not infer exponential decay from an upper bound containing an additive constant.

The [arXiv source](https://arxiv.org/src/2606.19362v1) confirms the typography, especially the summation sign in the sentence that calls the expression a product. In `main.tex` see lines 4214–4244 for the first comparison and 4267–4388 for the later claims. To reproduce these checks with curl, tar and Poppler run

```sh
curl -fLsS https://arxiv.org/src/2606.19362v1 -o fs-source.tar.gz
tar -xOf fs-source.tar.gz main.tex | nl -ba | sed -n '4214,4244p;4267,4388p'
curl -fLsS https://arxiv.org/pdf/2606.19362v1 -o fs.pdf
pdftoppm -f 122 -l 123 -r 160 -png fs.pdf fs
pdftoppm -f 125 -l 129 -r 160 -png fs.pdf fs
```

## Public discussions before this Comment

The first review of this project missed relevant repository material. We followed the external audit's leads, searched by identifier, theorem and equation, checked issue and pull request bodies through GitHub and read source files and commit metadata. A public working note can establish prior discussion even without peer review. GitHub creation times are server records for the entries, whose bodies may later change. Git dates are supplied by contributors and cannot establish an independent date of dissemination. Dates below are in 2026. The order describes records found in this search, without assigning global priority.

| Date and evidence | Public source | Content relevant to this note |
| --- | --- | --- |
| 5 August, Git | chboishabba, [DASHI Agda commit 8f650fd](https://github.com/chboishabba/dashi_agda/commit/8f650fd63041fd4d7eb4e25fb291412076d1f9df) | Explicit finite example in which the mixed error defeats the cubic and a conditional cone argument. Our analytic map has a curve of fixed points. |
| 11 August, GitHub | SzeChunYiu, RAKL_math [#166](https://github.com/SzeChunYiu/RAKL_math/issues/166), [#168](https://github.com/SzeChunYiu/RAKL_math/pull/168), [#172](https://github.com/SzeChunYiu/RAKL_math/pull/172), [#177](https://github.com/SzeChunYiu/RAKL_math/issues/177), [#178](https://github.com/SzeChunYiu/RAKL_math/pull/178) | Both momentum grids including Theorem 10.7, possible reindexing, harmonic majorant, finite telescope and the omitted terminal difference in §9. |
| 11 August, GitHub | RAKL_math [#189](https://github.com/SzeChunYiu/RAKL_math/issues/189), [#193](https://github.com/SzeChunYiu/RAKL_math/pull/193) | Additive generation versus multiplicative control and cubic feedback from quadratic activity. |
| 17–20 August, GitHub | stevemoraco, qs [#792](https://github.com/stevemoraco/qs/pull/792), [#834](https://github.com/stevemoraco/qs/pull/834), [#864](https://github.com/stevemoraco/qs/pull/864), [#868](https://github.com/stevemoraco/qs/pull/868), [#912](https://github.com/stevemoraco/qs/pull/912), [#936](https://github.com/stevemoraco/qs/pull/936), [#939](https://github.com/stevemoraco/qs/pull/939) | Reports of finite Lean checks on fixed-time accumulation, signed matching, a quadratic response graph and cone, fixed-scale contraction, cubic comparison and scheme invariance. The #792 receipt indicates a cached response. T2 gives explicit contraction semigroups in operator norm. |
| September | [Figurelli](https://doi.org/10.5281/zenodo.22759416) | Physical normalization of gap transport. |
| 1 November, Zenodo creation | [Liu](https://zenodo.org/records/23850671) | The deposit lists 1 October as its publication date. Detailed criticism of the harmonic estimate and the inference to equality, among other topics. |
| 17 and 21 November, Git | ernestyalumni, mathphysics [YM-W04](https://github.com/ernestyalumni/mathphysics/blob/287161933a4c03b6d39265ce3250ab550d306ca6/docs/plans/yang-mills-mass-gap/notes/YM-W04-faizal-shabir.md), [YM-O03](https://github.com/ernestyalumni/mathphysics/blob/e8485113d3c959a0fb1b20e47297585b6f3d4f04/docs/plans/yang-mills-mass-gap/notes/YM-O03-codex-review-2026-11-21.md) | Explicit one-loop coarse direction and independent check of its sign. |
| 23 November, heading, 24 November, Git | FujoJTOP, [RGENTRY §§5.5–5.6](https://github.com/FujoJTOP/yang-mills-mass-gap/blob/484e1b8b5b5d37ba0f89474091d4c169fe9fafbe/research/unconditional/CHATGPT-METHOD-RGENTRY.md) | Grid switch, logarithmic accumulation and potentially summable differences. The linearized rate requires hypotheses. The logarithmic coefficient depends on the quintic term. |

The repository records include AI-assisted work. We did not independently execute those Agda or Lean artifacts. The proof tree in this supplement is separate. The record below distinguishes contemporary publications and the December development from these discussions.

## Published and deposited work

- [Dylan Z. Liu's comment](https://doi.org/10.5281/zenodo.23850671), especially §5, p. 4, **already identifies** the harmonic divergence from (10.63), its use after (10.59), the inverse-index bound with additive forcing, the loss of the additive activity term, and the unsupported summation in (10.72)–(10.73). See also §3 for common entry and §6 for (10.81). We checked the [PDF itself](https://zenodo.org/api/records/23850671/files/comment.pdf/content) and the [record](https://zenodo.org/records/23850671). The metadata lists 1 October 2026 as the publication date and 1 November as the record creation date. We cite the year. Liu also treats lattice-spacing conditions, the proposed crossover, an abelian comparison and the distinction between dimensionless and physical gaps. We do not attribute the scale reversal, a specific logarithmic coefficient or the quarter normalization to Liu. In §5 the upper inequality by itself allows zero discrepancy even with positive forcing. A limit equal to a strictly positive forcing-to-damping ratio would require further information. The Comment proves the rate for an equality recurrence bounding the differences. Liu cites a companion manuscript as [16]. Searches by title, author and DOI did not locate a publicly accessible copy, so we make no claim about its contents.
- [Rogério Figurelli](https://doi.org/10.5281/zenodo.22759416), §V, discusses physical time and preservation of a gap across the limiting procedure. The present tests address the particular numerical comparisons in §10.
- [Shabir, Gunara and Faizal, arXiv:2612.30552v1](https://arxiv.org/abs/2612.30552v1), submitted 18 December 2026, is a **separate** work. See [printed p. 64](https://arxiv.org/pdf/2612.30552v1#page=65) for its treatment of the earlier programme and [Appendix I](https://arxiv.org/pdf/2612.30552v1#page=219) for the setting. [Definition I.14](https://arxiv.org/pdf/2612.30552v1#page=233) gives the controlled recursion. [Theorem I.17](https://arxiv.org/pdf/2612.30552v1#page=234) gives logarithmic growth of the square sum with a more precise step expansion. [Hypotheses I.25–I.26](https://arxiv.org/pdf/2612.30552v1#page=240) distinguish the positive coarsening step from the negative ultraviolet scalar step and include the log block factor. [Lemma I.29](https://arxiv.org/pdf/2612.30552v1#page=244) compares backward trajectories for common terminal coupling. Formula (I.161) already uses the inverse-square identity in our discussion of Hypothesis 1. [Corollary I.34](https://arxiv.org/pdf/2612.30552v1#page=249) separates coordinate information from a uniform heat estimate with independently assigned Hamiltonians. We do not treat this work as an erratum, prove its hypotheses or evaluate its main theorem.
- [Higham, §2, equation (2.1)](https://webhomes.maths.ed.ac.uk/~dhigham/Publications/P5.pdf#page=2) describes Hermite interpolation with prescribed derivatives at shared endpoints for differential equation residuals. The [published article](https://doi.org/10.1137/0726065) is a methodological precedent. S4 uses a fixed logarithmic step and an error measured in powers of the small coupling.
- For context we checked [Jiang, Li, Milzarek and Qiu, Lemma 2.4](https://arxiv.org/pdf/2406.05637v2#page=8) on Chung-type estimates, [Resman, Appendix, Proposition 3](https://arxiv.org/abs/1207.2954v3) on analytic iterates ([journal article](https://doi.org/10.3934/dcds.2013.33.3767)), and [Bauerschmidt, Brydges and Slade, (1.6) and Lemma 2.3](https://arxiv.org/abs/1211.2477v3) on initial-data sensitivity. They are comparisons. The Lean project does not import a Yang–Mills or renormalization-group theorem.

## Classical and constructive precedents

The following studies give hypotheses, sources read, citation chains and specific access gaps. They are historical comparisons, separate from the proof inventory.

- [Iteration and comparison](literature/asymptotics.md) covers Pólya–Szegő, de Bruijn, Stević, Chung, Polyak and the deterministic summation argument. In particular the Euler logarithm is classical.
- [Scaling, embedding and evolution](literature/embedding.md) covers Gupta, step scaling, Szekeres, Takens, Higham, Ueda, Hakim and Lax–Richtmyer. Fitting one sequence is weaker than embedding a map. For the related [Chernoff product formula](https://doi.org/10.1016/0022-1236%2868%2990020-7) we verified bibliographic metadata and a [later formulation, Theorem 1](https://www.mathnet.ru/PresentFiles/47828/remizov_article31_ver_11.pdf#page=3), without relying on an original full-text reading. There a strongly continuous approximating family starting at the identity has an exponential norm bound and a derivative on a core for the given generator. The conclusion concerns strong convergence of products. T2 compares two powers in norm without identifying their generators.
- [Signed tails](literature/trench.md) compares Trench and later asymptotic integration with Migda's remainder estimates and absolute summability of matrices.
- [Constructive field theory](literature/constructive.md) compares the single-path quadrature, common-mass and changing-cutoff problems with the two independent starts of R5. It covers Gawędzki–Kupiainen, Feldman–Magnen–Rivasseau–Sénéor, Hara–Tasaki, BBS and later work.
- [December article and archive](literature/december.md) identifies the actual [v1.0.0 release asset](https://github.com/aslone186/yang-mills-mass-gap-lean/releases/tag/v1.0.0), its hashes and the Lean 4.36.0 declarations. We examined the sources without replaying them. Theorem I.17 has a proof in `YM.Marginal.quantitative_decay`. H.31–32 charge errors in physical units. I.29 bounds a common-terminal response. I.31 compares **shifted** trajectories with separate physical data. The stronger countermodel in `YM.UVShift.running_countermodel` concerns decay along horizons. None is used as a proof dependency.

**Revision checks.** The [arXiv submission history](https://arxiv.org/abs/2606.19362) listed only v1. The [journal record](https://doi.org/10.1002/prop.70097) is *Fortschritte der Physik* **74** (4), e70097. [Crossref](https://api.crossref.org/works/10.1002/prop.70097) dates online publication to 20 April 2026. The [Crossref updates query](https://api.crossref.org/works?filter=updates%3A10.1002%2Fprop.70097) returned zero records. We did not establish identity of the journal and arXiv texts. An [INSPIRE citing-records search](https://inspirehep.net/api/literature?q=refersto%3Arecid%3A3165984) led to the December paper. We searched arXiv and the open web by identifier, title, authors, the numbered equations, summability, scale direction, comment, erratum and reply. No directly identified correction or reply resolving both passages in the June version was located. Indexing and access are incomplete. This observation is time-limited.

**Contribution.** RAKL #166 predates this treatment of the sign, both grids and harmonic order. Liu explicitly identifies the square-series contradiction. DASHI and qs also predate this treatment of mixed feedback and finite-time accumulation. This comment supplies explicit hypotheses, quantitative tests, counterexamples, conditional repairs and kernel-checked proofs. H1 uses elementary harmonic comparison for the logarithmic coefficient. H2 computes the cost of the iterated two-trajectory bound under the leading equivalents alone. That cost is for a majorant, without an equality assumption on the physical activity differences. In particular, R5 is a comparison of entire absolute-difference sums for possibly different recursions with different starting values. It does not require a common terminal condition. The literature check cannot establish that any individual lemma is new.

## Research provenance

The later independent Claude Fable 5.2 audit of `8286be6` is preserved at `28032ae4187d3cdafee0fe3fd9e368ce8759b329:ym/external-review/fs-comment/`. It supplied the repository leads and an independent proof-term walk, adapted here to reject unexpected axioms. See the [revision disposition](../../reviews/fs-revision-report.md). The following paragraph refers to an earlier, separate review.

The [earlier project note](../../reviews/lattice-frontier.md) recorded the scale, mixed-term and majorant concerns. Its original text is at `c9669cc763c3d613305dfeec9759d7e3b05e153e:ym/reviews/lattice-frontier.md`, line 182. The separate Fable review called attention to Theorem 10.7's opposite convention, the possibility of a summable scalar *difference*, and Liu's prior critique. We used these as objections to check. We kept fifth-order error bounds in the differential argument and treated activity upper bounds as one-sided. The finite-window tests and the two signs in S2 do not assume the exact one-loop equation. For readers with the full project history the relevant review can be read without switching branches.

```sh
git show 668ea7e1c09ce18f262157fb3806f9e1a8762ff8:ym/external-review/fable/work/C2-challenges-lattice.md
```

The example in S4 develops the alternating-offset test in the [scale review](../../reviews/fs-scale-defense.md). The [independent interpolation report](../../reviews/fs-interpolation-defense.md) gives another proof of the equivalence using inverse squares. The paper and Lean files use a cubic in the scalar coupling itself.

The Fable review was read on `t3/yang-mills-independent-review`. The file's Git blob is `5860aebcd6fde60d6d971c8d03446a934eb195d3`. The article and all formal proofs are self-contained with respect to these project notes.

## Document fingerprints

SHA-256 of the copies examined. These identify the bytes used for review, independently of changes to online serving or PDF generation. No third-party paper is redistributed. The arXiv record for 2606.19362 and both cited Zenodo records list CC BY 4.0. Consult each source record for its terms.

```text
0648f30f67719a6c83976f1da53131fc6f9a9ddc9ba1c406345f5ed959b32939  2606.19362v1.pdf
9e1d40ae4e65880e6b90af41de4f718993cd9f741a1fff8b9cca28e0c379f620  2606.19362v1 source archive
18a5ec718f76caf4cd9e65a415fabe96e73c76f3a67e759574d69a0e858378d7  main.tex from that archive
34956fa1d00ccc2accd455f661a1346614da66aa6f9af4d099c07e4a70f1a950  Liu, Zenodo 23850671, comment.pdf
dd72439e741c14ed6ff2a45d12115ce49f3ccf7cd887858a46b5a1e82d05b857  Figurelli, Zenodo 22759416
c442abb24ad0dd18b10e872b7a8c220e69abd75ac9e430b47d66b4e5bdf38586  2612.30552v1.pdf
2e2dfde19b26a2ce18ad3ecc47a2aef1e8bafd83f8c423241f9c8bec7a85f329  2406.05637v2.pdf
12e5d8b2cc10b198a4e36c32bda074a385d3ffa4f612e272fc9a25cdd2c1ceae  1207.2954v3.pdf
4eb96b7884e1cf4b1ca270b0e950395d3b77856e91706745c58f08a9a062b98d  1211.2477v3.pdf
b4dd148c13f28eed04d70c4b2869eb9730b5376ed04509ce9f5b27063c1ba1bd  Higham, author's P5.pdf
```

## Editorial source checks

In the [June v1 PDF](https://arxiv.org/pdf/2606.19362v1) the following checks use the main article only. The retrieved PDF has SHA-256 `0648f30f67719a6c83976f1da53131fc6f9a9ddc9ba1c406345f5ed959b32939`. The extracted `main.tex` has SHA-256 `18a5ec718f76caf4cd9e65a415fabe96e73c76f3a67e759574d69a0e858378d7`.

- **Normalization.** [PDF pp. 126–127](https://arxiv.org/pdf/2606.19362v1#page=126), lines 4287–4345. The coefficient of a quarter of the field-strength integral is the inverse square of the background-field coupling. The coefficient of the integral itself has a quarter in (10.67). In (10.68) the additive step is outside that quarter. Multiplication by four yields the increment of the same inverse square defined just before (10.71). Equation (10.72) gives twice the step coefficient plus its stated error. The conflict uses the claimed vanishing of this error, or the fifth-order hypothesis of H3, independently. The reparametrization after (10.74) follows both increments. The Comment does not determine the intended correction to the determinant normalization.
- **Identification.** [PDF pp. 128–129](https://arxiv.org/pdf/2606.19362v1#page=128), lines 4353–4388. The spacing decreases as the index increases. The partial isometry is printed on both sides without an adjoint, and the discussion after (10.79) inserts the product of two such maps. The identity on a common plane removes any choice of transport or adjoint in the numerical test. We use the special choice of equal refinement and power factors, both two. Exact refinement and the approximate relation in the printed direction are separate statements. No general identity for arbitrary partial isometries is presumed. Reflection-positive blocking, slice locality, finite-range decomposition and the regulator metric are additional structure. The example has not been shown to supply it.
- **Endpoint.** [PDF pp. 102–104](https://arxiv.org/pdf/2606.19362v1#page=102), lines 3698–3756. Theorem 9.3 is in §9.1. It concerns fixed physical times, local gauge-invariant observables and admissible choices of the projector and block map. Equation (9.30) uses the coarser correlation minus the finer one. Bounds (9.31)–(9.33) concern increments or kernels. In (9.34), first subtract at a common finite horizon, then pass to the limit. Neither absolute convergence of the two series nor equality of their increments removes the terminal difference. An independently established (9.28) for the proposed pair would suffice. That bound is the conclusion of the displayed proof. We have not ruled out some separate argument establishing it.

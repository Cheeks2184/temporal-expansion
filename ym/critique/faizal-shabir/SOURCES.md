# Sources, scope and attribution

**Search date: 22 December 2026.** The target is the main article in [Faizal and Shabir, arXiv:2606.19362v1](https://arxiv.org/abs/2606.19362v1), submitted on 9 June 2026. Its PDF contains several other texts that reuse equation numbers. The article's printed pages are two less than the PDF page numbers in §10. All checks below are about that version.

## Source map

| Main article | PDF page and location | What was checked |
| --- | --- | --- |
| Theorems 9.3 and 9.4 | [102–105](https://arxiv.org/pdf/2606.19362v1#page=102), (9.28), (9.32), (9.34)–(9.35) and §9.2 | Admissible pairs in a fixed-time comparison and the separate role of matched limiting data. We do not decide the validity of these theorems. |
| Hypothesis 1 | [110–111](https://arxiv.org/pdf/2606.19362v1#page=110), (10.3)–(10.7) | Additive bound, asserted exponential decay and bounded inverse-square error. The reference **momentum** decreases with the step index. |
| Theorem 10.4 | [116–119](https://arxiv.org/pdf/2606.19362v1#page=116), (10.34)–(10.42) | Cubic coefficient, mixed error, normalization of the squared field strength, coarsening of lattice spacing and whole-product decrement. |
| Lemma 10.5 | [119–120](https://arxiv.org/pdf/2606.19362v1#page=119), (10.44)–(10.47) | Quadratic and cubic entry orders, with the activity and coupling taken at a common index. |
| §10.2 | [122](https://arxiv.org/pdf/2606.19362v1#page=122), (10.55)–(10.57) | Decrement, explicit square-sum claim, the interval $[\mu_{k+1},\mu_k)$, differential sign and same-scale matching. |
| Identification argument | [123](https://arxiv.org/pdf/2606.19362v1#page=123), (10.58)–(10.59) and next two paragraphs | Polymer norm, comparison by sums of squares, additive activity difference, passage to equal Schwinger functions. |
| Theorem 10.7 | [125–127](https://arxiv.org/pdf/2606.19362v1#page=125), (10.62)–(10.76) | Ascending grid and half-open cells, time reparametrization, multiplicative activity law, factor $1/4$ in (10.68), claimed summable errors and finite difference. |
| Theorem 10.8 | [128–129](https://arxiv.org/pdf/2606.19362v1#page=128), (10.77)–(10.81) | Separate argument, refining mesh, direction of the displayed power, vacuum annihilation and finite telescope. |

The [arXiv source](https://arxiv.org/src/2606.19362v1) confirms the typography, especially the summation sign in the sentence that calls the expression a product. In `main.tex` see lines 4214–4244 for the first comparison and 4267–4388 for the later claims. To reproduce these checks with curl, tar and Poppler run

```sh
curl -fLsS https://arxiv.org/src/2606.19362v1 -o fs-source.tar.gz
tar -xOf fs-source.tar.gz main.tex | nl -ba | sed -n '4214,4244p;4267,4388p'
curl -fLsS https://arxiv.org/pdf/2606.19362v1 -o fs.pdf
pdftoppm -f 122 -l 123 -r 160 -png fs.pdf fs
pdftoppm -f 125 -l 129 -r 160 -png fs.pdf fs
```

## What was known

- [Dylan Z. Liu's comment](https://doi.org/10.5281/zenodo.23850671), especially §5, p. 4, **already identifies** the harmonic divergence from (10.63), its use after (10.59), the inverse-index bound with additive forcing, the loss of the additive activity term, and the unsupported summation in (10.72)–(10.73). See also §3 for common entry and §6 for (10.81). We checked the [PDF itself](https://zenodo.org/api/records/23850671/files/comment.pdf/content) and the [record](https://zenodo.org/records/23850671). The metadata lists 1 October 2026 as the publication date and 1 November as the record creation date. We cite the year. We do not need a claim that two limits differ. An upper estimate alone allows zero discrepancy. Liu cites a companion manuscript as [16]. Searches by title, author and DOI did not locate a publicly accessible copy, so we make no claim about its contents.
- [Rogério Figurelli](https://doi.org/10.5281/zenodo.22759416), §V, discusses physical time and preservation of a gap across the limiting procedure. The present tests address the particular numerical comparisons in §10.
- [Shabir, Gunara and Faizal, arXiv:2612.30552v1](https://arxiv.org/abs/2612.30552v1), submitted 18 December 2026, is a **separate** work. See [p. 64](https://arxiv.org/pdf/2612.30552v1#page=65) for its treatment of the earlier programme and [Appendix I](https://arxiv.org/pdf/2612.30552v1#page=233) for the controlled scalar recursion. Theorem I.17 gives logarithmic growth of the square sum with a more precise step expansion. [Hypotheses I.25–I.26](https://arxiv.org/pdf/2612.30552v1#page=240) distinguish the positive coarsening step from the negative ultraviolet scalar step and include the log block factor. [Lemma I.29](https://arxiv.org/pdf/2612.30552v1#page=244) compares backward trajectories for common terminal coupling. Formula (I.161) already uses the inverse-square identity in our discussion of Hypothesis 1. [Corollary I.34](https://arxiv.org/pdf/2612.30552v1#page=249) separates coordinate information from a uniform heat estimate with independently assigned Hamiltonians. We do not treat this work as an erratum, prove its hypotheses or evaluate its main theorem.
- [Higham, §2, equation (2.1)](https://webhomes.maths.ed.ac.uk/~dhigham/Publications/P5.pdf#page=2) describes Hermite interpolation with prescribed derivatives at shared endpoints for differential equation residuals. The [published article](https://doi.org/10.1137/0726065) is a methodological precedent. S4 uses a fixed logarithmic step and an error measured in powers of the small coupling.
- For context we checked [Jiang, Li, Milzarek and Qiu, Lemma 2.4](https://arxiv.org/pdf/2406.05637v2#page=8) on Chung-type estimates, [Resman, Appendix, Proposition 3](https://arxiv.org/abs/1207.2954v3) on analytic iterates ([journal article](https://doi.org/10.3934/dcds.2013.33.3767)), and [Bauerschmidt, Brydges and Slade, (1.6) and Lemma 2.3](https://arxiv.org/abs/1211.2477v3) on initial-data sensitivity. They are comparisons. The Lean project does not import a Yang–Mills or renormalization-group theorem.

**Revision checks.** The [arXiv submission history](https://arxiv.org/abs/2606.19362) listed only v1. The [journal record](https://doi.org/10.1002/prop.70097) is *Fortschritte der Physik* **74** (4), e70097. [Crossref](https://api.crossref.org/works/10.1002/prop.70097) dates online publication to 20 April 2026. The [Crossref updates query](https://api.crossref.org/works?filter=updates%3A10.1002%2Fprop.70097) returned zero records. We did not establish identity of the journal and arXiv texts. An [INSPIRE citing-records search](https://inspirehep.net/api/literature?q=refersto%3Arecid%3A3165984) led to the December paper. We searched arXiv and the open web by identifier, title, authors, the numbered equations, summability, scale direction, comment, erratum and reply. No directly identified correction or reply resolving both passages in the June version was located. Indexing and access are incomplete. This observation is time-limited.

**Contribution.** The sign issue and square-series objection are not claimed as priority results. This comment supplies explicit hypotheses, quantitative tests, counterexamples, conditional repairs and kernel-checked proofs. H1 uses elementary harmonic comparison for the logarithmic coefficient. H2 computes the cost of the iterated two-trajectory bound under the leading equivalents alone. That cost is for a majorant, without an equality assumption on the physical activity differences. In particular, R5 is a comparison of entire absolute-difference sums for possibly different recursions with different starting values. It does not require a common terminal condition. The literature check cannot establish that any individual lemma is new.

## Research provenance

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

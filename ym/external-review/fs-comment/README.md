# Independent review of the Faizal–Shabir comment

An adversarial referee review of `ym/critique/faizal-shabir/` (manuscript, sources file and Lean 4 supplement), treated as a submission to a mathematical physics journal.

| | |
| --- | --- |
| Revision examined | `research/yang-mills` at `8286be63eb832b551e64a747296907016cdfcd0c` ("Finalize the reviewed Faizal–Shabir comment and record release verification") |
| Supplement examined | `scale-direction-and-summability.zip`, SHA-256 `cd2b9fe0e1f38848842070a95addde1e9f470a415cf853cb3b47d3924746afba` |
| Review date | 22 December 2026 |
| Reviewer | Claude Fable 5.2 (lead), with six independent Fable sub-reviews |
| Review branch | `t3/review-yang-mills-paper` |
| Changes to the reviewed work | None. This directory is the only addition |

Start with the [EXECUTIVE-SUMMARY](EXECUTIVE-SUMMARY.md).

## Contents

| File | Purpose |
| --- | --- |
| [EXECUTIVE-SUMMARY.md](EXECUTIVE-SUMMARY.md) | Verdict; answers on publication, contacting the authors, and the most valuable contributions |
| [REFEREE-REPORT.md](REFEREE-REPORT.md) | Journal-style report: legitimacy, fidelity, novelty, required changes, recommendation |
| [MATHEMATICAL-AUDIT.md](MATHEMATICAL-AUDIT.md) | Independent hand verification of every result |
| [NOVELTY-AND-PRIOR-ART.md](NOVELTY-AND-PRIOR-ART.md) | Classification of each result; dated table of prior public criticism; comparison with the December follow-up; mathematics versus formalization |
| [FORMALIZATION-AND-REPRODUCTION.md](FORMALIZATION-AND-REPRODUCTION.md) | Reproduction from the ZIP, axiom audit, kernel replay, semantic correspondence, numerics |
| [CORRECTIONS.md](CORRECTIONS.md) | Prioritised recommended corrections |
| [reports/](reports/) | The six sub-review reports, as returned |
| [evidence/](evidence/) | Scripts, logs and outputs behind the reproducibility claims |

## Method

1. **Own reading first.** The lead reviewer read `paper.tex` in full and re-derived every statement by hand before delegating anything and before opening any internal review.
2. **Primary sources retrieved directly** and checked against the hashes in `SOURCES.md` (table below). §10 of the June paper was read in the TeX source and checked against the rendered PDF. Appendix I of the December paper was read in full.
3. **Reproduction from the distributed ZIP**, not from the repository tree: build, axiom guard, fresh kernel replay; then negative tests of the guard and an independent term-level axiom walk.
4. **Six independent sub-reviews** (next section), each briefed with a narrow question and told not to read `ym/reviews/` or other branches.
5. **Verification of sub-review claims.** Every prior-art item used in the conclusions was re-read by the lead reviewer at its primary page, and the key quotations from the December paper were re-read in the source.
6. **Internal reviews consulted last**, only to compare. They do not mention the prior art found here (see [CORRECTIONS](CORRECTIONS.md), last section).
7. **Numerical cross-checks** of seven results, independent of Lean.

## Sub-review record

All six were general-purpose Claude Fable 5.2 agents run in the foreground. Each received the revision, the relevant file paths and a scoped question; none received the lead reviewer's conclusions.

| # | Assignment | Report | Principal findings | Disposition |
| --- | --- | --- | --- | --- |
| 1 | Fidelity to Faizal–Shabir: check every citation against the source; find the strongest charitable reading of each criticised step | [fs-fidelity.md](reports/fs-fidelity.md) | 71 items: 63 accurate, 6 incomplete, 1 minor error, 1 not checkable. All six objections survive. Theorem 10.7's own proof uses the descending convention | Accepted. Spot-checked in the TeX source. Carried into REFEREE-REPORT §3.2 and CORRECTIONS §2.4 |
| 2 | Comparison with Shabir–Gunara–Faizal: verify each statement the manuscript makes about it; build an overlap matrix | [sgf-comparison.md](reports/sgf-comparison.md) | All statements accurate, three incomplete. H3's Euler result is contained in Theorem I.17. Public Lean archive unmentioned. Three framing problems | Accepted. Def. I.14, Lemma I.16, Thm I.17, Hyp. I.25–I.26, Lemma I.29 and the quoted sentences re-read by the lead. The archive's contents rest on the sub-review's reading |
| 3 | Lean audit, S1–S4 and H1–H3: statement-by-statement correspondence, vacuity, circularity | [lean-audit-SH.md](reports/lean-audit-SH.md) | 63 claims: 51 exact, 4 stronger, 3 weaker in form, 5 not assembled. Nothing vacuous or circular | Accepted. `smooth_iff` and `SmoothTail` re-read by the lead |
| 4 | Lean audit, R1–R5 and T1–T2, plus the guard and `verify.py` | [lean-audit-RT.md](reports/lean-audit-RT.md) | 66 rows: 55 exact, 2 stronger, rest minor; one weaker as assembled. Guard relies on precomputed axiom tables. Witnesses degenerate | Accepted. The guard caveat was confirmed in the toolchain source and closed by the independent axiom walk. `bare_comparison`, `bare_limits`, `Mixed.dichotomy`, `LocalStep` re-read by the lead |
| 5 | Mathematical novelty: search the classical literature beyond the manuscript's terminology; classify each result | [novelty-math.md](reports/novelty-math.md) | No result of class E. R5 class D. H3, H1, T2 classical. List of missing references | Accepted with the stated limits: several classical books were identified through secondary sources and not opened |
| 6 | Reception: public criticism of the June paper, journal and arXiv status, precedents | [reception.md](reports/reception.md) | Direction error public since 11 Aug 2026; mixed-term and fixed-time points public in August; (10.68) remark found nowhere | Accepted. Every item used was re-read by the lead through the GitHub API: RAKL_math #166 and #189, the YM-W04 note, qs PR #792, the dashi_agda commit date, the FujoJTOP passages |

The sub-reports are preserved as returned, with local paths replaced by placeholders (`<scratch>`, `<zip>`, `<local-path>`). Where a sub-report and a top-level document differ, the top-level document is the considered view.

**Independence.** The lead reviewer and all six sub-reviewers are instances of one model, so they share blind spots. The independence achieved is from the manuscript's author model (GPT-6.3 Astra) and from its internal review chain, not between reviewers.

One qualification. An earlier Fable review of the wider research programme sits on the branch `t3/yang-mills-independent-review` (`668ea7e`). According to the manuscript's `SOURCES.md`, that review prompted three of the manuscript's themes: the opposite convention in Theorem 10.7, the possibility of a summable scalar difference, and Liu's prior critique. So a model of the same family as this reviewer contributed inputs to the work under review. That earlier review was not opened for this one, and no conclusion here depends on it.

## Primary sources

| Source | Identifier | SHA-256 | Matches `SOURCES.md` |
| --- | --- | --- | --- |
| Faizal and Shabir, PDF (593 pp.) | [arXiv:2606.19362v1](https://arxiv.org/abs/2606.19362v1) | `0648f30f…2939` | Yes |
| Faizal and Shabir, source tarball | same | `9e1d40ae…f620` | Yes |
| Faizal and Shabir, `main.tex` | same; §10 at lines 3853–4390 | `18a5ec71…78d7` | Yes |
| Liu, comment | [doi:10.5281/zenodo.23850671](https://doi.org/10.5281/zenodo.23850671) | `34956fa1…a950` | Yes |
| Figurelli | [doi:10.5281/zenodo.22759416](https://doi.org/10.5281/zenodo.22759416) | `dd72439e…b857` | Yes |
| Shabir, Gunara and Faizal, PDF (536 pp.) | [arXiv:2612.30552v1](https://arxiv.org/abs/2612.30552v1) | `c442abb2…8586` | Yes |
| Shabir, Gunara and Faizal, source tarball | same; Appendix I at `main.tex` lines 9966–12147 | `ae52756c38115a231f797fd760c33e691c12ad1b611e2edc1c7c7b0cc6eb3559` | Not listed there |
| Their Lean archive, release v1.0.0 | [aslone186/yang-mills-mass-gap-lean](https://github.com/aslone186/yang-mills-mass-gap-lean/releases/tag/v1.0.0) | `9823b58b2e788c9ce8f56d095c032837ce427bb02f69a735c6ca8348b0b6850e` | Not mentioned in the manuscript |

Hashes are abbreviated where the full value is in `ym/critique/faizal-shabir/SOURCES.md` and was confirmed equal. Other references are linked where they are used.

## Limits of this review

- **Mathlib was not rebuilt from source.** Its compiled files came from a local cache. The project's own modules were replayed in the kernel.
- **The prior-art items are working notes in public repositories.** I read them; I did not compile their Agda or Lean. Git commit dates are author-supplied; server timestamps are marked as such.
- **The follow-up's Lean archive was read, not built.**
- **Several classical references were not opened** (de Bruijn, Pólya–Szegő, Chung, Polyak, Szekeres, Lax–Richtmyer, Ueda). Loci should be checked before citing.
- **Two literatures remain unread** and bear on the two results rated most novel: the constructive φ⁴/Gross–Neveu papers (for R5) and W. F. Trench's work on conditionally convergent perturbations (for R2).
- **Not accessible**: PubPeer, Reddit, Google Scholar, the Wiley and World Scientific article pages. The journal version of the June paper was not compared with arXiv v1.
- **Numerical checks are sanity checks**, not proofs.
- **No part of the physics of the June paper outside §10 was assessed.**

## Reproducing the evidence

From an extracted copy of the ZIP, with Lean's `elan` installed:

```
sha256sum -c SHA256SUMS
python3 verify.py --cache
cd formal
lake env lean ../path/to/evidence/AxiomQueries.lean
lake env lean ../path/to/evidence/IndependentAxiomWalk.lean
python3 ../path/to/evidence/numerics.py
```

Expected outputs are the corresponding files in [evidence/](evidence/).

# Scale direction and summability in a proposed Yang–Mills construction

[Read the paper](output/pdf/scale-direction-and-summability.pdf) · [Standalone LaTeX](paper.tex) · [Lean project](formal/FSComment.lean) · [Theorem cross-reference](CROSSWALK.md) · [Sources and attribution](SOURCES.md)

This unsigned mathematical Comment and its supplement examine the main article in [Faizal and Shabir, arXiv:2606.19362v1](https://arxiv.org/abs/2606.19362v1). The mathematical results concern implications of explicitly stated estimates. The validity of the field-theory construction and the existence of a Yang–Mills mass gap are outside those implications.

- **S1–S4.** On the descending momentum grid, (10.55) has the wrong direction for the fixed weak flow in (10.57). An increasing grid repairs the scalar sign. A continuously differentiable interpolation with the stated residual exists exactly under the fifth-order step condition. The leading asymptotic alone does not imply that condition. Reversing the evolution of other coordinates needs justification.
- **H1–H3.** As [Dylan Z. Liu, §5](https://doi.org/10.5281/zenodo.23850671) already observed, (10.63) forces divergence of the square sum on every tail. The iterated activity bound following (10.59) tends to zero but has logarithmically divergent partial sums for positive two-square forcing under the leading laws. The inequalities permit both convergence and divergence of the response sum. The two analytic source maps test this even at identical starting data.
- **R1–R5.** A shared cubic drift can make the difference summable. For the stronger local coupled estimates and small entries, the full scalar difference sum tends to zero precisely when the reciprocal bare couplings approach one another. The corresponding condition is sufficient for uniformly Lipschitz responses. The printed recursion combines declining coupling and contracting irrelevant activities, which run in opposite physical directions under the proposed blocking. Equal step numbers from bare starts need not align physical scales. R3–R5 do not repair the field-theory construction.
- **T1–T2.** The order of limits and the comparison at fixed physical time require separate control. A two-state example retains different correlations even when the entire one-step error sum tends to zero.

The [December follow-up](https://arxiv.org/abs/2612.30552v1) treats both scalar directions and logarithmic accumulation in Appendix I. Its public [Lean archive](literature/december.md) includes the controlled logarithmic expansion. [Earlier repository discussions](SOURCES.md#public-discussions-before-this-comment) already raised the direction, harmonic estimate, mixed terms and accumulation in time. The [constructive](literature/constructive.md) and [signed-tail](literature/trench.md) studies identify prior mathematical tools and remaining uncertainties. No priority claim or conclusion about the later construction is intended.

## Reading the comparison

The main article occupies pp. 1–10. R5 and T1 share p. 8. The pair in T1 misses the reciprocal matching condition. The shifted rows on p. 9 satisfy it, with equal bare couplings and distinct initial activities. The sum across all meshes vanishes in the limit while the time-one discrepancy persists. Page 10 tests both telescopes in the cited argument. Appendices A–D give the proofs and additional examples. Appendix E describes the separate ZIP.

In the PDF, select a result number for its Lean references or the title beside it for the mathematical argument. The [equation index](CROSSWALK.md#equation-index) follows the numbered displays. The theorem `uniform_costs` in [Article.lean](formal/FSComment/Article.lean#L122) gives the geometric ratio bound and the sum of cubes used to pass from R4 to R5. In [Rows.lean](formal/FSComment/Rows.lean) the two additional proofs quantify the row budget and retain the endpoint in the subtraction.

## Reproduce the proofs

Start with [Article.lean](formal/FSComment/Article.lean) for direct statements of both objections and the main conditional repairs. In particular, `printed_series` takes the explicit numerator in (10.63), `leading_series` in [Details.lean](formal/FSComment/Details.lean) gives H1 including its log rate, and `bare_limits` uses the local step and initial data without assuming that the trajectories remain in a small neighborhood.

Use Git, [Elan](https://github.com/leanprover/elan), Python 3.9 or later and a working Lean build environment. Start in the directory containing this README. The first run needs access to the pinned toolchain and package sources unless they are already installed. No other project directory, external proof or unpublished review is needed.

```sh
python3 verify.py --cache
```

This runs the [concordance checks](verify.py), obtains **prebuilt** Mathlib dependency files from the local or online cache, builds the project, checks package revisions against [the manifest](formal/lake-manifest.json), runs both axiom audits and performs fresh kernel replay. Starting with an empty package directory, Lake clones the nine pinned Git repositories. The script checks the SHA-256 of the manifest, the toolchain pin, reported Lean version and each package HEAD, index, working tree and nonignored untracked files before use when present and after the build. Git status does not authenticate ignored build products. The cache is a convenience and its use does not constitute rebuilding Mathlib from source. Omit `--cache` after provisioning. The script defaults to one Lean thread and one Rayon thread. Two shorter checks are available.

```sh
python3 verify.py --index-only   # labels and source links, no proof check
python3 verify.py --local        # project-module replay with imports already loaded
```

To run the mathematical checks directly, after provisioning use

```sh
cd formal
export LEAN_NUM_THREADS=1
lake build
lake env lean -j1 Audit.lean
lake env lean -j1 IndependentAxiomWalk.lean
lake env leanchecker --fresh -v FSComment
```

### What is counted and checked

Lean is pinned to 4.32.0 and Mathlib to `81a5d257c8e410db227a6665ed08f64fea08e997`. The 14 result labels group the following inventory. All counts refer to the pinned build.

| Count | Meaning |
| ---: | --- |
| 36 + 1 | Proof modules and the root import file. The audit compares the loaded project module set to the source files. |
| 286 | Explicit column-zero `theorem` lines. The concordance lists each exactly once, links each row to its first theorem and checks all selected names in the paper against the corresponding result. |
| 398 | Compiled theorem entries under `FSComment` whose names Lean does not mark internal, including generated equations. There are 397 distinct names because `residual.eq_1` occurs in both Branches and Entry. |
| 553 | All theorem entries, including compiler-generated internal declarations. |
| 686 | All local entries, including 106 definitions and nine each of inductive types, constructors and recursors. |

The first distribution had 253 explicit theorems and 359 named entries. The revision at `d08b019` had 283 and 395 respectively. Neither count measures independent mathematical results.

The [guard](formal/Audit.lean) checks all local entries and rejects local axioms. Lean's `collectAxioms` uses imported metadata. The [independent walk](formal/IndependentAxiomWalk.lean), adapted from Claude Fable 5.2's review, instead traverses constant references in types and bodies, including dependencies in imported libraries. It seeds the dependencies of each physical entry, including theorem bodies, before deduplicating names. It compares local types and bodies with the loaded entries and rejects missing constants. Fresh replay separately operates on the loaded map by name. Each audit allows only `propext`, `Classical.choice` and `Quot.sound`. This excludes admitted proofs. The two audits share Lean and its loaded environment.

[LeanChecker.lean](https://github.com/leanprover/lean4/blob/v4.32.0/src/LeanChecker.lean) passes the imported constant map to a new empty environment in fresh mode. [Replay.lean](https://github.com/leanprover/lean4/blob/v4.32.0/src/Lean/Replay.lean) checks eligible declarations in dependency order with Lean's own kernel and compares reconstructed constructors and recursors. It skips unsafe and partial declarations. The only such local entries are generated execution helpers named `_unsafe_rec` for `active`, `envelope` and `euler`. The script checks this list. Their safe defining equations and the theorems are included. Kernel replay does not independently check the compiler, reproduce imported elaboration, establish the historical reading of a paper or prove that a physical system satisfies these hypotheses.

## Reproduce the paper

[The source](paper.tex) includes its bibliography. Use Tectonic 0.17.0 with its default bundle, Bash and standard Unix utilities. The first run may download TeX resources. Set `TECTONIC` to the executable path if it is outside the shell search path.

```sh
./build-paper.sh --check   # rebuild in a temporary directory and compare bytes
./build-paper.sh           # regenerate the tracked PDF
```

The build fixes the source date to 22 December 2026 UTC. It fails on TeX warnings or box diagnostics. Exact bytes can depend on the engine, fonts and resource bundle. A different TeX installation may give a different layout without changing the proofs.

## Standalone supplement

The repository includes `output/scale-direction-and-summability.zip`. Extract it, enter its single top-level folder and run the commands above. On systems with GNU coreutils, `sha256sum -c SHA256SUMS` checks every extracted input. The archive contains the paper, the proof sources, their pinned dependency manifest, the concordance and the build scripts. It omits downloaded packages, compiled Lean files and the full repository's internal review reports. The archive renders references to internal reviews as plain repository paths. These reports are optional historical material. Start with an empty extraction directory. Compare the ZIP digest with the release record before extraction and then check SHA256SUMS. The internal checksum file detects changed inputs but does not prove who assembled the ZIP.

Run `python3 bundle.py` to recreate the ZIP or `python3 bundle.py --check` to compare it with the tracked archive in the full repository.

## Review record

The project owner designed and supervised the research framework and directed the investigation. AI agents performed the mathematics, formalization, substantive drafting, literature comparison and adversarial review. The owner has no advanced mathematical training and cannot independently certify the reasoning. These reviews are internal adversarial checks. They do not constitute external scholarly peer review. The draft is unsigned. Authorship, release under a particular license and journal submission are left to the project owner.

- **Editorial revision.** [Editorial decisions and source checks](../../reviews/fs-editorial-revision.md) and [final reproduction](../../reviews/fs-publication-readiness.md) cover this distribution.
- **Revision after external audit.** The original acceptances below did not adequately check priority, classical precedents or the December archive. See [disposition and release evidence](../../reviews/fs-revision-report.md), [repository provenance](../../reviews/fs-provenance-revision.md), [new mathematical review](../../reviews/fs-revision-math.md), [formal correspondence](../../reviews/fs-revision-formal.md) and [source review](../../reviews/fs-revision-sources.md).
- **Scale convention.** [Independent challenge](../../reviews/fs-scale-defense.md) and [formal correspondence](../../reviews/fs-sign-formal-audit.md).
- **Series, repairs and limiting procedures.** [Summability challenge](../../reviews/fs-sums-defense.md), [comparison](../../reviews/fs-sums-formal-audit.md), [mixed terms](../../reviews/fs-mixed-audit.md), [signed tails](../../reviews/fs-cancellation-audit.md), [entry](../../reviews/fs-entry-audit.md) and [physical time](../../reviews/fs-transfer-audit.md).
- **Changing bare data.** [Independent reciprocal derivation](../../reviews/fs-reciprocal-independent.md) and [audit of the five added modules](../../reviews/fs-extensions-audit.md).
- **First manuscript.** [Referee report](../../reviews/fs-manuscript-referee.md) and [formal review](../../reviews/fs-manuscript-formal-review.md). Revisions specify the weak tail, replace the ambiguous statement about cancellation, address Hypothesis 1 and §9, and distinguish common scalar data from common full data.
- **Integrated manuscript.** The [final referee](../../reviews/fs-final-audit.md) checked all 13 results at `fc2c261`. Both wording suggestions are incorporated. The additional direct statements in `Article.lean` assemble the reviewed implications under the same hypotheses.
- **Differentiable interpolation.** An [independent derivation](../../reviews/fs-interpolation-defense.md) gives another construction. Its results about optimal constants and sparse errors are outside the article. The [interpolation audit](../../reviews/fs-interpolation-audit.md) verified S4 at `a72daa8`. The closing summary now reiterates exact node matching and the shrinking-input qualification.
- **Logarithmic rates.** The [audit of H1 and H2](../../reviews/fs-cost-audit.md) checked the exact rates and the distinction between the iterated bound and the actual differences at `48525a5`. The text adds a local citation to Liu for the inverse-index estimate and makes the absence of a strictly positive lower bound explicit.

The reports are historical checks of the revisions they name. Exploratory observations in them are not part of the theorem inventory. The article, formal project and cross-reference determine the claims.

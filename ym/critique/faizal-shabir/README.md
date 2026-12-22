# Scale direction and summability in a proposed Yang–Mills construction

[Read the paper](output/pdf/scale-direction-and-summability.pdf) · [Standalone LaTeX](paper.tex) · [Lean project](formal/FSComment.lean) · [Theorem cross-reference](CROSSWALK.md) · [Sources and attribution](SOURCES.md)

The paper examines the main article in [Faizal and Shabir, arXiv:2606.19362v1](https://arxiv.org/abs/2606.19362v1). Its mathematical results concern implications of explicitly stated estimates. The validity of the field-theory construction and the existence of a Yang–Mills mass gap are outside those implications.

- **S1–S4.** On the descending momentum grid, (10.55) has the wrong direction for the fixed weak flow in (10.57). An increasing grid repairs the scalar sign. A continuously differentiable interpolation with the stated residual exists exactly under the fifth-order step condition. The leading asymptotic alone does not imply that condition. Reversing the evolution of other coordinates needs justification.
- **H1–H3.** As [Dylan Z. Liu, §5](https://doi.org/10.5281/zenodo.23850671) already observed, (10.63) forces divergence of the square sum on every tail. The iterated activity bound following (10.59) tends to zero but has logarithmically divergent partial sums for positive two-square forcing under the leading laws. The inequalities permit both convergence and divergence of the response sum. The two analytic source maps test this even at identical starting data.
- **R1–R5.** A shared cubic drift can make the difference summable. For the stronger local coupled estimates and small entries, the full scalar difference sum tends to zero precisely when the reciprocal bare couplings approach one another. The corresponding condition is sufficient for uniformly Lipschitz responses. Its application to the two proposed physical trajectories is unproved.
- **T1–T2.** The order of limits and the comparison at fixed physical time require separate control. A two-state example retains different correlations even when the entire one-step error sum tends to zero.

The [December follow-up](https://arxiv.org/abs/2612.30552v1) treats both scalar directions and logarithmic accumulation in Appendix I. The source record explains the overlap. No priority claim or conclusion about the later construction is intended.

## Reproduce the proofs

Start with [Article.lean](formal/FSComment/Article.lean) for direct statements of both objections and the main conditional repairs. In particular, `printed_series` takes the explicit numerator in (10.63), and `bare_limits` uses the local step and initial data without assuming that the trajectories remain in a small neighborhood.

Use Git, [Elan](https://github.com/leanprover/elan), Python 3.9 or later and a working Lean build environment. Start in the directory containing this README. The first run needs access to the pinned toolchain and package sources unless they are already installed. No other project directory, external proof or unpublished review is needed.

```sh
python3 verify.py --cache
```

This runs the [concordance checks](verify.py), fetches the compiled cache for the imported Mathlib modules, builds the project, checks package revisions against [the manifest](formal/lake-manifest.json), runs the [axiom guard](formal/Audit.lean), and replays the complete imported environment into an empty Lean environment. Omit `--cache` after provisioning. The script defaults to one Lean thread and one Rayon thread. Two shorter checks are available.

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
lake env leanchecker --fresh -v FSComment
```

The project pins Lean 4.32.0 and Mathlib `81a5d257c8e410db227a6665ed08f64fea08e997`. The local modules contain no admitted proofs or new axioms. The guard rejects local axiom declarations and any transitive axiom outside `propext`, `Classical.choice` and `Quot.sound`. The guard covers definitions and generated declarations too. The 253 explicit theorems indexed in 34 modules are a subset of the 359 named theorem declarations in this build, which include generated equations. The complete guard count is 619 local declarations. The paper has 14 lettered results. A fresh replay uses Lean's own kernel. It is a separate execution from elaboration, with no claim of a second kernel implementation.

## Reproduce the paper

[The source](paper.tex) includes its bibliography. Use Tectonic 0.17.0 with its default bundle, Bash and standard Unix utilities. The first run may download TeX resources. Set `TECTONIC` to the executable path if it is outside the shell search path.

```sh
./build-paper.sh --check   # rebuild in a temporary directory and compare bytes
./build-paper.sh           # regenerate the tracked PDF
```

The build fixes the source date to 22 December 2026 UTC. It fails on TeX warnings or box diagnostics. Exact bytes can depend on the engine, fonts and resource bundle. A different TeX installation may give a different layout without changing the proofs.

## Standalone supplement

The repository includes `output/scale-direction-and-summability.zip`. Extract it, enter its single top-level folder and run the commands above. On systems with GNU coreutils, `sha256sum -c SHA256SUMS` checks every extracted input. The archive contains the paper, the proof sources, their pinned dependency manifest, the concordance and the build scripts. It omits downloaded packages, compiled Lean files and the full repository's internal review reports. In the archive those references appear as repository-relative paths in plain text.

Run `python3 bundle.py` to recreate the ZIP or `python3 bundle.py --check` to compare it with the tracked archive in the full repository.

## Review record

The paper and formalization were developed with AI assistance. Separate research agents challenged the mathematics and the correspondence to the paper. These reviews are internal adversarial checks. They do not constitute external scholarly peer review. The draft is unsigned. Authorship, release under a particular license and journal submission are left to the project owner.

- **Scale convention.** [Independent challenge](../../reviews/fs-scale-defense.md) and [formal correspondence](../../reviews/fs-sign-formal-audit.md).
- **Series, repairs and limiting procedures.** [Summability challenge](../../reviews/fs-sums-defense.md), [comparison](../../reviews/fs-sums-formal-audit.md), [mixed terms](../../reviews/fs-mixed-audit.md), [signed tails](../../reviews/fs-cancellation-audit.md), [entry](../../reviews/fs-entry-audit.md) and [physical time](../../reviews/fs-transfer-audit.md).
- **Changing bare data.** [Independent reciprocal derivation](../../reviews/fs-reciprocal-independent.md) and [audit of the five added modules](../../reviews/fs-extensions-audit.md).
- **First manuscript.** [Referee report](../../reviews/fs-manuscript-referee.md) and [formal review](../../reviews/fs-manuscript-formal-review.md). Revisions specify the weak tail, replace the ambiguous statement about cancellation, address Hypothesis 1 and §9, and distinguish common scalar data from common full data.
- **Integrated manuscript.** The [final referee](../../reviews/fs-final-audit.md) checked all 13 results at `fc2c261`. Both wording suggestions are incorporated. The additional direct statements in `Article.lean` assemble the reviewed implications under the same hypotheses.
- **Differentiable interpolation.** An [independent derivation](../../reviews/fs-interpolation-defense.md) gives another construction. Its results about optimal constants and sparse errors are outside the article. The [interpolation audit](../../reviews/fs-interpolation-audit.md) verified S4 at `a72daa8`. The closing summary now reiterates exact node matching and the shrinking-input qualification.
- **Logarithmic rates.** The [audit of H1 and H2](../../reviews/fs-cost-audit.md) checked the exact rates and the distinction between the iterated bound and the actual differences at `48525a5`. The text adds a local citation to Liu for the inverse-index estimate and makes the absence of a strictly positive lower bound explicit.

The reports are historical checks of the revisions they name. Exploratory observations in them are not part of the theorem inventory. The article, formal project and cross-reference determine the claims.

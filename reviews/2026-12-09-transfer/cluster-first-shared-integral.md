# Clean replay: shared cluster integral

**Question and ledger relevance.** This pass checks whether the shared ten-parameter cluster integral and its paired numerical control reproduce on the requested revision. It can change the computational-support assessment of the LV2/D40 cluster comparison recorded at notes 296–297 and the later gas-calibration controls; it does not change empirical viability, prediction, or explanatory classifications. The decision-changing observation here is a parser/runtime failure, nonfinite endpoint integral, broken pairing, incorrect release prior, or mismatch in the frozen DESI input.

**Revision and scope.** The clean archive was made from `b6c85c390a3b8411efb93d6cc14e2383206d8964` (`t3/temporal-expansion-research`). The shared worktree advanced during the pass, first to `b9c4abcb604100d7841e88ce71fcb2bf509be4bb` and then to `ad99a9152da660cea7b47bc275809ebf8ec2232d`; this report and all calculation outputs below refer only to the requested `b6c85c…` archive. No production files or commits were made. The pre-existing deletion `reviews/2026-12-08-primary-fit/explanation.md` was left untouched.

The tested domain is the fixed vacuum and induced trained endpoint geometries in release `/tmp/temporal-fgas-759723f`, twelve calibrated lens terms, ten shared nuisance parameters, two depletion intervals `[(0.763, 0.932), (0.71, 0.87)]`, and three log-normalization half-widths `[0, ln(2), ln(2)/2]`. This is a small-net integration control, not a fit or model-preference estimate.

## Execution and evidence

- Assigned runtime/model: GPT-6 Luna, xhigh. Python 3.12.3, NumPy 2.5.5, SciPy 1.18.1 via `/tmp/d42-camb-review/bin/python`.
- Clean archive: `/tmp/cluster-verify.MV2DM9`.
- Full suite: `/tmp/d42-camb-review/bin/python -m unittest discover -s tests -q` — **71 tests passed** in 1.713 s.
- Requested integral: `/tmp/d42-camb-review/bin/python -m experiments.cluster_shared_integral /tmp/temporal-fgas-759723f --power 8 --seeds 316 317 318 319` — exit 0, no stderr, about 65 s. JSON: `/tmp/cluster-verify.MV2DM9/out/shared-integral.json`; stderr: `/tmp/cluster-verify.MV2DM9/out/shared-integral.stderr` (empty).
- Independent JSON audit and link/blob checks: `/tmp/d42-camb-review/bin/python /tmp/cluster-verify.MV2DM9/audit.py` — passed. Four seeds give 128-point half nets and 256-point full nets. The program restarts the same seeded Sobol design at each endpoint and evaluates all six depletion/width combinations per shared nuisance vector.
- Changed-link check: 1,744 inline local Markdown links across 20 changed Markdown files had existing targets; zero broken targets. This checks file targets, not heading fragments or reference-style link syntax.
- Frozen DESI blob: `predictions/desi-five-year-curves.json` has the same SHA-256 at `5785a7c` and the tested revision: `aa5aea8e9002c602dacc1b1bc6871f87a28768d42a4c9974289a407ee6a996fa`.
- Resource preflights before each job found 9.3–9.4 GiB available RAM, 10 GiB free disk, and app-slice PID use around 1,100–1,158 of 2,769. `pids.events` stayed at `max 30487153`; `memory.events` stayed at `oom 0`, `oom_kill 0`, and `oom_group_kill 0`. No T3 execution block occurred.

The first version of the independent prior audit incorrectly compared a truncated Gaussian's post-truncation mean and standard deviation to the input center and scale. The audit was corrected to compare the frozen distribution's `loc` and `scale` to `fgas.ini`; the corrected check passed. No implementation change was needed.

## Results

All 16 endpoint/seed/net log-integral records were finite and each had the expected six outputs. Recomputing the delete-one-scramble jackknife directly from the JSON agrees with the reported standard errors to maximum absolute difference `3.45×10⁻¹⁵`.

The largest full-net jackknife standard error is **1.322723868** in twice-log-ratio units. This is a four-scramble error estimate, not a rigorous numerical-error bound. The six full-net contrasts and paired jackknife errors are:

| Depletion interval | Half-width | Full net (256) | Jackknife SE | Full minus half net |
| --- | ---: | ---: | ---: | ---: |
| 0.763–0.932 | 0 | −0.612588758 | 0.074795609 | −0.099361842 |
| 0.763–0.932 | ln 2 | −0.656554042 | 1.322723702 | −0.035078570 |
| 0.763–0.932 | ln 2 / 2 | −0.649558249 | 1.321936695 | −0.028256296 |
| 0.71–0.87 | 0 | −0.899137530 | 0.176354385 | +0.829992159 |
| 0.71–0.87 | ln 2 | −0.656554056 | 1.322723868 | −0.035078572 |
| 0.71–0.87 | ln 2 / 2 | −0.636699403 | 0.869918337 | −0.015515128 |

The largest absolute half-to-full shift is `0.829992159`. Half-net contrasts were respectively `[-0.513226916, -0.621475472, -0.621301953]` for depletion 0.763–0.932 and `[-1.729129690, -0.621475485, -0.621184274]` for depletion 0.71–0.87. These net shifts and the wide replicate errors make the small-net output insufficient for a marginal preference claim.

The ten bounds and distribution types match the release `cosmomc/fgas.ini`: four truncated Gaussians are `fgas_rslope` (center 0.390, sigma 0.024, bounds 0–0.9), `fg_Mtot_rslope` (1.065, 0.016, 0–2), `fg_lenssys` (0.956, 0.090, 0.01–1.99), and `fg_lenssysev` (−0.090, 0.030, −0.2–0.2). The six remaining parameters are uniform over their `fgas.ini` bounds: `U_gas_1` −0.05–0.05; `fgas_scatter` 0–0.5; `fg_Mscaling` −1–1; `fg_cal` 0–2; `fg_calev` −0.05–0.05; and `fg_calscat` 0.0001–1.

## Assessment and objections

The parser/runtime, finite-estimate, shared-design, prior, changed-link, and frozen-blob checks pass for the stated revision and domain. The independently coded jackknife matches the implementation. The numerical precision remains weak: four scrambled replicates yield a maximum estimated standard error of 1.32 and a largest half-to-full shift of 0.83. Do not infer a model preference, absolute adequacy, or robust marginalized score from this control. A larger registered net and more independent scrambles are required before using the integral for a consequential score. The link audit did not validate heading fragments or reference-style links.

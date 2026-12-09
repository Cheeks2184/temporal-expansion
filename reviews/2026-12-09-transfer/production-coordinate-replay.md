# Frozen production-coordinate replay

Replay scope: commit `75ad354b352ea62ada27042bfd9cbfd2782bd932`, archived with `git archive --format=tar 75ad354 | tar -xf - -C /tmp/temporal-sampler-replay-75ad354.dqLP0B` (tree `0c5cb41a2d9f7c90b05443f3804ec1cb36aaa2a8`). The author release is commit `759723f51e236f1932648fbe32bd86b207694196`; its proposal checksum matches the pinned `aaf6f6e83afdebae2929d505189d852a44083e1344ff481a7dcfa509df0c0911`. Runtime: Python 3.12.3, NumPy 2.5.5, SciPy 1.18.1. The registered control is `predictions/restricted-cluster-gas.md:36`; implementation is `experiments/cluster_importance_draws.py:29-117`.

## Draws and importance weights

An independently written PCG64 replay for seed 5110 generated the 2,048 mixture uniforms, 2,048×10 standard normals and 2,048 chi-square variates in the registered order. Its `<1/4` normal branch selected 505 rows and the Student branch selected 1,543; all transformed rows matched `draw_replicate` bit-for-bit. Across the 16 seeds the branch counts were 8,199 normal and 24,569 Student rows. Independently normalized SciPy standard-normal and multivariate-Student mixture densities gave a maximum absolute log-weight difference of `2.49e-14` (required `<1e-9`). The full control covered seeds 5110–5125, all 32,768 draws: maximum density-check error `2.84e-14`, maximum log weight `1.3852909254 < ln(4)`, minimum `-366.1455383`; all weights were finite and untruncated.

The ordinary importance estimates for `(E[w], E[w·mean(z²)])`, whose targets are both one, were `(1.00100698, 0.99847089)` at 1,024 points with between-replicate SE `(0.01558399, 0.01471093)`, and `(1.00190113, 1.00218886)` at 2,048 with SE `(0.01126934, 0.01150618)`. No self-normalization was used.

## Bounded Gaussian tails and endpoints

I compared every generated bounded-Gaussian coordinate to an independent inverse obtained by bracketing and solving the lower or survival **log** tail with SciPy `log_ndtr`/`brentq`. This avoids `truncnorm.ppf/isf`'s loss of accuracy in the most extreme tails: direct SciPy `isf` differed by as much as `0.0988` in physical units (`0.1102` of a prior width) on this sample, so it was not used as the tail oracle. The independent root and production transform agreed within `2.22e-16` physical units overall (within `2.78e-16` prior widths). For the 131,008 coordinates at least `1e-8` of a width from a bound, the largest forward lower/survival log-tail error was `5.132e-9`, below the registered `1e-6` limit. Signs were handled correctly: 23 positive-tail rows had ordinary `ndtr(z)` round to one, while the survival-log path remained available; no lower CDF rounded to zero.

There were 14 exact bounded-Gaussian endpoints for `fg_lenssysev` (12 low, 2 high), and no premature-rounding failures against the first inward float. Another 50 `fg_lenssysev` values were non-endpoint but within `1e-8` of the width from a bound. At the closest one (`seed=5119`, `z=-8.55004`, distance `9.02e-16` widths), the stored physical float's `truncnorm.logcdf` round trip differed from the input log tail by `0.04295`; the independently solved continuous quantile agrees with the stored coordinate to floating-point precision. This is loss of tail resolution in the rounded physical coordinate; the registered strict round-trip gate excludes this sub-threshold region, and endpoint handling passed. Uniform-coordinate endpoint counts and rounded distances were also retained by the control; largest rounded uniform distance was `6.82e-18` physical units.

These are sampler and coordinate controls only. No cluster joint likelihood, evidence contrast, or cosmology score was computed, so this replay gives no sign for a production model preference.

## Required validation

- `/home/joshua/.cache/uv/archive-v0/VWC76yHoYIbxzXuD/bin/python -m experiments.cluster_importance_draws /tmp/temporal-fgas-759723f` from the clean archive: PASS; all 16 registered replicates and controls completed.
- `/home/joshua/.cache/uv/archive-v0/VWC76yHoYIbxzXuD/bin/python -m unittest discover -s tests` from the clean archive: PASS; 71 tests.
- `git diff --exit-code 1c733e5..75ad354 -- predictions/desi-five-year.md` from the source worktree: PASS; no diff. Both commits resolve that file to blob `1c372278eb5a5de93fddbf45fbec2a03cbb4b1b6` (file SHA-256 `7047e522e65232718e44e218ebc1805d010c06058a6e7f1fe1e30b9b432697cd`).
- Resource check: app-t3code slice was `1436/2769` PIDs before replay and `1414/2769` after tests; `pids.events max` remained `30487153`, and `memory.events` retained `oom=0`, `oom_kill=0`, `oom_group_kill=0`. Available memory was 8.3 GiB initially and 8.2 GiB after checks. No PID denial or OOM occurred.

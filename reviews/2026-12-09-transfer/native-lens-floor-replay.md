# Native lens floor and exact revision replay

**Question and decision-changing result.** This replay checks the computational support for the narrow-scatter, per-draw native lens response in [note 297](../../research/297-cluster-shell-geometry.md). A center mismatch, any per-lens floor error, or any summed error at the registered `10⁻⁶` tolerance would require correcting that record. This is a fixed-control replay; it does not calculate a marginalized evidence score or change empirical, predictive, or explanatory judgments.

## Revision and release

I ran a clean Git archive of `afd9f9ac7fc879e153bca2b0e2f78f1ec3cc0705` (the shared checkout's `HEAD`) at `/tmp/te-cluster-floor-afd9f9a`. The author release at `/tmp/temporal-fgas-759723f` was clean at `759723f51e236f1932648fbe32bd86b207694196`, the revision pinned by the [input manifest](../../data/restricted-cluster-inputs.json). I checked all 49 manifest entries against the release: byte length, SHA-256, and Git blob ID matched. The catalog parser found 44 objects and 12 lens systems.

The native executable compiled in C++98 mode without modifying the author library. All Python runs below used single-thread limits for OpenBLAS, OpenMP, MKL, and NumExpr.

## Native paired-draw centers

For each endpoint and each registered shared vector (`point=0` central, `point=1` displaced), the driver compared the release's mixture log likelihood at the released mass centers with the paired-draw reconstruction. All twelve lenses were finite. Maximum absolute differences were:

| Geometry | Point | Maximum center difference |
| --- | ---: | ---: |
| Vacuum | 0 | `1.776356839e-15` |
| Vacuum | 1 | `4.440892099e-15` |
| Restricted | 0 | `1.776356839e-15` |
| Restricted | 1 | `1.776356839e-15` |

## Direct integration at the scatter floor

At scatter `0.0001`, I checked the central shared vector at offsets `−0.2`, `0`, and `+0.2` for both endpoints. The native conditional mass integrals use Gauss–Legendre orders 48 and 96; the independent per-draw probability integral uses order 48. Each error column reports the maximum absolute individual-lens error and the absolute error in the twelve-lens sum. The unchanged registered tolerance is `10⁻⁶` for both.

| Geometry | Offset | Native order-96 log sum | Refinement: max / sum | Probability reference: max / sum | Result |
| --- | ---: | ---: | ---: | ---: | --- |
| Vacuum | −0.2 | −105.171419745744 | `8.3844e-13 / 4.5954e-12` | `6.2306e-12 / 1.5588e-11` | Pass |
| Vacuum | 0 | −99.991736912194 | `7.6028e-13 / 3.1672e-12` | `1.3946e-11 / 6.8514e-12` | Pass |
| Vacuum | +0.2 | −107.224810013895 | `1.2186e-12 / 3.5696e-12` | `1.8492e-11 / 3.4821e-11` | Pass |
| Restricted | −0.2 | −105.357432845492 | `8.1890e-13 / 3.3618e-12` | `5.1976e-11 / 1.4164e-10` | Pass |
| Restricted | 0 | −100.027420334913 | `8.8285e-13 / 3.6797e-12` | `1.3847e-10 / 5.8768e-11` | Pass |
| Restricted | +0.2 | −106.976774329503 | `1.7089e-12 / 3.4786e-12` | `2.7638e-10 / 4.2099e-10` | Pass |

The largest floor-reference discrepancy was `2.7638e-10` per lens and `4.2099e-10` in the sum, both at restricted `+0.2`. The largest refinement discrepancy was `1.7089e-12` per lens; all six refinement sums were at most `4.5955e-12`. There were no precision failures.

## Registered integral and regression checks

The existing [native lens integral](../../experiments/cluster_native_lens_integral.py) ran for both endpoints and both shared vectors. Its composite 16-panel rules at orders 12 and 24 were compared with the independent probability integral at order 48. The table gives log sums and maximum individual / summed absolute errors; all four rows pass the registered `10⁻⁶` checks.

| Geometry | Point | Native log sum | Refinement max / sum | Order-48 reference max / sum |
| --- | ---: | ---: | ---: | ---: |
| Vacuum | 0 | −98.863153569424 | `2.0215e-12 / 1.9993e-12` | `4.3086e-08 / 7.8705e-08` |
| Vacuum | 1 | −101.023883949125 | `1.4220e-11 / 1.4153e-11` | `4.0279e-08 / 8.3793e-08` |
| Restricted | 0 | −98.893025250140 | `2.0250e-13 / 1.8208e-13` | `4.1312e-08 / 7.6324e-08` |
| Restricted | 1 | −100.974837653739 | `1.0845e-12 / 1.0734e-12` | `3.8611e-08 / 8.1046e-08` |

The registered independent control `finite_crossing_work` also passed: at `s=4`, energy and work were both `0.0162535894815` (residual `1.39e-17`, refinement `4.73e-15`); at `s=8`, both were `0.0325912366873` (residual `2.78e-16`, refinement `4.64e-14`). The documented unittest discovery passed all 71 tests in 1.773 seconds.

## Commands and workspace checks

Commands ran serially from `/tmp/te-cluster-floor-afd9f9a`:

```sh
g++ -O2 -std=gnu++98 -I"/tmp/temporal-fgas-759723f/src" \
  experiments/cluster_native_control.cpp \
  /tmp/temporal-fgas-759723f/src/{clusters,fgas,lensing,wrapper,xray,ConfigFile}.cpp \
  -o /tmp/te-cluster-control-afd9f9a

env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 \
  /tmp/d42-camb-review/bin/python -m experiments.cluster_native_lens_floor \
  /tmp/temporal-fgas-759723f /tmp/te-cluster-control-afd9f9a
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 \
  /tmp/d42-camb-review/bin/python -m experiments.cluster_native_lens_integral \
  /tmp/temporal-fgas-759723f /tmp/te-cluster-control-afd9f9a
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 \
  /tmp/d42-camb-review/bin/python -m experiments.finite_crossing_work
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 \
  /tmp/d42-camb-review/bin/python -m unittest discover -s tests -q
```

The required C++ build, all three experiment commands, and unittest discovery exited successfully. I checked the local Markdown targets in this report against the archive and current checkout; no targets were missing. The frozen forecast inputs retain the same blobs in this revision, current `main` (`2997a6e9f5d7bc32f2c74d672f37ff132d1fb671`), and `e2f837d`: `predictions/desi-five-year.md` (`1c372278eb5a5de93fddbf45fbec2a03cbb4b1b6`), `predictions/desi-five-year-curves.json` (`386429776df156e93a806f24384d3ae38a3d3f8f`), and `experiments/five_year_distances.py` (`9d684246bef4673e108e394ca6d56a0921d5d27a`).

Before execution, the enclosing `app-t3code.slice` had `pids.current=1183` (`1191` on the immediate pre-launch read), `pids.max=2769`, and `pids.events max=30487153`; `memory.events` had `oom=0`, `oom_kill=0`, and `oom_group_kill=0`. Available RAM was 8.9 GiB and `/tmp` had 9.9 GB free. The process list showed other long-running app workers but no concurrent cluster numerical run. After all checks, `pids.current=1185`, the PID and OOM counters were unchanged, available RAM was 9.2 GiB, and free disk remained 9.9 GB. No process denial, OOM, or T3 blocker occurred.

**Disposition.** The note 297 per-draw native floor response and existing lens-integral controls reproduce at the pinned release and this exact archive revision. Every registered per-lens and summed check passes; no score or physical conclusion is inferred.

# Computational release replay at `6d5d577`

**Assignment and scope.** Test sub-agent: GPT-6 Luna, xhigh. This is a computational release check of registered notes [436](../../research/436-velocity-covariance-reach.md), [437](../../research/437-combined-clock-radiation.md) and [438](../../research/438-lepton-compensated-launch.md), not a scientific adjudication. No production files were edited and no commit was made. Only this review was authored.

## Inputs and replay trees

- Source revision: `6d5d577fc015f385708aca3ec1703848db6d6dcf`.
- Fresh source came from `git archive --format=tar 6d5d577fc015f385708aca3ec1703848db6d6dcf | tar -xf - -C "$REPLAY_DIR"`; the archive stream SHA-256 is `e1335faa9cde5a877ba8050b04d21d6ed5daef7af65b1c466933a312c1117e53`.
- Supplied CLASS v3.3.4 archive: `/tmp/temporal-class-334/release.tgz`, SHA-256 `35f2599f0eaa680d2f8198ddb7f70099df7c00a6c04f239c142cd8f3c420545c`.
- The prebuilt CLASS binary for 436 was `/tmp/temporal-class-334/class_public-3.3.4/class`, SHA-256 `5d1c5ed64e620195068c38e94a03e6fc52f2bc2c16bd0e60a66566a95a5db727`.
- Driver fingerprints: `experiments/velocity_covariance_reach.py` `ea96bb3980950d2eb0dc4d71d2236066c2edab7c4abb51d382f944af8a64cde4`; `experiments/combined_clock_radiation.py` `528edec09e5604e8efd78305299261273c35e2c4e621bd2ec45bf1b8e6e2341f`; `experiments/lepton_compensated_launch.py` `6a1b5736abd240ae057746fc861a895759415fef63e54f5e7f57791242ada107`.
- One numerical-library thread was enforced with `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1`. Python was `/tmp/d42-camb-review/bin/python`, version 3.12.3.

## Registered replays

**436 — velocity covariance.** From the fresh archive tree, ran:

```sh
/tmp/d42-camb-review/bin/python -m experiments.velocity_covariance_reach /tmp/temporal-class-334/class_public-3.3.4/class
```

Exit 0. The coarse/fine rank-three power ceilings were `0.0545140236` and `0.0545057008`; the necessary ranks for 50% power were 11,940 and 11,984. The fine-grid power ratios and rms values reproduce the registered table to its printed precision.

**437 — complete Hessian response.** Ran:

```sh
/tmp/d42-camb-review/bin/python -m experiments.combined_clock_radiation
```

Exit 0. All six registered mode/initial-column derivatives returned `resolved=True`. The largest refinement change was `6.9906053168e-11`; the largest constraint/continuity residual was `3.5971226e-14`. Printed base values and derivatives match the registered table to rounding.

**438 — compensated launch.** Extracted the supplied archive into a fresh tree, then applied these three patches in order with `patch -p1 --batch --forward`:

1. `class-v3.3.4-lapse.patch`, SHA-256 `3f8904922b8a79d0693f120c98900399efaadccb7b66f2c501d3416b90bd1fce`.
2. `class-v3.3.4-lepton-shape.patch`, SHA-256 `1df25de85077d464d67f982c00cf715e0eec2375b7e753d6fef7f69908c24f38`.
3. `class-v3.3.4-lepton-compensation.patch`, SHA-256 `a9d8ce87518a25b1ac5b89115f07fc8997d7ae9f94d433a014f8b912cdeb829e`.

All patches applied. The last patch reported one successful hunk with fuzz 1 at source line 5386. Built with the requested serial command:

```sh
make -j1 class
```

Build exit 0; resulting binary SHA-256 `32f358db6b0c9b65acd8c7c974f1570ba48b2c88fbf4743693cb92216c408293`. The build log contains one compiler warning in CLASS `snprintf` output-title sizing; it did not prevent the build.

Then ran:

```sh
/tmp/d42-camb-review/bin/python -m experiments.lepton_compensated_launch /tmp/temporal-class-438.gqLj6Z/class_public-3.3.4/class
```

Exit 0. Both registered compensated-launch decisions passed. The rolling and vacuum compensated-to-uncompensated Weyl shift ratios were `0.0002897367` and `0.0003603648`; the midpoint residuals were at most `5.04e-11`. Maximum relative density errors were `3.8758e-5` (rolling) and `3.8843e-5` (vacuum), within the registered bound.

## Test workflow and Lean

- `python -m unittest discover -s tests -v` passed all 77 tests (1.744 s). The workflow’s repeated unittest discovery also passed all 77 (1.764 s).
- Ran every Python command in `.github/workflows/research.yml` serially. All 29 experiment commands and both unittest runs passed. The workflow’s exact `python -m pip install sympy==1.14.0` command could not run because this Python environment has no `pip` module. SymPy 1.14.0 was already available from uv’s cache; `uv pip install --python /tmp/d42-camb-review/bin/python --offline sympy==1.14.0` succeeded, and the remaining workflow commands passed. No network install was needed.
- The clean archive has no Lean package dependencies (`lake-manifest.json` has an empty package list). `lake build` passed with Lean 4.32.1 and built all seven declared modules. The CI commands `lake env leanchecker Lattice`, `Dust`, `Burst` and `Kinetic` each exited 0.
- Frozen DESI files match their HEAD blobs byte-for-byte: `predictions/desi-five-year.md` `1c372278eb5a5de93fddbf45fbec2a03cbb4b1b6`; `predictions/desi-five-year-curves.json` `386429776df156e93a806f24384d3ae38a3d3f8f`; `experiments/five_year_distances.py` `9d684246bef4673e108e394ca6d56a0921d5d27a`.

## Resource and workspace record

The enclosing cgroup was `/sys/fs/cgroup/user.slice/user-1000.slice/user@1000.service/app.slice/app-t3code.slice`. At replay start: `pids.current=653`, `pids.max=2769`, `pids.events max=30487153`; `memory.current=7052124160`, `memory.max=max`; `memory.events high=65693685`, with `max=0`, `oom=0`, `oom_kill=0`, `oom_group_kill=0`. At completion: `pids.current=673`, the PID event count was unchanged; `memory.current=6744371200`, and every memory event counter was unchanged. No new PID denial or OOM event was observed. Available disk was 6.7 GB initially and 6.6 GB after the CLASS build.

The initial checkout already had a deleted review and an untracked combined-Hessian review. Concurrent repository work later changed the visible status: the combined-Hessian file ceased appearing as untracked, and `experiments/class-v3.3.4-lepton-stream-output.patch`, `experiments/lepton_streaming_integral.py` and `research/440-lepton-streaming-integral.md` appeared as untracked. These files and the pre-existing deletion were left untouched. The only file written for this assignment is this review.

**Disposition.** The registered calculations and applicable release checks replayed successfully within the declared scopes. The sole workflow exception was using cached uv offline installation because the task Python lacks `pip`; the stated package version was verified. These outputs confirm computational reproduction only; the notes retain their scientific assumptions, domains and open qualifications.

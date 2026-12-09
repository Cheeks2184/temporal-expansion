# Clean-archive replay: cluster density and thermal/tube controls

## Scope and revisions

Each checkpoint was unpacked with `git archive` into a disposable directory without creating a worktree. The tested trees were:

| Revision | Commit | Tree | Archive |
| --- | --- | --- | --- |
| Initial checkpoint | `d2174bf6fa56d04fa440f3c9658558b1bf4893bb` | `45181b2d9f92b4b01c2a077ff50efe4b66fd420e` | `/tmp/temporal-replay-d2174bf.uwVCo7` |
| Density correction | `55f3cc4b42039a18939140477799b581d1426488` | `e90aa840ae0c841cd086fd478486b7511284d255` | `/tmp/temporal-replay-55f3cc4.LcDxCg` |
| Gas-normalization control | `3999c10ab03b307f371206cff42884b12b7ab625` | `b143ace47f978ff6dc378bfac608119d99ce6bb6` | `/tmp/temporal-replay-3999c10.rpiYZi` |

Input release: `/tmp/temporal-fgas-759723f` (8.1 MiB). The auxiliary interpreter was Python 3.12.3; numerical jobs used OMP, OpenBLAS, MKL, and NumExpr thread counts of one.

Before each numerical job, `app-t3code.slice` had `TasksMax=2769`, with `TasksCurrent` between 1029 and 1055; available memory was about 9–10 GiB and `/tmp` had 11 GiB free. The `pids.events` `max` counter stayed at 30487153 and all OOM counters stayed zero from baseline through final check. No competing numerical job, process-creation denial, or T3 execution block was observed.

## Density integration

At `d2174bf`, the default spacing was 0.01. From the initial archive, this command completed all 108 controls but failed its registered 0.001 maximum-error criterion:

`OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 /tmp/d42-camb-review/bin/python -m experiments.cluster_calibration_density /tmp/temporal-fgas-759723f`

The global maximum absolute log error was 0.0112040392. Per-lens maxima were:

| Lens | Maximum absolute log error | Worst scatter | Worst offset | Result at 0.001 |
| --- | ---: | ---: | ---: | --- |
| a2204 | 0.00168892692 | 0.0001 | -0.2 | Fail |
| rxj1347.5-1145 | 0.0112040392 | 0.0001 | +0.2 | Fail |
| rxj2129.6+0005 | 0.00114375347 | 0.0001 | +0.2 | Fail |
| Other nine lenses | each < 0.001 | — | — | Pass |

All 108 controls ran; none were skipped. The module raised `ValueError` after reporting the global criterion failure.

At `55f3cc4`, the default is 0.001 (`experiments/cluster_calibration_density.py:81-86`). This fresh-archive run passed:

`time -p env OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 /tmp/d42-camb-review/bin/python -m experiments.cluster_calibration_density /tmp/temporal-fgas-759723f`

It completed 108/108 controls in 44.98 s. The maximum absolute log error was 0.000170778274 at rxj1347.5-1145, scatter 0.0001, offset +0.2. All 12 per-lens maxima were below 0.001. This worst point is also the old 0.01-spacing maximum, reduced by 65.6×. The density module is byte-identical between `55f3cc4` and `3999c10`, so this result applies to the latter as well.

## Unit suite

The exact command in each archive was `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v`:

- `/tmp/temporal-replay-d2174bf.uwVCo7`: 71 tests passed in 1.729 s.
- `/tmp/temporal-replay-55f3cc4.LcDxCg`: 71 tests passed in 1.710 s.
- `/tmp/temporal-replay-3999c10.rpiYZi`: 71 tests passed in 1.709 s.

## Independent 311 and 310 numerical controls

A disposable script at `/tmp/te_replay_d2174bf_controls.py`, run from `/tmp/temporal-replay-d2174bf.uwVCo7` with `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 python3 /tmp/te_replay_d2174bf_controls.py`, independently sampled the tube ratio over 4,001 energies and minimized over the charge-to-energy fraction. For an energy doubling it found `M/e=0.666666666667`, spread `1.1249999956` versus the sharp `9/8=1.125`, and relative radius `0.0588235275` versus `1/17=0.0588235294`. The numerical controls took 0.60 s. This checks the bound in `research/311-charged-tube-clock.md` (finite-range minimax result).

The same script numerically integrated Bose/Fermi free-energy factors with 4,000 Simpson panels on `[0,50]`, then maximized `F+τS` at fixed `S=1` for `d0=3`, `dB=2`, and `dF=4`. At `q=0`, the computed `U=0.483670067225` differed from the stated formula `0.483670068622` by `−2.89×10⁻⁹` relative. At `m/τ∞=30`, `U=0.684408040005` differed from the neutral-only limit `0.684408040009` by `−6.31×10⁻¹²` relative. This checks both limits in `research/310-thermal-capture-at-fixed-entropy.md` (fixed-entropy thermal energies).

## Frozen DESI files and optional runtime replay

The frozen prediction Markdown, curve JSON, evaluator, and imported `experiments/mixed_cmb.py` helper have identical Git blob IDs at `2238021`, `d2174bf`, `55f3cc4`, and `3999c10`:

- `predictions/desi-five-year.md`: `1c372278eb5a5de93fddbf45fbec2a03cbb4b1b6`
- `predictions/desi-five-year-curves.json`: `386429776df156e93a806f24384d3ae38a3d3f8f`
- `experiments/five_year_distances.py`: `9d684246bef4673e108e394ca6d56a0921d5d27a`
- `experiments/mixed_cmb.py`: `2e52a903a3bb220104d871591861a5e0c3d3acf3`

The evaluator ran in the `d2174bf` archive at all seven frozen illustrative redshifts for all three models (21 rows):

`OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 /tmp/d42-camb-review/bin/python -m experiments.five_year_distances`

The supplied runtime reports CAMB 1.6.6, while the forecast scope names CAMB 2.0.5. At z=0.51 this optional runtime returned vacuum `(D_M/r_d,D_H/r_d)=(13.335637,22.564859)`, lapse `(13.323023,22.492240)`, and CPL `(13.268555,22.377049)`; these differ slightly from the rounded Markdown values. The frozen file blobs are verified against `2238021`; this runtime output is not claimed as a CAMB 2.0.5 reproduction.

## Gas-normalization controls

At `3999c10`, this command passed with no score calculation:

`time -p env OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 /tmp/d42-camb-review/bin/python -m experiments.cluster_gas_normalization /tmp/temporal-fgas-759723f`

It took 0.74 s and ran 24 normalization-integral controls: 12 per geometry. Both floor lower bounds exceed the 0.001 floor:

| Geometry | Floor lower bound | Integral controls | Maximum absolute log error |
| --- | ---: | ---: | ---: |
| induced | 0.10601480 | 12 | 3.31112915×10⁻¹² |
| vacuum | 0.10538798 | 12 | 2.48689958×10⁻¹² |

These controls are implemented in `experiments/cluster_gas_normalization.py:80-141`. No controls were skipped. No cosmological score was run, as instructed.

## Outcome

The d2174bf calibration-density check fails at spacing 0.01; the correction in 55f3cc4 passes at 0.001. The full 71-test suite passes at each tested revision. The 310/311 controls and the 3999c10 gas floor and normalization checks pass. Frozen DESI blobs match the 2238021 baseline. The only runtime qualification is CAMB 1.6.6 for the optional evaluator run.


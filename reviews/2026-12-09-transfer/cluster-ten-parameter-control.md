# Cluster ten-parameter and endpoint calibration replay

## Assignment and scope

Routine execution of the requested controls at commit `601c3224a599c4eae4ddfdc5ad14a1c8cc633e0f`: create a clean temporary Git archive, run the full unittest suite, build the native cluster control against the pinned local fgas release, run the ten-parameter gas/lens normalization control, and run vacuum and induced calibration-density endpoint controls serially at spacing 0.001. No model evidence scores were calculated or reported.

The archive source was commit `601c3224a599c4eae4ddfdc5ad14a1c8cc633e0f` (parent `b5728133394d58cf009739e1bc63ccaa554db484`), extracted to `/tmp/te-cluster-ten-parameter-601c322`. The pinned release was `/tmp/temporal-fgas-759723f`; Python was `/tmp/d42-camb-review/bin/python`. The native executable was `/tmp/te-cluster-control-601c322`. The shared checkout had pre-existing edits to `STATUS-HISTORY.md`, `STATUS.md`, `literature/README.md`, a deletion of `reviews/2026-12-08-primary-fit/explanation.md`, and an untracked `reviews/2026-12-09-transfer/attractor-and-publication.md`; these were left untouched.

## Commands and outcomes

The first archive extraction attempt failed because its destination directory did not yet exist (`tar: ... Cannot open: No such file or directory`). Creating the directory and repeating the extraction succeeded. This was a setup issue; it did not involve source or data. The successful command was:

```sh
mkdir -p /tmp/te-cluster-ten-parameter-601c322
git archive 601c3224a599c4eae4ddfdc5ad14a1c8cc633e0f | tar -x -C /tmp/te-cluster-ten-parameter-601c322
```

All Python work used one numerical thread per library. The unittest command was:

```sh
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 \
  /tmp/d42-camb-review/bin/python -m unittest discover -s tests
```

Result: **71 tests passed**, 1.694 s, exit status 0.

Native control build:

```sh
g++ -O2 -std=gnu++98 -I"/tmp/temporal-fgas-759723f/src" \
  experiments/cluster_native_control.cpp \
  /tmp/temporal-fgas-759723f/src/{clusters,fgas,lensing,wrapper,xray,ConfigFile}.cpp \
  -o /tmp/te-cluster-control-601c322
```

Result: compiled successfully, exit status 0.

Ten-parameter control:

```sh
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 \
  /tmp/d42-camb-review/bin/python -m experiments.cluster_gas_normalization \
  /tmp/temporal-fgas-759723f --native-control /tmp/te-cluster-control-601c322
```

It completed for both trained endpoints. Values below are the Python control's gas, lens and joint log-likelihood terms; the final column is the maximum absolute Python/native difference across the registered ten-coordinate comparison:

| Endpoint | Gas | Lens | Joint | Maximum absolute Python/native difference |
| --- | ---: | ---: | ---: | ---: |
| Vacuum | 40.957064132696 | −69.718303755549 | −28.761239622853 | 1.38×10⁻¹¹ |
| Induced | 40.064709818365 | −69.660919432371 | −29.596209614005 | 8.35×10⁻¹¹ |

Calibration-density controls, each run serially:

```sh
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 \
  /tmp/d42-camb-review/bin/python -m experiments.cluster_calibration_density \
  /tmp/temporal-fgas-759723f --endpoint vacuum --spacing 0.001

env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 \
  /tmp/d42-camb-review/bin/python -m experiments.cluster_calibration_density \
  /tmp/temporal-fgas-759723f --endpoint induced --spacing 0.001
```

Each endpoint evaluated 108 controls (12 lenses × 3 scatter values × 3 offsets). The registered maximum absolute log-error threshold is 0.001. Both endpoints passed:

| Endpoint | Controls | Maximum absolute log error | Worst control | Outcome |
| --- | ---: | ---: | --- | --- |
| Vacuum | 108 | 0.000112188873 | `rxj1347.5-1145`, scatter 0.0001, offset +0.2; signed error +0.000112188873 | Pass |
| Induced | 108 | 0.000198536288 | `rxj1347.5-1145`, scatter 0.0001, offset +0.2; signed error +0.000198536288 | Pass |

The table gives each lens's maximum absolute error across its nine controls at that endpoint. Signed error and the control location are shown so the direction and setting of each per-lens extremum are preserved.

| Lens | Vacuum max error (scatter, offset; signed error) | Induced max error (scatter, offset; signed error) |
| --- | --- | --- |
| `rxj1347.5-1145` | 0.000112188873 (0.0001, +0.2; +0.000112188873) | 0.000198536288 (0.0001, +0.2; +0.000198536288) |
| `a2204` | 8.8471527×10⁻⁶ (0.0001, −0.2; +8.8471527×10⁻⁶) | 2.12343761×10⁻⁵ (0.0001, −0.2; +2.12343761×10⁻⁵) |
| `rxj2129.6+0005` | 7.25151365×10⁻⁶ (0.0001, +0.2; +7.25151365×10⁻⁶) | 2.00457635×10⁻⁵ (0.0001, +0.2; +2.00457635×10⁻⁵) |
| `a1835` | 5.19824504×10⁻⁶ (0.0001, −0.2; +5.19824504×10⁻⁶) | 3.40376539×10⁻⁶ (0.0001, −0.2; +3.40376539×10⁻⁶) |
| `macs1115.8+0129` | 2.83706758×10⁻⁶ (0.0001, −0.2; +2.83706758×10⁻⁶) | 3.1546085×10⁻⁶ (0.0001, −0.2; +3.1546085×10⁻⁶) |
| `ms2137.3-2353` | 2.21538439×10⁻⁶ (0.0001, 0.0; −2.21538439×10⁻⁶) | 1.13482533×10⁻⁶ (0.17, 0.0; −1.13482533×10⁻⁶) |
| `macs1532.8+3021` | 2.02488528×10⁻⁶ (0.0001, 0.0; −2.02488528×10⁻⁶) | 2.98238366×10⁻⁶ (0.0001, 0.0; −2.98238366×10⁻⁶) |
| `macs1720.2+3536` | 2.01530624×10⁻⁶ (0.0001, +0.2; −2.01530624×10⁻⁶) | 1.62665484×10⁻⁶ (0.0001, +0.2; −1.62665484×10⁻⁶) |
| `macs1423.8+2404` | 1.40140684×10⁻⁶ (0.0001, +0.2; −1.40140684×10⁻⁶) | 6.83459885×10⁻⁷ (0.0001, +0.2; −6.83459885×10⁻⁷) |
| `macs1621.3+3810` | 1.34369976×10⁻⁶ (0.0001, +0.2; +1.34369976×10⁻⁶) | 1.21766186×10⁻⁶ (0.17, +0.2; −1.21766186×10⁻⁶) |
| `macs1427.2+4407` | 1.26738429×10⁻⁶ (0.0001, 0.0; −1.26738429×10⁻⁶) | 1.2687273×10⁻⁶ (0.0001, 0.0; −1.2687273×10⁻⁶) |
| `macs0429.6-0253` | 1.1636925×10⁻⁶ (0.0001, +0.2; −1.1636925×10⁻⁶) | 1.48555671×10⁻⁶ (0.0001, +0.2; −1.48555671×10⁻⁶) |

## Resource checks and limitations

Before each of the five jobs (unittest, native build, ten-parameter control, and the two endpoint calibration runs), the enclosing `app-t3code.slice` was checked along with available RAM, `/tmp` free space, and active Python/compiler/cluster jobs. The PID-denial counter remained `pids.events max=30487153` throughout, matching the supplied baseline; `pids.max=2769`. `memory.events` remained `oom=0`, `oom_kill=0`, and `oom_group_kill=0` (with `max=0`). Available RAM was 9.2–9.3 GiB and `/tmp` had 11 GiB free. No new denial, OOM, or T3 execution block occurred. Other pre-existing Python services were observed and left untouched.

These are software regression and numerical-accuracy controls for the pinned release, archive commit, nuisance point, endpoint geometries and grid spacing. They do not establish empirical adequacy, compare cosmological evidence, or assess any model's evidence score. The ten-parameter command reports the maximum native/Python discrepancy, not each internal coordinate's separate residual. Calibration logs were captured under `/tmp/te-cluster-cal-{vacuum,induced}-601c322.log`; the per-lens table above records the worst of each lens's nine logged controls.

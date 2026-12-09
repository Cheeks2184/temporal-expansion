# Clean archive regression replay: crossing, walls, and native gas

## Assignment and scope

Replayed commit `608ebe7f60426c7d24f427e021c0dc266edbb813` (base `84bd85c1cab0b13dfcca9e748f8225e1e4bb10b5`) from a fresh `git archive` extracted to `/tmp/te-transfer-replay.QPxpxp`. The native cluster source was the pinned release `/tmp/temporal-fgas-759723f`; Python was `/tmp/d42-camb-review/bin/python`. This pass checks software regression, the native gas normalization controls, two dimensionless quadratures and one complex inverse-metric identity. It does not score cosmological evidence or change an empirical, predictive or explanatory judgment.

The decision-sensitive records are the computational support for the cluster gas comparison in notes 296–297 and the conditional calculations in notes 323–324. A failed test, a gas integral outside its `10⁻⁶` gate, a quadrature discrepancy beyond rounding, or an inverse-metric sign mismatch would require correcting those records. All requested checks passed.

## Commands and results

Commands ran serially from the clean archive. Python numerical libraries were restricted to one thread:

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 BLIS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 \
  /tmp/d42-camb-review/bin/python -m unittest discover -s tests -q

g++ -O2 -std=gnu++98 -I"/tmp/temporal-fgas-759723f/src" \
  experiments/cluster_native_control.cpp \
  /tmp/temporal-fgas-759723f/src/{clusters,fgas,lensing,wrapper,xray,ConfigFile}.cpp \
  -o /tmp/te-cluster-control-608ebe7f-clean

/tmp/te-cluster-control-608ebe7f-clean \
  /tmp/temporal-fgas-759723f/data/fgas.dat --release-centers --all-nuisance-control

OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 BLIS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 \
  /tmp/d42-camb-review/bin/python -m experiments.cluster_gas_normalization \
  /tmp/temporal-fgas-759723f --native-control /tmp/te-cluster-control-608ebe7f-clean

OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 BLIS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 \
  /tmp/d42-camb-review/bin/python -m experiments.cluster_native_gas_integral \
  /tmp/temporal-fgas-759723f /tmp/te-cluster-control-608ebe7f-clean
```

The suite passed all **71 tests**. The C++ control compiled successfully. Its all-nuisance point (index 2) returned native gas, lens and joint log terms `18.458298129260`, `−69.402044991755` and `−50.943746862495`; changing the reference shear efficiency from 1 to 0.8 left the joint term unchanged at printed precision.

The existing trained-geometry all-nuisance comparison passed at both endpoints:

| Endpoint | Gas | Lens | Joint | Max native/Python difference |
| --- | ---: | ---: | ---: | ---: |
| Vacuum | 40.957064132696 | −69.718303755549 | −28.761239622853 | 1.38×10⁻¹¹ |
| Induced | 40.064709818365 | −69.660919432371 | −29.596209614005 | 8.35×10⁻¹¹ |

The new native gas module completed its 24 conditional integrals (two geometries × two nuisance settings × two depletion intervals × three normalization widths). Across the four endpoint/settings batches, the maximum native quadratic residual was `1.82×10⁻¹²`, the maximum order-160/order-320 refinement difference was `3.36×10⁻¹²`, and the maximum difference from the separate analytic normalizer was `4.46×10⁻¹¹`. Each is below the registered `10⁻⁶` tolerance.

## Independent dimensionless checks

Using adaptive improper-integral quadrature for note 323, I evaluated

```text
2π ∫₀∞ q² exp(−πq²) / (1 + √(1 + exp(−πq²))) dq
```

as `0.232264216531` (estimated absolute quadrature error `2×10⁻¹³`). This differs from the referee's rounded `0.23226422` by `−3.47×10⁻⁹`.

For the note 324 minus-metric trial with `ε=1`, writing `x=z/v` gives

```text
I = ∫₋₁¹ (1−x²) / √(1 + 2(1−x²)²) dx = 0.891281514595.
```

Dividing by the calibrated constituent-tension sum `4/3` gives `I/(4/3) = 0.668461135946`, differing from the referee's rounded `0.66846114` by `−4.05×10⁻⁹`. This verifies the trial-wall upper bound, not the exact minus-metric infimum or stability of that profile.

For a nonreal field pair `A=0.3+0.4i`, `B=−0.2+0.6i`, `v=λ=1`, and `ε=0.3`, direct numerical inversion of `G=I+εu†u` gave

| Metric sign `s` | `‖dW‖²_{G⁻¹}−‖dZ‖²_{G⁻¹}` | Formula value | Absolute difference |
| ---: | ---: | ---: | ---: |
| +1 | +1.36651321847 | +1.36651321847 | 6.66×10⁻¹⁶ |
| −1 | −1.36651321847 | −1.36651321847 | 6.66×10⁻¹⁶ |

The example confirms both signs for this complex point; the algebraic identity, rather than this numerical sample, supplies the all-field conclusion.

## Archive integrity and resource checks

The local inline-link audit checked **1,232** local targets in the 13 changed Markdown files against the clean archive; none were missing. An initial audit against the shared worktree alone encountered its pre-existing deletion of `reviews/2026-12-08-primary-fit/explanation.md`; that file is present in the requested commit archive and the link resolves there. I preserved the shared-worktree deletion.

Between base and tested revision, the DESI forecast text and these blob IDs were unchanged:

- `predictions/desi-five-year.md`: `1c372278eb5a5de93fddbf45fbec2a03cbb4b1b6`
- `predictions/desi-five-year-curves.json`: `386429776df156e93a806f24384d3ae38a3d3f8f`
- `experiments/five_year_distances.py`: `9d684246bef4673e108e394ca6d56a0921d5d27a`

Before execution, `app-t3code.slice` had `pids.current=1182`, `pids.max=2769`, and `pids.events max=30487153`; memory events showed `oom=0`, `oom_kill=0`, `oom_group_kill=0`. Available RAM was 8.6 GiB and `/tmp` had 10 GiB free. After the serial clean-archive runs, the PID-denial and OOM counters were unchanged. No T3 execution block occurred. A later host snapshot showed higher shared activity (`pids.current=1764`, 5.6 GiB available); that did not alter the event counters.

These checks establish reproducibility for the stated revision, pinned release, nuisance points and quadratures. They do not validate a full nuisance marginalization, a cosmological evidence ratio, absolute cluster adequacy, a finite-gravity wall, or quantum consistency of the material model.

# Independent replay of notes 306–308 and cluster endpoints

**Archive and scope.** Commands used a clean `git archive` of `066f4b90347ff32ab55fa558b53faea0d16c6aad` in `/tmp/te-thermal-cluster-066f4b9`. The upstream fgas release was `/tmp/temporal-fgas-759723f`; Python was `/tmp/d42-camb-review/bin/python` with CAMB 1.6.6. No tracked source was edited for this replay. The native-control rename at `066f4b9` removes the `y0` collision with glibc's `y0(double)`.

## Reproduction and fixed-point controls

The first build ran from archive root `/tmp/te-thermal-cluster-842a39a` and used this documented command against the requested `842a39a364f0bf0149389953771a60a8ec216320` archive. It failed at `experiments/cluster_native_control.cpp:104,107`: `y0` was ambiguous between the anonymous-namespace `double y0` and glibc `double y0(double)` (`g++`, exit 1):

```sh
g++ -O2 -std=gnu++98 -I"/tmp/temporal-fgas-759723f/src" experiments/cluster_native_control.cpp /tmp/temporal-fgas-759723f/src/{clusters,fgas,lensing,wrapper,xray,ConfigFile}.cpp -o /tmp/te-cluster-control-842a39a
```

The corrected documented command passed from archive root `/tmp/te-thermal-cluster-066f4b9`:

```sh
g++ -O2 -std=gnu++98 -I"/tmp/temporal-fgas-759723f/src" experiments/cluster_native_control.cpp /tmp/temporal-fgas-759723f/src/{clusters,fgas,lensing,wrapper,xray,ConfigFile}.cpp -o /tmp/te-cluster-control-066f4b9
```

An initial top-level discovery attempt on `842a39a` (`env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 /tmp/d42-camb-review/bin/python -m unittest discover`) found zero tests and exited 5. The repository's 71 tests were discovered and passed with `env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 /tmp/d42-camb-review/bin/python -m unittest discover -s tests` (exit 0, 1.710 s) on `066f4b9`; the same command passed all 71 on `842a39a` (1.917 s).

A Python standard-library checker compared all manifest byte counts, SHA-256 digests, and Git blob IDs against the release: **49 files, 5,595,222 bytes, zero mismatches**. The inline check ran from `/tmp/te-thermal-cluster-066f4b9` and was:

```sh
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 /tmp/d42-camb-review/bin/python - <<'PY'
import hashlib, json
from pathlib import Path
root = Path('/tmp/te-thermal-cluster-066f4b9')
release = Path('/tmp/temporal-fgas-759723f')
manifest = json.loads((root/'data/restricted-cluster-inputs.json').read_text())['files']
errors=[]
total=0
for name, expected in manifest.items():
    data=(release/name).read_bytes()
    total += len(data)
    sha256=hashlib.sha256(data).hexdigest()
    git_blob=hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()
    if len(data)!=expected['bytes'] or sha256!=expected['sha256'] or git_blob!=expected['git_blob']:
        errors.append((name, len(data), sha256, git_blob))
print(f'files={len(manifest)} bytes={total} mismatches={len(errors)}')
for row in errors:
    print(row)
if errors:
    raise SystemExit(1)
PY
```

The following fixed-point commands ran from `/tmp/te-thermal-cluster-066f4b9`. The auxiliary Python run was:

```sh
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 /tmp/d42-camb-review/bin/python -m experiments.cluster_reference_likelihood /tmp/temporal-fgas-759723f --release-centers
```

The native auxiliary command was `/tmp/te-cluster-control-066f4b9 /tmp/temporal-fgas-759723f/data/fgas.dat --release-centers`. The trained-endpoint commands were run serially from `/tmp/te-thermal-cluster-066f4b9`:

```sh
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 /tmp/d42-camb-review/bin/python -m experiments.cluster_reference_likelihood /tmp/temporal-fgas-759723f --endpoint vacuum --release-centers
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 /tmp/d42-camb-review/bin/python -m experiments.cluster_reference_likelihood /tmp/temporal-fgas-759723f --endpoint vacuum --print-native-background > scratch/vacuum-background.txt
/tmp/te-cluster-control-066f4b9 /tmp/temporal-fgas-759723f/data/fgas.dat --release-centers --trained-background < scratch/vacuum-background.txt
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 /tmp/d42-camb-review/bin/python -m experiments.cluster_reference_likelihood /tmp/temporal-fgas-759723f --endpoint induced --release-centers
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 /tmp/d42-camb-review/bin/python -m experiments.cluster_reference_likelihood /tmp/temporal-fgas-759723f --endpoint induced --print-native-background > scratch/induced-background.txt
/tmp/te-cluster-control-066f4b9 /tmp/temporal-fgas-759723f/data/fgas.dat --release-centers --trained-background < scratch/induced-background.txt
```

Python/native log terms at both nuisance points were:

| Geometry | Point | Gas | Lens | Joint |
| --- | ---: | ---: | ---: | ---: |
| Auxiliary | 0 | 51.546217397368 / 51.546217394162 | −65.575979580711 / −65.575979581474 | −14.029762183343 / −14.029762187312 |
| Auxiliary | 1 | 33.238594799553 / 33.238594796353 | −65.517869383681 / −65.517869384446 | −32.279274584128 / −32.279274588093 |
| Vacuum | 0 | 66.008149487032 / 66.008149487023 | −65.517495358113 / −65.517495358114 | 0.490654128919 / 0.49065412890946 |
| Vacuum | 1 | 51.173534935329 / 51.173534935319 | −65.484960686544 / −65.484960686545 | −14.311425751215 / −14.311425751226 |
| Induced | 0 | 65.265381755486 / 65.265381755548 | −65.556902549511 / −65.556902549514 | −0.291520794025 / −0.2915207939664 |
| Induced | 1 | 50.627095736801 / 50.627095736869 | −65.516848299913 / −65.516848299916 | −14.889752563112 / −14.889752563047 |

Each table cell is Python / native. Maximum absolute Python/native differences by geometry and term were: auxiliary gas 3.206×10⁻⁹, lens 7.65×10⁻¹⁰, joint 3.969×10⁻⁹; vacuum gas 1.0×10⁻¹¹, lens 1×10⁻¹², joint 1.1×10⁻¹¹; induced gas 6.8×10⁻¹¹, lens 3×10⁻¹², joint 6.5×10⁻¹¹. All pass the 10⁻⁶ criterion. Native joint values were exactly invariant at printed precision when `beta_ref` changed from 1 to 0.8 for both nuisance points in all three geometries.

The auxiliary reference uses `h=0.7`, `Ωm=0.3`, `ΩΛ=0.7`, `fb=0.16`, and `Y_He=0.24`. The six trained-background inputs `(h, physical matter, physical radiation, y0, fb, Y_He)` were vacuum `(0.683086807878808, 0.14103782576396323, 3.612718243251373e-05, 1, 0.1595771098886718, 0.24547340805308837)` and induced `(0.6716280741178966, 0.1405184546454489, 3.612718243251373e-05, 0.8551193781814406, 0.16042989464618376, 0.24548642469543738)`. All endpoint calls used the twelve released lens-mass centers.

## Independent checks for notes 306–308

`env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 /tmp/d42-camb-review/bin/python scratch/thermal306_308_check.py` from the archive used a direct unit-area hexagonal reciprocal-lattice sum, fixed-step RK4 for the scalar response, and direct substitution into the finite-wavelength equations.

For the finite shear `u=±0.05`, the theta-kernel changes from the undeformed unit-area hexagon were positive on both sides of the Poisson-summation split: at `h=π/2`, ΔΘ(+u)=0.000678281081589294 and ΔΘ(−u)=0.000948515134112426, with central curvature 0.650718486280866; at `h=2π`, the changes were 0.000339140540795535 and 0.000474257567056657, with central curvature 0.325359243140966.

For the note-306 `f=1` dust–vacuum equality launch, RK4 integrated `(sinh²u y′)′=−(2/3)y` from `u₀=asinh(1)`, `y=1`, `y′=0` to `u=16`. Steps `10⁻³` and `5×10⁻⁴` gave 0.878477559123139 and 0.878477559123151 (difference 1.2×10⁻¹⁴); `|y′(16)|=4.52×10⁻¹³`, and the fine result differs from 0.8784775591 by 2.32×10⁻¹¹.

For note 307, direct substitution at five finite `K²` values from `10⁻⁴` to 100 gave maximum number and scalar equation residuals 1.42×10⁻¹⁴ each. The compensated rest-energy contrast scales as `a`, its absolute density contrast as `a⁻²`, and the unit-mass log-ratio offset is √2.

## Frozen forecast and resource checks

Git blob IDs at `ee242060f11b27ef255c7f081d203e36b7d5f24e` and `066f4b90347ff32ab55fa558b53faea0d16c6aad` match for the frozen curve JSON (`386429776df156e93a806f24384d3ae38a3d3f8f`), forecast specification (`1c372278eb5a5de93fddbf45fbec2a03cbb4b1b6`) and evaluator (`9d684246bef4673e108e394ca6d56a0921d5d27a`).

Before final-archive test execution, `app-t3code.slice` had `pids.current=997`, `pids.max=2769`, `pids.events max=30487153`; `memory.events` reported `low=0 high=65654570 max=0 oom=0 oom_kill=0 oom_group_kill=0`, available RAM was 9.6 GiB and `/tmp` had 11 GiB free. Rechecked preflights before the later serial runs ranged from 970–1,024 pids; the pids and memory event counters stayed unchanged. The final snapshot was `pids.current=983`, available RAM 9.7 GiB and `/tmp` still had 11 GiB free. Other workspace browser, Deno and i18n tasks were observed and left untouched. No process denial, OOM or T3 execution block occurred. Checks here cover fixed-point controls only; no nuisance marginalization or cosmological score was run.

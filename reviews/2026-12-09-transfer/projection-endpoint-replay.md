# Independent replay: note 368 projection endpoints

## Question and decision-changing result

Does the literal pinned NFW implementation agree with the analytic projection enclosure at the 24 catalog-selected binary64 arguments and three synthetic controls, within the registered `10⁻²⁰` enclosure-width gate? Any out-of-domain point, incorrect selected input, or failed width would require revising note 368 before using these values as numerical controls. This replay does not score or alter the registered cluster likelihood.

## Revision, inputs, and workspace

The assigned revision was `da64c63163357b4fdbf5afdeff1f8b43fb8366fa`. The shared checkout was at that revision during initial inspection, then advanced while this replay was underway (observed later at `1af4c66`, `4272198`, and `086d9e8`). I left the shared checkout untouched and extracted a clean Git archive of the assigned commit to `/tmp/te-projection-endpoints-da64c63/src`. SHA-256 values from the archive matched `git show da64c63:<path>` for the note, registration, endpoint experiment, and native driver:

| File | SHA-256 |
| --- | --- |
| `research/368-native-projection-endpoints.md` | `cbbe6f0b7365e12580378926eda5945a85a7a56019beea1dc0020e71d0211327` |
| `predictions/restricted-cluster-gas.md` | `2581405f093ec6e90131c03b376f3003bbcce7b90f2f34ddf3bbad70ae554e9e` |
| `experiments/cluster_projection_endpoints.py` | `60c813bed29ff0c6d4d24ed4b3dc0f9fee3a31d17dd9d6ff475758d939b10a71` |
| `experiments/cluster_native_control.cpp` | `531f1a69373408e1b0de326454b5d6b538e6da7240ff864789105c7411e865db` |

The author release was `/tmp/temporal-fgas-759723f`, Git revision `759723f51e236f1932648fbe32bd86b207694196`, matching the project input manifest. The endpoint script checked manifest hashes for files it read, including the catalog and the selected lenses' `.lens` and `.xray` products, and checked the released `clusters.cpp`, `clusters.hpp`, and `util.hpp`. It found the expected 44 catalog rows and 12 lens systems. The registration is retrospective and had already fixed the histories, geometry endpoints, controls, and `10⁻²⁰` numerical criterion; no cluster likelihood or cosmological score was opened here.

## Commands and exact results

I built the driver in C++98 mode from the pinned release, then ran the experiment and the requested tests from the exact-revision archive. All NumPy/OpenMP-style numerical thread counts were set to one.

```sh
git archive da64c63163357b4fdbf5afdeff1f8b43fb8366fa | tar -x -C /tmp/te-projection-endpoints-da64c63/src

g++ -O2 -std=gnu++98 -I"/tmp/temporal-fgas-759723f/src" \
  /tmp/te-projection-endpoints-da64c63/src/experiments/cluster_native_control.cpp \
  /tmp/temporal-fgas-759723f/src/{clusters,fgas,lensing,wrapper,xray,ConfigFile}.cpp \
  -o /tmp/te-projection-endpoints-da64c63/cluster-native-control

cd /tmp/te-projection-endpoints-da64c63/src
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 \
  /tmp/d42-camb-review/bin/python -m experiments.cluster_projection_endpoints \
  /tmp/temporal-fgas-759723f /tmp/te-projection-endpoints-da64c63/cluster-native-control

env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 \
  /tmp/d42-camb-review/bin/python -m unittest discover -s tests -q
```

The projection experiment returned 27 points: 24 catalog endpoints plus the float immediately below one, exactly one, and the float immediately above one. Every point passed. The largest enclosure width was `2.68852613e-32`, below `1e-20`. The largest catalog discrepancy for both profiles was at vacuum / Abell 2204, draw 705, radial index 2, mass-grid edge 851: `x=0x1.ffffff782416dp-1`, native convergence absolute error `0.0140434445`, native shear absolute error `0.0280868905`. The largest induced-geometry discrepancies were at RX J2129.6+0005: `0.00676328524` for convergence and `0.0135265682` for shear. The adjacent-float shear discrepancies were `1.43925539` below one and `0.939255389` above one. At exactly one, the larger profile discrepancy was `2.40791609e-16`. The unittest discovery passed: 71 tests in 1.731 seconds.

## Independent high-precision check

Using `mpmath 1.3.0` at 80 decimal digits, I independently evaluated
`D(x)=∫₀¹ u²/(1+(x²−1)u²) du` by numerical quadrature and then
`G(x)=4[ln(x/2)+1−(x²−1)D(x)]/x²−2D(x)`. Inputs were the selected Abell 2204 value and both adjacent binary64 values around one. The direct results reproduce the note's catalog discrepancy: at the Abell 2204 input `D=0.3333333396597623625218317626167896536903644305351355623` and `G=0.5607446161782489253928906272500563996808559383933848557`; the native absolute errors are `0.0140434444977` and `0.0280868904913`, respectively. At the floats immediately below and above one, the direct values approach `D≈1/3` and `G≈0.5607446111`, while the native routine returns convergence `0.0` at both and shear `2.0` and `1.5`; the resulting convergence discrepancies are each approximately `1/3`, in addition to the stated shear discrepancies. At one, the direct shear is `0.5607446110935520956644048475006270610313327958923123169` and native shear differs by `2.44335595e-16`.

This independent calculation supports the enclosure and the reported catalog values. It also reveals a useful reporting addition: note 368 gives the adjacent-float shear errors but not the equally large adjacent-float convergence errors. The note's broader warning that exact-equality handling does not protect nearby inputs remains correct.

## Prior art and relevance

The analytic NFW convergence and shear forms are established prior art. Wright and Brainerd derive the projected surface density and analytic shear, including the continuous `x=1` branch, in equations 11 and 14–16 of [*Gravitational Lensing by NFW Halos*](https://arxiv.org/abs/astro-ph/9908213). The contribution assessed here is the computed binary64 endpoint audit and rational error enclosure, not a new NFW projection law. If entered in the claim ledger, classify the numerical finding as **computed, conditional, supporting**; the short remainder bounds are proved-math for the explicitly stated `|t|<1`, `|z|<1` domain. Its mission relevance is **supporting**: it identifies instability in one numerical input path, but it does not establish any mass-bin, twelve-lens likelihood, empirical-adequacy, or predictive result. The registration's no-double-counting and no-score scope remains intact.

## Resource checks and disposition

Before the first launch, the enclosing `app-t3code.slice` had `pids.current=1774` and `pids.max=2769`; `pids.events max=30487153` and `memory.events oom=0`, `oom_kill=0`, `oom_group_kill=0`. Available RAM was 7.2 GiB and `/tmp` had 8.7 GB free. Before the exact-revision experiment rerun, PID current was 1671 with the same event counters. After the work, PID current was 1672; the PID event and OOM counters were unchanged; available RAM was 7.4 GiB and `/tmp` still had 8.7 GB free. No process denial, OOM, or T3 execution block occurred. The worktree already contained an unrelated deletion, `reviews/2026-12-08-primary-fit/explanation.md`; it was left unchanged. No source files or commits were made.

**Disposition.** The assigned-revision replay passes the registered endpoint-width check and all 71 tests. The catalog and synthetic-control outputs match note 368. Recommend adding the adjacent-float convergence failure (native `0.0` versus analytic `≈1/3`) to the note's stated near-one examples. Neither this replay nor the note changes the cluster likelihood or any cosmological judgment.

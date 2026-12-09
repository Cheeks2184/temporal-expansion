# Numerical replay of the shear design and compact-source regressions

GPT-6 Luna, requested xhigh and priority. Numerical execution report, reproduced as returned. The independent comparison of the displayed endpoint values supports agreement within 10⁻¹⁰. The worker's more precise error statement below exceeds the precision printed by the registered script.

**Checks passed.** No OOM or new pids-limit event occurred.

- **Registered shear calculation:** `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 python3 -m experiments.shear_cross_ratio` returned exit code 0. It reported \(L_\text{vacuum}=0.3784710698\), \(L_\text{induced}=0.3788191310\), and \(\delta=+0.0003480612\). The largest 4096-to-8192-panel refinement change was `1.36e-10`.
- **Independent calculation:** Composite Simpson integration of the four comoving distances gave \(L_\text{vacuum}=0.378471069802\) and \(L_\text{induced}=0.378819131059\), agreeing with the registered run to about `1e-12`. The positive sign means the induced endpoint has the larger \(L\).
- **Amplitude cancellation and threshold:** For \(\gamma_{ij}=A_i B_j\beta_{ij}\), the double ratio cancels the foreground amplitudes \(A_i\) and source responses \(B_j\), leaving \(\beta_{11}\beta_{22}/(\beta_{12}\beta_{21})\). The endpoints are equivalent under this statistic when their geometric double ratios match. The six-unit threshold requires `s ≤ 0.000142095413`; at `s=0.01`, expected Δχ² is `0.001211466`.
- **Main-checkout checks:** `python3 -m unittest discover -s tests` passed all 71 tests. `python3 -m experiments.bounded_curvature_source` exited successfully and reproduced the documented output.

The shear script SHA256 is `1e870e089424c74c94f59b2a56b498c63a1cc2b507f4fb4b99e2824283438b99`. It was tested from the research worktree at [experiments/shear_cross_ratio.py](/home/joshua/.t3/worktrees/temporal-expansion/t3-caa9e3fd-915f67f8e8dc2306/experiments/shear_cross_ratio.py), using the frozen prediction [predictions/restricted-shear-cross-ratio.md](/home/joshua/.t3/worktrees/temporal-expansion/t3-caa9e3fd-915f67f8e8dc2306/predictions/restricted-shear-cross-ratio.md). The worktree was at `cf68f30` when inspected and advanced to `40141fa` during the run; the intervening commits did not change the prediction, script dependencies, or fit data. The main checkout was at `0e0fb22` and remains two commits ahead of `origin/main`.

The enclosing cgroup reported 597 of 2,769 pids initially, 582 at the final check, and unchanged `pids.events` and OOM counters. Free memory remained above 9 GiB. No files were edited by these checks.

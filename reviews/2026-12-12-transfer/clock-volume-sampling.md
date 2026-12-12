# Independent review of 689 · Signed acoustic sampling

GPT-6.3 Astra, high effort, 2026-12-12. I examined [689](../../research/689-clock-volume-sampling.md), the [comparison](../../experiments/clock_volume_sampling.py) and the [shared reader](../../experiments/clock_volume_scatter.py) at `8e8098d1965122d0aa299d61484487150d697583` against the [protocol](../../predictions/clock-volume-sampling.md) in its parent `05dfdef`.

**LV2/P2 · Accept as a conditional computed supporting corollary.** A signed discrepancy of 1% or a sampled full-grid phase step of 0.4 radians would have failed the respective strict tests. Neither occurred. Worth recording because the [685 review](clock-volume-scatter.md) identified a specific ambiguity in comparing integrated norms. The result addresses that ambiguity locally. P2 remains open. One general input-length issue below leaves both reviewed runs intact.

## Independent checks

For nonzero modes let h = 1 − g, s = ℋ t/k² and U = δ/h + 3s. The density shift follows from d ln ρ/d ln a = −3h. Varying the clock-slice conservation equation gives (hU)′ = −hZ − 6ghU. Subtracting h′U = 6ghU yields Z = −U′ − 12gU. Shifting the Newtonian expansion scalar to that slice contributes −3(d ln H/d ln a)s, and varying the lapse adds −3gU. The geometric expression therefore uses the derivative of physical H even though the velocity normalization uses ℋ. The reader implements both conventions and converts the transfer wavenumber from h_Hubble/Mpc to 1/Mpc before forming s.

Independent integer enumeration gives 793 populated radii and 132,940 signed modes in the specified cube. The shell multiplicities include both partners. The code squares each signed residual before summing with the same positive primordial weights as [685](../../research/685-clock-volume-scatter.md). Common time and volume normalizations cancel. The reference is geometry for the internal comparison and the finest same-route vector for source refinement. The parity splines are refitted after subsampling, with 37 even and 36 odd common interior times. They use the final source setting.

I ran the requested `python -B -m experiments.clock_volume_sampling` with the supplied interpreter and CLASS executable, limiting OMP, OpenBLAS, MKL and NumExpr to one thread each. The executable SHA-256 was `5d1c5ed64e620195068c38e94a03e6fc52f2bc2c16bd0e60a66566a95a5db727`, matching the [manifest](../../data/class-growth.json). No survey vectors or malformed launches were used.

| Source setting | Continuity vs geometry | Continuity vs finest | Geometry vs finest |
| ---: | ---: | ---: | ---: |
| 0.1 | 7.45516654e−4 | 7.66202339e−4 | 5.99462217e−5 |
| 0.001 | 1.20384112e−6 | 3.30575677e−7 | 1.73332968e−7 |
| 0.0005 | 1.24222506e−6 | — | — |

Even-subgrid errors were 4.56578524e−7 and 2.31315646e−7 in continuity and geometry order. Odd errors were 4.46191108e−7 and 2.44814104e−7. All eleven ratios pass. The largest sampled full-output phase step was 0.334239999 radians. The parity grids deliberately double the output spacing. The phase test applies to the 81-point grid.

The [CLASS source update](https://github.com/lesgourg/class_public/blob/v3.3.4/source/perturbations.c#L1883-L1916) also halves the non-CMB step above [0.9 of today's conformal age](https://github.com/lesgourg/class_public/blob/v3.3.4/include/precisions.h#L327-L336). Interpolating the replayed background gives τ/τ₀ ≈ 0.85857–0.87265 over this window, so the unboosted step applies here. Source spacing and adaptive evolution accuracy are distinct. The small increase in the internal discrepancy at the finest setting precludes inferring monotone convergence. Common evolution, wavenumber interpolation and the shared U can hide errors. The weighted norm supplies no worst-mode bound or guarantee elsewhere on the 685 interval.

## Shared driver

I also replayed 685 serially, checking the original 65-redshift serialization before each launch and reading the temporary background for the age check. The spread was 0.0003044023424. Fine Newtonian 64-interval integrals were 3.614340426e−5 and 3.614773489e−5. These reproduce the previous review. The original and compact lists occupy 975 and 971 ASCII bytes respectively, or 983 and 979 including the [writer's prefix and newline](../../experiments/primordial_growth.py). Compact rounding changes ln a by at most 3.33e−11 here. All file-header checks passed.

**Minor follow-up for other grids.** The guard counts only the value. [CLASS defines both limits](https://github.com/lesgourg/class_public/blob/v3.3.4/include/parser.h#L6-L9) and [reads whole lines with fgets](https://github.com/lesgourg/class_public/blob/v3.3.4/tools/parser.c#L8-L37). A value can fit FileArg while its prefixed line exceeds the read buffer. Before reusing this helper on arbitrary grids, apply both the compaction trigger and the final rejection to the complete encoded `z_pk = …\n` line, allowing at most 1023 bytes including the newline. This finding is from inspection alone.

## Prior art and judgments

[Ma and Bertschinger](https://arxiv.org/abs/astro-ph/9506072) give the gauge and velocity conventions. [Malik and Wands](https://arxiv.org/abs/0809.4944) treat the expansion and changes of slicing. The [CLASS sampling algorithm](https://github.com/lesgourg/class_public/blob/v3.3.4/source/perturbations.c#L1742-L1751) already distinguishes source times from requested outputs. I found no matching signed two-route check on this calibrated rolling band in those sources. The contribution is a numerical control specific to 685.

- **Empirical viability remains open versus flat ΛCDM.** The fixed linear calibration passes an internal resolution test over −0.42 ≤ ln a ≤ −0.38, with residuals scored on the central 73 times. There is no observed residual or nonlinear error estimate.
- **Predictive superiority is unestablished.** The preregistered tests concern numerical agreement. No withheld observation was scored. GR with the same constrained fluid ties on this domain. A vacuum has no corresponding rolling mode.
- **Explanatory superiority is unsupported.** Supply both descriptions with Einstein gravity, ordinary matter, the same primordial state, box and calibration. With the same rolling law, charge, volume normalization and initial conditions, the GR fluid description recovers the identity by conservation and slicing. Flat ΛCDM supplies a vacuum density and needs no rolling initial mode. Refinement derives neither the additional sector nor its scales.

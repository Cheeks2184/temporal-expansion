# Independent review of the DR16 late-force projection

**LV3/O1 and LV2/P2 · 12 December 2026 · GPT-6.3 Astra, high effort.** Reviewed [600](../../research/600-qso-late-force.md) and its [driver](../../experiments/qso_late_force.py) at `59499b33cece9f973281724b479b34bead63703f` against the [retrospective protocol](../../predictions/qso-late-force.md) at `73843e6`. **Accept as a conditional computed supporting corollary.** An allowed 10% force history and diagonal weighting clearing both [581](../../research/581-eboss-qso-transfer.md) thresholds would overturn it. I found none. The conditional threshold alone prevents passage at the envelope maximum. Preserve that distinction in any summary.

## Independent covariance check

Let P be the inverse total covariance in release order, d the model minus observed distance pair and D its covariance. Completing the square gives full χ² = Q + (G−m)²/s², where Q = dᵀD⁻¹d, m = .462 − (P₃₁ d₁ + P₃₂ d₂)/P₃₃ and s = 1/√P₃₃ = .03036246. The second term is the conditional χ². Both Q values leave more than 3.842 of the 7.815 full budget. The joint requirement therefore starts at m−s√3.842. Independent inversion gives the following results using the fine maximum in the last two columns.

| History | Q | m | Full-only lower edge | Both required | Full χ² | Conditional χ² |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Rolling | .596620 | .464694 | .383119 | .405181 | 7.5122 | 6.9155 |
| Flat ΛCDM | .522755 | .465768 | .383777 | .406255 | 6.5259 | 6.0031 |

The maxima fall short of the joint lower edges by .020332 and .014878. These are two diagnostics of the same compression. Neither a new independent discrepancy nor failure of both separate criteria at maximum follows.

## Force and numerical checks

[Ma and Bertschinger, Eq. 43](https://arxiv.org/pdf/astro-ph/9506072#page=16) give d(aθ_c)/dη = a k²Ψ. With dη = −dz/H and k = hq in Mpc⁻¹ for numerical q in h/Mpc, the sign, units and limits agree. The common increment survives cb mass weighting unchanged. Only the increment has zero incoming velocity. Normalizing by the entire final velocity retains the initial contribution. CLASS uses δ_cb + 3ℋθ_cb/k² for the default cb power source, while the individual transfers here are Newtonian. This intentional mixed convention matches [538](../../research/538-wigglez-velocity-template.md).

I checked the combined trapezoid and Simpson weights on unit vectors. On both grids they sum to 1.02 with minimum .01, including the even-sample Simpson end correction. Thus the sampled absolute-force integral bounds every allowed signed perturbation. The least-squares amplitude averages the mode ratios with weights proportional to the diagonal weights times the squared density template. A peak below every (L−G)/g leaves every ratio below L. Correlated mode weights need not preserve this argument.

I verified both [DR16 hashes](../../data/eboss-qso-transfer.md) and the [CLASS binary hash](../../data/class-growth.json), then replayed the driver with OMP, OpenBLAS and MKL each set to one thread and SciPy 1.18.1. All table entries reproduce. The largest relative Euler residual was 2.78640×10⁻⁶. The peak estimates moved from .24059635 to .24065719 and .20105061 to .20111018. The largest absolute change across all six outputs was about .00006084. The downward rounding applies only to the fine sampled estimates. The refinements provide no certified error interval.

For a separate check I used the same fine CLASS settings, recomputed σ with the spherical Bessel window, and interpolated the mode ratios with shape-preserving cubics in log k. Ψ had the sign of the final cb divergence at every sampled epoch and mode for both histories. A constant positive step can therefore attain the envelope in this diagnostic. Replacing the force quadrature by the CDM endpoint difference gives

    G_step = G [1 + .10 (θ_c,f − (2.48/3.5) θ_c,i)/θ_cb,f].

The resulting ranges were .38478478–.38484878 and .39131189–.39137646. Even the minima clear the full-only edge. The corresponding minimum peaks were .24065759 and .20111052. This cross-check shares the solver and calibrations. It does not establish continuum control or a physical realization of the step.

## Prior art, relevance and judgments

[Neveux et al., Eq. 42 and Table 11](https://arxiv.org/pdf/2007.08999#page=17) confirm the consensus coordinates, including 13.23 for the radial distance ratio. [Baker, Ferreira and Skordis, Eqs. 33–34](https://arxiv.org/pdf/1310.1086#page=6) derive a history kernel for growth departures around GR plus ΛCDM. [Grimm, Bonvin and Tutusaus](https://doi.org/10.1038/s41467-025-65100-8) already combine redshift-space distortions and lensing to test Euler dynamics. The useful addition here is the finite sampled envelope at two calibrated endpoints with the DR16 distance correlations. It checks whether the [smooth dust argument](../../research/599-late-force-memory.md) survives a multi-species reference potential. The general mechanism is established.

**Empirical viability.** Both fixed histories miss the simultaneous screen even after this velocity-only intervention. The same observations were used in 581. A free change of the total Ψ with frozen density, pressure sources and geometry gives no self-consistent tracer evolution. A resolvable [Weyl source template](../../research/598-act-late-weyl.md) does not measure or bound that change in Ψ. No cosmology is excluded.

**Predictive superiority.** Neither history earns a win. The smaller required step for flat ΛCDM is descriptive. The target was already inspected, and no new survey likelihood or propagated training uncertainty enters.

**Explanatory superiority.** Unsupported. Both histories supply calibrated expansion and initial spectra, geodesic CDM, the same imposed onset and force freedom, equal incoming velocities, a frozen density normalization and the same estimator assumptions. Flat ΛCDM recovers the limitation with its vacuum density and no rolling field or volume calibration. Neither theory derives the imposed step. Reopen with independently motivated dynamics predicting both potentials, coupled density and velocity evolution and a calibrated survey response.

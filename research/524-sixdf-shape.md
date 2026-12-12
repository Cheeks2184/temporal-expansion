# 524 · How much can a positive velocity window change the inferred amplitude?

**LV3/O1.** [Registration 7d4b2ae](../predictions/sixdf-shape-transport.md). Challenge the amplitude proxy of [523](523-sixdf-velocity.md). Use a linear analogue of [Johnson et al. §§3.3, 5.4](https://doi.org/10.1093/mnras/stu1615) rather than an implementation of their velocity perturbation theory, noise or selection likelihood.

## Fixed noise bound

For each mode i let Sᵢ be its positive semidefinite contribution to a reference signal covariance, including any fixed linear window. In particular an outer product of radial velocity responses is positive semidefinite even when some off-diagonal entries are negative. Write S=ΣSᵢ≠0. If the real amplitude ratios are between l and u with l>0, then l²S≤T=Σrᵢ² Sᵢ≤u²S. This assumes the same coordinate map, response directions and independent mode variances. For a zero-mean field with true covariance N+T and model C=N+tS, fixed positive noise N, the expected Gaussian negative twice log likelihood is log det C + tr[C⁻¹(N+T)] plus a constant. Its derivative is

    tr[C⁻¹ S C⁻¹ (tS−T)].

This is strictly negative below l² and strictly positive above u² because tr[C⁻¹ S C⁻¹ S]>0. Thus every expected-likelihood minimizer has amplitude √t in [l,u], even without Gaussian true modes if the specified covariance holds. A common fixed projection preserving signal and positive noise also works. One realized data vector need not return such an amplitude.

A free dispersion changes the argument. With S=diag(1,2), T=diag(1,2.2), and true N=I, fitting N*=nI admits n=0.8 and t=1.2 with *exactly* the true covariance. The expected Gaussian objective is then minimized, yet the two squared ratios are 1 and 1.1. This illustrates a real limitation of transferring a bound to a likelihood that fits dispersion. A fitted background changing radial positions also changes Sᵢ.

## Linear design

Use the [522](522-boss-primary-growth.md) calibrated models. Build the Planck-shaped reference from the paper's h, baryon and matter fractions, tilt and total rms, fixing the remaining microphysics to the 522 conventions. Normalize its linear transfer to total σ₈=0.8344 by one common factor. For each model form the signed Newtonian-gauge radial speed amplitude before angular projection,

    v(k) = c θ_cb(k) √[A_s(k/0.05 Mpc⁻¹)^(n_s−1)] / k,

with k in physical inverse Mpc and θ_cb the cold and baryon velocity divergences averaged by their physical densities. Compare at common numerical k/h in each model, holding radial coordinates in h⁻¹ Mpc fixed. This defines a discrete covariance design, not a gauge-independent light-cone prediction at the lowest k. Use the paper's 0.443 as reference amplitude label. The reference is normalized by σ₈, not constrained to reproduce that reported growth value by a new derivative calculation.

[Driver](../experiments/sixdf_shape_transport.py). Run python -m experiments.sixdf_shape_transport /path/to/class with the single-thread environment of 522. Interpolate signed amplitudes with shape-preserving cubics in log wavenumber, then sample the registered logarithmic grids. No sign crossing occurred. Refinement changed ratio extrema by at most 0.00003650.

| Model | Lower k/h | Amplitude ratios | Effective interval | Largest departure from proxy / 0.068 |
| --- | ---: | --- | --- | ---: |
| Rolling | 0.0005 | 0.935827–0.951110 | 0.414572–0.421342 | 0.0982 |
| Rolling | 0.005 | 0.935827–0.951110 | 0.414572–0.421342 | 0.0982 |
| ΛCDM | 0.0005 | 0.932622–0.968062 | 0.413152–0.428851 | 0.1969 |
| ΛCDM | 0.005 | 0.932622–0.968010 | 0.413152–0.428828 | 0.1965 |

**Judgments.** Conditional computed and mathematical comparison, supporting corollary. Every discrete interval lies within [0.292,0.586] and within 0.25 smaller widths of its model's 523 proxy. This is a sensitivity check on the same statistic. It gives no further observational score. The grid does not enclose arbitrary continuum windows, nonlinear velocities or freedom to refit noise. Neither model has a demonstrated predictive or explanatory advantage here. A calibrated test needs the actual fitted response and covariance.

# Independent review of the WiggleZ velocity template

**LV3/O1 · 2026-12-12 · GPT-6.3 Astra, high effort.** Accept [note 538](../../research/538-wigglez-velocity-template.md) at `cc240fc4b373a450c1ff0931a194b1757a4a6769` as a **conditional, computed, supporting corollary**. No blocking finding. The [design](../../predictions/wigglez-velocity-template.md) at `da58e8d` predates this calculation and is retrospective with respect to [535](../../research/535-wigglez-growth-geometry.md). The velocity substitution preserves both screens within the stated class of weights. O1 and O2 remain open.

## Transfer conventions and replay

I ran the [driver](../../experiments/wigglez_velocity_template.py) with the supplied executable matching the [local CLASS digest](../../data/class-growth.json).

```sh
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 \
  /home/joshua/.cache/uv/archive-v0/LmjxAna0UB1xBna8/bin/python -B -m experiments.wigglez_velocity_template \
  /tmp/temporal-class-334/class_public-3.3.4/class
```

All 24 reported endpoints agree at display precision. Maximum absolute endpoint changes under joint refinement were 0.00000997141 for rolling and 0.00001015675 for flat ΛCDM, below 0.001. This checks two sampled grids with the same solver. It gives no continuous error bound.

I traced the native output through the local patched CLASS source. In `source/perturbations.c` (7854–7862, 7885–7895, 8001–8011) the species columns carry the evolved δ and θ with zero N-body shifts here. The Newtonian choice permits nonzero CDM velocity. The common adiabatic curvature normalization cancels in the ratio. Both stable species dilute as a⁻³, so ω weights give the background mass fractions. With c = 1, θ and ℋ = H/(1+z) both have units Mpc⁻¹. The growing-mode sign follows from δ′ = −θ + 3φ′ for pressureless matter in Newtonian gauge. The metric term alone precludes identifying −θ/ℋ with an exact density derivative in general.

The cb power uses a different density. CLASS forms cb before adding massive relics, then uses Δ_cb = δ_cb + 3ℋθ_cb/k² by default (`source/perturbations.c` 7082–7088 and 6727–6743, `source/input.c` 5777, `source/fourier.c` 2361–2362). I reran both fine configurations, read the numbered species columns independently, and tested

    2π² A_s (h q / k_pivot)^(n_s−1) Δ_cb² / [q³ P_cb(q)] = 1

with q the numerical wavenumber in h/Mpc, k = h q in Mpc⁻¹ and power in (Mpc/h)³. On native nodes in [0.02, 0.2] across the six outputs the maximum absolute departure was 5.34×10⁻⁷. Substituting the uncorrected Newtonian density raised it to 0.001026. Thus the mixed convention in the note is material and correctly described. Integrating the file power over d ln q with a spherical Bessel top hat 3j₁(8q)/(8q) gave σ₈,cb of (0.634024, 0.585859, 0.550660) and (0.644465, 0.595212, 0.559251) respectively. Background distances and rates recovered the frozen geometry to within 4.5×10⁻⁹.

## Conditioning and independent challenge

I reconstructed the [WiggleZ covariance](../../data/wigglez-growth-geometry.json) by filling the upper triangle, reflecting and dividing by 1000. For each independently reconstructed fine box I solved Lw = prediction − observation with LLᵀ = C in A,F,G order. The last three entries of w whiten the growth residual **after subtracting** its regression on the first six residuals. Their squared norm gives the conditional score, while all nine give the full score. The conditional covariance has eigenvalues approximately (0.00039137, 0.00189099, 0.00386576). The fixed geometry contributions are 1.96900216 and 1.79817649. The same vertex must maximize both scores within a box.

| Model | Upper q | Worst endpoint choices in increasing z | Maximum full | Maximum conditional |
| --- | ---: | --- | ---: | ---: |
| Rolling | 0.2 | low, high, low | 3.03954614 | 1.07054397 |
| Rolling | 0.1 | low, high, low | 3.03798461 | 1.06898245 |
| Flat ΛCDM | 0.2 | high, high, low | 2.70544456 | 0.90726807 |
| Flat ΛCDM | 0.1 | high, high, low | 2.70433652 | 0.90616003 |

I checked all 32 vertices against 16.91898 and 7.81473. The driver prints the threshold comparisons without asserting them. All were true. For diagonal weights the normalized coefficients of vᵢ/tᵢ are proportional to wᵢtᵢ², so the fitted amplitude lies in the sampled interval. Convexity of the squared whitened norms then bounds every point of the product box, even with the full correlated nine-component covariance. The diagonal restriction concerns the **mode fit**. For example, t = (1,1), v = (1,2) and positive definite mode precision with rows (1,−2), (−2,5) give a fitted amplitude of 2.5 outside [1,2]. Extending the box to general correlated mode fits would therefore fail.

## Prior art, relevance and judgments

[Ma and Bertschinger, Eq. 43](https://arxiv.org/pdf/astro-ph/9506072) give the Newtonian CDM convention. [Blake et al. on WiggleZ growth](https://academic.oup.com/mnras/article/415/3/2876/1053484) discuss density–velocity coupling and the limitations of linear theory. The [anisotropic method](https://arxiv.org/pdf/1108.2637) and [joint release, §2 and Tables 1–2](https://arxiv.org/pdf/1204.3674v2) involve survey windows, nonlinear modelling and a joint F and growth fit with bias marginalized. The useful contribution is the numerical sensitivity at the two frozen points. The linear relation and convex bound are standard. Retain the check alongside 535 and count the observations once.

- **Empirical viability.** Both fixed models clear this Gaussian compression screen for the two sampled bands. A calibrated transfer through the angular and survey windows with bias, geometry and nonlinear velocities refitted could change that assessment.
- **Predictive superiority.** Neither earns it. These are reused observations at fitted primary points. The smaller ΛCDM maxima are descriptive and the extrema need not correspond to common survey weights. There is no independent loss or noninferiority test.
- **Explanatory superiority.** Unsupported for this substitution. With the same matter laws, initial spectrum, transfer machinery, radius convention and compression, flat ΛCDM recovers the entire prescription. The rolling branch still supplies its dark mode and calibration in place of the vacuum model's constant density. The calculation derives neither calibration nor a galaxy velocity or bias law.

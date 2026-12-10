# 453. Off-grid power errors in the projected ACT–unWISE cross bands

**LV3/O1.** The [registered question](../predictions/unwise-projected-error.md) is how accurately power outside the tested rectangle must be known to control a selected physical band. The [angular support test](448-unwise-angular-support.md) supplied a window norm at each redshift. Here the signed density–Weyl and Weyl–Weyl powers, source distributions and foreground magnification efficiency enter the integral at every redshift. The reference is the nominal flat ΛCDM point. The angular selection is the seven ACT-only cross bands in each of Blue and Green. [ACT projection](https://github.com/ACTCollaboration/unWISExLens_lklh/blob/6302c30d9e70f8e4ff2d4a84a9977b4471705179/unWISExLens_lklh/theory_modules/unWISExkappa_model.py) · [Farren et al., measurements and calibration](https://arxiv.org/abs/2309.05659v2)

## Error propagated to a physical band

Use flat comoving distance χ and conformal-distance units for the physical Hubble rate H(z)/c. Write K=−χ(1−χ/χ⋆) for the CMB lensing kernel and M=−χ∫ᶻ³nₛ(z′)(1−χ/χ′)dz′ for magnification, with the integral taken from lens redshift z to 3. The clustering distribution nᵦ integrates to unity on the projection domain; the cross-matched source distribution nₛ is normalized on its full tabulated support. For each native multipole knot let k=(ℓ+1/2)/χ. Per unit dz the two dimensionless angular signals use

    J_density = K nᵦ P_Wc / χ²,
    J_magnification = K M P_WW / [(H/c) χ²].

The sign of P_Wc is negative in these conventions. With positive distributions and unit coefficients both signal kernels are positive before angular mixing. The release trims 3D power above 10 Mpc⁻¹. This diagnostic uses that ceiling and its Limber angular prescription. It assumes unit bias and unit magnification coefficient (5s−2=1), fixes the clustering-redshift correction to one and omits higher-order bias and stochastic corrections. These are separate component sensitivities. A signed nuisance-weighted sum can have its own cancellations.

Let R be the actual band response to the 256 release knots, including interpolation, pixel window and transfer. For either component S=ΣR∫Jdz. Inside the reference rectangle retain 0.25≤z≤3 and 0.005≤k≤0.2 Mpc⁻¹. If a multiplicative perturbation of the component's power has |δP/P|≤η outside that rectangle and vanishes inside, triangle inequality gives |δS|≤η L_out, where L_out=Σ|R|∫outside |J|dz. The required fractional precision off-grid for a one-percent component budget is η₁%=0.01 |S|/L_out. This statement assumes the reference projected shapes and fixed kernels. On one band it allows fully correlated errors of adversarial sign; a joint physical deformation or common nuisance state can be more restricted. The absolute bound remains meaningful when a signed band is small.

## Result at the fixed ΛCDM reference

None of the fourteen sample/band pairs passes the synthetic η=1 screen for both components. The table gives the maximum uniform off-grid relative error permitted by the conservative one-percent component budget. Larger entries indicate more tolerance in that band. A one-percent budget applied to the combined observable would require the actual bias and magnification slope, their uncertainties and the relative component amplitudes.

| Sample and component | ℓ=52–101 | ℓ=152–201 | ℓ=352–401 |
| --- | ---: | ---: | ---: |
| Blue density | 18.85% | 32.04% | 4.87% |
| Blue magnification | 3.67% | 5.23% | 1.71% |
| Green density | 37.30% | 82.41% | 21.46% |
| Green magnification | 6.89% | 11.39% | 3.26% |

Across the seven sampled bands, 152–201 permits the largest uniform off-grid perturbation for every sample/component. This ordering is descriptive. For Green at that band, the density term has S=8.4010×10⁻⁸, signed in-rectangle contribution 8.3095×10⁻⁸ and L_out=1.0194×10⁻⁹. Magnification has S=7.2377×10⁻⁹, in-rectangle contribution 6.6647×10⁻⁹ and L_out=6.3555×10⁻¹⁰. Off-grid changes with a specified correlated physical shape can cancel or project weakly even for rows that fail the unrestricted-error screen. [All 28 components](../data/unwise-projected-error.csv)

**Numerical controls.** CAMB 2.0.5 uses the signed linear power at 65 redshifts. The 60 density–Weyl and Weyl–Weyl entries at the archived [CLASS coordinates](446-unwise-signed-transfer.md) agree within 0.0900%, including sign and physical units. The lower native k was 3.594×10⁻⁶ Mpc⁻¹, below every requested point. The CMB distance uses conformal age today minus the time of maximum visibility, giving χ⋆=13,912.02 Mpc at z=1088.34. Split each knot integral at the tabulated source redshifts and limiting wavenumbers. Increasing Gauss order per interval from four to eight while doubling the smooth distance and efficiency grid changes S and L_out by at most 2.98×10⁻⁷ fractionally. Use NumPy 2.5.5, SciPy 1.18.1 and Astropy 8.0.3, one numerical thread, and run `python -m experiments.unwise_projected_error AUX_DIR OUTPUT_CSV` with [the same checked auxiliary files](../data/unwise-support-inputs.json). CSV SHA-256 b548c07a11f645a1943bf62400eee6dfb4b8034c031b994830fa6571cf511f11. Only derived weights and signals are recorded. Credit the ACT–unWISE collaboration for its source calibration and windows. [Release](https://lambda.gsfc.nasa.gov/product/act/actadv_dr6_lensing_xunwise_info.html) · [Power conventions](https://camb.readthedocs.io/en/latest/transfer_variables.html)

**Judgments.** Conditional, computed, supporting, corollary, pending independent review. The reference calculation supplies explicit targets for an off-grid error envelope for two different physical terms. It estimates neither the actual nonlinear error nor the retained signal of the κ=2 model. Empirical adequacy and comparative predictive performance remain open. Both cosmologies require a tracer state, signed nonlinear powers, calibration covariance and a defended model discrepancy on the included scales. No explanatory input is removed. Next propagate a specified κ=2 transfer and empirically or dynamically calibrated errors through both components, with the full nuisance model. The observed cross bands remain unopened.

[Independent scientific review at a830469](../reviews/2026-12-10-transfer/collisionless-margin-and-act-budgets.md). All registered continuous results reproduce. The native 512-node radial operator changes the hard-mask outside norm by up to 2.55%; use its own allowance when evaluating the discrete likelihood.

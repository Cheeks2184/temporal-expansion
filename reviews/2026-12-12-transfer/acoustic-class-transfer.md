# Independent review of smooth late transport with physical species

**LV2/P2 and LV3/O1 · 2026-12-12 · GPT-6.3 Astra, high effort.** I reviewed [542](../../research/542-acoustic-class-transfer.md) at `01af5244740bde6823d67dfda5b8fa78c681c94b` against [registration 5eac48f](../../predictions/acoustic-class-transfer.md), an ancestor of the calculation. **Accept as a conditional computed supporting corollary.** Worth recording because it tests the regular dust continuation against an independently supplied multi-species state on the two fitted histories. The 1% decision survives a challenge to the massive-neutrino closure. Keep “full” qualified as the linear CLASS reference with its numerical approximations. The grid test alone substantially understates sensitivity to that closure.

## Registered replay

The release archive, both patches and the executable matched the [manifest](../../data/class-growth.json), including the binary SHA-256 `5d1c5ed64e620195068c38e94a03e6fc52f2bc2c16bd0e60a66566a95a5db727`. The input helper checks the training snapshot hash and selects the refined points. The rolling run has κ=2, no PPF and no higher derivative term. Both use adiabatic, linear Newtonian-gauge output. I ran

    OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 \
    /home/joshua/.cache/uv/archive-v0/LmjxAna0UB1xBna8/bin/python -B -m experiments.acoustic_class_transfer /tmp/temporal-class-334/class_public-3.3.4/class

All six signed fine-grid extrema of smooth/full − 1 occurred at z=0 and k/H₀=150. The last column takes the maximum absolute change over all modes, epochs and components.

| Model | M | P | W | Grid change |
| --- | ---: | ---: | ---: | ---: |
| Rolling | −0.00008518923 | −0.00040416569 | −0.00035895538 | 1.411457×10⁻⁶ |
| Flat ΛCDM | −0.00008291896 | −0.00039569969 | −0.00034446755 | 5.061123×10⁻⁸ |

The [driver](../../experiments/acoustic_class_transfer.py) prints the 1% booleans and asserts refinement. I checked both criteria explicitly. The nine launch points per model agree by construction, leaving 36 later mode–epoch pairs per model. No survey data were used.

## Conventions and independent calculation

I checked the patched v3.3.4 `source/output.c` (1114–1125) and `source/perturbations.c` (452–500, 6727–6754, 7082–7090, 7800–7825, 7886–7895 and 8002–8011). CLASS-format species columns carry δ and θ in the chosen gauge with N-body shifts off. Only the separate aggregated matter source already has the comoving correction. Weighting b and cdm by ω and adding +3ℋθ/k² once reproduces the pressureless cb source. CLASS prints k/h, so multiply the tabulated coordinate by h before squaring in that correction. Conversely K=k/H₀ corresponds to K·100/c in h/Mpc. The velocity sign follows from dδ/dτ=−θ+3 dΦ/dτ for dust. The two potential columns give the Weyl sum even with anisotropic stress.

I separately inserted the nine physical k values with `k_output_values` and selected their exact rows (relative coordinate tolerance 10⁻¹⁰). At all five epochs I recovered |M| from the independently tabulated linear cb power as

    [q³ P_cb(q) / (2π² A_s (k/k_pivot)^(n_s−1))]^(1/2),   q=k/h.

The largest fractional mismatch was below 1.14×10⁻⁸. This checks normalization and the gauge conversion within one solver. The sign still comes from the signed transfers.

For a separate integration I used a as the independent variable, Q=a²H P and C=(ω_b+ω_cdm)(100/c)². Then

    dM/da = Q/(a³H),       dQ/da = 3 C M/(2a²H).

This avoids differentiating H. I used shape-preserving cubic interpolation of H(a), RK45 with relative and absolute tolerances 10⁻¹¹ and 10⁻¹³, and the same initial Weyl calibration. For this retrospective check only, I set `P_k_max_h/Mpc=0.24`, `background_Nloga=80000`, `perturbations_sampling_stepsize=0.05` and `tol_perturbations_integration=1e-6`, with default k sampling plus the inserted nodes. With CLASS's default massive-relic fluid switch the largest absolute P errors were 0.00040386 and 0.00039584 in table order.

Changing only `ncdm_fluid_approximation` from 2 to 3 (no fluid switch) at default `l_max_ncdm=17` changed individual discrepancies by at most the following amounts. The maxima need not coincide with the largest discrepancies.

| Model | ΔM error | ΔP error | ΔW error |
| --- | ---: | ---: | ---: |
| Rolling | 1.841×10⁻⁵ | 7.760×10⁻⁵ | 3.098×10⁻⁵ |
| Flat ΛCDM | 1.729×10⁻⁵ | 7.634×10⁻⁵ | 3.089×10⁻⁵ |

With that switch disabled and `l_max_ncdm=50`, the largest absolute (M,P,W) errors were (0.00010339, 0.00048078, 0.00036484) and (0.00010026, 0.00047112, 0.00035075). The decision is stable. These finite checks do not bound remaining hierarchy, momentum-quadrature or common solver errors.

## Interpretation and prior art

Even for pressureless cb, M′−P contains 3Φ′+3(ℋθ/k²)′ with primes in ln a. The smooth equations drop the net correction and replace the force by cb self-gravity. Other species can source the force and potential slip. Calibrating W at z=1 cancels any constant normalization error in its subsequent ratio. Thus neither P=M′ in the reference solution nor an absolute Weyl prediction follows. The similar residual in ΛCDM and the closure challenge rule out attributing the whole discrepancy to the rolling field on this evidence. The two backgrounds and launch states also differ.

[Ma and Bertschinger](https://arxiv.org/abs/astro-ph/9506072) give the gauge and multi-species equations. [Hu and Eisenstein](https://arxiv.org/abs/astro-ph/9710216) already analyze scale-dependent growth with neutrino infall. [Lesgourgues and Tram](https://arxiv.org/abs/1104.2935) describe the subhorizon relic fluid approximation. The specific calibrated comparison is useful here. The growth law and the need to test neglected species have established precedents.

- **Empirical viability remains open.** Both approximations pass against their own linear references on the discrete late grid. This samples neither a nonlinear survey response nor a measured absolute residual. It cannot extend [541](../../research/541-acoustic-growing-bound.md)'s continuum theorem to physical species.
- **Predictive superiority is untested.** Both meet the registered numerical thresholds. There is no withheld observational outcome, training-uncertainty propagation or differential preference test.
- **Explanatory superiority is unsupported for this approximation.** Both sides receive gravity, common matter microphysics, a primordial prescription, fitted parameters, H(a) and three mode-dependent initial transfers. The rolling side also specifies its lapse law, transition and perturbation closure where the baseline uses a cosmological constant. Supplying the same expansion and boundary values to any smooth cb solver reproduces the same evolution without invoking their origin. The approximation derives neither that history nor the incoming state.

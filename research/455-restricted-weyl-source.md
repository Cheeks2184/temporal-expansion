# 455. Which matter sources does the late-time lensing potential require?

**LV2/P2 and LV3/O1.** At both nominal fits a cold-dark-matter and baryon Poisson source fails the registered 0.25% Weyl-amplitude allowance at k=0.005/Mpc at all five test redshifts. It passes at each of the other five wavenumbers. Adding the massive-neutrino comoving density passes all 30 points in each cosmology. This is a necessary linear-limit test of a proposed cold-matter nonlinear calculation. It uses the same adiabatic transfers as note 446 and adds no observation. [Preregistered screen](../predictions/restricted-weyl-source.md) · [Signed transfer and calibration](446-unwise-signed-transfer.md)

## Source and coordinate conventions

Take flat linear Einstein gravity with Ψ in the time-time metric and Φ in the spatial metric. Use the release variable W=k²(Φ+Ψ)/2 and units c=1, k in inverse Mpc. For a separately conserved species with density contrast δ and velocity divergence θ, write its contribution to k²Φ as

    Uⱼ = −(3/2)a² ρ̃ⱼ [δⱼ+3ℋ(1+wⱼ)θⱼ/k²],     ρ̃ⱼ = 8πGρⱼ/3.

The time-shift terms in the bracket cancel at linear order. CLASS supplies synchronous cold-matter gauge species transfers and the two Bardeen potentials. The CDM divergence is zero in this gauge, and baryons retain their own velocity. Background density and massive pressure are in inverse Mpc squared. For radiation use w=1/3, for the massive neutrino use the actual pressure/density ratio and for the rolling material use w(a). The metric slip contribution to W is W−k²Φ. The residual of the summed comoving sources against k²Φ tests numerical closure of the Hamiltonian and momentum constraints. Keeping the slip separate avoids assigning it to any density transfer. This is the standard relativistic Poisson identity. [Ma and Bertschinger](https://arxiv.org/abs/astro-ph/9506072) · [CLASS perturbation outputs](https://github.com/lesgourg/class_public/blob/v3.3.4/source/perturbations.c)

At each point compare the signed reconstructed amplitude to W from the metric. The same primordial-mode normalization divides out. Use the project fits at z=0.25, 0.5, 1, 2 and 3 and k=0.005, 0.01, 0.02, 0.05, 0.1 and 0.2/Mpc. The following entries are maximum absolute errors as percentages of the native Weyl amplitude. The final column includes all three comoving matter sources, while photon and massless-neutrino sources and metric slip remain excluded from that reconstruction.

| Model and grid | Cold matter and baryons | Including massive neutrino | Also including rolling fluid if present |
| --- | ---: | ---: | ---: |
| Flat ΛCDM, full | 0.33456% | 0.001884% | 0.001884% |
| Fixed κ=2, full | 0.34191% | 0.006609% | 0.001885% |
| Flat ΛCDM, k≥0.02/Mpc | 0.13859% | 0.000416% | 0.000416% |
| Fixed κ=2, k≥0.02/Mpc | 0.13908% | 0.000421% | 0.000416% |

The largest cold-only deficits occur at z=0.25 and k=0.005/Mpc. The same point gives the largest rolling comoving source, +0.006463% of W. Over both grids the radiation contribution stays below 0.00156%, the metric slip below 0.0000240% and the remaining constraint residual below 0.000355%. At k≥0.02/Mpc the maximum rolling contribution is only 0.000410%; the constraint residual can matter at this level. These contribution bounds concern linear amplitudes at the specified coordinates and preparation. A bound on second-order neutrino or rolling stress does not follow. [All signed source terms and residuals](../data/restricted-weyl-source.csv)

## Verification and decision

With the note 446 patched CLASS v3.3.4 executable, run `python -m experiments.restricted_weyl_source CLASS_BINARY OUTPUT_CSV` with one numerical thread and the same CAMB 2.0.5 helium table, NumPy 2.5.5 and SciPy 1.18.1. The fine runs recover W/δ_cb from the archived signed power ratio within 7×10⁻¹⁶ fractionally. This checks input and normalization continuity within the same solver. Increasing the transfer sampling and integration precision changes the fractional source budgets by at most 4.46×10⁻⁷. The release CSV SHA-256 is d0bb040c9ab7c9166be4bc2b0c9600a65949a09e0dd409a2e64316496572e174. [Replay](../experiments/restricted_weyl_source.py)

Conditional, computed, supporting, corollary, pending independent scientific review. Empirical growth and lensing adequacy remain open. Both ΛCDM and κ=2 require a massive-neutrino transfer or a justified error allocation for the full-grid linear test. The result does not calibrate nonlinear matter, galaxy bias, baryonic feedback or the source distribution. No comparative predictive score was evaluated. Equal-input GR with the same material stress, couplings, early state, mass, phase-space distribution and fitted background supplies the same calculation. No independent input is removed. Next evolve a specified pressureless nonlinear response with a controlled neutrino and dark-force remainder and test its effect under the actual survey projection.

[Independent scientific review at 738b360](../reviews/2026-12-10-transfer/finite-clock-and-weyl-sources.md). The native species-shear check and pointwise screen reproduce; the two output routes differ by up to 3.55×10⁻⁶ of the Weyl amplitude.

# 411. Does collisionless shear change the compensated Weyl potential through horizon entry?

**LV2/P1.** [Note 410](410-free-streaming-compensation.md) fixes the initial derivative. The [protocol](../predictions/finite-start-free-streaming.md), committed at be46480 before running this calculation, separately tests the potential and its rate along the interval. The single perfect-radiation approximation misses the 0.002 budget for both outputs of the velocity column. The potential difference peaks after launch and has largely subsided at the final epoch. The second column stays inside both sampled budgets.

| Unit column (v,d+4v) | Maximum sampled absolute W difference / α₀ | Maximum sampled absolute W_N difference / α₀ | Signed final differences, same units |
|---|---:|---:|---:|
| (1,0) | 0.00222152 | 0.07999997 | −0.000006463, −0.00004328 |
| (0,1) | 0.000051484 | 0.000774907 | −0.000001286, −0.000008736 |

The differences subtract the exact perfect-radiation solution on the identical finite-density background. For (1,0), the maximum sampled potential difference occurs at a=0.269690 (launch 0.25), before radiation-only Hubble entry at a=0.5. This transient would be missed by checking only the final transfer. Here W=(Φ+Ψ)/2, N=ln a, α₀=3Rx and the two radiation species start with equal fractional densities and equal velocities. All results refer to the 257 preregistered samples. A constraint-satisfying numerical transfer does not set the physical probability of either launch.

### Equations and independent constraint

Use the dark energy and momentum equations of note 409 with 3Φ_N and Ψ in their respective metric terms. Let f=2/5 be the collisionless fraction of the radiation density, g=(ln ℋ)_N, K=k/ℋ and v_j=ℋθ_j/k². Put δ_j=δρ_j/ρ_j for each radiation species. Below the metric and radiation variables are unscaled. Both radiation densities obey δ_{j,N}=−(4/3)K²v_j+4Φ_N. Their velocities obey v_{j,N}=g v_j+δ_j/4+Ψ−σ_j. Photon shear vanishes. For the neutrinos,

    σ_N = (4/15)K²v_ν − (3/10)K F₃,     F₂=2σ,
    F_{ℓ,N} = K[ℓF_{ℓ−1}−(ℓ+1)F_{ℓ+1}]/(2ℓ+1),    ℓ≥3.

The upper boundary sets the omitted moment to zero. These are the massless collisionless equations with a perfect-photon fluid and no baryons, on the finite synthetic background of [note 409](409-finite-abundance-matching.md). The launch monopoles and dipoles compensate dark density and momentum, and all higher multipoles initially vanish. With β the dark fraction of total density, δ_r and v_r the radiation-density weighted means, evolve

    Φ_N = −Ψ + 2(1−β)v_r + αv/2,
    Φ−Ψ = 6f σ/Kᵣ².

For W_N, differentiate this slip using (ln Kᵣ²)_N=2 and the quadrupole equation. No difference of consecutive potential samples is needed. The unused Hamiltonian constraint independently reconstructs

    Φ_H = −3[(1−β)(δ_r+4v_r)+α(d/3+v)]/(2K²).

The [Python replay](../experiments/compensated_neutrino_transfer.py) evolves each ordinary and metric variable divided by α₀, so its scaled evolution includes the additional −10 diagonal term. The perfect-radiation comparison integrates the spatial Einstein trace with the dark conservation equations. It does not use the hierarchy code's evolution for Φ.

### Checks and judgments

The largest sampled constraint residual |Φ−Φ_H|/α₀ across both columns and all registered runs was below 3.52×10⁻¹². Raising the last moment from 8 to 12 changed normalized Weyl outputs by less than 10⁻¹⁸ at the computed precision. Doubling 1,024 integration steps changed the results by less than 9.35×10⁻¹¹. The zero collisionless-fraction and analytic launch checks passed. These are convergence checks on this background and short range of free streaming. They provide no uniform bound for a general wavenumber band or long hierarchy.

The single-fluid approximation fails one prepared transient at the predeclared tolerance. Empirical viability and predictive superiority against flat ΛCDM remain open. GR with the same material, radiation fractions, initial monopoles and dipoles and vanishing higher moments gives this same prediction. The closure, wavenumber, epoch and launch norm are supplied, and explanatory superiority is unsupported. The next physical decision is whether a common photon-density event or a projected observable is sensitive at its own budget on a thermal history with baryons and the appropriate collision term. The unmeasured initial distribution still needs an independent physical prescription. [Einstein and kinetic equations, Ma and Bertschinger](https://arxiv.org/pdf/astro-ph/9506072v1)

The [independent angular-ordinates solution](../reviews/2026-12-10-transfer/compensated-neutrino-replay.md) solves for the neutrino brightness along 16, 32 and 64 directions instead of terminating the moment hierarchy. It reproduces all four sampled maxima and the signed final differences, including when evolved in unscaled radiation and metric variables.

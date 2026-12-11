# 465. Late lensing retains the incoming massive-neutrino distribution

**LV2/P2 and LV3/O1.** Setting the massive-neutrino phase-space perturbation to zero on the conformal Newtonian z=3 slice misses the registered comoving-source allowance at **all 16** later mode–epoch–cosmology coordinates. At k=0.005 per Mpc and z=2 the omission exceeds even 0.25% of the native Weyl source in both fitted backgrounds. At k=0.020 per Mpc and z=0.25 it still exceeds the allocated 0.025%. The metric in this test is prescribed. These are local linear source contributions, without a survey likelihood or metric backreaction from the reset. [Prospective test at 755cfb5](../predictions/incoming-thermal-neutrino-source.md) · [Component results and controls](../data/incoming-thermal-neutrino-source.csv)

## Transport and physical preparation

Use one minimally coupled, collisionless thermal 0.06 eV relic with the temperatures, mass density and regular adiabatic mode of the nominal fits. In longitudinal gauge Φ is the spatial metric potential and Ψ the temporal one. Write q for comoving momentum in units of the present thermal temperature, ε²=q²+(am/T₀)², v=q/ε and s=d ln f₀/d ln q for f₀=1/(1+exp q). In conformal time τ the fractional occupation perturbation h evolves as

    ∂τ h + ikμv h = s [−Φ̇ + ikμ Ψ/v].

For a source at τ′ observed at τ let x=k∫v dτ from τ′ to τ. In the Fourier convention h=Σ(−i)^ℓ(2ℓ+1)hℓPℓ, the two retarded kernels for the monopole and dipole are

    s [−Φ̇ j₀(x) + k Ψ j₁(x)/v],
    s [−Φ̇ j₁(x) − k Ψ j₁′(x)/v].

The incoming contribution includes the freely transported primordial monopole and dipole plus the integral of these kernels up to z=3. The driven contribution includes the rest. In both pieces x ends at the same observed event. The initial relativistic adiabatic monopole and dipole use −s δγ/4 and −s θγ/(3k). The numerical start has kτ≤0.002002 and am/T₀<0.01. Higher initial moments are omitted. The native comparison tests the combined effect on the final source. A reset at another slicing or with a different metric defines a different experiment. [Ma and Bertschinger, Eq. 41](https://arxiv.org/abs/astro-ph/9506072) · [CLASS treatment of noncold relics](https://arxiv.org/abs/1104.2935)

Weight h₀ by q²ε f₀ for density; weight h₁ by q³ f₀ for (ρ+p)θ/k. Multiplication of the latter integral by 3ℋ/k and division of both by ∫q²εf₀ dq gives the comoving contrast. Multiplication by −3a²ρ̃ν/2 gives its signed contribution to k²Φ. Divide by the *native* k²(Φ+Ψ)/2. This retains the density and velocity at a common time and uses the full native metric as denominator. It does not substitute a matter-only Poisson solution for the Weyl field. Read Newtonian output variables from the synchronous CLASS integration and compare the full reconstruction to the native density and velocity with its fluid approximation disabled.

## Registered decision

| Incoming contribution as percent of native Weyl source | z=2 | z=1 | z=0.5 | z=0.25 |
| --- | ---: | ---: | ---: | ---: |
| Flat ΛCDM, k=0.005/Mpc | 0.26407 | 0.22374 | 0.19185 | 0.17457 |
| Fixed κ=2, k=0.005/Mpc | 0.26486 | 0.22455 | 0.19273 | 0.17548 |
| Flat ΛCDM, k=0.020/Mpc | 0.08092 | 0.05092 | 0.03524 | 0.02863 |
| Fixed κ=2, k=0.020/Mpc | 0.08105 | 0.05104 | 0.03539 | 0.02878 |

At the boundary the driven term is zero by construction. At the final long-wave κ=2 point, incoming and driven contributions are 0.17548% and 0.15581% of the Weyl source, respectively. Both are positive with the registered signed normalization. Over both fits and all five slices, the largest fine characteristic-to-native discrepancy is 8.83×10⁻⁸ of the Weyl source. The largest change under characteristic refinement is 4.39×10⁻⁷, and under native hierarchy refinement it is 9.36×10⁻⁸. All are below the 10⁻⁵ numerical screen. These differences are convergence diagnostics for conditioned transfers. They do not measure a cosmological parameter uncertainty.

**Judgments.** Conditional, computed, supporting corollary. The homogeneous preparation fails this source-budget test for both cosmologies on all later registered coordinates. The earlier synthetic homogeneous plane calculation remains valid on its stated preparation. Absolute survey adequacy and comparative predictive performance remain open. Equal-input GR with the same expansion, metric, massive thermal species and primordial preparation has the same transfer. No explanatory input was removed. Next transport this correlated initial distribution through a nonparallel second-order force and project both its cold backreaction and its direct metric source, or bound them at a jointly declared tolerance. [Replay](../experiments/incoming_thermal_neutrino_source.py)

**Independent review.** Direct integration over angle from the incoming finite-slice distribution independently recovers all 16 misses, including the smallest 0.0286281% omission. The metric is conditioned on the full solution throughout. [Scientific review at ede2da7](../reviews/2026-12-10-transfer/incoming-neutrino-and-exact-collision.md)

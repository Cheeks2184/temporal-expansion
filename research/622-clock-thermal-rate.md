# 622 · The plasma rate misses one expansion floor

**LV2/P1.** [Protocol f9b4416](../predictions/clock-thermal-rate.md). Use the ideal photon and electron thermodynamics of [449](449-energy-compensated-weak-freezeout.md), three massless neutrino pairs and zero chemical potentials. Equilibrium to T_D=3 MeV and instantaneous decoupling thereafter are assumptions. For deviations see [Froustey and Pitrou](https://arxiv.org/abs/1912.09378). This test uses the conventional photon normalization 2.7255 K of the CLASS comparison. It is not a numerical solution of electromagnetic reheating.

Let C=3×7π²/120, ρ_ν=C T_ν⁴, S₀=4π² T₀³/45. Write s for the photon plus electron entropy density. Solve a_D³ s(T_D)=S₀, giving a_D/b=.5591694. For earlier times solve a³[s(T)+4C T³/3]=S₀+4C(a_D T_D)³/3 with T_ν=T. Later solve a³s(T)=S₀ and use T_ν=a_D T_D/a. Compute H²=8πG_N(ρ_γe+ρ_ν)/3. The [replay](../experiments/clock_thermal_rate.py) uses MeV internally, x=a/10⁻¹⁰ and h=Ha²/(1.38×10⁻³⁵ eV).

| x | Tγ (MeV) | Tν (MeV) | h |
| --- | ---: | ---: | ---: |
| .3 | 5.59034 | 5.59034 | .908600 |
| 1 | 1.67995 | 1.67751 | .909470 |
| 1.2 | 1.40125 | 1.39792 | .909877 |
| 1.5 | 1.12289 | 1.11834 | .910604 |

Run python -m experiments.clock_thermal_rate. The maximum fractional change from 96 to 192 quadrature nodes is below 8×10⁻¹². The .99 rate floor at A=.3b fails. The .9 floor at b passes. Both reflect the chosen radiation normalization. With positive density and pressure H decreases, so the homogeneous lower bound at either endpoint also holds earlier at that endpoint's value. The thermal-only solution cannot be extrapolated indefinitely under 617's finite upper H ceiling.

## Relax the analytical requirement

In [617](617-clock-boost-energy.md) replace .99 by .85 in the early lapse bound. At fixed initial scale ratio ≥1 this changes only the integrated force allowance. At p=3.4 the new right side is at most 2.30012×.99/.85+2.75×10⁻⁹+.23704×3.4^(2/3)<3.215. Thus p<3.4 by monotonicity after division by p. The necessary T/σ is at most .70225. Cantelli with the same field-event cost gives success below .00089. No change is needed on [A,b] for the homogeneous thermal lapse since h>.5 there by the endpoint value and conservation of a⁴ρ up to nonnegative trace production.

**Judgments.** Conditional computed and proved-math supporting corollary. An inaccurate rate approximation mattered to the original hypotheses. Relaxing it preserves the probabilistic obstruction under the other inputs, including the early H ceiling, initial scale, volume and pointwise energy. The calculation supplies no decay history satisfying them all. The same ordinary bath enters either cosmology. There is no empirical exclusion, predicted abundance or explanatory advantage.

**Preparation caveat.** The [independent calculation](../reviews/2026-12-12-transfer/clock-thermal-onset.md) shows the uninterrupted ideal bath would exceed the upper rate ceiling by a factor above 10¹³ at even the latest admissible subhorizon start. Applying the revised obstruction requires a different earlier phase. The finite [onset interval](623-clock-thermal-onset.md) avoids this extrapolation.

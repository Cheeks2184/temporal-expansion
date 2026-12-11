# 474 · Thermal feedback on ordinary quadratic structure

**LV2/P2.** The [472 comparison](472-thermal-pair-feedback.md) suppresses feedback to a neutrino driver by two powers of the massive rest abundance r. A pre-existing cold driver costs only one. Test that distinction under the [registered surrogate](../predictions/thermal-cold-seed.md) at e07f7e6. The incoming cold contrasts are A=0.2 at z=0.25 on p=0.005 and q=0.020/Mpc and μ=−0.5,0,+0.5 as in [466](466-correlated-neutrino-cold-pair.md). From z=3 prescribe a real quadratic cold sum-wave density per A² of X₀=F₂ Dp Dq. D is the corresponding Newtonian-slicing linear cold transfer normalized to its final value. F₂ is the pressureless EdS coefficient in [463](463-nonparallel-cold-kernel.md). That earlier test used other wave numbers and a different slicing, so it cannot establish the accuracy of this X₀. Supply any residual force necessary to maintain X₀ in the absence of the additional response. Retain it unchanged in the comparison.

Take the same K and J as 472. With zero initial differences the change in total contrast in cold units satisfies

    ΔY = K ΔY + r J (X₀+ΔY).

The cold density already gravitates in X₀. Its incremental force is K ΔY. The thermal distribution experiences the whole new potential of the sum wave. There is no inhomogeneous initial term in this difference. The thermal kernel in log scale factor at output N and integration time t is

    J(N,t) = g(t) a(t)² H(t) [s(N)−s(t)] χ(k[s(N)−s(t)]).

Here g=3Ωcb/2 and k=|p+q| with vector addition understood. The measure follows from ds/dt=1/(a²H) for t=ln a. This is the same linear collisionless response as [Ali-Haïmoud and Bird](https://arxiv.org/abs/1209.0461), used here on a prescribed quadratic mode. Both kernels vanish on the diagonal. Forward substitution solves the strictly triangular Simpson discretization directly. There is no iteration error. At χ=1 differentiating twice gives the independent forced ODE in the registration.

| Model | A ΔY at −0.5 | at 0 | at +0.5 | Cold limit at +0.5 |
| --- | ---: | ---: | ---: | ---: |
| ΛCDM | −0.00004506 | 0.00011041 | 0.00027232 | 0.00037021 |
| κ=2 | −0.00004510 | 0.00011051 | 0.00027256 | 0.00037059 |

The medium to fine changes are below 7.88×10⁻¹³ in the reported fractions. The zero-dispersion ODE agrees to within 1.25×10⁻¹² on the fine grids. These are discretization checks on the supplied inputs. The [results](../data/thermal-cold-seed.csv) and [code](../experiments/thermal_cold_seed.py) also retain the absolute sum of this magnitude and the [473 bounds](473-thermal-double-deflection.md). This sum is below 0.00025 at the first two angles. At +0.5 **the channel alone** exceeds that allowance in both fits. The sum of absolute values cannot exclude physical cancellation.

**Judgments.** Conditional computed supporting corollary. Include the ordinary thermal response when relying on this source budget. This is an approximation failure for a prescribed history. A physical second-order history might change it. No sky residual or likelihood enters and neither cosmology is favored. GR with identical preparation, material and forces recovers this comparison. There is no selection of the primordial state or explanatory saving. Replace the imposed late trajectory with the forced nonlinear continuity and Euler solution and combine all three thermal sources with their signs.

The [independent oscillator calculation](../reviews/2026-12-11-transfer/thermal-cold-seed.md) verifies the miss and shows the induced cold response is essential to reaching it. All 18 rows reproduced.

# 476 · A thermal mode invisible to the initial stress can change the source test

**LV2/P1–P2.** Does matching the entire initial stress tensor suffice for the [475 omission decision](475-signed-thermal-response.md)? At the same three sum modes add a distribution difference at z=3 of

    δf = ε f₀(q) P₃(v̂·k̂) sin(k·x).

Here ε is an actual fractional occupation amplitude. In a quadratic ordering set ε=A²η. This is a difference about an isotropic distribution for one massive species, with spin states perturbed alike. The polar variable is direction relative to the sum wave. Its value at zero momentum can be assigned arbitrarily for the integrals. The bounded angular ansatz does not give a smooth Cartesian limit at that point. On its own |ε|≤0.1 keeps the occupation between zero and one because 0≤f₀≤1/2 and |P₃|≤1. Joint positivity with all linear perturbations and higher-order dynamics is not assumed. [Registration at 2f7c93b](../predictions/thermal-octupole.md) · [Boltzmann multipoles](https://arxiv.org/abs/astro-ph/9506072)

The angular weights of the energy density, momentum and spatial stress have degrees at most two. Orthogonality annihilates all these moments separately at each radius, even for a relativistic dispersion relation. The perturbation does not change the instantaneous Einstein sources. Free streaming produces a cosine density. With w=v̂·k̂, x=kqΔs/m in the late units of 466, its coefficient per ε is

    −½ ∫₋₁¹ P₃(w) sin(xw) dw = j₃(x).

The positive leading term x³/105 checks the sign. Average over q with the normalized q²f₀ weight. For this source D solve Y=rD+(K+rJ)Y with zero initial cold differences. Divide the result by A to convert a coefficient per ε to a source fraction per incident wave. The late transfer is the Newtonian nonrelativistic approximation of [472](472-thermal-pair-feedback.md). No additional power of A enters.

| Model | Response per ε at −0.5 | At 0 | At +0.5 | Threshold amplitudes in the same order |
| --- | ---: | ---: | ---: | --- |
| ΛCDM | 0.001879 | 0.002312 | 0.002652 | 0.13305, 0.10812, 0.09427 |
| κ=2 | 0.001882 | 0.002317 | 0.002657 | 0.13283, 0.10792, 0.09409 |

The [driver](../experiments/thermal_octupole.py) and [18 rows](../data/thermal-octupole.csv) retain both signs. Medium to fine changes for |ε|=0.10 are below 6.64×10⁻¹³ of one incoming wave. The direct polar integral agrees with the free projection within 3.32×10⁻¹⁶ per ε on the fine grids. At |ε|=0.01 no combined decision changes. At +0.10 both zero-angle-cosine preparations cross from below to above 0.00025 in each model. At −0.10 both +0.5 preparations cross from above to below in each. No −0.5 case changes. This compares the omission of the enlarged set of terms against a baseline omitting them all. It does not change the response of the original three drivers considered separately.

**Judgments.** Conditional computed supporting corollary. The effect of a late stress-invisible mode is large enough in this test to motivate a physical input bound. Its assigned amplitude is a sensitivity scenario with no measured probability. No claim is made that such an angular dependence is generated in a regular adiabatic history. Both models share the obstruction, the same kinetic assumption and the same freely imposed mode. There is no predictive or explanatory preference. A next test should propagate a distribution correlated with earlier gravitational forces through the matching surface.

[Independent verification](../reviews/2026-12-11-transfer/thermal-octupole.md) reproduced all 18 rows and checked the amplitude response within 4.44×10⁻¹³ by an independent solver. It confirms the signs and threshold reversals under the conditional superposition.

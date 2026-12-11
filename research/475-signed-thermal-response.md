# 475 · Three signed thermal contributions with evolved cold structure

**LV2/P2.** Is the [474 miss](474-thermal-cold-seed.md) removed by including the other two drivers or evolving the pressureless seed? Use the [registration at f719609](../predictions/signed-thermal-response.md), with the same fixed external linear sources, cold normalization and two nominal backgrounds. This is a second-order calculation in a late Newtonian closure. It follows the [mixed-species response decomposition](https://arxiv.org/abs/1412.2764).

Solve the [463 pressureless equations](463-nonparallel-cold-kernel.md) for X₀,V on z=3 to 0.25 using the angular configurations of [466](466-correlated-neutrino-cold-pair.md). Use Newtonian-slicing D and its derivative for the surrogate infall. Keep the measured linear theory histories by allowing a residual first-order force. The two launch prescriptions are X₀=F₂DpDq with its derivative, and X₀=X₀′=0. Because X₀′=V+J_adv, the second has V=−J_adv. Neither is a physical derivation of the initial state. The first is labeled growing in the code only to identify the EdS launch.

With the retarded kernels of [472](472-thermal-pair-feedback.md), solve

    ΔY = r(S_in+S₂) + r J X₀ + (K+rJ) ΔY.

S_in is one force acting on the incoming distribution. S₂ is [two forces on the homogeneous population](473-thermal-double-deflection.md). The response of homogeneous neutrinos to the ordinary cold potential enters once via J X₀. The quadratic density difference then gravitates through both species. The ordinary cold self-attraction is already in X₀. Each applied potential retains its first-order neutrino component. This treatment assumes zero incoming quadratic thermal difference. All terms refer to the same real sum-wave cosine.

| Model and preparation | A ΔY at −0.5 | At 0 | At +0.5 |
| --- | ---: | ---: | ---: |
| ΛCDM, EdS | −0.00005116 | 0.00021520 | 0.00048624 |
| ΛCDM, zero | −0.00001642 | 0.00013072 | 0.00027931 |
| κ=2, EdS | −0.00005109 | 0.00021516 | 0.00048608 |
| κ=2, zero | −0.00001627 | 0.00013048 | 0.00027865 |

The +0.5 omission exceeds 0.00025 in both preparations and fits. For κ=2 with the EdS launch the three contributions are +0.00010542, +0.00010805 and +0.00027261. They reinforce each other here. At −0.5 the first opposes the last two. Changing launch moves the correction by at most 0.00020743. That last comparison concerns ΔY only. The underlying cold sum-wave density changes substantially more.

The [driver](../experiments/signed_thermal_response.py) solves the three columns and their sum by forward substitution. Their largest superposition discrepancy is below 1.09×10⁻¹⁹. Maximum grid change is below 5.78×10⁻⁹ and the fine one-way and dust controls differ by at most 2.87×10⁻⁷ of one incident wave. [24 rows](../data/signed-thermal-response.csv). The checks retain the common external histories. Relativistic velocities, pressure, stress, the metric closure and omitted orders in A still require separate validation.

**Judgments.** Conditional computed supporting corollary. Retain these terms on these configurations. This is a counterexample to dropping them uniformly in the stated closure. Neither cosmology is excluded. No independent sky test or predictive ranking follows. The supplied history, linear forces, kinetic law, cold equations and two launch choices give equal-input GR the same result. There is no explanatory gain.

[Independent verification](../reviews/2026-12-11-transfer/signed-thermal-response.md) reproduced all rows and checked the signed response with a separate differential solver to 3.90×10⁻¹¹. The internally assigned cold infall and the kinetic force history still require a common physical metric treatment.

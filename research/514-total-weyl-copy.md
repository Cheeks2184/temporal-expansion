# 514 · The total potential response and its sensitivity to launch

**LV2/P2.** [Registration c637ed2](../predictions/annular-finite-growth.md). Use the [513](513-finite-mode-copy.md) system with the common physical background and incoming dust data of the protocol. Define K=kc/H₀ in the rolling calibration and h=aH/H₀, so q=K/h. The potential is proportional to Y=M D+Xu C at a common k and epoch. Let D₀ solve the smooth equation with D₀=P₀=1 initially.

## Does induced dust cancel the direct term?

For the prepared branch W/q=P/q²+O(K⁻⁴). Subtract the two dust equations. The term proportional to V is common at order K⁻², as is the 3sC term because sA=3MD/2. Only C contributes differential forcing to this order. Define R=3Xu²h²/[2(−w)]. Then F=lim K²(D_rolling−D_canonical) obeys

    F″+(1+j)F′−3MF/2 = 3M R D₀/2,    F_initial=F′_initial=0.

The uniform remainder in 513 and continuous dependence for the remaining slow linear equation justify this limit. The forcing is strictly positive. Integrating the derivative equation with its positive integrating factor shows F′>0 and F>0 after launch by continuation, since D₀ stays positive by the same argument. The asymptotic fractional Y difference multiplied by K² is R+F/D₀. Induced matter reinforces the direct response. The sign argument is asymptotic, not a claim about every scale.

## Finite integration

[Replay](../experiments/annular_finite_growth.py) with python -m experiments.annular_finite_growth. Use the original S,V variables of [109](109-finite-growth.md) and the rolling background with two rest sound speeds. The helper's h parameter for today's reduced Hubble constant cancels in q. Integrate from z=2.33 to 0.295. Below are K² times the fractional rolling-minus-canonical changes in D, P and Y. Divide each entry by K² for the fractional change. Zero launch means S=V=0, not the absence of later dark perturbations.

| Calibration | K | Forced D | Forced P | Forced Y | Zero D | Zero P | Zero Y |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| shared | 10 | -1.2997e-05 | -0.000256656 | 0.000844907 | -1.48466e-05 | -0.000268004 | 0.000945352 |
| shared | 30 | 2.43127e-06 | 4.82798e-05 | 0.00147974 | 3.76781e-06 | 0.000163376 | 0.00104684 |
| shared | 100 | 5.76601e-06 | 0.000114907 | 0.0016147 | 7.05402e-06 | -0.000215059 | -0.00408472 |
| shared | 300 | 6.08834e-06 | 0.00012136 | 0.00162762 | 3.75433e-06 | 5.86952e-05 | 0.08913 |
| shared | 1000 | 6.12172e-06 | 0.000122099 | 0.0016291 | 5.62612e-06 | 0.0012441 | 0.207385 |
| shared | limit | 6.12888e-06 | 0.000122173 | 0.00162925 | — | — | — |
| split | 10 | -1.33223e-06 | -2.66821e-05 | 8.87943e-05 | -1.50524e-06 | -2.71549e-05 | 9.86597e-05 |
| split | 30 | 2.5372e-07 | 4.9873e-06 | 0.000154185 | 4.72456e-07 | 1.36224e-05 | 7.21353e-05 |
| split | 100 | 5.93142e-07 | 1.18574e-05 | 0.000168084 | 3.624e-07 | -9.82868e-06 | 0.00113996 |
| split | 300 | 6.26062e-07 | 1.2522e-05 | 0.000169425 | 5.67627e-07 | -0.000111633 | 0.00229773 |
| split | 1000 | 6.29328e-07 | 1.25984e-05 | 0.000169576 | 5.7185e-07 | -0.000362431 | 0.0247299 |
| split | limit | 6.30061e-07 | 1.26057e-05 | 0.000169591 | — | — | — |

The maximum scaled refinement movement was 1.20×10⁻⁷. At K≥100 all six forced results meet the 10% test for Y with less than 0.9% error. All six zero launches fail it. The zero launch misses the prepared W by order K⁻¹, so the [513](513-finite-mode-copy.md) remainder does not apply. At K=100 the shared zero launch even reverses the sign. All K≥100 fractional Y differences are below 10⁻⁶ in magnitude, inside the 10⁻⁴ warning level. The sign of the smaller induced D also reverses at K=10 for both forced examples. The refinement check controls absolute movement only. Tiny subleading digits are diagnostic.

**Judgments.** Conditional computed and proved-math supporting corollary. The [independent Newtonian-gauge calculation](../reviews/2026-12-11-transfer/total-weyl-copy.md) confirmed the decisions. Prepared power counting survives on the specified short scales and fails under a change of state. No observations were scored. The selected initial conditions, linear regime and absence of radiation and other stresses preclude a survey inference. The kinetic laws differ, but neither description derives the incoming state. No predictive or explanatory advantage follows.

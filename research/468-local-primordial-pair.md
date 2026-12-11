# 468. How much primordial quadratic structure can be omitted?

**LV2/P1–P2.** At the extreme of the registered local non-Gaussianity scenario both fixed cosmologies fail both omission tests. This is a limit on assuming Gaussian initial data at the stated precision. The observation permits zero local amplitude. The result supplies no evidence against the two cosmologies. [Protocol at 21a6cac](../predictions/local-primordial-pair.md) · [Earlier finite-wave source](466-correlated-neutrino-cold-pair.md)

## Physical comparison

Use the Planck 2018 temperature and polarization estimate of local fNL, −0.9 ± 5.1 (68%, statistical), only to define the retrospective symmetric envelope |fNL| ≤ 10.896. This envelope covers the central Gaussian 1.96-error range. The calibration assumes the collaboration's transfer and estimators. Its portability to κ=2 remains conditional. Planck data also enter the nominal training fits. There is no independent likelihood multiplication here. [Planck 2018 IX](https://arxiv.org/abs/1905.05697) · [Matter power with primordial non-Gaussianity](https://arxiv.org/abs/0808.4085)

At fixed Gaussian curvature realization compare ζ=ζG+(3/5)fNL(ζG²−⟨ζG²⟩) to fNL=0. At second order the generated gravitational forcing from two first-order legs is identical and cancels in this difference. The added regular adiabatic mode propagates with the linear transfer. This leaves gravitationally generated quadratic initial data, other primordial shapes and higher orders outside the test. Use Newtonian-gauge cold density at z=0.25, with baryons and CDM weighted by their background mass. The source comparison uses the density contribution to the Poisson equation, before dividing by wave number squared to obtain a potential.

## Two imposed waves

Normalize each real final density cosine to A=0.2. Write T for the signed cold transfer per unit native primordial curvature and K=|p+q|, with p=0.005 and q=0.020 in inverse Mpc. Each input curvature amplitude has magnitude A/|T|. Two orderings of the product cancel the factor 1/2 from resolving cosines into sum and difference. The absolute sum-wave amplitude relative to one input is therefore (3/5)|fNL| A |T(K)/(T(p)T(q))|. The sign of the curvature convention drops out.

| Cosmology | Angle cosine | Maximum fraction (%) | Absolute fNL at 0.25% |
| --- | ---: | ---: | ---: |
| Flat ΛCDM | −0.5 | 0.31577 | 8.627 |
| Flat ΛCDM | 0 | 0.36848 | 7.392 |
| Flat ΛCDM | 0.5 | 0.41282 | 6.598 |
| Fixed κ=2 | −0.5 | 0.31608 | 8.618 |
| Fixed κ=2 | 0 | 0.36868 | 7.388 |
| Fixed κ=2 | 0.5 | 0.41289 | 6.597 |

All six maxima exceed the 0.25% allowance. These coherent cosines are prescribed waves. Their amplitudes carry no sampling probability. Changing the massive-species momentum bins and maximum angular order from (24,24) to (40,48) changes the fractions by at most 3.17×10⁻¹⁰, below 10⁻⁶. This checks that refinement within one transfer solver.

## Random fields with disjoint input bands

Use independent long and short Gaussian bands with edges given by each center times 2^(±1/4). The output wave number k is 0.020/Mpc. At positive k the mean subtraction drops out. With P(k)=2π² As (k/kpivot)^(ns−1)/k³ at kpivot=0.05/Mpc, the squared field-rms ratio per output Fourier mode is

    R² = (6 fNL/5)² ∫long d³p/(2π)³ P(p) P(|k−p|) 1short(|k−p|) / P(k).

The final transfer cancels at fixed output. Both input orderings contribute in amplitude. Only the long–long and short–short Wick pairing survives the disjoint supports. The Gaussian cross term is an odd moment and vanishes. Changing variable from polar cosine to q=|k−p| gives the measure p q dp dq/(4π² k) over the short band intersected with [|k−p|,k+p]. Independent polar and triangle-side integrations and 32/64-point angular refinements agree within 1.1×10⁻¹⁹ in R on the recorded run, below the 10⁻⁸ tolerance.

At the envelope edge R is 0.000305467 for ΛCDM and 0.000304977 for κ=2. Both exceed the 0.00025 field allocation. The fractional powers are only 9.3310×10⁻⁸ and 9.3011×10⁻⁸. The same shell result repeats across the three prescribed angles in the table archive and counts once per cosmology. Neither the field-rms threshold nor the coherent-wave threshold applies directly to an observed power spectrum. In particular a cross term with the gravitationally generated quadratic density involves a fourth Gaussian moment and can survive.

**Decision.** Conditional computed result, supporting corollary. Include the initial-state term or constrain its amplitude when using those field budgets. The comparison has no held-out sky residual and selects no predictive winner. The two models share the primordial spectrum, imposed local law, bands and Einstein matter transfer prescription. Neither gains explanatory economy. Next bound the signed mixed power with the evolved gravitational kernel on the same triangle support before deciding its observational relevance. [Replay](../experiments/local_primordial_pair.py) · [Six derived rows](../data/local-primordial-pair.csv)

[Independent verification at 5355f76](../reviews/2026-12-11-transfer/primordial-pair.md) recovered the six rows and both normalizations, including a closed-form integral because the full long–short rectangle satisfies the triangle inequalities. The native density transfer is negative on the sampled modes. Specify the sign of the primordial convention before evaluating interference.

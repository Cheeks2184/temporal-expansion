# 174. Does κ=2 retain its distance gain against an exponential potential?

**LV3.** On the 13 DESI DR2 and 1,820 DES-Dovekie coordinates, exponential quintessence has a lower minimum χ² by 0.084 with a shared magnitude and by 0.252 with separate low- and high-redshift magnitudes. Neither model reaches the registered six-unit margin over the other. Allowing both signs of the present scalar velocity makes this a test of the finite-redshift solution family. Its growing or decaying modes need a separate early-universe check. [Pre-fit contract at 9c2dbe1](../predictions/restricted-exponential-distances.md) · [Design review](../reviews/2026-12-09-transfer/extremal-graph.md)

| Magnitudes | History | SN χ² | BAO χ² | Total χ² |
| --- | --- | ---: | ---: | ---: |
| Shared | Vacuum | 1634.0455 | 11.2323 | 1645.2778 |
| Shared | κ=2 | 1629.2342 | 8.8772 | 1638.1114 |
| Shared | Exponential | 1629.8716 | 8.1555 | 1638.0271 |
| Shared | CPL | 1629.5368 | 8.5831 | 1638.1199 |
| Split | Vacuum | 1626.9200 | 10.2764 | 1637.1964 |
| Split | κ=2 | 1627.2454 | 9.7262 | 1636.9716 |
| Split | Exponential | 1627.5704 | 9.1488 | 1636.7192 |
| Split | CPL | 1627.1472 | 9.6103 | 1636.7575 |

**Dynamics and likelihood.** In flat dust plus scalar, define u=ln(1+z), p=χ̇/(√6 M H₀), Ṽ=V/(3M²H₀²) and E²=Ωm exp(3u)+p²+Ṽ. Integrate dp/du=3p−√(3/2) λṼ/E, d ln Ṽ/du=√6 λp/E and d(H₀Dₘ)/du=exp(u)/E in light units, with Dₘ(0)=0. The independent expanding state at a₀=1 is (Ωm,λ,s=p₀), with Ṽ₀ fixed by flat closure. In the two exponential fits respectively these coordinates are (.30077054,1.06091201,.22947910) and (.28875292,.62354449,.16239018). Both are interior to the matter, slope and acceleration bounds. The present velocities are downhill. The independently profiled positive BAO scales are 30.131740 and 29.779746. DESI covariance and DES precision and both nuisance projections are the same as in [note 132](132-induced-distances.md), with zero assumed cross-survey covariance. [Reproduction code](../experiments/exponential_distances.py)

**Numerical checks.** A constant potential with signed initial momentum gives an exact stiff component s²a⁻⁶. The distance and inverse expansion match independent quadrature of that solution to relative tolerance 10⁻⁹. The exact vacuum boundary reproduces the separately optimized vacuum likelihood. A preliminary forward-difference optimizer failed the predeclared agreement check for the split calibration. Centered differences and additional separated starts recovered the same minimum at integration tolerances 10⁻⁸ and 10⁻¹⁰. At the tighter tolerance six shared-calibration searches reach the minimum to 0.00001; two split-calibration searches reach the best basin, four reach a second basin 0.07953 higher and two end at vacuum. One refined common start returned a line-search failure. These comparisons test numerical stability, without proving global optimality.

**Three judgments.** The two exponential residual lower tails are 0.000584 and 0.000571 using nominal 1,828 and 1,827 degrees of freedom (five or six fitted coordinates including calibrations). There is no excess upper-tail residual power. The unusual deficit appears for the other models too; mock calibration of the released compression remains outstanding. No observations were withheld, and the exercise supplies no predictive superiority. The exponential law requires a slope and a scalar state, with redundant field origin eliminated. κ=2 fixes its shape by the calibrated volume premise and retains a physical density and transition. Neither in-sample fit derives those inputs or establishes explanatory superiority. Earlier exponential analyses use other SN releases, CMB information or restrictions on initial data. [Copeland, Liddle and Wands](https://arxiv.org/abs/gr-qc/9711068v2) · [Akrami, Alestas and Nesseris](https://arxiv.org/abs/2504.04226) · [DESI constraints on exponential quintessence](https://doi.org/10.1103/PhysRevD.110.L041303)

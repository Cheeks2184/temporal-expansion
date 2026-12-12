# 701 · Finite exposure and phase drift in the radiation limit

**LV2/P1.** [Protocol be49016](../predictions/clock-quartet-duration.md). Use the first two limits of [700](700-clock-quartet-trace.md), retaining finite h and N. The proper-time phase is z and the tracking phase is 2z/(a+1) since a=√(1+2z/h). Both refer to the same sampling interval. No radiation or metric perturbation survives these first limits.

## Retarded equations

Write e=1/h and L_j=∂²+3e a⁻²∂+j a⁻²−6e² a⁻⁴ with derivatives in z. Use the first derivative f with f(0)=0, f′(0)=1, pair derivatives divided by 24e³ called p,q at squared spatial frequencies 2,1, and the distinct triple derivative divided by 216e⁴ called s. All higher initial variations vanish. With B=p+2q, differentiation of the potential in 700 gives

    L₁ f=0,     L₂ p=L₁ q=−a⁻⁹ f²,
    L₁ s=a⁻¹⁴ f³−(8/3)e² a⁻⁹ f B.

The normalized trace integrand before the demodulation factor is

    J=4a⁻⁹ f³−2f′B′+2a⁻² f(p+q)−18e a³s′−216e² a s−24e² a⁻⁴ f B.

The spatial kinetic factors follow from minus twice the Euclidean dot product of the pair and remaining arm, equal to the squared pair length here. The background velocity in scaled units is a³. At e=0 the product rule gives J=f³−(∂²+1)(fB). Thus the fixed-phase integral equals exp(iN)(∂−i)(s−fB) at N. This checks transient endpoint signs separately from the asymptotic carrier.

## Relative complex error from 3i/8

Run python -m experiments.clock_quartet_duration with SciPy. The [driver](../experiments/clock_quartet_duration.py) integrates both trace quadratures and evaluates exp(iN)(s′−is)/N. DOP853 at maximum step .1 and relative tolerance 2×10⁻¹¹ is compared to .05 and 2×10⁻¹³, using absolute tolerances one hundredth as large. Maximum complex movement was below 2×10⁻¹³. The frozen integral identity passed at all four endpoints to 10⁻⁸ absolute before dividing by N.

| h | N | Fixed trace | Tracking trace | Fixed scalar |
| ---: | ---: | ---: | ---: | ---: |
| 10000 | 20 | .13902 | .14580 | .04711 |
| 10000 | 50 | .06114 | .03692 | .12468 |
| 10000 | 100 | .17102 | .09190 | .46925 |
| 10000 | 200 | .53063 | .19745 | 1.53857 |
| 1000000 | 20 | .14914 | .14921 | .03710 |
| 1000000 | 50 | .01475 | .01513 | .00503 |
| 1000000 | 100 | .01961 | .02124 | .00621 |
| 1000000 | 200 | .00652 | .00067 | .01795 |

All magnitudes exceed .1. No sampled duration at h=10000 gives simultaneous 10% agreement of the two fixed-phase readings. At h=1000000 all except N=20 do. The short trace exposure fails even in the frozen control at N=20 (.14927). At h=10000 and N=200 the final phase offset is about 1.96 radians. A large complex error there need not mean a small induced field.

**Judgments.** Conditional computed supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-quartet-duration.md). This is a finite classical calculation in the common limiting equation of the two reconstructions. A fixed-parameter gravitational error bound, quantum perturbativity and a physical incident spectrum remain separate questions. No observational score, predictive distinction between those reconstructions or explanation of the selected scales follows.

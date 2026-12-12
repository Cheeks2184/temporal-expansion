# 623 · Clock onset survives a varying radiation rate on a prescribed metric

**LV2/P1.** [Protocol 3c48991](../predictions/clock-thermal-onset.md). In [605](605-clock-offset-boost.md) retain the ideal potential, fixed b and Hᵣ and take the resting scalar data of [621](621-clock-emergence.md). Use a prescribed spatially flat metric with proper time increment a da/(Hᵣ h(x)), where x=a/b and .85≤h≤1.05 is continuous. Omit the independent curvature seed and compensation. The force is set by the original field function, so every right side of the three x equations in 605 is divided by h. Spatial differentiation commutes with this change.

## Thermal example

For the [622](622-clock-thermal-rate.md) bath, stress conservation gives d(a⁴ρ)/d ln a = a⁴(ρ−3p)≥0. The only trace is the electron mass term, with a positive integrand proportional to m²/E. The total density is continuous at the instantaneous split. Thus h is nondecreasing. Writing P=π²/15, N=7π²/40, R=10.75π²/30 and u=a_D T_D, conserved entropy gives the hot comoving temperature [(P T₀³+N u³)/R]^(1/3). The limiting comoving densities are R times its fourth power and P T₀⁴+N u⁴. The [replay](../experiments/clock_thermal_rate.py) gives limiting h of .908511 and .997256 at both quadrature orders. These limits refer solely to extrapolating this species list. Even the two finite endpoints in 622 suffice by monotonicity.

## Spatial estimate

Use the joint 605 field event, failure below .000284. The initial G and Z are the same coordinate fields, U=0. In s=ln(x/.3) take λ=.05−.01s>.0339 and the 605 bootstraps M≤200, ‖Z‖≤.03. Then, with κ=6.23×10⁻⁶,

    D⁺M ≤ (25κ−.01) M₁ + 6.24 x⁵/.85.

Indeed the two differentiated flux costs together are bounded by (2/.3+4×1.5³)κ/.85 times M₁. The potential and F estimates of 605 use the field range and reference function only. Hence M<148+6.24×1.5⁵/(5×.85)<160 and the Z change is below (b/d)⁴×201/(.85×.3)<10⁻⁶. Spatial projection and compactness as in 605 give a solution analytic in space and continuously differentiable in x. The radicand stays positive with |F−1|<10⁻⁴⁰. No derivative of the plasma rate enters.

At zero radius κ×160/(.0339 exp(1))<.011. Allowing the binomial corrections and even a √3 trace cost gives |D(UF)|<.012 and |D·(G/F)|<.020. Integration yields |G|≤1.8+.012(1/.3−1/1.5)/.85<1.838. On [1.2,1.5] the force and divergence imply

    U/x² ≥ 1.2×.96/1.05 (x³−.3⁵/x²) − .020x/(3×.85) > 1.88.

Use the lower endpoint for the positive term and upper for the cost. Thus UF/x²>|G| throughout. A nonconstant draw starts with spacelike gradient somewhere almost surely. This construction does not require a timelike field before onset.

**Judgments.** Conditional proved-math supporting corollary with computed inputs. The same synthetic law clears .99 for this external geometry. The ideal thermal transfer is a computed example. The coupled thermal Einstein evolution, production of the initial state and persistence at later times remain open. The result gives no empirical preference, new predictive advantage or explanation of the prescribed potential over a GR scalar with those inputs. The original compact model requires a clock from the outset.

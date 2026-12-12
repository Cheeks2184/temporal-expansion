# 648 · Approaching the energy ceiling with exact current and stress matching

**LV2/P3.** [Protocol 19e188f](../predictions/clock-relic-excess.md). The two extrema of [647](647-clock-relic-excess.md) would use a single central energy and a mixture of endpoints. Translated layers of [645](645-clock-relic-monotone.md) permit an approximation while satisfying the additional angular constraints exactly. This is a supremum over small excitations. No uniform nonzero energy is prescribed.

## Construct the limiting profiles

Use mass units, level measure ν and filled-ball coefficients A,B,C,F from 645. For any radial moment W(E), the quadratic coefficient of the normalized ball average under translation is the ball average of ΔW/6. The divergence theorem at radius r gives W′(E)/(2E) with E=√(1+r²). Hence

    A=1/(2E),    B/A=1+z,    F/A=1+2z−3z²,    z=1/E².

The corrected anisotropy coefficient C is strictly negative since every shell has that sign. Choose three distinct interior levels with z₁<z₂<z₃ where the level density is smooth positive. For the unbounded case the Fermi example of 645 works. For 0<v_max<1 take a smooth compact seed strictly decreasing up to the cap, zero beyond, with levels strictly inside it. All translations can be made smaller than their remaining momentum clearance.

Use y=A(r) as a coordinate, dν=w(y)dy with orientation chosen for positive measure. Around each center y_j form a compact profile p_j of width h_j by normalizing

    h_j^(−1/2) χ″((y−y_j)/h_j)/w(y),      ∫ A p_j² dν=1,

with a fixed nonzero smooth compact bump χ. Then ∫p_j dν=∫A p_j dν=0 by two integrations by parts. Supports are disjoint. For any smooth weight G, ∫ G p_j² dν tends to G_j/A_j. Also h_j ∫ C p_j⁴ dν tends to a finite strictly negative constant c_j. Both normalized expressions extend smoothly to zero width after substitution of the fixed bump variable. These statements follow by canceling the width powers before differentiation.

## The remaining anisotropy equation

Take h₁=h₃=h and h₂=βh. Compare translation profiles a=p₂ and b=√u p₁+√v p₃. All first-order momentum and current contributions vanish. At zero translation amplitude require equality of the quadratic energy and stress trace coefficients and the quartic corrected anisotropy coefficient, multiplying the last equation by h. At zero width the three conditions are

    u+v=1,   u z₁+v z₃=z₂,   c₂/β=u²c₁+v²c₃.

There is a unique strictly positive solution. The first two rows have invertible u,v minor, and the last β derivative is nonzero. Thus for sufficiently small fixed h>0 there are nearby exact solutions for these three coefficients. This width freedom matters because fixing the weights by energy and trace alone does not ensure equal anisotropy.

At that fixed width take actual translations λa and λb. Restore the complete divided moments of 645 for energy, trace and corrected anisotropy. Add to a a variable multiple of a fixed smooth compact variation q with ∫ q dν=0 and ∫ A q dν≠0, available from two separated bumps. Match the current divided by λ as the fourth equation. At λ=0 this row has nonzero derivative in the added variable and zero derivatives in u,v,β. The previous three-row minor stays invertible. Momentum vanishes identically on both sides. The implicit solution at small λ therefore matches all particle currents and stresses exactly. All profiles are smooth for that fixed width. The implicit neighborhood may shrink with h.

Use λ equal to an arbitrarily small spatial radial bump in an annulus as in 645. The same primitive construction and nesting check yield canonical maps for both states. Each has the same positive excess inside the active region. Taking amplitude to zero first, the ratio of integrated U difference to integrated excess tends to the difference of the F integrals weighted by squared profiles, since the central energy coefficient is one. The common spatial factor cancels. Sending h to zero next gives

    3[u z₁²+v z₃²−z₂²]=3(z₃−z₂)(z₂−z₁).

Finally approach l and 1 with the outer centers and keep z₂ at the midpoint. The result approaches 3v_max⁴/4. This shows sharpness for the gas inequality under the local moment and orbit restrictions. The common radiation adjustment in 645 embeds each pair individually. No claim of a common lifespan, uniform momentum derivative bounds, or optimality at finite imposed excitation follows.

**Judgments.** Conditional proved-math supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-relic-excess.md). Exact angular constraints do not improve the universal small-excitation coefficient. Fine velocity structure, deliberate pairing and a freely shrinking excitation are costs. No physical preparation, empirically calibrated reversal or explanatory saving over the equivalent constrained equations has been demonstrated.

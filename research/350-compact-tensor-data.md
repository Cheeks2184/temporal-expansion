# Can a standing tensor wave satisfy the exact compact constraints?

**LV2.** The [registered initial-data question](../ROADMAP.md) and the [compact-slice objection](../reviews/2026-12-09-transfer/bending-material-gravity.md) distinguish positivity of linear modes from integrability as initial data. Keep precisely the two-derivative gravity and bending matter of [note 347](347-cell-stability-and-gravity-calibration.md), at a strictly positive finite-box point. The relevant precedent is the closed-slice lapse equation linear in the square root of the lapse. Its ground-state condition is due to Donnelly and Jacobson. We use it to determine the homogeneous expansion required by a specific standing wave, including the departure from the integrated quadratic estimate. [Donnelly and Jacobson, Eqs. 20–22](https://arxiv.org/abs/1106.2131v3) · [Brill and Deser](https://doi.org/10.1007/BF01645610)

## An exact periodic family

Set the spatial metric to the flat cubic torus with side ℓ in proper units on the initial slice. Choose a periodic wave number k=2πj/ℓ, j≥1, a constant transverse traceless polarization eᵢⱼ with e₁ⱼ=0 and eᵢⱼeⁱʲ=1, and extrinsic curvature

    Kᵢⱼ = H δᵢⱼ + ε eᵢⱼ cos(kx¹).

Here H and ε have units of inverse proper time. Set the ordinary density and cosmological constant to zero. Use T=t, zero shift on the slice, the original affine compact angles, and zero normal angle velocities. Their spatial Laplacians and momenta vanish. Their contributions to both constraints therefore vanish exactly. The equations for the phases set their initial momentum derivatives to zero since the bending variation is proportional to D²(ND²θ); these are evolution equations. The preferred-time scalar supplies the foliation; its covariant equation follows from the metric and matter evolution through the diffeomorphism identity for timelike dT. No independent scalar datum may be used to cancel an integrated charge. The shift equation is the divergence of the momentum proportional to Aσⁱⱼ−(2/3)CΘδⁱⱼ, zero by transversality and spatial constancy of Θ=3H. In these data the prescribed quantity is physical extrinsic curvature. The coordinate derivative of the spatial metric is 2NKᵢⱼ with our sign convention and chosen shift.

Varying the lapse at fixed coordinate velocities gives −Aσ²+(2/3)CΘ²+BR⁽³⁾−L(2D·a+a²)=0. Spatial curvature vanishes and 2D·a+a²=4Δu/u for u=√N. The whole local constraint becomes

    [−4LΔ − Aε² cos²(kx¹)] u = −6CH² u.

On a connected compact torus the smooth real scalar potential and positive L give a simple lowest eigenvalue λ₀ and a strictly positive periodic eigenfunction. Normalize its spatial mean to one, a choice of the remaining time coordinate. Positivity of N requires precisely this eigenvalue. With H=±√(−λ₀/(6C)) and N=u² both periodic constraints hold pointwise. A constant trial function gives λ₀≤−Aε²/2, with strict inequality at ε≠0 since the potential is nonconstant. The lower potential bound gives λ₀>−Aε². In particular an exactly static mean geometry cannot carry this prescribed wave, even with an arbitrary smooth positive lapse, and the correction increases the required magnitude of H over the quadratic estimate. Translational symmetries and simplicity allow u to depend on x¹ alone.

A direct check uses the unweighted spatial mean of the original constraint. The divergence integrates to zero, leaving 6CH²=Aε²/2+L⟨|∇ln N|²⟩ exactly. The strict increase comes from a spatially varying lapse. Pure Einstein gravity without this operator has no lapse-gradient term to balance the local wave profile at fixed flat metric and constant H. The equal-input comparison includes the same preferred-foliation operators.

For Aε²≪Lk², the first periodic harmonic of the correction and its feedback into the eigenvalue are

    u = 1 + [Aε²/(32Lk²)] cos(2kx¹) + O((Aε²/Lk²)²),
    6CH² = Aε²/2 + A²ε⁴/(128Lk²) + O(A³ε⁶/(L²k⁴)).

Indeed, the second harmonic has free eigenvalue 16Lk² and the oscillating part of the potential has amplitude −Aε²/2. Multiplying the perturbed equation by the constant mode and averaging gives the second line. The simple free ground state has an analytic continuation in ε² near zero for the fixed torus. Choosing H=±ε√(A/(12C))[1+O(Aε²/(Lk²))] yields smooth families through the static data. The sign encodes independent expanding or contracting data for a given standing wave. At leading order the lapse has no first-order fluctuation.

**Assessment.** This constructs exact initial data for one family tangent to a combined tensor and homogeneous mode. The quadratic standing wave with its homogeneous trace fixed to zero still fails. An exact evolution over a finite interval, propagation in a cosmological medium, arbitrary mixed perturbations and nonlinear stability require more. The lapse here fixes a preferred foliation of a deformed torus and supplies no microscopic clock or κ=2 rate. Winding is present but drops out of these constraints through its vanishing momentum and Laplacian. The known static and cosmological responses retain the calibrations 1/[8π(B−L/2)] and 1/(8πC) in their respective domains, and c_T²=B/A. The initial-data construction uses no new calibration. No new observation or held-out prediction enters. Equal-input gravity with the same foliation, coefficients, compact material, box, wave and boundary data gives the identical criterion. This improves mathematical viability only for the stated family.

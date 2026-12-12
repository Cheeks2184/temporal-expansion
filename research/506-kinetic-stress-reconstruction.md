# 506 · Can a local stress history remove the unknown kinetic moment?

**LV2/P3.** The [massive moment obstruction](504-massive-annular-moments.md) leaves Qp free at fixed Qρ. Test whether the next coefficient of anisotropic stress determines it without specifying a distribution. Retain the same uniform isotropic launch, smoothness, free transport and dust frame, H>0 and E:E>0. This is an ideal curvature and velocity-gradient reconstruction. Use a spatial tetrad parallel transported along the observer, with coefficients denoting ordinary Taylor powers rather than derivatives.

Let σ=−Eτ+S₂τ²+O(τ³) be the measured dust shear. For one species the first distribution coefficient is H Df₀. The degree-two angular part at the next two orders is

    f₂|₂ = −(Df₀) Eᵢⱼ lⁱlʲ/2,
    f₃|₂ = [−(H/2)(D²f₀) Eᵢⱼ + (Df₀) S₂ᵢⱼ/3] lⁱlʲ.

Indeed the isotropic expansion acts on f₂ and the linear shear acts on f₁, contributing −H D²f₀/2 and −H D²f₀ to the order-two source along E. The shear at order two acts on f₀. Divide by three for the time integration. Spatial streaming at this order maps the even angular terms to odd ones. Directional redirection by the shear acts on angularly isotropic f₀ and f₁ and therefore does not contribute. These order statements follow from the same [Liouville equation](https://arxiv.org/abs/astro-ph/0203507) used in 504.

The spatial trace-free stress Π is the quadrupole weighted with P=p²/ε. Write its coefficients as Π₂ and Π₃. Other components in the stated closure have tilt O(τ⁵) and no rest anisotropy. With the radial measure p²dp and the normalization of 504,

    ∫ P Df₀ = −15 Qρ,      ∫ P D²f₀ = 45(Qρ+Qp).

The second equality follows from integration by parts once using (3+D)P=3P+DP and Qp=−∫(DP)Df₀/45. Angular averaging contributes 2/15. Summing over species therefore gives

    Π₂ = Qρ E,      Π₃ = −3H(Qρ+Qp) E − (2/3) Qρ S₂.

These relations hold for the aggregate, even without resolving the particle masses. Einstein's equations give Π directly from the spatial trace-free Ricci tensor times M². To measure that tensor one needs the directional information lost in the mean B of [501](501-annular-ricci.md). In particular opposite null directions cancel flux, and a set of directions spanning the symmetric spatial tensors recovers the trace-free part. The three diagonal axes alone cannot recover a general tensor.

## Reconstruction and checks

Contract first with E and divide by E:E to recover Qρ. Next subtract the S₂ contribution, contract with E and divide by −3H E:E to recover Qρ+Qp. Perpendicular residuals in the tensor equations are consistency checks. For massless particles Qp=Qρ/3 and Π₃=−4HΠ₂−(2/3)Qρ S₂, as expected from radiation redshifting. At H=0 the second inversion fails. Small H or small E magnifies errors.

Let C be measured from the two initial time slopes of total pressure and density. With all quantities defined on the original dust histories, a corrected contrast is

    [Δp_equal − 3(Qp−C Qρ) Z] / [Δρ − 3Qρ Z] → 4y Fd/F.

The denominator uses the equal-time difference. This expression removes both kinetic excesses, not the kinetic enthalpy in F. An unknown collision operator contributing to the quadrupole at cubic order, earlier angular structure, a tilted source or independent anisotropic stress invalidates the inversion. For instance an imposed quadrupole relaxation term −ΓΠ adds −ΓΠ₂/3 to Π₃ and shifts an inferred Qp by ΓQρ/(9H). This example is a moment-level modification, not a complete collision law.

**Judgments.** Conditional proved-math supporting corollary. The [independent characteristic calculation](../reviews/2026-12-11-transfer/kinetic-stress-reconstruction.md) exhibits an initially stress-invisible fifth harmonic with cubic spatial dependence that biases the inversion. Isotropy of the entire distribution on an open set is essential. The extra information is a tensor measurement through cubic order plus shear and curvature calibration, not an independent prediction of the distribution. No error model, detector or finite-duration likelihood has been supplied. Both competing metrics use Einstein gravity and can exploit this same correction. The observable alone cannot explain the rolling geometry.

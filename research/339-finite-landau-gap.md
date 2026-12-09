# The finite-gap onset of a probe with two spatially varying twists

**LV2/D47.** The [question at 6813c0d](../ROADMAP.md) tests [the projected face calibration](338-landau-face-calibration.md) while retaining the excited microscopic orbitals. Use one particle, one internal magnetic flux quantum and square transverse physical and microscopic tori, with sides L and l respectively. The probe is a scalar on this product configuration space. Only the first torus lies in physical space. The third physical direction is free and has trivial holonomy. This is a static linear instability calculation. It tests how much the adiabatic projection changes the volume inferred from a measured onset.

In length units let B=2π/l², k=2π/(Ll), and b=k²/B=2π/L². In physical coordinates x,y and internal coordinates u,v use the connection potential

    A = kx du + (Bu+ky) dv .

With covariant momenta Π=−i∂−A, translating by L in x or y shifts A by d(kLu) or d(kLv), and translating by l in u shifts it by d(Blv). Translation in v leaves A fixed. The corresponding wavefunction phases exp(iχ) obey the bundle cocycle because kLl=Bl²=2π. This implements the two twists (a sign convention for both) as well as the original internal flux. A constant Wilson phase can be included without changing the commutators. The static Hessian with a real scale μ>0 is

    H = Πₓ²+Πᵧ² + α(Πᵤ²+Πᵥ²−B) − μ²,     α>0 .

At frozen x,y the internal ground energy is set to zero. The gap in the Hessian is Δ=2αB, in inverse length squared. The subtraction defines the measured bare coefficient μ at constant twists. It does not supply a gravitational vacuum subtraction. Varying the positive internal stiffness α leaves the ground eigenvectors and their Berry curvature fixed.

## Exact lowest eigenvalue on the compact product

In the ordered momenta (Πₓ,Πᵧ,√α Πᵤ,√α Πᵥ) write the commutator matrix as i times a real antisymmetric matrix. Its independent nonzero entries are √α k at (1,3) and (2,4), and αB at (3,4). A constant orthogonal rotation puts it into two oscillator blocks of magnitudes λ₊ and λ₋. The trace-square and absolute Pfaffian give

    λ₊²+λ₋²=(αB)²+2αk²,       λ₊λ₋=αk² .

For each block choose a ladder operator with [a,a†]=1. The corresponding sum of momentum squares is λ(2a†a+1). The compact magnetic Laplacian is elliptic with smooth ground eigensections. Covariant differentiation along any constant torus vector respects the transition functions, including after rotating the four weighted momenta. A lowering operator sends a ground eigensection to zero or an eigensection lower by 2λ. The latter is impossible for either positive λ. Thus the simultaneous zero-point energy is attained even when the rotated basis does not respect coordinate periods. The general constant-field torus spectrum and its global analysis are known. [Sakamoto and Tanimura v2](https://arxiv.org/abs/hep-th/0306006v2)

Consequently the lowest eigenvalue and its unique zero as a function of positive b are

    E_min = √[(αB)²+4αB b] − αB − μ²,
    b_c = (μ²/2)(1+μ²/Δ),       L_c²=4π/[μ²(1+μ²/Δ)] .

A positive quartic does not affect this linear onset. For b<b_c the zero-order-parameter state has a negative quadratic direction. The large-gap result of note 338 is recovered as Δ/μ²→∞. At fixed b the expansion above −μ² is 2b−4b²/Δ+O(b³/Δ²). The first correction lowers the projected eigenvalue as required by the variational principle. The relative change in the critical field from its projected value is exactly μ²/Δ. Thus an accuracy target δ in this field requires Δ≥μ²/δ for this microscopic realization. Three identical independent copies with paired spatial twists give the same simultaneous threshold, if all longitudinal zero modes are allowed.

**Scope and comparison.** This provides a finite-gap prediction against the projected probe for identical bare μ and twist winding. An independently measured gap would make the change in onset testable in this material. Neither the compact topology nor the Chern number fixes Δ. The result assumes the product kinetic operator, chosen constant gap offset and external phase texture, unit filling, both torus metrics and the specific Hilbert bundle. Interactions, backreaction on the phases, relativistic time dynamics and other internal multiplets remain open. The ordinary gauged quantum system supplied to Einstein gravity gives the same spectrum. No cosmological observation, independent vacuum cancellation or full rolling stress follows. The [independent review](../reviews/2026-12-09-transfer/face-spectrum-vacuum-and-publication.md) confirms the spectrum and the volume correction (1+μ²/Δ)⁻³ᐟ² relative to the projected critical volume.

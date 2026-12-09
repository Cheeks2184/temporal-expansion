# Can a nonuniform material hide its winding in regions of small volume?

**LV1/D47 and LV2.** The [question at 61e7e5a](../ROADMAP.md) removes the uniform-amplitude and linear-phase assumptions in [note 343](343-dynamical-phase-carrier.md). A material might store phase gradients in small regions or pass through zeros where winding changes. Test its full field equations with only a spatially averaged enthalpy budget. Work on a flat expanding FLRW metric with a fixed compact comoving three-torus, scale factor a(t) increasing from zero at proper time t=0, and finite early conformal age ∫₀ᵗ dt/a. The metric is prescribed in this matter test. An exact Einstein solution with this metric must pass the test and also source the requisite pointwise stress.

Use any finite number of minimally coupled canonical complex fields with the quartic potential of note 343, each in the normal probe branch with no spatial source. Averages and normalized Lᵖ norms below refer to the comoving torus; the homogeneous physical volume factor cancels. In particular use p=tr(Tⁱⱼ)/3 locally, allowing anisotropic stresses. For one field the exact traced enthalpy and its equation are

    ⟨ρ+p⟩ = 2‖Ψ̇‖₂² + (2/3)a⁻²‖∇Ψ‖₂²,
    Ψ̈+3HΨ̇−a⁻²ΔΨ+F(Ψ)=0,       F(z)=λ(|z|²−v²)z.

Suppose the sum of these enthalpies is o(a⁻²) as a→0. This is much weaker than the restricted O(a⁶) enthalpy, and also follows if other uncoupled dark components share that budget with nonnegative averaged enthalpy. Assume smooth periodic solutions on each positive-time compact slab. No lower bound on the modulus, upper bound on the local energy density, or common phase gradient is required.

## An estimate on the spatially varying energy

Write m(t)=⟨Ψ⟩, w=Ψ−m. Then ‖∇Ψ‖₂=o(1) and ‖Ψ̇‖₂=o(1/a). The latter is integrable in proper time by the finite conformal-age assumption. The mean therefore has a finite early limit and is bounded. Poincaré–Sobolev on the fixed torus gives ‖w‖₆≤C‖∇w‖₂, hence ‖Ψ‖₆ is bounded near zero despite any local concentration. The pointwise cubic difference and Hölder's inequality give

    ‖F(Ψ)−F(m)‖₂ ≤ Cλ(v²+‖Ψ‖₆²+|m|²) ‖w‖₆ ≤ B‖∇w‖₂.

B is finite on the early interval and can depend on the solution and torus. For E=‖ẇ‖₂²+a⁻²‖∇w‖₂², periodic integration by parts and ⟨ẇ⟩=0 yield

    Ė = −6H‖ẇ‖₂²−2Ha⁻²‖∇w‖₂²−2 Re⟨ẇ*,F(Ψ)−F(m)⟩
      ≤ (−2H+B a)E.

The last pairing denotes the average product with complex conjugation on ẇ. Consequently for 0<tᵢ<t,

    a(t)²E(t) ≤ a(tᵢ)² E(tᵢ) exp[B ∫ₜᵢᵗ a(s)ds].

The right side tends to zero as tᵢ→0. It follows that each carrier is spatially constant. The same estimate on successive compact regular time slabs propagates that conclusion as long as the source-free normal equations apply. A smooth field zero and an arbitrarily small volume filling fraction do not evade the estimate. A uniform amplitude may evolve but cannot label spatial cells. On the stated early branch its angular momentum a³ Im(Ψ*Ψ̇) is conserved and vanishes in the limit. Its phase is therefore constant on intervals of nonzero amplitude. A signed radial solution can pass through zero. At a finite initial time the displayed inequality instead transmits an initial energy budget with a finite amplification factor. A small nonzero seed can then matter and the singular-limit verdict alone gives no finite-epoch exclusion.

## A nonzero winding at the borderline rate

On a prescribed spatially flat radiation background a=Aη with conformal time η and A>0, put χ=aΨ. The canonical equation becomes

    χ″−Δχ+λ(|χ|²−a²v²)χ=0.

It is regular at η=0. Choose smooth periodic data χ(0)=0, χ′(0)=A g(x). Local smooth semilinear wave evolution gives χ=Aηg+O(η³) in spatial smooth norms because χ″(0)=0. Thus Ψ→g, its proper-time derivative is bounded, and

    a²⟨ρ+p⟩ → (2/3)‖∇g‖₂².

For a nonzero winding choose g=f₀ exp(2πin x/L₀), with fixed nonzero f₀ and comoving side L₀. Its phase stays defined for sufficiently small positive η. Three equal copies along the three axes have homogeneous isotropic total stress. The a⁻² enthalpy is subdominant to radiation but exceeds the restricted enthalpy. This establishes the borderline power in the prescribed matter problem. Gravitational backreaction would change the exactly radiation scale factor. Linear FLRW waves with nonconstant regular profiles at the singularity have established existence results. [Girão, Natário and Silva](https://arxiv.org/abs/1809.09633v1)

**Assessment.** No new cosmological likelihood enters. Cosmological viability fails this early stress test for a regular classical material of this type that is to carry identifiable spatial cells all the way from a dust or radiation singularity. The test applies for independently changed dust abundances whenever the stated geometric conditions persist. An equal-input Einstein theory with identical kinetic terms, couplings, potential, compact volume, vacuum convention, regularity and initial preparation derives the same theorem. There is no explanatory or predictive advantage over that baseline. Finite-epoch production, quantum fluctuations with a specified stress prescription, driven or gauged fields and inhomogeneous gravity require separate calculations. The [independent referee](../reviews/2026-12-09-transfer/inhomogeneous-phase-carrier.md) verified the estimate and the radiation example and identified the conserved-charge constraint on the remaining uniform phase.

# 374. Does a zero of pair scattering survive changing a clock's inertial mass?

**LV1/D47 and LV2.** The independent publication review at 3666d0b proposed testing the zero pair shift assumed by the spin material. Grant an internal excitation of *physical* rest-energy gap Δ>0 whose kinetic mass changes from m to m+Δ in units c=ℏ=1. Hold the finite-range pair potential fixed between internal states. The discriminator is a term linear in density in the dilute clock frequency; the restricted rate's first correction is quadratic. Purely field-dressed splittings need not give this kinetic Hamiltonian, so this tests a distinct material hypothesis. [Review and registration](../reviews/2026-12-09-transfer/exchange-spin-and-publication.md) · [Scattering variational identity](https://arxiv.org/abs/2108.08099) · [Condensate and thermal collision shifts](https://arxiv.org/abs/cond-mat/0208294)

For an energy-independent, real, bounded, central potential W(r) supported on [0,R], write μ for the two-body reduced mass. Work in the zero-energy s wave on a regular interval of μ with no scattering-length pole. Normalize the reduced radial solution by u(0)=0 and u(r)=r−a for r≥R. Differentiating the radial equation u″=2μWu gives

    (u ∂_μu′−u′ ∂_μu)′ = 2Wu²,       ∂_μ a = 2∫₀ᴿ Wu² dr.
    μ∂_μ a = R−a−∫₀ᴿ u′² dr
            = a−∫₀ᴿ (u′−1)² dr.

The endpoint evaluation uses u′(R)=1, ∂_μu′(R)=0. No assumption on the sign of W is needed. Thus d(a/μ)/dμ=−I(μ)/μ², with I=∫(u′−1)²≥0. Equality requires u=r throughout, hence W=0 almost everywhere. For every nonzero potential the contact coefficient 2πa/μ strictly decreases along the regular interval. At a zero of a, even a sign-changing potential gives a strictly negative derivative of a. A zero for the free channel therefore cannot recur at a larger reduced mass on that same interval. A pole or a change in the potential invalidates that finite comparison.

Let μ₀=m/2 and μ₁=m(m+Δ)/(2m+Δ). Prepare an all-ground-state homogeneous condensate on its dilute scattering branch with a(μ₀)=0 and negligible population transfer. At first order in the dilute contact description the energy to make one distinguishable excited atom at zero momentum is

    ω=Δ+[(N−1)/V](G_ge−G_gg)+o(n),       n=N/V,
    G_gg=2πa(μ₀)/μ₀=0,    G_ge=2πa(μ₁)/μ₁.

Each newly excited atom replaces precisely N−1 ground-state pairs. The leading term is the difference of energies of the dilute quasiparticle branches, with a weak spectroscopic probe addressing that excitation, rather than a claim for the centroid of a broadband sudden-pulse spectrum. The contact convention has the identical-boson factor 1/2 in the ground–ground energy density and one for the cross interaction. Spin-changing channels, thermal bunching, recoil, losses, multiparticle binding and state-dependent microscopic potentials are outside this model. An attractive cross interaction is a statement about the metastable scattering branch when deeper bound states exist.

For fixed Δ on a pole-free interval the coefficient G_ge is strictly negative. For small Δ, μ₁−μ₀=Δ/4+O(Δ²/m), so

    lim_{Δ→0⁺} G_ge/Δ = −2π I(μ₀)/m² .

The reduced shift per density in the calibrated rate ω/Δ can remain finite even for a small gap. This expression has volume units since I has length units. A three-body shift of order n² cannot cancel the linear term as n→0. If W vanishes identically, a microscopic three-body interaction with exactly empty two-body sectors evades this obstruction. Independent retuning of the excited pair potential, a resonance crossing, or internal-state dynamics beyond one elastic channel also changes the test. No claim about the size of a true laboratory shift follows without measuring or calculating I and specifying the readout.

**Accounting and verdict.** Both accounts receive the same atomic rest energies, reference spectrometer, branch, projection, pair potential and scattering zero. The equal-potential assumption is favorable to deriving the transition without another coupling. Even so it supplies a different leading density power when the kinetic mass changes. This is a conditional source–clock compatibility failure, not an observed exclusion or a theory of the common vacuum energy. Equal-input Einstein gravity predicts the same dilute response. The result does not apply automatically to external Zeeman energy in the single-orbital experiment of note 372.

A spectrometer measures this branch energy as a line only if the prepared branch has measurable weight and sufficient lifetime at the chosen volume and interrogation time. The ideal-bath limit makes even the perturbative residue singular. For a stationary polarized state in a finite box with spin-independent forces and uniform zero-recoil excitation, closure gives the complete spectral centroid exactly: ω̄−Δ=−[Δ/(m+Δ)]⟨T_g⟩/N, where T_g is the total initial kinetic energy. The potential commutes with the spin flip. Finite-band measurements require their own spectral weights. [Referee derivation and square-well pole counterexample](../reviews/2026-12-09-transfer/euler-ensemble-and-mass-defect.md) · [Mobile impurity energy and residue](https://arxiv.org/abs/1503.06979v2)

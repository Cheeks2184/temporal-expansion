# 167. A uniform BBN expansion bound on the accelerating κ=2 branch

**LV2 · independently checked feasibility bound.** At the same ordinary plasma state, how much can changing the late-time dark law itself alter the expansion during nucleosynthesis? Compare flat rolling κ=2 with ΛCDM at the same H₀ and present ordinary and dark densities. Use the standard Einstein equations with constant reduced Planck mass M, natural units and 0<a≤1. All components have nonnegative energy, all present pressures except the dark pressure are nonnegative, and the rolling branch accelerates today. Compare the direct source in Friedmann’s equation at common plasma state. A self-consistent computation of the temperature and nuclear abundances in two thermal histories is a subsequent test. [Registration](../predictions/restricted-bbn-expansion.md) · [Restricted density law](131-induced-volume.md) · [PRIMAT thermal and nuclear evolution](https://arxiv.org/abs/1801.08023)

Let Ωₓ=ρₓ₀/ρcrit,₀ and y₀=−w₀. Present acceleration gives 3Ωₓ y₀>1+3Σordinary Ωᵢwᵢ≥1. The geometric density obeys ρₓ₀≤ρₓ(a)≤ρₓ₀/√y₀ throughout the past. Combining the two inequalities gives

    0 ≤ ρₓ(a)−ρΛ < ρcrit,₀ Ωₓ [√(3Ωₓ)−1] ≤ (√3−1) ρcrit,₀.

The bound is independent of the fitted transition parameter and of the temperature-to-scale-factor relation. At fixed thermal state HΛ²≥ργ/(3M²), with ργ=π²Tγ⁴/15 for a blackbody photon bath. Other positive species only increase the denominator. Rationalizing the difference of the two positive Friedmann roots gives

    0 ≤ (Hκ−HΛ)/HΛ ≤ (ρₓ−ρΛ)/(2ργ)
                     < 4.51×10⁻²⁷ [H₀/(100 km s⁻¹ Mpc⁻¹)]² [10 keV/Tγ]⁴.

For reproduction, the coefficient before outward rounding is (√3−1)×3(2.435×10²⁷ eV × 2.13312×10⁻³³ eV)²/[2(π²/15)(10⁴ eV)⁴] = 4.50249×10⁻²⁷. Direct subtraction of two machine-precision Friedmann rates at these temperatures would lose the effect. The inequality uses positive photon energy evaluated at the local temperature; it needs no assumption of constant relativistic species through electron–positron annihilation. The same argument works with a stated lower bound on photon energy if corrections to the ideal photon equation of state are retained.

**What remains physically testable.** This is a conditional background result for every accelerating member in the registered H₀ domain. It falls below the 10⁻⁶ design screen even at the cold edge. It leaves open the compatibility of the baryon densities inferred in distinct CMB fits with deuterium and helium, background changes from energy injection, the scalar’s microscopic or perturbative validity, and the fully coupled abundance response. A viable completion that introduces a new positive early component does not inherit the dark-density ceiling without a derivation. The matched scalar and transient fluid share this background bound; its satisfaction gives no relative predictive or explanatory gain. A registered transfer of the independently inferred baryon densities through one common reaction network is a separate, potentially informative comparison.

**Independent check.** The [reviewer](../reviews/2026-12-09-transfer/restricted-bbn.md) recovered the coefficient directly in SI units. Matching the ordinary energy density includes the neutrino distributions; equal photon temperatures alone do not ensure that equality.

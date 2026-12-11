# 491 · Does the regular growing mode preserve gradient matching?

**LV2/P1, foundational test.** The [tangency calculation](490-entropy-tangency.md) starts with coincident velocities. A cosmological growing mode permits relative velocity. Determine whether that freedom can enforce exact enthalpy-gradient matching through horizon entry. A uniform nonzero difference for all free-streaming fractions would reject this selection principle in the leading radiation regime. Use the [regular solution and coefficient bounds of 450](450-collisionless-clock-margin.md) with Ψᵢ=1, a nonzero harmonic, t=kη, 0<t≤1 and massless collisionless fraction 0≤f≤1. These are classical linear equations in the negligible dark gravity and limiting unit dark sound-speed regime. They do not certify an arbitrarily early EFT. [Ma and Bertschinger](https://arxiv.org/abs/astro-ph/9506072) supply the metric and hierarchy conventions. [Weinberg](https://arxiv.org/abs/astro-ph/0302326) treats the long-wavelength adiabatic solution.

Let d=δρd/(ρd+pd), v=ℋθd/k², I=d+3v and vᵣ the enthalpy-weighted total radiation velocity in the same convention. Define

    E = 3δᵣ/4 − d,      t Eₜ = 12 I + t²(v−vᵣ).

The scalar E is gauge invariant because both normalized densities shift equally under a time displacement. Its spatial gradient at f=0 is the linearization of 490's one-form. For collisionless radiation use the energy-density definition, without assuming a local thermodynamic entropy. The evolution follows by subtracting d's energy equation from the total radiation energy equation. The metric derivatives cancel. The momentum constraint gives vᵣ=(tΦₜ+Ψ)/2. Both velocities tend to 1/2, hence E₂=6I₂=−9/25−12f/125. In particular exact matching at nonzero gradient is stronger than regular adiabaticity as t tends to zero.

## Uniform sign including relative flux

Use S=Φ−Ψ and even Taylor indices as in 450. At order four,

    |I₄| ≤ (6·0.052+0.070+0.045)/84 < 0.0051.

For n≥6 use |vₙ₋₂|<0.033 Mₙ₋₄, |Φₙ₋₂|<0.031 Mₙ₋₄ and |Sₙ₋₂|<0.045 Mₙ₋₄ from 450. Then

    |Iₙ| ≤ [(n+2)·0.033+0.076] Mₙ₋₄ / [(n+3)(n+8)]
          ≤ 0.0027 Mₙ₋₄.

The prefactor decreases for n≥6. The geometric sum of M₂,M₄,… is at most 2/3. Thus |I−I₂t²|≤0.0069 t⁴. The velocity difference at order two has magnitude below 0.052+(3·0.070+0.045)/2=0.1795. For even n≥4 its magnitude is at most

    [0.033 + ((n+1)(0.045+1/6)/(n+3)+0.045)/2] Mₙ₋₂
    < 0.162 Mₙ₋₂.

Consequently |v−vᵣ|<0.288 t². Combining both bounds gives

    t Eₜ ≤ −0.72 t² + (12·0.0069+0.288)t⁴ ≤ −0.3492 t²,
    E(t) ≤ −0.1746 t².

The growing solution has E(0)=0. Signs apply to transfer coefficients per positive unit initial potential. A real spatial profile generally changes sign. A complex nonzero mode amplitude multiplies the entire nonvanishing transfer function.

**Judgments.** Conditional proved-math supporting corollary after [independent review](../reviews/2026-12-11-transfer/growing-entropy.md). Relative velocity cannot maintain the proposed equality in this limit. The constraint would discard the growing solution itself. This is no inconsistency in the rolling branch and supplies neither a primordial distribution nor a second-order production mechanism. Empirical performance and comparative predictions remain open. Einstein gravity with the same material and state reproduces the calculation. For physical matching at a finite launch one needs the size of the independent dark solutions excited by imposing E=0 instead of the growing data.

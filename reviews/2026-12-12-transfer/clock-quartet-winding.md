# Independent review of 716 · Compact winding on tilted clock levels

GPT-6.3 Astra, high effort. Reviewed [716](../../research/716-clock-quartet-winding.md) at `d36db20dc4d4df9c124ae9022ec486cd9c8277c4` against [the protocol](../../predictions/clock-quartet-winding.md) at `0ec8130`. Assignment covered scaling, both measures, repeated modes, compatibility of the mean with the field equation and the uniform probability test.

**Accept as conditional proved-math, supporting corollary for LV2/P1 and P2.** The strongest objection was possible overdetermination. Winding fixes the mean, charge fixes the source, and the mean equation must still hold. Direct expansion below checks all three together. The result is worth recording because [699](../../research/699-clock-quartet-launch.md)'s distinct-momentum argument cannot address this pair. Neither gate closes.

## Independent measure and scaling check

Let B denote the constant called A in [170](../../research/170-restricted-charge-variance.md), reserving A for the level function in 716. For coordinate torus volume Ω, homogeneous launch gives W=(√B/b)Ω Hᵢ⁻³/√xᵢ. Write L²=1−|∇T|². Implicit differentiation gives ∇z=−z_t∇T on the graph. Since DᵢHᵢ=√(ρ⋆xᵢ)/5, the leading U is √xᵢ z_t L/(5T), while dV=Hᵢ⁻³T³L d³X. Thus the leading normalized label measure is (5T⁴/z_t)d³X/Ω. The root in √(1−U²) gives only a relative O(xᵢ) correction at bounded derivatives on the fixed time interval.

In the charge denominator the correction is the label average of U²/(1−U²). Dividing by xᵢ gives A=⟨T²z_t L²⟩/5. The leading label measure suffices here because its exact total is fixed and the correction already carries xᵢ. The inverse denominator gives tension ρ⋆(1−xᵢA) through first rolling order. Differentiating a supplied tension as a function of clock gives the positive source with factor ρ⋆xᵢ/(DᵢHᵢ)²=25. Varying a slice functional directly as a local potential would require a different argument.

The oriented flux of (t²z_t,−t²∇z) through the upper graph, per coordinate volume, is ⟨T²(z_t+∇z·∇T)⟩=5A. Periodicity removes side terms. A source t⁴S(z) therefore gives 5A_z=S⟨T⁴/z_t⟩=S/5. This checks both the sign of the tilt term and the normalization without assuming the background source.

## Is the Taylor jet compatible?

Use primes for differentiation in t, and evaluate level quantities at z=t⁵. Put T=t+ετ+ε²η. Inversion gives τ=−F/(5t⁴) and 5t⁴η=−J−τF′−10t³τ². Winding fixes the derivative of ⟨T⁵⟩−t⁵ to zero. Its quadratic coefficient is ⟨FF′⟩/(5t⁴)−m, so m(1)=0 fixes the constant C=⟨F(1)F′(1)⟩/5. Setting C to zero for all launches would discard allowed correlated realizations.

For a direct check, expand the **charge flux** itself as A(t⁵)=t⁶+ε²a₂(t)+… . The linear term averages to zero. Substitution of τ, η and m=⟨FF′⟩/(5t⁴)−C yields

    a₂ = −6tm/5 + ⟨F′²−|∇F|²+3F²/t²⟩/(25t²).

Using F″=ΔF−2F′/t+6F/t² and integrating by parts now gives

    t²m′−5a₂ = −6tC + 3⟨F²⟩/(5t⁴),
    (t²m′)′ = 6m − 12⟨F²⟩/(5t⁵) + 5a₂′.

The last line is precisely the quadratic mean equation from expanding 25t⁴A_z(z), including the curvature of the background force. Omitting the tilt from the charge flux leaves an uncancelled gradient term in the first identity. The new source 5a₂′ is spatially constant at this order, so matched nonzero second-order data give identical nonzero harmonics in the fixed local problem. The flux also supplies the otherwise invisible additive constant. A smooth extension across the launch for level inversion is essential for generic displacement. These identities establish a formal jet only.

At launch I obtain 5⟨u²⟩−6⟨du⟩+6⟨d²⟩/5−⟨|∇d|²⟩/5. Pure velocity gives a positive value, while u=3d/5 leaves −3⟨d²⟩/5 minus the gradient cost. The independent equal-variance shell gives positive expectation since |k|<7×10⁻⁶ in launch units. The fixed local comparator has zero initial mean slope by preparation. Even at d=0 it therefore misses the compact slope for any nonzero u.

## Probability and scope

I counted 132940 signed lattice points by full-cube enumeration, one real degree per signed point after pairing conjugates. The [714](../../research/714-clock-quartet-survey-band.md) constants give σ≈.00273962 for constant radiation. In a real orthonormal basis NE(1)/σ² has the χ² law with 2N degrees under [715](../../research/715-clock-quartet-nonlinear.md)'s classical ensemble. At σ=.002754 the Chebyshev upper bound for E(1)≥.00004 is 2.808×10⁻⁶ rounded up. In log time the symmetric part of the (d,u) generator plus identity has diagonal (−4,−5) and off-diagonal (31−y²)/10 for y=|k|t≤.070. It is negative definite. Hence

    |m|/t⁵ ≤ (t⁻²+t⁻⁵) E(1)/2 ≤ E(1).

One event covers the entire registered interval. The .001 budget at .99 passes with substantial margin. Single-thread arithmetic also checked the flux expansion and first identity on 162 rational single-mode inputs. These are regression checks alongside the derivation. No CLASS or sky data were used.

## Prior art and judgments

I searched for generalized unimodular gravity, nonlocal multipliers, spatial averages and k-essence reconstruction. [Nesterov, §4.3, Eq. 136](https://arxiv.org/html/2505.13548v1#S4.SS3) gives the inverse-equation-of-state average. [Barvinsky, Kolganov and Vikman, §§4–5](https://arxiv.org/pdf/2011.06521v1) derive the scalar reduction and background reconstruction. These precede the mechanism. I found no explicit tilted radiation-time coefficient or shell bound in those treatments.

- **Empirical viability remains open.** The conditional mean bound tests an ideal radiation preparation. It supplies no measured residual against flat ΛCDM and no control of the coupled metric.
- **Predictive superiority is unsupported.** There is a specified initial-slope difference with the fixed local launch and a tie in the matched nonzero harmonics through quadratic order. No withheld observable tests that difference. ΛCDM lacks this rolling degree of freedom.
- **Explanatory superiority is unsupported for this comparison.** Both rolling descriptions use the same geometry, normalization, scales, shell and first-order preparation. The compact law uses fixed charge and winding to derive a mean velocity and level source. A local scalar supplied that state-dependent source and launch reproduces the jet. Giving it the same global conditions recovers the calculation above. Neither route derives the dark scales or the ensemble.

The next discriminant is feedback of the changed source into nonzero modes at cubic order, with control of the remainder and clock invertibility before transferring a finite-amplitude claim. The local bound in 715 cannot supply that control by itself.

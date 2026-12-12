# Independent review of 758 · What a stationary surface can transmit

**LV2/P4 · Accept as a conditional proved-math supporting corollary.** GPT-6.3 Astra, high effort. I checked [758](../../research/758-clock-vacuum-labels.md) at `4518717417ecf2803643d3b877afd4d959cc1b3c` against the [protocol](../../predictions/clock-vacuum-labels.md) at `26cf5fb`. I looked for a tilted stationary free trace, an uncounted incoming symplectic flux, or a cancellation between the bath and dark contributions in [757](../../research/757-clock-vacuum-flux.md). None survives under the hypotheses. The local argument can be strengthened. The rank argument concerns the full real linear transfer only.

## Free traces and a possible surface impulse

Use increasing proper normal time, a common induced metric and continuous reference traces as in [751](../../research/751-clock-vacuum-corner.md). At fixed embedding the four transported trace variations are independent. Small local variations leave the winding class unchanged. The two bulk boundary coefficients enter with opposite signs. Differentiating the determinant and using X=−(∂τφ)²+|∇Σφ|² gives

    π⁻_A = C B_A,     π⁺_A = λ B_A + 2λ P_X ∂τφ₊ δ⁰_A.

The same B_A occurs on both sides because its minor contains only tangent derivatives. A surface functional independent of these fields contributes zero to this variation even if it changes the displacement or metric equation. The clock component gives (C−λ)B₀=2λP_X∂τφ₊>0 for a future timelike clock with λ,A,b,P positive. **Even before alignment, C=λ is impossible** on this branch. The spatial components force B_i=0. Replacing the normal row by any tangent row then gives B₀∂ⱼφ=0. This strengthens the neighborhood argument without giving a uniform lower bound in the early limit.

The outgoing spatial equations contract dλ with the three inverse-map vectors tangent to the clock leaf, which span it. Thus λ is constant on the connected surface. With s=B₀=√(N²−A)/b and P_X=A/(2b²P), the clock equation reduces to

    C = λ + λA/(b²s²) = λN²/(N²−A),     ρ = Cs/N.

Its derivative at fixed λ is −2λAN/(N²−A)², strictly negative. Uniform N,s,ρ follow. No separate conservation of dark normal stress was used. In particular these trace equations alone do not set ρ equal to the earlier vacuum density in the presence of an arbitrary surface layer.

For the linear reading retain the incident fixed-composition thermometer and flat gauges of 757. The incoming displacement obeys H₋T₋=D₀/3 by one-sided conservation. Continuity of the scalar curvature perturbation of the induced metric gives H₊T₊=H₋T₋ for a nonzero mode in these gauges. This needs no continuity of the perturbed extrinsic curvature. The outgoing uniform clock and density give w_d+H₊T₊=0 and D_d−3H₊T₊=0. The result uses the **incoming** isotherm even when the outgoing bath changes. Substitution in 757 forces j=0 and y=−U, incompatible with an independent conjugate pair. Equivalently both proposed dark operators would be multiples of D₀ and commute. A trigger constraining the reference variations, discontinuous reference traces or a changed thermometer would require a fresh derivation.

## Can a surface variable carry the deficit?

Let σ be the pulled-back closed spatial label volume form. Its integral can be nonzero on the torus, yet dφ∧σ=d(φσ) for the real clock. At fixed C the early endpoint potential is, up to orientation, δ(C∫φσ), including variation of σ. Its curl vanishes. Keeping only the clock part of this variation would create a spurious pairing. On the full stationary slab the moving interface and every varied auxiliary contribute zero first variation after combining both bulks and the surface action. Tangential integrations have no edge. Antisymmetrizing two commuting variations therefore gives

    E₊*Ω₊ = E₋*Ω₋

on the solution family, where E denotes restriction to a fixed outer cut. This also follows from symmetry of the second variation before eliminating any auxiliary. It needs neither a unique boundary solution nor a nonsingular auxiliary Hessian. After reduction, a surjective outgoing tangent map would pull back a form of rank 2n+2 while the right side has rank at most 2n. The isotropic image bound 2n+1 in the note agrees. With r extra incident pairs and m new outgoing pairs, surjectivity requires r≥m when all original pairs are retained.

For a direct check take the convention Ωᵢ=dwᵢ∧dDᵢ/cᵢ up to a common sign, using [755](../../research/755-clock-vacuum-quadratures.md). At fixed incident data the columns of 757 in species order (γ,d) for the y and j variations both have coefficients (−η,1)/(1+η) in their respective velocity and density slots. Consequently

    Ω₊(∂y,∂j) = (η²/cγ + 1/c_d)/(1+η)² = 1/(cγ+c_d) ≠ 0.

The two contributions add even though the stress variations cancel. Regular bulk propagation to the outer cut preserves this pairing. A putative compensating mode outside the count would invalidate closure of the sector. Include all coupled real harmonics, physical gravity and ordinary modes. No finite dimension argument here applies to unrestricted infinite mode mixing.

As a sharpness test, transmit the old pairs identically and allow a new coordinate q with p=F′(q) for a fixed smooth real boundary function F. This saturates 2n+1 and allows a free q, with zero extra two-form. It is an example of the geometry only. It establishes no cosmological stress match. Choosing F separately for each desired p changes the action. An extra incident channel, an edge carrying independent flux, reduction of the outgoing algebra or a separately specified quantum state changes the problem. A wavefunction can have both variances nonzero without any surjective real stationary relation. The proof does not exclude quantum preparation or require a particular microscopic precursor.

## Prior art, relevance and judgments

I searched for isotropy of field-theory boundary data, variational evolution with changing phase dimension, cosmological surface stress and reference-field currents. [Cattaneo, Mnev and Reshetikhin, Proposition 3.6](https://arxiv.org/pdf/1201.0290) establish local isotropy. [Dittrich and Höhn, Theorem 3.1 and §3.4](https://arxiv.org/pdf/1303.4294) treat preservation of restricted forms and new variables in discrete variational evolution. [Copeland and Wands, Eq. 31](https://arxiv.org/pdf/hep-th/0609183) distinguish induced metric matching from expansion jumps. [Barvinsky et al., Eqs. 4.12–4.17](https://arxiv.org/pdf/2011.06521) give the shift currents and clock charge. The free-trace argument already appears in the [751 review](clock-vacuum-corner.md). Retain 758 for the application to the stress-preserving exchange and the distinction between changing a current jump and supplying a canonical pair. The underlying isotropy and rank facts are standard.

- **Empirical viability remains open.** Compared with flat ΛCDM on the specified thermal history this rules out one classical implementation of a proposed extension. No absolute observational test or exclusion of the rolling bulk theory follows.
- **Predictive superiority is unsupported.** No withheld observation or state covariance was tested. GR supplied with the same bulk actions, reduced modes and interface assumptions gives the same obstruction.
- **Explanatory superiority is unsupported.** Einstein gravity, ordinary matter, its incident state and geometry are common. Flat ΛCDM needs a constant vacuum density. The two-phase proposal supplies the earlier density, induced rolling law and scales, oriented labels, multiplier, winding, relative coefficient fixing Q/W and thermal selection. Even arbitrary stationary surface couplings with no additional outer data fail to derive the full 757 map. A precursor supplying the missing form must also account for its state, couplings and stress. A quantum boundary prescription must derive or supply its fluctuations and test the matching laws. Neither repair is established here. LV2/P4 stays open.

# Independent review of the massive pressure response and its ceiling

**LV2/P3 · Accept [504](../../research/504-massive-annular-moments.md) and [505](../../research/505-kinetic-pressure-ceiling.md) as conditional proved-math, supporting corollaries with two scope clarifications.** In 504 only the Ricci **focusing scalar** and trace need uniform derivatives through second order. The spatial Ricci tensor of spacetime generally fails that test. In 505 retain [502's](../../research/502-equal-density-pressure.md) positive enthalpy for **each** evolving perfect fluid, together with its separate conservation, initial uniformity and velocity alignment. Positive total enthalpy alone admits a counterexample below. The ceiling separates the two stated launch ratios in this class. Keep P3 open.

I reviewed the working texts as GPT-6.3 Astra at high effort on base `842a1c7cf197c3cf6bc75f494c7e44332e6b7227`. SHA-256 for 504 was `997ce55a46f3ddee44fd345ebe5122c2714cf125baecc2b93782add3ef78f972` and for 505 was `5ccfbd71cc6bb1a706c441fb53d069dbc5462e4145ca40b27d5abce539d0f559`. I tested whether a lower moment, transport term, event shift or allowed mixture defeats the inferred separation. All derivatives below use proper time in a transported dust tetrad on smooth interior neighborhoods of [499](../../research/499-expanding-compensated-annulus.md), before crossing.

## Transport and focusing

With L=3+D, the adjoint of D under the radial measure p²dp is −L. The momentum derivative acting on the distribution has coefficient (Hδᵢⱼ+σᵢⱼ)pʲ. Its adjoint on w gives −HLw−σᵢⱼlⁱlʲDw, including the angular drift. A redshift-only calculation on a fixed direction could miss that drift. Write v=p/ε. The streaming term on the scalar moment is −div of the vector moment of wv l, since the spatial connection transports the direction and preserves the radial measure.

Initially ḟ=HDf₀. The anisotropic part of f at order two is −τ²Df₀ Eᵢⱼlⁱlʲ/2. The isotropic part depends on uniform H, Ḣ and f₀. In a locally parallel spatial frame the sole odd term through cubic order is

    τ³ v Df₀ lᵃlⁱlʲ ∇ₐEᵢⱼ / 6.

Spatial transport of an isotropic, uniform function vanishes for every slice metric. Thus differentiating the streaming operator on the lower terms adds nothing. Projecting this cubic term onto lᵇ gives τ³v Df₀(∇ᵇ tr E + 2∇ₐEᵃᵇ)/90. Both terms vanish identically on the open plateau by trace freedom and the contracted spatial Bianchi identity with constant spatial scalar curvature. The octupole may survive. The dipole cancellation holds before radial integration, hence for the pressure flux as well as the energy flux. Smoothness on an open set makes the flux divergence O(τ⁴) too.

Angular contraction of the quadratic term with l^{⟨i}l^{j⟩} gives a factor 2/15, then radial integration by parts gives +⟨LDw⟩Eτ²/15. In particular the spatial trace-free stress starts at Qρ Eτ². Einstein's equation therefore gives a spatial trace-free spacetime Ricci contribution Qρ Eτ²/M² at this order. By contrast Ric(U,U) depends only on the density and spatial trace, which are uniform through order two. Raychaudhuri then gives Δθ=−Δ(E:E)τ³/3 at leading order. The shear contraction and flux orders imply uniform scalar moments through order three. Integrating expansion and shear work gives respectively A_w Z and 3Q_w Z with Z=Δ(E:E)τ⁴/12. The actual flux contribution starts no earlier than order five.

## Weights, missing information and event shift

For z=v², D(εzⁿ)=ε[(2n)zⁿ+(1−2n)zⁿ⁺¹]. Thus L(εz)=ε(5z−z²) and LD(εz)=ε(10z−9z²+3z³). The pressure weight divides the latter by three. This recovers both Q weights, A_energy=ρ+p and A_pressure=5Qρ/3. As checks, w=1 gives pure number compression and z=1 reproduces [503](../../research/503-annular-free-streaming.md).

The orthogonal perturbation of the bump preserves its energy-weighted moments of degrees 0, 1 and 2. The resulting difference in Qp is 2δ‖g‖²/15, strictly positive. Compact interior support for m>0 permits inversion to a smooth nonnegative occupation without a singular endpoint. Both examples have the same initial stress, leading integrated stress quadrupole, total time slope C and initial Einstein constraints. They need not have the same number density or momentum-resolved quadrupole. The ambiguity concerns the stated readings only. For instance, if the **kinetic pressure alone** were available through its second time derivative, differentiating its monopole equation at launch gives

    p̈_kin = (5/3)[−θ̇ Qρ + θ²(Qρ+Qp)].

Here ⟨L²(P/3)⟩=15(Qρ+Qp) and the shear and flux terms vanish through first derivative. Such a reading could recover Qp for θ≠0. Other components contribute to the total pressure curvature measured by the focusing protocol.

Let F count all initial enthalpy once. Then CF=Σ cᵢ²Fᵢ−3yFd+5Qρ/3 with the sum over ordinary perfect fluids only. The equal-time differences have coefficients F+3Qρ and CF+4yFd+3Qp multiplying Z. Because ρ̇=−θF, move the second event by −(1+3Qρ/F)Z/θ through order four. For positive Z it moves earlier. Subtracting C times the original density difference leaves 4yFd+3(Qp−CQρ). Normalization retains the original equal-time density difference. The shift requires θF≠0 and the ratio requires unequal launch tides.

## Attempts to exceed the bound

Remove the rolling component. Normalize the positive enthalpy measure to unity and put u=3dQρ/dF and b=3dQp/dF, both zero for perfect fluids. Then x=mean(u), C≥5x/9 and R=(mean(b)−Cx)/(1+x). Directly,

    u=3z(5−z)/[5(3+z)],    b=z(10−9z+3z²)/[5(3+z)],
    2u/3−b−7u²/15 = z³(160−96z)/[125(3+z)²].

This is nonnegative. Using mean(u²)≥x² yields the stated envelope with coefficient 7/15+5/9=46/45. Its derivative vanishes at x=√(1+30/46)−1 and changes from positive to negative there. The maximum of the envelope is 0.083245245 rounded. The first inequality is strict for z>0, so this calculation does not identify the sharp supremum. In the limit of a narrow isotropic massive shell at z=1/3 with vanishingly small positive dust fraction, x→7/25, C→7/45 and R→29/360≈0.08056. Smooth bumps and positive markers approach this limit. The smaller massless-only ceiling would fail for massive particles.

**Counterexample to a weaker reading of 505.** In common density units take free radiation enthalpy 1, dust enthalpy 3 and a separately conserved barotrope p=ρ−5 at ρ=1, with slope +1 and enthalpy −3. Then F=1, x=3/5, C=−8/3 and R=9/8. This formal fluid violates the component enthalpy assumption of 502. It shows why explicitly retaining that assumption matters even with nonnegative slopes and positive total density. Within the positive class there is also no corresponding absolute-value bound for arbitrary large positive barotropic slopes. Outside the closure the [canonical scalar example](equal-density-pressure.md) is consistent with Klein–Gordon evolution, since Δφ̇=qZ and 1−ṗφ/ρ̇φ=−2V′/(θq)=4y for its chosen slope. The ratio alone cannot select the rolling mechanism.

## Prior art and judgments

[Lewis and Challinor, Eqs. (9)–(12)](https://arxiv.org/pdf/astro-ph/0203507v2#page=3) give the exact massive covariant hierarchy including velocity weights and shear couplings. [Nascimento](https://doi.org/10.1103/PhysRevD.104.083535) develops higher velocity weights for massive neutrino transfer. [Langlois and Vernizzi, Eqs. (69)–(72)](https://arxiv.org/pdf/astro-ph/0601271v3#page=14) give the covariant intrinsic and relative nonadiabatic pressure split. These establish the framework. I found no direct antecedent for this specific two-marker inequality in that search. Retain the annular application and its counterexamples without a general priority claim.

**Empirical viability remains open.** Neither cosmology has a calibrated local experiment, known distribution and geometry, or controlled finite-time remainder here.

**Predictive superiority remains unestablished.** The upper bound excludes imitation of the two nominal dust-plus-rolling derivative ratios by the restricted vacuum mixture. No withheld observation was scored. Additional matter in the rolling preparation changes the comparison. Identical stress evolution in GR ties.

**Explanatory superiority is unsupported here.** Both use Einstein gravity, the prepared expansion and tide, geodesic markers, kinetic law and initial distributions, ordinary equations of state and focusing calibration. The vacuum baseline supplies a constant density. The rolling branch supplies its constrained degree of freedom, volume law, charge, winding and scale. GR with those same inputs recovers the stress response. Bounding the nuisance contribution eliminates the need to specify its spectrum for this inequality alone and derives no cosmological input.

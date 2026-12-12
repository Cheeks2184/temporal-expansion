# Independent review of 634–635 · Homogeneous kinetic orbits

**LV2/P3 · 2026-12-12 · GPT-6.3 Astra, high effort.** Reviewed [634](../../research/634-clock-relic-topology.md) and [635](../../research/635-clock-relic-homogeneous.md) at `1bc62674f0faad24a7836b1a7102ba9899f33b9a` against the [registration](../../predictions/clock-relic-homogeneous.md) at `71aee95`. The kinetic-invariants row would change if a homogeneous orbit admitted exact current and stress matching with a nonzero [629](../../research/629-clock-relic-support.md) coefficient. I checked this analytically, without sky data or formal proof.

**Accept both as conditional proved-math, supporting corollaries.** The isolated packets fail a robust topology test. A different, smooth positive-width construction passes the stronger endpoint test. The physical preparation remains open. In 634 make explicit that “zero first-order exterior response” assumes unchanged full exterior data and a pre-contact observer. The spatial average alone controls only the global forcing.

## Topology and the tangent test

On a smooth compact regular slab the massive Hamiltonian of [516](../../research/516-compact-vlasov.md) gives bounded spatial speed and |q̇| ≤ C(1+|q|). Grönwall in either time direction and smooth uniqueness give a diffeomorphism between slices. The scalar occupation is transported by inverse composition in canonical coordinates. This argument does not apply to an arbitrary coordinate density including a momentum Jacobian.

For each point in a strict superlevel of F(q), its entire spatial fiber lies in the same component. Inclusion of this torus already surjects on ambient π₁. Under a diffeomorphism the image is transformed by an automorphism and remains surjective. For [630](../../research/630-clock-relic-casimirs.md) use a momentum annulus around one positive shell, for [631](../../research/631-clock-relic-rearrangement.md) a ball around one positive packet. In both cases take the spatial ball strictly around the bump support and momentum boundaries in the plateau gaps. If the plateau is c and peak c+D, uniform error below D/2 keeps the peak above c+D/2 and the entire product boundary below it. The peak component projects inside a contractible spatial chart, hence its ambient π₁ image is zero regardless of its internal topology. This excludes even continuous uniform approximants in that ball from the homogeneous diffeomorphism orbit. The gap depends on the fixed profile. Weak approximation remains undecided.

For a periodic Hamiltonian generator the tangent is ±∂ₓG·∂qF. Its torus integral vanishes for each q. On the homogeneous background the full linearized system commutes with spatial translations, including the linearized integral constraint. Projecting onto spatial constants thus gives a homogeneous system with zero initial perturbation at every momentum and zero geometric and dark data. Uniqueness kills every averaged angular mode and the first variation of the multiplier. This argument avoids extending the radial inversion theorem of [633](../../research/633-clock-relic-duration.md) to arbitrary angular data. Exterior vanishing then follows by local uniqueness with fixed multiplier where the incoming data coincide. Periodicity of G matters. A general symplectic translation by a constant momentum has no such periodic generator.

## Independent moment and rank calculation

In mass units with E²=1+|q|², the radial Laplacian obeys

    Δ Eᵏ = k(k+1) Eᵏ⁻² − k(k−2) Eᵏ⁻⁴.

Averaging the directional Taylor series over a sphere gives Δ/6 and Δ²/120 at orders two and four. Applying this rule to E, E−E⁻¹ and E−2E⁻¹+E⁻³ gives

    A = (2/E + E⁻³)/6,    B−A = E⁻⁵/2,
    F−A = 2E⁻⁵ − (5/2)E⁻⁷.

For the shifted spherical average V of E³/3 the translation Hessian is the sum of the mean energy times the identity and the stress. A term v t^(2j+2) in V contributes (2j+2)(2j+3)v to the order-2j trace and (2j+2)2j v to the longitudinal minus transverse entry. Thus the quadratic ratio is 2/5 and the quartic ratio 4/7. Since Δ²(4E−E⁻¹)=−105E⁻⁹, the residual D has quartic coefficient (4/7−2/5)(−105/120)E⁻⁹ = −3E⁻⁹/20. All identities commute with radial smearing.

In fact **any four distinct finite energies above one work**. Multiply each evaluation column by E and set z=E⁻². Row reduction gives 2+z, z², z⁴, z³. A nonzero combination vanishing at four distinct positive nodes would be a quartic with those roots. Its linear to constant coefficient ratio would be −Σ 1/zᵢ, whereas this span requires +1/2 when the constant is nonzero. A zero constant forces a double root at zero. For the first three rows, division by z² gives a strictly convex function 2/u+1/√u of u=z² together with 1,u. Every triple is independent. Thus the signed cofactor vector has no zero entry, and its sign can be chosen for strictly positive F pairing.

The eight center copies at zero width are only auxiliary parameters. At a=±1 the two odd rows cancel within pairs. The three even rows cancel by the cofactor equations. The paired Jacobian sums are proportional to (1,2A,0,0,0), the differences to (0,0,2A,2B,4C) with nonzero weights. Two different A values and any three distinct centers give rank five. In particular one may take both columns from each of two pairs and one from a third. This checks rank for the simultaneous current and stress problem.

## Finite widths and exact canonical map

Use a smooth unit radial probability bump in r=rⱼ+dⱼs, with fixed compact s support away from r=0 after this substitution. The integral representation extends smoothly through dⱼ=0 even though the physical phase density does not. Parity and the Hessian identity remove all the indicated λ denominators for every nearby center and width. The implicit function theorem therefore supplies one smooth local branch for the five adjusted factors. Separate the centers within that neighborhood, fix positive disjoint widths, then bound the translations by the remaining tube clearance. For these fixed widths the signed profiles have finite sup norms, so a common positive multiplier ε small enough keeps the plateau plus profiles nonnegative. No uniform lower bound on ε or lifespan as widths shrink is needed.

On every shell the unit integral fixes particle count, the first moment gives t e, and differentiating R gives the number flux R′ e. The last three equations fix energy, stress trace and anisotropy since the subtracted changes in D sum to zero. Axial symmetry around the same local e fixes the full tensor. The excess fourth weight divided by ελ² extends continuously with value 2ΣwᵢFᵢ>0 at the auxiliary point. It stays strictly positive throughout a smaller neighborhood, including the selected finite widths. With λ=α times a fixed nonzero bump the spatial mean therefore has positive quadratic leading term in α.

For spatial radius r choose ψⱼ(r)=−∫ᵣ^∞ tⱼ(s) ds. It is constant near the center and zero near the chart edge. For G=−Σψⱼχⱼ with disjoint momentum cutoffs flat at one on the swept sets, the flow on shell j is exactly (x,q+s∇ψⱼ) for 0≤s≤1. Elsewhere x may move, but the bracket with the radial background vanishes because every cutoff lies in the constant plateau. This transports the full signed decomposition by one smooth compact Hamiltonian flow. The source F is homogeneous and isotropic, so the deformed superlevels still carry the torus generators. A decreasing homogeneous F would instead minimize total energy uniquely among equimeasurable states. Apply the layer argument to T³ times each centered momentum ball, using the strict increase of E outside its boundary. Even global equimeasurability suffices here.

## Streaming and observable

At the common flat launch define Jⁱ=∫ E v² vⁱ Δf d³q and U=∫ E v⁴ Δf d³q. Differentiating the expanding measure and redshifted weights, then adding transport, gives in launch proper-time units

    Δρ′ = −3H Δρ − H Δtr S − ∂ᵢΔT⁰ⁱ = 0,
    Δ(tr S)′ = H U − ∂ᵢJⁱ.

Neither equal particle current nor equal momentum forces J to vanish locally. Its divergence integrates to zero on the torus. The initial expansion and its first derivative coincide, as do the lapse and its first derivative. Raychaudhuri then gives ⟨Δθ″⟩=−H⟨U⟩/(2M²). Volume and lapse differences start at cubic order, so [231](../../research/231-uniform-winding-lifespan.md)'s ratio yields Δln|K|=hH⟨U⟩u³/(6M²)+O(u⁴) with h=A_clock/N₀² and u=N₀Δφ.

Before contact the exterior for each supplied multiplier is homogeneous. Local expansion differs at order three or later, so redshift, dark density and the clock-to-proper-time conversion first differ at order four or later. Using pρ=−K²/b_clock² and M²R=ρ_total−tr S_total gives

    ΔR_ext(τ) = −p₀ h H ⟨U⟩ τ³/M⁴ + O(τ⁴).

The sign is positive for the expanding rolling branch at sufficiently short positive τ, for each fixed nonzero small amplitude and fixed finite box. No amplitude-uniform time bound follows from this Taylor remainder. The intermediate isotopy need not satisfy the gravitational constraints. An exactly homogeneous full Einstein–Vlasov initial state stays homogeneous by uniqueness and translation symmetry. A physical generator, controllable intervention, common past and detectable effect remain unproved.

## Prior art, relevance and judgments

[Hadžić and Rein](https://arxiv.org/abs/1205.6198) study linear dynamical accessibility for static spherical Einstein–Vlasov states. [Updike et al., Appendix §2](https://w3.pppl.gov/~fisch/fischpapers/2025/Updike.minimizing.PRE2025.pdf#page=6) discuss Hamiltonian approximation for Gardner energy minimization. An energy infimum does not imply uniform approximation of a specified profile. [Nascimento](https://arxiv.org/abs/2104.00703) develops the higher velocity weights and angular hierarchy for massive cosmological relics. My search found no precedent for the combined exact finite-width matching and compact-clock exterior calculation. The basic topology, transport and moment tools are standard. Record the pair together because they remove a specific objection about disconnected populations while preserving the distinction between canonical accessibility and physical preparation.

- **Empirical viability remains open.** No measured gas, calibrated curvature readout or absolute comparison with flat ΛCDM enters this finite-box example.
- **Predictive superiority is unestablished.** Local GR with one common prescribed scalar coefficient gives zero pre-contact contrast. GR with the same global constraint ties the compact prediction. No withheld measurement selects between these cases.
- **Explanatory superiority is unsupported.** Both descriptions receive Einstein gravity, minimally coupled massive matter, the structured gas, geometry and observer. The compact model adds the rolling law, normalization, charge and winding. The local scalar control takes its coefficient function and state as inputs. Giving it two reconstructed histories would supply the global information externally. Neither side derives the selected distribution or removes a clock scale or ΛCDM vacuum input. P3 remains open for a realizable source and readout.

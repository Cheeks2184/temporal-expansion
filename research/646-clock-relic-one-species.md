# 646 · Constant energy without compensating radiation

**LV2/P3.** [Registration a4ac616](../predictions/clock-relic-one-species.md). Keep [645](645-clock-relic-monotone.md)'s smooth massive distribution and the same compact action. Remove all other species. The price is a common excitation across the torus and a localized *difference* in a slab. This is a Cauchy-data test. [Hamiltonian accessibility](https://arxiv.org/abs/1205.6198) does not furnish an ordinary matter interaction that implements the map.

## Two radial bands of the same particle

Use two disjoint compact intervals in the level radius of the strictly decreasing seed. On the first use 645's profile a₀ and smooth family a₁(r,λ,δ), retaining δ as a parameter. At δ=0 the family is a₀. It is even in λ since all six divided moment equations are even and the implicit solution is locally unique. On the second choose a nonzero smooth compact profile a₂ with zero ν mean. All shifts will be along the fixed first Cartesian direction.

For j=0,2 let B_j(λ) be the energy increase integrated over levels of that band for translation λ a_j. It is smooth even and starts with λ² ∫ A a_j² dν with positive coefficient. Thus λ↦λ√(B_j(λ)/λ²) is a smooth odd local diffeomorphism, inverse l_j. Its point is to specify the energy by a square exactly. Because moments add over levels, not over displaced momentum supports, the two bands cost B₀+B₂ even though the underlying filled balls overlap.

Let x be proper spatial coordinate along the first circle. Set z=2πx/P, with P one quarter of its circumference. At small fixed ε>0 choose

    λ₀(x)=l₀(ε cos z),       λ₂(x)=l₂(ε sin z).

Take translations λ₀a₀ and λ₂a₂ in the two bands. Each has zero x integral at every level by antiperiodicity. The first state is therefore a periodic potential translation of each layer, realized by the moving-level Hamiltonian of 645. The gas excess is exactly ε², spatially constant, and momentum vanishes. Pressure and higher moments need not be spatially constant.

## A Hamiltonian change confined to a slab

Choose a smooth nonnegative small bump of δ in an interval shorter than P/4 where cos z is nonzero, and an identical translated copy P/2 later. Put both strictly inside one slab of width P. In the first band only replace a₀ by a₁(r,λ₀(x),δ(x)). Translation changes at corresponding points of the two lobes are opposite because λ₀ flips and a₁ is even. Thus the difference has zero spatial integral at each level and has a primitive supported in the slab. Each shifted field still has small radial derivative by choosing ε small. Both states belong to the seed orbit. Moreover the interpolation replacing δ by sδ, 0≤s≤1, preserves *all* the matched lower moments throughout and changes U by sδ(x)λ₀². At each s the derivative of the center has a primitive supported inside the slab by the same pairing. In 645's moving-level proof use minus this velocity primitive evaluated at the current level as Hamiltonian. The same tangency calculation now transports the first excitation into the second with a slab-supported generator. This is an auxiliary path on the constraint surface. The parameter s is not clock time.

## Exterior without exact homogeneity

Use the energy of the seed plus ε² in the gas part of the flat Friedmann constraint. Expansion H, clock and geometry are initially homogeneous and common. [516](516-compact-vlasov.md) applies with the radiation block deleted as in [629](629-clock-relic-support.md). Full initial stresses and currents agree pointwise between the two states. Isotropic expansion makes the initial redshift contribution to Δ(tr S)′ equal H ΔU even with anisotropic occupations. Streaming is a periodic divergence. Common first geometry and lapse derivatives give

    Δ ln|K| = h H ⟨δ λ₀²⟩ u³/(6M²) + O(u⁴)

in the notation of 629. Spatial variation in the common first expansion derivative does not enter this order because the weights agree through second order.

On an open exterior neighborhood every local data jet agrees. The first different multiplier-rate term is spatially constant at order u². By [231](231-uniform-winding-lifespan.md) it first changes N at order u³, with spatially constant coefficient because N₀ is constant. The spatial metric and extrinsic curvature agree through order three there. Indeed their evolution uses N and spatial derivatives, energy and stress, without the lapse time derivative. Through order two all these sources agree locally. The exterior Vlasov equation uses N, the spatial metric and their spatial derivatives, so the gas distribution and its trace agree through third order. Dark energy conservation along the normal gives ∂φ ln ρ_d=−Aθ/N and hence no cubic density difference. The exact product ρ_d p_d proportional to −K² gives twice the cubic log change in |p_d|. Finally the initially normal geodesics have identical coordinates through cubic proper time since their connection differences are O(u²) and enter acceleration. Thus for fixed small nonzero ε and nonzero bump,

    ΔR_ext(τ)=−p_dark,0 h H ⟨δ λ₀²⟩ τ³/M⁴+O(τ⁴)>0

at sufficiently short positive proper times before ordinary contact. This argument uses smooth finite jets, without an analytic continuation assumption.

**Judgments.** Conditional proved-math supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-relic-one-species.md). No compensating fluid is needed for this comparison. The common energy excess, spatially organized velocity structure, initial expansion and slab geometry are supplied. The support defect is absent in the corresponding local GR scalar at fixed coefficient and tied in an equivalent globally constrained description. The construction neither predicts a measured violation nor derives a physical way to generate these data. There is no predictive or explanatory preference.

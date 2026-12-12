# Independent review of 645 · Equal excitations of a decreasing gas

**LV2/P3 · homogeneous orbit · GPT-6.3 Astra, high effort · 2026-12-12.** I reviewed [645](../../research/645-clock-relic-monotone.md) at `f34cb6bb8f02ca87db491b68d9d8d7e18478dbd0` against the [registration](../../predictions/clock-relic-monotone.md) at `2c20eea`. The decision turns on whether two compact rearrangements of a single decreasing seed can match all the registered data and still differ in the averaged fourth weight. A rank loss at finite amplitude, a merely volume-preserving map or a cancellation in the constrained evolution would defeat the argument.

**Accept as conditional proved-math, supporting corollary.** The monotone seed is admissible for the pair of excited endpoints. The energy minimum still forbids using that seed as one endpoint. The result is worth recording because it removes the structured seed of [635](../../research/635-clock-relic-homogeneous.md) while isolating the remaining preparation problem. I used an analytic derivation and a single-thread rational arithmetic check. No sky data or formal proof.

## A second construction of the canonical map

Write (y,p) for the seed coordinates and (x,q) for the displaced coordinates. The mixed generating function on the spatial cover is

    W_s(x,p) = x·p + s S(x,|p|),
    q = ∂ₓW_s = p + s c(x,|p|),    y = ∂ₚW_s = x + s Sᵣ(x,|p|) p/|p|.

The correction is periodic and zero near p=0, so the map descends to the torus. At fixed p, solving for x given y is a contraction on the cover since the correction has derivative norm bounded by s sup|∂ᵣc|<1. Likewise p given x,q solves p=q−s c(x,|p|) by contraction. Both inverses are smooth. The identity dW_s=q·dx+y·dp at fixed s proves canonicity. The transported seed has |p|=R_s. In particular, a map keeping x fixed for every p would generally omit the necessary spatial shift.

With n=(q−s c)/R_s and d=1+s n·cᵣ, implicit differentiation gives ∂ₛR_s=−n·c/d and ∂qR_s=n/d. For G_s=−S(x,R_s) the term proportional to dR_s contributes zero Poisson bracket with R_s, leaving {R_s,G_s}=n·c/d. This verifies the sign and exact level transport. The radial primitive can depend on momentum radius inside the central spatial hole. Its flow there may translate positions while leaving the homogeneous occupation unchanged. Outside the enclosing ball the generator vanishes.

Strict nesting makes the layer integral exact at each x. The superlevel volumes match the original ball volumes even though the characteristics move in x. Thus the occupation statistics and particle density agree pointwise, and no signed population is used.

## Direct ball calculation and finite amplitudes

In mass units put X=(1+r²)⁻¹ᐟ² at the ball boundary. For a smooth radial integrand g the t² and t⁴ coefficients of its normalized translated ball average are g′(r)/(2r) and (Δg)′(r)/(40r). Isotropy gives the averages of Δg/6 and Δ²g/120, then the divergence theorem gives these boundary expressions. Applying them directly gives

    A = X/2,    B = (X+X³)/2,    F = (X+2X³−3X⁵)/2,
    C = −3(8X³+12X⁵+15X⁷)/700.

For the last row, the translation Hessian of the mean E³/3 is the mean energy times the identity plus the stress. The ratio of longitudinal minus transverse to trace for its degree-2j Hessian term is 2j/(2j+3). Subtracting 2/5 times the trace change leaves 6/35 of the quartic trace coefficient. Indeed Δ(4E−1/E)=8X+4X³+3X⁵ at the boundary. This checks the potentially singular anisotropy equation independently of the shell integral.

The four ball coefficients span X,X³,X⁵,X⁷. On the zero plateau the first two derivative weights are 1,X. Four distinct radii on the unit plateau give an invertible remaining block by the Vandermonde determinant in X² after factoring X. As a regression, I evaluated the six rows in 645 in their printed order with columns X=1/k for k=2,…,7 and plateau values 0,0,1,1,1,1. Summing the signed permutation products with exact fractions gives determinant 1573/177094686720000000. This is a check of rank only. Every open radius interval has positive ν measure by strict decrease, even if f₀′ has zeros. Normalized smooth bumps therefore preserve rank for sufficiently small fixed widths.

The smooth quotients follow from Taylor remainders on a common compact radial support. Apply the inverse function theorem to the six bump amplitudes with λ and δ as parameters at (amplitudes,λ,δ)=(0,0,0), subtracting the full λ-dependent reference outputs. A fixed positive δ in a smaller product neighborhood works across the spatial bump including λ=0. The profiles then have bounded radial derivatives, so scaling down λ enforces nesting. Both momenta vanish by the reference adjustment and first row. Flux is the partial translation derivative of energy at fixed radius, with no derivative of the chosen profile. It agrees and need not vanish. The two scalar stress rows and D recover the full tensor by axial symmetry. The exact difference for state 1 minus state 0 is ΔU=δλ². Strict convexity of the massive energy makes the common excess positive wherever λ≠0.

## Constraints, streaming and the exterior

Subtract the common excess from the same initially normal radiation density. Its strict positive margin survives because the excess is uniformly O(λ²). The total density is constant and momentum zero, which suffices for flat data with extrinsic curvature −Hγᵢⱼ and 3M²H²=ρ_total. The shared anisotropic stress can affect subsequent shear. Initial clock, winding and charge are unchanged. The smooth massive seed and compact momentum deformation meet [516](../../research/516-compact-vlasov.md) on the regular rolling branch. Smoothness here includes the momentum origin. A massive relic with a linear cusp in |q| would require a separate argument.

Use u=N₀Δφ and primes for u derivatives at launch. Radiation has ρᵣ′=−4Hρᵣ at rest and tr Sᵣ=ρᵣ by tracelessness in the normal frame. Its common pressure gradient accelerates both fluids identically. For the gas, redshift and streaming at the flat launch give

    Δρ′ = −3HΔρ − HΔtr S − ∂ᵢΔT⁰ⁱ = 0,
    Δ(tr S)′ = Hδλ² − ∂ᵢ ∫ E v² vⁱ Δf d³q.

The last flux need not match. Periodicity removes its divergence only after integration. Raychaudhuri gives ⟨Δθ″⟩=−Hδ⟨λ²⟩/(2M²). In particular the lapse Laplacian and its first derivative agree. To justify the integral weights explicitly, θ and θ′ agree, hence [231](../../research/231-uniform-winding-lifespan.md)'s algebraic rate and its derivative agree by the common first lapse and metric derivatives. The lapse equation and metric evolution then give common second derivatives of N and √γ. Their differences enter the ratio no earlier than cubic order. With h=A_clock/N₀² this yields

    Δ(k/N₀) = −2h⟨Δθ⟩ + O(u³),
    Δln|K| = hHδ⟨λ²⟩u³/(6M²) + O(u⁴).

In the open homogeneous exterior before contact, solve separately with each supplied multiplier. There Δθ″ vanishes locally. The proper-time conversion differs first at order four or later, as do the accumulated redshift and dark density. The radiation trace is zero and the massive exterior trace agrees through cubic order. From p_dark ρ_dark=−K²/b² and M²R=ρ_total−tr S_total I recover

    ΔR_ext(τ) = −p_dark,0 h H δ⟨λ²⟩ τ³/M⁴ + O(τ⁴).

The sign is positive for H>0, p_dark,0<0 at fixed finite volume and fixed nonzero small preparation for sufficiently short positive proper time. A uniform detection interval as amplitude tends to zero does not follow.

## Prior art and judgments

[Helander](https://arxiv.org/abs/1706.05219v1) treats collisionless ground states. [Hadžić and Rein](https://arxiv.org/abs/1205.6198v1) study linear accessibility around static spherical Einstein–Vlasov solutions. [Burton and Noble](https://arxiv.org/abs/0908.4498v1) treat relativistic waterbag boundaries, and [Nascimento](https://arxiv.org/abs/2104.00703v2) develops the higher velocity hierarchy for massive relics. My search found no matching result combining this smooth nested family, exact equality of current and stress, and compact exterior curvature. The component methods are established.

- **Empirical viability remains open.** These finite-torus endpoints supply neither an observed preparation nor a calibrated curvature measurement against flat ΛCDM.
- **Predictive superiority is unestablished.** A local GR scalar with one common prescribed coefficient gives zero pre-contact contrast by local uniqueness. GR supplied the identical global material constraint reproduces the compact result. No withheld measurement selects either prediction.
- **Explanatory superiority is unsupported.** Both sides receive Einstein gravity, minimal matter, geometry, seed, engineered displacements, radiation compensation and observer. The compact law adds rolling dynamics, normalization, winding and charge. The local scalar takes a coefficient function and state. Supplying two histories reconstructed from the compact solutions imports the global information. No clock scale, vacuum input or state-selection law follows.

The isotopies act on the gas. No physical exchange with radiation along them or common prior Einstein history is demonstrated. Exactly homogeneous full data would remain homogeneous by uniqueness. P3 still needs a realizable intervention and an independently calibrated readout.

# 200. Can joining neighboring regions select the vacuum prescription?

**LV1 and D49.** The residual curvature in the positive-clock model depends on what is held fixed at the ends of the universe. The proposed independent criterion is that an arbitrary cut through a smooth solution should introduce no physical surface action. Test the positive intrinsic surface tension from the [challenge to note 196](../reviews/2026-12-09-transfer/positive-clock-residual.md), then ask whether the same criterion selects a clock preparation. Work classically on a homogeneous flat spatial torus with smooth complete spacelike cuts, matched canonical fields and no corners. The observable is the expansion rate at fixed material density. No validation data enter.

## What composes

Write A for the extensive Einstein–matter numerator including its boundary action, W for the positive proper four-volume, and λ=A/W in the convention with zero bare matter vacuum. Along a joined history with additive A and W the full ratio is

    λ₁₂ = (W₁λ₁ + W₂λ₂)/(W₁+W₂).

Its stationary variation is proportional to δA₁−λ₁₂δW₁+δA₂−λ₁₂δW₂. Thus ordinary local propagation and matching work with *one common* λ in A−λW. Finding λ still requires A−λW=0 on the whole history. Fixing W instead gives a multiplier variational problem whose local equations have the same form. The ratio problem also requires the global zero of A−λW. The pair (A,W) composes exactly. The individual ratios alone lack the weights needed for composition.

There is an on-shell obstruction to normalizing every subregion independently. For homogeneous positive dust energy D the fixed-phase prescription gives λᵢⱼ=−D/(Vᵢ+Vⱼ). For D=1 and volumes 1,2,4, the separate solutions have offsets −1/3 and −1/6, and the whole interval requires −1/5, in common density units. At the cut the two individual solutions have different H²=(D/V+λ)/(3M²). The restricted pieces of the whole solution use its common offset and inherited endpoint phase data. The comparison holds D fixed across preparations. Imposing the separate quotient equations would overconstrain these pieces. [Finite-slab derivation](196-clock-vacuum-boundary.md)

## Which surface actions survive?

The bare intrinsic term σ(Vᵢ+Vⱼ) leaves 2σV at an artificial cut. With the *same* prescription at every end and no interface weight this excludes σ≠0. An action assigned only to the true outer surfaces or a compensating interface functional requires distinguishing those surfaces in the rules.

For endpoints described only by x=(V,θ), with θ a lifted oscillator phase, strict additivity of the extra Dirichlet boundary functional for arbitrary compatible endpoint triples requires B(x,z)=B(x,y)+B(y,z). On a connected set of freely joinable data, fixing a reference endpoint yields B=F(z)−F(x). Equivalently one may assume a local function on each oriented end from the start. Require an exact common shift θ→θ+α and differentiability. Then F(V,θ+α)−F(V,θ) is independent of the endpoint, so F=f(V)+cθ. Time reversal interchanges the ends and sends θ→−θ, J→J for the reversible harmonic clock. Invariance removes the difference of f(V), leaving cΔθ. The constant c has units of action. A single-valued endpoint potential on an unlifted circle would further restrict this class. Additional endpoint fields, boundary derivatives and an interface measure are outside this calculation.

This remaining term can change the finite-volume equation. Yet along *any existing sequence* of strictly expanding compatible slabs at fixed J, Vᵢ, M, c and bounded positive frequency, with ρ(Vf)→0, it leaves a zero limiting offset. To see this, the equation of note 196 becomes

    ∫ (ρ+2λ)/√(ρ+λ) dV = √3 c Δθ/M,
    Δθ = (M/√3) ∫ ω(V) dV/[V√(ρ+λ)].

Negative offsets have magnitude less than ρ(Vf) by the local constraint. If λ≥ε>0 on a subsequence, the left side is at least 2√ε(Vf−Vᵢ), since (ρ+2λ)²−4λ(ρ+λ)=ρ². The magnitude of the right side is bounded by |c| sup(ω) log(Vf/Vᵢ)/√ε. This excludes every such subsequence. Neither existence for all c nor a general infinite-domain variational principle follows. The bound uses the bounded late frequency and a fixed physical occupation. Endpoint phase readings change compatibly along the sequence.

For a single species with E=Jω and constant J>0, Δθ/W=⟨ρ⟩/J on shell. Here brackets denote the four-volume average and M²=(8πG)⁻¹. Averaging the local constraint and taking the value of the numerator therefore gives

    2λ = (c/J−1)⟨ρ⟩,       6M²⟨H²⟩ = (1+c/J)⟨ρ⟩.

This distinguishes three preparations without a fit. At c=0 one recovers note 196. Setting c=J gives λ=0 on each finite slab: integrate the positive zero-offset Friedmann root at the chosen J and use its elapsed phase as the Dirichlet displacement. This choice equates a boundary coefficient (held fixed in the variation) with the physical occupation of that solution. Changing J at fixed c removes the cancellation. For c≤−J the averaged constraint excludes expansion at positive density. The canonical momentum in the extensive numerator is J+c and its energy in terms of p=J+c is (p−c)ω, so relabeling the momentum preserves the physical state dependence. A quotient makes the value of the total derivative relevant to metric variation through W. Other species or spectator stresses require their own contribution to the averaged equation.

**Existence matters even for dust.** The [referee](../reviews/2026-12-09-transfer/clock-slab-composition.md) obtained the strict finite-slab threshold k* for k=c/J. At fixed positive J and endpoints, write ρf=ρ(Vf). Let I₀ and I₁ be the integrals of 1 and ρ against dV/√(ρ−ρf). Under the strict density and differentiability hypotheses of note 196,

    k* = 1 − 2ρf I₀/I₁.

There is a unique strictly expanding root for compatible phase data exactly when k>k*. In fact k*>−1 since I₁>ρf I₀, and k*<0 by the negative endpoint test at k=0 in note 196. For k>−1 the derivative of the residual integrand with respect to λ is [(3+k)ρ+2λ]/[2(ρ+λ)³ᐟ²]>0. The residual goes to positive infinity at large λ and its limiting sign at λ=−ρf is the sign of k*−k. Equality gives a final turning point outside the strict domain. For a constant-frequency oscillator, ρ=D/V, the substitution V/Vf=sin²t yields k*=−sin(2tᵢ)/(π−2tᵢ), with tᵢ=arcsin √(Vᵢ/Vf). Every fixed negative k therefore loses the strict branch at sufficiently large final volume. The [offline regression](../experiments/normalized_clock_boundary.py) also evaluates the endpoint integrals directly. This example limits the applicability of the large-volume statement above.

## Why the ensemble is still a physical input

The action fixing the physical oscillator action J adds −[Jθ] at the two ends, which telescopes at a matched cut and is time-reversal invariant. In the sector with equal prescribed endpoint J it preserves the common phase shift. The resulting canonical boundary variation in the numerator is −θδJ. On shell the global equation gives λ=−3M²⟨H²⟩−⟨ρ⟩ for the single source. The averaged local constraint then forces ⟨H²⟩=0, excluding an expanding solution. In contrast the minimal phase prescription admits the expanding sequence in note 196. Gluing controls the allowed boundary term *given* the ensemble. It cannot choose between these two preparations. The failure is already present for this single clock without spatial gradients or loops.

**Comparison.** Classical normalized Einstein gravity with the same oscillator, surface data and choice of normalization region gives all these results. Conditional vanishing of the residual is more robust within the specified phase ensemble than the arbitrary-surface-term example suggests. The choice of ensemble and global condition remain physical inputs. The scale set by the oscillator energy and the scale of its transition remain independent. Empirical viability and predictive superiority over ΛCDM are untested by this calculation. The equal-input normalized-gravity baseline predicts the identical expansion. An explanatory advantage from composition alone is unsupported. Reopen with an independently specified preparation or quantum composition measure that selects the phase kernel and the common global condition.

**Prior art.** Brill and Hayward distinguish smooth gravitational gluing from identification involving boundary joints. Davidson and Rubin treat normalized Friedmann dynamics and sensitivity to the fluid action. Brown derives the dependence of relativistic fluid actions on canonical boundary data. The endpoint classification and density bound here concern the particular oscillator slab. [Brill and Hayward, v2](https://arxiv.org/abs/gr-qc/9403018v2) · [Davidson and Rubin, v1](https://arxiv.org/abs/1401.8113v1) · [Brown, v1](https://arxiv.org/abs/gr-qc/9304026v1)

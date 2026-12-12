# 592 · Closing the metric estimate with a full angular hierarchy

**LV2/P1.** [Registration c2e8302](../predictions/clock-offset-gravity.md). Take the [forced field](591-clock-offset-forcing.md) on the displaced homogeneous state. Use the [Einstein and radiation conventions](https://arxiv.org/abs/astro-ph/9506072) of [494](494-collisionless-reset.md), with conserved pressureless dust added. This is a finite launch in an idealized bath. We test the actual metric amplitudes entering the scalar estimate.

## Units and initial constraints

Divide perturbations throughout this note by A=5×10⁻⁶. Write u=ka/Hᵣ, K=k/(aH), K²=Ωᵣu², and

    L=(m/R)a+u²+50000 a⁴ ≤ .01501,     L′≥L.

Here Ωᵢ are physical density fractions and prime means d/d ln a. Then 1−Ωᵣ≤L, 0≤2−ε_H≤2L. Normalize the potentials initially by Ψ=1, Φ=P=1+2f/5 for collisionless radiation fraction f. For each species use w=ℋθ/k², ℋ=aH, with w=1/2 initially for both ordinary radiation sectors and dust. Give dust δ_m=−3/2. Set T_j=F_j/u² for collisionless brightness moments j≥2, T₂ initially 2/15 and all higher moments zero. Drop absent species. The slip is S=Φ−Ψ=3fT₂. Write δ_d for the local dark density contrast and J_d for its momentum in units of its own density, i.e. (1+w_eos)w_d. The two Einstein constraints are

    Φ′+Ψ = −K²Φ/3−(Ωᵣδᵣ+Ω_m δ_m+Ω_d δ_d)/2
         = 2Ωᵣwᵣ + 1.5 Ω_m w_m + 1.5 Ω_d J_d,

using weighted radiation means. Hence choose both initial radiation contrasts equal to

    −2−2u²P/3−(Ω_d/Ωᵣ)(δ_d+3J_d).

The dust terms cancel. These data fix Φ′. Use the ordinary constrained evolution with separate stress conservation, so both identities hold throughout. Equivalently evolve the spatial Einstein equations with initial constraints, using the Bianchi identity. The scalar traceless equation fixes slip. For nonzero k one may also use the momentum and slip equations with conservation, since the spatial Bianchi identity then forces the spatial trace residual to vanish and the initial Hamiltonian constraint propagates.

## Dark source size

Bootstrap |Ψ|, |Φ′|≤2. In these units [591](591-clock-offset-forcing.md) gives |Z|≤66 S_Y, |U|≤66 W S_Y with S_Y=√r max(a,d)⁵/Hᵣ and W≤2.5. The scalar stress gives δ_d=−λZ+vHU/G and J_d=HvZ. Throughout the band HS_Y≤1.003√r max(a,d)⁵/a²≤10⁻¹⁷ (on a≤d maximize at the earliest time). Also λ/H≤9√r max(a,d)³ and |v|<10⁻¹⁷. Thus |δ_d|+3|J_d|<10⁻²⁹. Since Ω_d/Ωᵣ≤50000a⁴, the initial radiation correction has magnitude <L. In particular the momentum constraint puts |Φ′|<2 initially.

## Uniform bootstrap

Let B=δ−4Φ for each radiation sector and B₀=−2−4P. The ordinary equations are

    B′=−4K²w/3,   w′=−(ε_H−1)w+B/4+2Φ−S−u²T₂/2,
    w_m′=−ε_H w_m+Ψ,     (δ_m−3Φ)′=−K² w_m,
    T₂′=−2T₂+(8/15)Ωᵣ wν−(3/5)K T₃,
    T_j′=−2T_j+K[jT_{j−1}−(j+1)T_{j+1}]/(2j+1),  j≥3.

Omit the shear term in ideal radiation. Test the bounds

    |Φ−P|≤3L,   |B−B₀|≤1.5L,   |w−1/2|≤6L,
    |T₂−2/15|≤1.4L,   sup_{j≥3}|T_j|≤.1u.

They hold strictly initially. They give |Ψ−1|≤7.2L, |w|<.6 and |T₂|<.16. Dust damping gives |w_m|≤1, whence |δ_m+1.5|≤9L+u²/2 and |δ_m|<1.65. For B, integrate K²≤u² to get at most .4u² plus the initial L. For the tail, the row sums after extracting K are at most one. The forcing is at most .16u, below .3u for the moving envelope with damping. This integral comparison on bounded sequences needs no finite closure. Physical angular data persist by bounded streaming on the angular distribution over this finite interval.

For T₂−2/15 the forcing divided by L is at most (8/15)(6+.5)+.06<4.2. For w−1/2 it is at most 1+1.5/4+6+4.2+.08=11.655, below 6(1+.96). For Φ−P use the energy constraint with damping 1+2Ωᵣ. The remaining forcing in units L is at most

    4.2 + 1.45/3 + 1 + .75 + 1.65/2 + 10⁻²⁹ < 7.3.

Here the terms come from slip variation, gradient, radiation fraction deficit, B variation, dust and dark density. This is below 3(2+2Ωᵣ). All bounds improve and |Φ′|≤(9+7.3)L<.25, closing the original metric bootstrap. The linear equations have regular coefficients on this finite interval for each nonzero mode.

**Judgments.** Conditional proved-math supporting corollary. The single-mode excursion test survives self-gravity for the specified finite data and k range. Neither the assumed amplitudes nor the absence of higher initial moments is derived. A velocity perturbation can reverse the local field motion even inside the launch box, as shown in the [independent review](../reviews/2026-12-12-transfer/clock-offset-gravity.md). A physical thermal history, a stochastic sum and a late survey transfer remain open. The equal-input GR scalar reproduces this result. No empirical preference or explanatory gain follows.

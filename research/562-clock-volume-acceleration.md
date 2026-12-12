# 562 · Less initial volume acceleration for flat compensated clock data

**LV2/P2–P3.** [Registration d943598](../predictions/clock-volume-acceleration.md). [Buchert](https://arxiv.org/abs/gr-qc/0102049) treats lapse and averaging effects in perfect-fluid cosmologies. We use one specified time convention and a restricted class of slices. Continue [561](561-clock-average-stress.md)'s compact model with c=1, no additional vacuum, and pressureless dust minimally coupled to Einstein gravity.

## Initial constraints with the same dust mass

Take a flat torus of proper volume V with extrinsic curvature −H times the metric. Dust initially moves normally to the dark leaf. Set its rest density to 3M_P²H²−ρ, requiring positivity. Choose H>0 to give a fixed total dust rest mass M_d. The Hamiltonian and momentum constraints hold pointwise and

    H²=(M_d/V+ρ₀(1+E))/(3M_P²),       H²−H₀²=ρ₀ E/(3M_P²).

Here ρ₀ and H₀ refer to the homogeneous comparison at that volume and the same Q,W,M_d. They are not present-day fit parameters. A periodic u of label mean one can be realized by the volume-form construction of 439. For a profile depending only on one coordinate, proper length along it is proportional to u times label length. This comparison is conditional on regular developments from the data, with no claim of a common preparation in the distant past.

## Remove the uniform time reparameterization

For the leaves of the calibrated dark field t let an overbar be the instantaneous proper spatial mean. Set dT=N̄ dt, α=N/N̄ and a_V∝V^(1/3). The parameter T is the integrated mean normal duration for this slicing and is invariant under homogeneous relabeling. It is generally not any one observer's proper time. Use zero shift locally in time. With θ the normal expansion,

    H_V=(d ln a_V/dT)=overline(α θ)/3.

Initially θ=3H is constant in space. When differentiating the average the terms multiplying this constant sum to zero because the evolving normalized measure α dV/V has integral one. Thus 3 dH_V/dT=overline(α ∂_T θ) at this instant. Normal Raychaudhuri gives ∂_T θ=−α(3H²+R_nn)+Δα since the initial shear vanishes and the normal acceleration divergence in spacetime is Δα/α. Here Δ is the intrinsic Laplacian. The constraint gives R_nn=(3M_P²H²+3p)/(2M_P²). Integrate the Laplacian by parts with no boundary.

In 561's notation N/N₀=s/u, N̄/N₀=⟨s⟩, p=−gρ₀/(Ds). Put L₁=⟨s⟩, B=⟨s/u⟩, C=⟨s²/u⟩. Consequently overline(α²p)=−gρ₀ B/(D L₁²). The original draft at ccbde8e dropped a factor 1/u in this average. For the acceleration difference from the homogeneous member the result is

    Δ[(d²a_V/dT²)/a_V]
      = −ρ₀ E/(6M_P²) − (3/2)H² Var_proper(α)
        − gρ₀[1−B/(D L₁²)]/(2M_P²) − overline(|∇α|²)/3.

The pressure term alone need not be negative. Combine it with Var_proper(α)=C/L₁²−1. Since 3M_P²H²≥ρ₀ and D≥1, it suffices when B>D L₁² to prove C−L₁²≥g(B−D L₁²). Put F=s+g+hu and z=(u−1)². Rationalization gives L₁−1=gh⟨z/F⟩ and ⟨(1−s)/u⟩=h⟨z(s+hu)/(u F)⟩. Substituting C−gB=h+g⟨(1−s)/u⟩ gives the reviewer's identity

    C−L₁²−g(B−D L₁²)=gh⟨z[L₁²+(s/u−hL₁)/F]⟩.

The bracket is positive. Indeed L₁≥1 by convexity, L₁≤√g+√h by s≤√g+√h u, and L₁² F+s/u≥√g+√h>hL₁. This repairs the sign without requiring each contribution to be negative. Any nonuniform profile gives a strictly negative difference. The formula includes the adjustment of H when dust mass is fixed. It uses neither a vanishing time derivative of the lapse nor an assumption that future slices remain umbilic. For uniform u it recovers the conventional acceleration −(M_d/V+ρ₀+3p₀)/(6M_P²).

## Why a small uniform response does not suffice

On a fixed box take u=1+ε cos(2πj q) in a unit-period label q along proper side length L. Then ∂_proper=(Lu)⁻¹∂_q and d(s/u)/du=−g/(su²). Hence

    overline(|∇α|²)=g²(2πj ε/L)² ⟨sin²(2πj q)/(s²u⁵)⟩/⟨s⟩².

With ε=j^(−1/2) and fixed h the average in brackets tends to 1/2. The multiplier deficit tends to zero as h/(2j), yet the magnitude of the acceleration difference grows without bound in the uncut classical equations. Dust remains positive for all sufficiently large j at any fixed positive M_d. The spatial derivatives are not uniformly bounded. A physical derivative cutoff or common regularity budget would restrict this sequence. It is neither a claimed cosmological instability nor a limit within an established effective theory.

**Judgments.** Conditional proved-math supporting corollary after [the pressure objection](../reviews/2026-12-12-transfer/clock-volume-acceleration.md) and [independent recheck](../reviews/2026-12-12-transfer/corrected-pressure-weight.md). The response applies to a dark-clock foliation under a specified averaging convention and compensation. Flat ΛCDM has no matching material clock. Einstein gravity given the same restricted fluid and charge law recovers the result. No line-of-sight acceleration, fit preference or explanatory saving follows. Nonuniform expansion, curvature, tilt, other stresses and evolution off the initial leaf can change the comparison.

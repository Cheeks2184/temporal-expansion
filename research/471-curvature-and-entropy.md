# 471 · Does winding select the initial curvature statistics?

**LV2/P1–P3, foundational input to growth.** A unique local quadratic curvature coefficient at fixed winding, dark charge, total entropy and volume would remove one uncertainty from [468](468-local-primordial-pair.md). Test that proposal on an initial clock slice, before requiring any production or growing-mode history. This is a local existence argument in function space. No data or numerical thresholds enter. [Weinberg](https://arxiv.org/abs/astro-ph/0302326) treats dynamical long-wavelength adiabatic modes. [Barvinsky et al.](https://arxiv.org/abs/2011.06521) motivate the fluid reduction. Here we require only a shared instantaneous enthalpy-normalized density gradient. This weaker condition needs to be explicit.

Take the regular compact branch of [187](187-plane-dark-compression.md) with flat reference three-torus of volume V, fixed positive A,b,W,Q, and untilted ideal radiation of fixed total entropy S>0 and equation of state ρᵣ=Cσ^(4/3), where σ is proper entropy density and C>0 is fixed. Use a clock-normal slice with extrinsic curvature Kⁱⱼ=−Hδⁱⱼ for constant H>0 to be determined. Prescribe an arbitrary sufficiently small periodic conformal perturbation ψ, with

    h = exp(2ζ) h₀,     ζ = ψ − (1/3) ln ⟨exp(3ψ)⟩₀.

This keeps V exactly. The clock-rate and label preparation can be specified by the inverse label density X=1/s>0. For I=∫X dV_h set

    λ = −b²Q/(AI+b²W),    N²=A+b²/X²,
    ρd=|λ|√(AX²+b²)/b²,   pd=−|λ|/√(AX²+b²),   σ=SX/I.

Then Dρd/(ρd+pd)=D ln X=Dρᵣ/(ρᵣ+pᵣ), where D is the spatial gradient. Both momenta vanish and the Euler law for the dark fluid holds by differentiation. The integrated charge and entropy are already imposed. The remaining equations are

    3M²H² + M²R[h]/2 − ρd − ρᵣ = 0,      ∫ dV_h/X − W = 0.

The momentum constraint holds identically. The volume-form construction of [439](439-three-dimensional-clock-concentration.md) realizes the positive label density by a degree-one diffeomorphism. A separate fixed pointwise label map would be an additional restriction.

## Local solvability

Set ψ=0, X₀=V/W and take the expanding Friedmann root H₀. For 0<α<1 the equations define a smooth map of ψ in C^(m+2,α) and (X,H) in C^(m,α) × ℝ to C^(m,α) × ℝ near this state (take integer m≥2). Write δX=X₀ y. The winding derivative is −W⟨y⟩₀. The nonconstant part of the Hamiltonian derivative at fixed ψ is

    −[ρd₀+pd₀+4ρᵣ₀/3] (y−⟨y⟩₀).

Indeed all derivatives of I and λ contribute only constants there. These two blocks recover the mean and fluctuation of y with bounded inverses. The mean Hamiltonian derivative then recovers δH through 6M²H₀. By the implicit function theorem every sufficiently small ψ admits a nearby positive X and H satisfying all displayed equations. Smooth ψ gives smooth X by pointwise inversion of the strictly increasing density sum at the solved constants. At first order the nonconstant y is M²δR/(2[ρd₀+pd₀+4ρᵣ₀/3]), with δR=−4Δ₀ψ. Thus this freedom changes intrinsic scalar curvature.

In particular set ψ=εg+cε²(g²−⟨g²⟩₀) for any smooth fixed nonconstant g and finite c. The volume subtraction changes only a constant. Two c values retain the same linear perturbation and change curvature at second order by −4Δ₀[(Δc)ε²g²], nonzero for nonconstant g on a connected torus. A scalar invariant sensitive to this difference for g=cos(kx) is the maximum of R at the crest for small positive ε. Its location remains at the crest by reflection and dominance of the linear cosine, and its change is 8k²(Δc)ε²+O(ε³) in reference proper units. Spatial relabeling cannot remove that difference.

## The zero mode costs something

Cauchy–Schwarz gives IW≥V² with equality only for constant X. Hence σ/X=S/I falls below its homogeneous value on every nonconstant member. Holding this ratio fixed **at the homogeneous value** would force a uniform X and then constant R. The construction allows H and the entropy normalization per X to adjust as determined by the constraints. It does not hold the integrated radiation energy fixed. Near homogeneity I/(VX₀)−1=⟨(X/X₀−1)²⟩_h+O(‖X/X₀−1‖³) by expanding the exact winding equation. The distinction first matters beyond linear order.

**Disposition after independent review.** Conditional proved-math supporting corollary. The specified constraints alone leave a curvature-shape coefficient free. This is a deterministic family on a clock slice, without a probability distribution or a transfer to primordial growing curvature. It does not prove arbitrary observable local fNL, stability, or extension to a regular past. Empirical viability and predictive comparison stay open. Neither κ=2 nor Einstein gravity with the same material, entropy and slice data gains an explanation of the statistical initial law here. Next ask which members survive a regular growing-mode condition including velocity and shear.

**Independent strengthening.** The [review](../reviews/2026-12-11-transfer/curvature-and-entropy.md) proves that even equal σ/X below its homogeneous maximum permits distinct curvature shapes. For u=X/X₀−1 one has ⟨u⟩=⟨u²/(1+u)⟩ exactly, by winding. For the cosine, translation by half a period makes the integrated excess even in ε and the leading positive quadratic coefficient is independent of c. Matching a small positive excess across c therefore requires an amplitude change of only O(ε³), which preserves the curvature maximum difference at quadratic order and also fixes λ. Radiation entropy per unit label is σX, distinct from the spatially constant σ/X. Relative accelerations generally differ after the initial instant.

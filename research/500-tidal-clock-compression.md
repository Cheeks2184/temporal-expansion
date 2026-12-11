# 500 · The first density response to a tide in a locally uniform annulus

**LV2/P2–P3.** On [499's data](499-expanding-compensated-annulus.md), test whether the first rolling-density difference between two radii on the mass plateau cancels when the homogeneous multiplier, lapse acceleration and freely falling dust are included. Assume a smooth development on a small interval. The comparison follows two clock-normal worldlines initially at different areal radii within the open plateau. It uses events at equal material clock value. This is a local Taylor calculation, without an assumption of stationary continuation. [Raychaudhuri for accelerating flows](https://arxiv.org/abs/gr-qc/0102049) and [the initial winding derivative](187-plane-dark-compression.md) supply the kinematics.

Use zero shift and material time t, with dτ=Ndt on each normal. Write k=∂t ln|λ|, s for label volume per proper volume, n for normal differentiation, θ for expansion and σ²=σⁱⱼσʲᵢ without a factor 1/2. On the smooth branch

    n ln s = θ + Nk/A,      N²=A+b²s²,
    nθ = −θ²/3 − σ² − Rₙₙ + D²N/N,
    nρd = −(ρd+pd)θ.

Here k is common over the whole clock leaf. It includes any influence of the compensating shell or remote data. At launch θ, s and N are constant, σ=0 and the dust and clock velocities agree. On the open plateau the dust density is constant as well. Thus the first normal derivatives of θ, s, N and both densities are spatially constant there. The radiation-free dust congruence is geodesic. Initially its relative velocity and first relative acceleration vanish since D ln N=0. Its second relative velocity derivative vanishes too because the first derivative of the acceleration is zero there. Consequently dust flux divergence makes no contribution to the first two density derivatives at launch. Its normal-frame energy and spatial stress trace have no boost correction at those orders.

Differentiating again gives spatially constant second derivatives of θ, s, N and both densities. In particular nσ²=0 and the differentiated spatial Laplacian vanishes because both N and its first time derivative are spatially constant throughout the open annulus. Therefore n²Rₙₙ is also spatially constant by Einstein's equation and the algebraic pressure law with spatially constant λ and its clock derivatives. In n²(D²N/N) all terms contain spatial derivatives of N or its first two clock derivatives, hence vanish. Shear is the first nonuniform source in the third expansion derivative. Write Δ for first radius minus second and T=6m₀²/R⁶ for the squared initial electric tide. Then

    Δ(n³θ) = −2 ΔT,       Δ(n⁴ρd) = 2(ρd+pd) ΔT.

In the last step the first three density and pressure derivatives are uniform, by the same energy equation and multiplier law. The first three derivatives of N are uniform as well since the s equation through third order uses only n²θ. Thus conversion between common t and elapsed proper time cannot modify the leading difference. Let τ₀=N_initial(t−t_initial) denote a common local time unit, and Fd the initial dark enthalpy. The result is

    Δρd/Fd = ΔT τ₀⁴/12 + O(τ₀⁵)
           = (m₀²/2)(R₁⁻⁶−R₂⁻⁶) τ₀⁴ + O(τ₀⁵).

The same leading term holds for Δ ln(1/s), and Δ ln N has the opposite sign times the initial rest sound speed squared. The smaller initial radius acquires greater density. Dimensions cancel because m₀,R and time have length units. No leading spatially varying contribution comes from k, although higher orders can depend on it. The result is local to smooth interior points. It has no uniform duration estimate as the shell approaches a point, or as the mass or smoothing scale changes.

**Judgments.** Conditional proved-math supporting corollary with [independent review](../reviews/2026-12-11-transfer/annular-clock-compression.md). An exactly homogeneous vacuum term has zero absolute density response. Its enthalpy vanishes, so the normalized ratio is undefined there. Ordinary dust also compresses and the total tide is not a direct measurement of dark density. A gravitational reading needs a separately calibrated dust response and specified path or local observer. GR with the same rolling material reproduces the coefficient. The common leading tide supplies no empirical win and the conditional response derives no input scale. Next isolate the observable Ricci response in a freely falling frame after accounting for ordinary stress.

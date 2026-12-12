# 585 · A finite tensor mode separates the local and compact laws at cubic order

**LV2/P2.** [Registration f1ed75c](../predictions/clock-helical-shear.md). Compare [576](576-clock-local-tracker.md) with the original fixed-winding system, holding scalar action coefficients and ordinary dust fixed. The wave interpretation of Bianchi VII₀ is established by [Pontzen and Challinor](https://arxiv.org/abs/1009.3935) and [Pereira and Pitrou](https://arxiv.org/abs/1909.13688). Here we compare two different volume responses for the same gravitational initial data.

## Periodic realization

Write ω¹=cos(kz)dx+sin(kz)dy, ω²=−sin(kz)dx+cos(kz)dy, ω³=dz on a spatial torus with kL_z a nonzero integer multiple of 2π. Use unit proper lapse in comoving dust time τ and spatial metric Σ aᵢ²(τ)(ωⁱ)². Take all aᵢ=1 initially, Hᵢ=d ln aᵢ/dτ, θ=ΣHᵢ and σᵢ=Hᵢ−θ/3. Launch σ=(s,−s,0). In the initially parallel Cartesian frame the tensor has xx component s cos(2kz), xy component s sin(2kz), yy its negative xx, and no longitudinal components. This is a mean-zero transverse traceless harmonic at 2|k|, with norm squared 2s². The invariant frame is globally defined even when its local isometries do not descend to global rotations of the lattice.

On each slice the orthonormal structure coefficients are n₁=k a₁/(a₂a₃), n₂=k a₂/(a₃a₁), n₃=0 in cyclic bracket convention. The spatial Ricci eigenvalues are Rᵢ=[nᵢ²−(nⱼ−nₗ)²]/2 cyclically, by the orthonormal Koszul formula. In particular R₁−R₂=n₁²−n₂² and the initial intrinsic curvature is zero. The connection of each spatial frame vector along itself vanishes, so the divergence of a homogeneous diagonal shear is zero. Both sources are comoving isotropic perfect stresses. The diagonal ADM evolution closes, with

    θ′=−θ²/3−Σσᵢ²−(ρ_total+3p)/(2M²),
    σᵢ′=−θσᵢ−Rᵢ+ΣRⱼ/3,
    ³R+2θ²/3−Σσᵢ²=2ρ_total/M².

Here primes denote τ derivatives and ³R in the last line denotes the intrinsic scalar ΣRᵢ. The Hamiltonian residual propagates by the Bianchi identity and energy conservation, with momentum identically zero. The orthonormal frame aᵢ⁻¹ dual(ωⁱ) is parallel along the dust worldlines by the time connection. The measured split S=H₁−H₂ therefore uses freely falling, nonrotating axes marked initially.

Let θ_b=3H_b(0)>0 at the dust reference epoch a=1. The common constraint requires θ_i=√(θ_b²+3s²) for initial trace θ_i. No ordinary density adjustment is made. Fix the same initial scalar Y and increasing normal rate as at the matched epoch. In the compact system the clock is homogeneous, s_dark=W/V and V proportional to a₁a₂a₃. The Jacobian is spatially constant in these coordinates. The initial labels can remain fixed as the proper volume changes. The homogeneous formulas of 573 preserve W and Q and give a conserved dark stress. In the local system evolve the scalar with its fixed potential and the actual θ. Both systems are regular ODEs near launch.

## First difference

Write Δ for compact minus local. In both models pρ_d=−T² with T the positive tension, and ρ_d′=−θ(ρ_d+p). At launch d ln T/dτ is −2hθ_i for compact, −2hθ_b for local because the prescribed potential sees the matched initial field rate. Here h=1−g(0) in 576. Thus

    Δp′=−4ph(θ_i−θ_b),       Δθ″=6ph(θ_i−θ_b)/M².

All initial expansion rates and their first derivatives coincide. The scale factors agree through second derivatives, so the Ricci difference and its first two derivatives vanish initially. The shear equation S′=−θS−(R₁−R₂) gives ΔS′=ΔS″=0 and ΔS‴=−2s Δθ″. Hence

    ΔS = −2s p h(θ_i−θ_b) τ³/M² + O_s(τ⁴).

Interchanging axes 1 and 2 reverses s and S while leaving the trace and scalar states even. Linear shear evolution is common since it sees only background θ and the same linearized curvature. Smooth parameter dependence therefore factors s³ from the difference throughout a short common interval. The leading joint coefficient of s³τ³ is −3ph/(M²θ_b)>0. A nonzero difference follows for sufficiently short positive times and small positive s at each fixed allowed k. No uniform high-frequency claim follows.

**Judgments.** Conditional proved-math supporting corollary. The [independent geometry audit](../reviews/2026-12-12-transfer/clock-helical-shear.md) confirms this term and shows its cancellation at equal dust density. Equal background and linear modes do not guarantee the same nonlinear gravitational response. This test keeps the volume calibration fixed and excites no independent rolling perturbation initially. A measurement of this cubic effect, realistic incoming tensor amplitudes and a likelihood comparison remain open. Neither model derives the supplied scales or predicts a superior observed fit here.

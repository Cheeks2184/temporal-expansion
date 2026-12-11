# 484 · Vacuum evolution after one collision

**LV2/P1.** [483](483-frozen-weak-galerkin.md) artificially removed the coherent Hamiltonian. Restore its vacuum part only, with [452](452-refractive-weak-readout.md)'s normal gaps and real mixing. For the precedent of averaging oscillations in decoupling see [Froustey, Pitrou and Volpe](https://arxiv.org/abs/2008.01074). Their evolving matter basis and full kinetic problem differ from this frozen diagnostic. [Registration](../predictions/weak-vacuum-average.md) at 112fb6b.

Let wᵢ=|Uₑᵢ|², Pᵢⱼ=√(wᵢwⱼ), V=diag(v) with cyclic vᵢ=wᵢ₊₁−wᵢ₊₂ and G the number functional in the odds metric of 483. Thus PVP=0. Write h for the incoming shape, D for the vacuum Hamiltonian and L for collisions. Evolve with −i[D,·]+λL in consistent frozen clock units. Differentiate the final tangent at λ=0. Because [D,V]=0 the input to the single collision is hV at every intermediate time. From 483 the output is

    (Lₓh)V + ((Lₑ−Lₓ)h)(PV+VP).

Propagate this output freely over the remaining interval and average uniformly over insertion times, i.e. divide by total duration. The first term has zero electron reading. Put d=(Lₑ−Lₓ)h/G(h), α=Δm²₂₁ Δt/(2Tν) in natural units, rᵢⱼ=Δm²ⱼᵢ/Δm²₂₁ for i<j. The real paired off-diagonal phases average to sinc(x)=sin(x)/x. Per initial mass-three perturbation the electron response is

    G[d(y)(A + Σᵢ<ⱼ Bᵢⱼ sinc(α rᵢⱼ/y))],
    A=2Σᵢ wᵢ²vᵢ/v₃,   Bᵢⱼ=2wᵢwⱼ(vᵢ+vⱼ)/v₃.

At zero phase A+ΣB=0. At infinite phase only A survives. The mass-three reading commutes with D and stays at G(Lₓh)/G(h)+2w₃G(d) for all phases at this order. Both statements refer to the coefficient of λ. Finite coupling and finite duration can generate further insertions.

## What the approximation certifies

In the 256-node positive metric of 483 apply |sinc|≤y/|αr| followed by Cauchy–Schwarz. The absolute error from dropping the off-diagonals is bounded by

    ‖d‖ ‖y‖ Σ |Bᵢⱼ/rᵢⱼ| / |α|.

Use the larger of the discrete norm and the infinite-domain Fermi norm √(7π⁴/30), obtained by integrating y⁴ f(1−f) by parts. This is a bound in the finite representation, subject to numerical roundoff. A continuum statement needs its own d norm.

[Four runs](../data/weak-vacuum-average.csv) give G(d)=+0.10931435 and a fast electron reading **+0.04001520** per frozen e-fold. The zero-phase residual is below 2×10⁻¹⁷. Order 16→24 changes the fast reading by less than 5×10⁻¹². The constant and h already lie in both spaces, so equality between dimensions 8 and 12 in this projection is structural. The mass rate is +0.11017764. The error ceilings 0.45616 and 0.045616 at α=100 and 1000 both exceed 10% of the fast reading. Neither finite-phase certificate passes. This inequality discards cancellations between momenta. Failure leaves the actual error unresolved.

**Judgments.** Conditional computed supporting corollary after independent review. This shared vacuum and weak calculation supplies no measured abundance or cosmological preference. Neither model explains the initial distortion. A matter calculation must rotate the input as well as the output. Substituting matter gaps alone is inconsistent once [D,V]≠0. [Driver](../experiments/weak_vacuum_average.py)

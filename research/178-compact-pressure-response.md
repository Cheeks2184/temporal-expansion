# 178. An exterior pressure derivative on a compact clock slice

**LV2 and D42.** Can a disturbance supported away from an observer change the first proper-time derivative of the constrained dark pressure when the initial fields near the observer agree? Compare the original compact theory at fixed dark charge and winding with its local scalar reconstruction at prescribed coefficient. A difference would obstruct transferring arbitrary finite-box nonlinear evolutions. Its scaling with volume matters for the local scattering question. This initial-data calculation uses no observational data.

**Clock and sign conventions.** Use the smooth timelike κ=2 branch on a three-torus with periodic shifts, increasing clock coordinate t=φ, lapse N>√A, fixed positive A,b, multiplier K(t)<0, signature −+++ and normal n. Put θ=∇·n, positive for expansion, and Dₜ=N n·∇ on scalars. Write s=√(N²−A)/b, so the winding measure is s dV and its integral W is fixed. The proper three-volume element dV is metric-dependent. The rest pressure is p=Ks/N and the density is ρ=−KN/(b²s). Their ratio is w=−1+A/N². Common radiation is minimally coupled. Compact slice averages and the reduction to a scalar with a solution-dependent coefficient are published features of generalized unimodular gravity. Here the observable compared is a derivative of the local stress in the clock-normal frame. [Barvinsky, Kolganov and Vikman](https://arxiv.org/abs/2011.06521v1) · [Nesterov](https://arxiv.org/abs/2505.13548v1) · [Fixed-sector lift](175-compact-scalar-lift.md)

**Evolution forced by winding.** Write k=d ln|K|/dt. Dark energy conservation Dₜ ln ρ=−N(1+w)θ and differentiation of ρ(N,K) give

    Dₜ N = (N²−A)[(N/A)k + θ].
    Dₜ ln|p| = 2k + Aθ/N.

For a scalar f the derivative of its proper-volume integral is ∫(Dₜf+Nθf)dV, since the shift divergence integrates to zero. Differentiating W gives the exact necessary rate

    k = −2A ∫ Nθ s dV / ∫ N² s dV.

The denominator is strictly positive. In a homogeneous FLRW geometry θ=3H in proper time, giving k=−6AH/N. This also follows by differentiating K proportional to −1/(1+Av²/b²) with v proportional to a³. Rescaling units of the clock rescales N and A consistently. The measured derivative below uses n, with inverse proper-time units. With K(t) prescribed, the local scalar obeys the same conservation equation but its k cannot respond to a different spatial average.

**Two solutions of the initial constraints.** Fix a flat three-torus, uniform N=N₀, uniform K=K₀, uniform initial clock and the same degree-one spatial labels with uniform s dV. These data fix both W and Q=∫Nρ dV. In the control choose constant θ₀>0. In the perturbed data set θ=θ₀+f with f smooth and supported inside a ball. Set the extrinsic curvature Bᵢⱼ=−θγᵢⱼ/3 in both. In units c=1 and M²=(8πG)⁻¹ the Einstein constraints require the following radiation energy and momentum measured by n:

    Eᵣ=M²θ²/3−ρ,      jᵢ=(2M²/3)∂ᵢθ.

Choose θ₀ with Eᵣ>0 and f small in value and gradient so |j|<Eᵣ. A positive ideal radiation fluid realizes these constraints. For a tilt of speed u along j its flux-to-energy ratio is 4u/(3+u²), increasing from zero to one on 0≤u<1. Choose its rest density to give Eᵣ. Outside the ball even the radiation data and extrinsic curvature agree. The construction varies the radiation preparation inside the ball and fixes no separate total radiation entropy. On the initial slice the dark Euler equation also holds because N and p are uniform. The argument supplies necessary time derivatives for smooth developments; a general existence theorem for the original constrained system is a separate issue. [Einstein–matter initial data](https://arxiv.org/abs/2106.15027)

**Exterior response.** With V=∫dV and an observer outside the ball, subtraction of the two winding rates and the two pressure rates gives

    Δk = −(2A/N₀V) ∫f dV,
    Δ(n·∇ ln|p|) = −(4A/N₀²V) ∫f dV,
    Δ(n·∇ ln ρ) = 0.

These are invariant local rest-stress derivatives at corresponding exterior initial events. A prescribed scalar coefficient, chosen for the control history with the same clock units, would give zero exterior difference for both. The equations therefore distinguish the preparations in a finite box whenever ∫f dV differs from zero. For two independent disjoint perturbations of the trace on this uniform-lapse slice the contributions add exactly. A mean-compensated trace gives zero, even at finite volume. A fixed bounded packet with fixed physical support gives inverse-volume dilution at fixed charge and winding *densities* as the tori grow. A perturbation whose support grows with the box can instead have a finite average. Distinct global initial preparations can exhibit this dependence without supplying a protocol for transmitting a signal. These data do not describe an isolated incoming scalar wave.

**Decision.** This is a conditional, single-slice obstruction to a *fixed* scalar coefficient in finite volume. It derives a rate from the already supplied constraint and supplies neither dark scale. The calculation gives no empirical or predictive preference against ΛCDM. It does not settle the connected four-point kernel, its soft limit, or the early strong-coupling scale. The remaining test is to evolve perturbations with the metric and radiation constraints through the wave-packet overlap, impose the same global sector and exterior boundary prescription, and test whether the integrated interaction retains a finite term after local stress differences dilute. [Independent scientific review](../reviews/2026-12-09-transfer/winding-and-asymptotic-radiation.md).

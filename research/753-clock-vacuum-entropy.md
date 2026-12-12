# 753 · A fixed temperature overconstrains the compact transition

**LV2/P1.** [Protocol 92e4444](../predictions/clock-vacuum-entropy.md). Keep the [vacuum corner](751-clock-vacuum-corner.md) and the [incoming vacuum solution](752-clock-vacuum-transfer.md). Test exact compatibility beyond linear order. Assume a smooth incident family near expanding FLRW with a regular spacelike photon-temperature foliation near the switch. Fix the integrated entropy of the tightly coupled photon-pair bath with its separately conserved baryon abundance, after instantaneous neutrino release. There is no entropy production or diffusion. For hypersurface projections see [Gourgoulhon](https://arxiv.org/abs/gr-qc/0703035) and the [earlier entropy test](490-entropy-tangency.md).

## The bath has a nonzero tilt

Use a real unit cosine seed and the incoming linear coefficients on 10⁻¹⁰≤a≤10⁻⁸. Apply [750's barriers](750-clock-pair-surface.md) to the vacuum history, deleting the dark rows. The same proof holds since the vacuum fraction is bounded by the rolling one there and x agrees at conversion. Write U=v_γ+d_γ/3. Relative to the normal of a constant-temperature surface the peculiar speed has first-order spatial amplitude x|U|, since the surface normal has w=−h−d_γ/3. The Euler equation and energy constraint give exactly

    U′=−(q−3c_γ²)U + [Σ_i q_i(d_γ−d_i)+x²(1−v_γ)]/3.

The sum is over ordinary components. Each d_γ−d_i starts nonnegative at the reset. Its derivative is x²(v_i−v_γ)≥−60x⁴. With r>.49 it stays above −31x⁴. The bracket divided by three is at least x²(1−92x²)/3>.33x². Initially U=x²/(3q_γ)≥x²/6. At U=x²/13 the derivative exceeds (.33−2/13)x², larger than the barrier derivative 2rx²/13 since r≤1. Thus U>x²/13 throughout. This is a finite-wavelength result. A common leading adiabatic velocity at x=0 would miss it.

## Selection by volume

Write σ(T) for the thermal rest entropy density, Γ=−u_γ·n for the Lorentz factor relative to the temperature leaf, and V_m for the proper volume required by the two charges and Λ₋. Let T_m be the unperturbed switch temperature. Integrating the conserved entropy current through any temperature leaf gives

    σ(T_m)V_m = σ(T) ∫ Γ dV.

At both T=T_m and V=V_m equality forces Γ=1 everywhere. For a family with amplitude ε and tangent given by the incident mode, the relative velocity has a nonzero derivative at some point by the preceding bound. Hence these two exact requirements fail together for every sufficiently small nonzero ε. Neither a second-order change of coordinates nor redistribution of the spatial volume density can cancel a strictly positive integrated Γ−1. This does not contradict the linear match because Γ−1 starts at second order.

Instead pick the uniform-temperature leaf whose volume equals V_m. On the background d ln V/d ln T=−d ln σ/d ln T<0, so the implicit function theorem selects a locally unique leaf in a smooth family on a common neighborhood. Its temperature obeys

    ln(T/T_m)=−ε² x_m² U_m² / (4 d ln σ/d ln T|_m) + o(ε²).

Indeed the proper mean of Γ−1 at fixed volume is half the squared relative speed at leading order, and the sine squared averages to one half. The implicit temperature change has zero first derivative by the entropy equation. Here x_m and U_m are the background ratio and linear coefficient at conversion. The cooler switch preserves the linear comparison and supplies a compatible volume for the uniform lapse and label Jacobian. This is a geometric selection on a compact leaf. It requires global information. It supplies no local trigger dynamics or nonlinear evolution theorem.

**Judgments.** Conditional proved-math supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-vacuum-entropy.md). This excludes a fixed-temperature extension with all the stated conserved inputs and mode, while allowing the volume-selected surface locally. Freeing the total entropy or changing the incident perturbation changes the test. Ordinary GR with the same entropy current gives the identical flux identity. Flat ΛCDM does not require the switch volume or its selection law. The result neither excludes the original rolling action nor establishes observational adequacy, predictive superiority or explanatory economy.

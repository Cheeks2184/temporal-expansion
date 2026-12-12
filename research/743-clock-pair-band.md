# 743 · Finite wavelengths through the pair transition

**LV2/P1.** [Protocol ac61fe0](../predictions/clock-pair-band.md). Extend [742](742-clock-pair-memory.md) at x=k/ℋ=.01,.04,.07 at a=10⁻⁶. Include the two passive readings of [728](728-clock-curvature-transient.md). These are discrete transfer checks on an ideal bath. Use [Ma and Bertschinger](https://arxiv.org/abs/astro-ph/9506072)'s scalar kinetic convention as in [450](450-collisionless-clock-margin.md).

## Variables that vanish at leading order

Use h,r,f,S and primes from 742. Set q_i=3(ρ_i+p_i)/(2ρ), q=Σq_i=1+r, c_i²=dp_i/dρ_i, d_i=δρ_i/(ρ_i+p_i)−3h and v_i=w_i+h for radiation components. Let M=Σq_i v_i, and v_d=w_d+h for the rolling field with I its density on the clock slice in enthalpy units. The energy constraint is

    3M+Σq_i d_i+x²(h−1)=0.

Evolve the momentum constraint and separate conservation equations without imposing that relation again:

    h′=1−(2+r)h+S+M,     d_i′=−x²(v_i−h),
    v_i′=−(1+r−3c_i²)v_i+c_i² d_i+M−σ_i,
    v_d′=−(1+r)v_d+I+M,    I′=−9I+3(M−q v_d)−x²(v_d−h).

Here σ_γ=0, σ_ν=F₂/2. The dark density equation follows from δρ_d′ in units of enthalpy by using its background log derivative 6 and rest sound speed one in the early limit. In particular the Newtonian normalized density D obeys D′=−12D−36w_d−x²w_d+3Φ′ since δp_d/(ρ_d+p_d)=D+12w_d in this limit. The readings are V=v_d−M/q and I. Set Gℓ=Fℓ/x², S=3fG₂. The quadrupole row is G₂′=−2rG₂+8(v_ν−h)/15−3xG₃/5. Higher rows take [729](729-clock-curvature-streaming.md)'s free streaming with −2rGℓ added.

## Launch and failure control

Before the split only one coupled fluid contributes. On the local uniform-temperature decoupling surface copy its d_i and velocity to both fluids and set all free moments ℓ≥2 to zero. The total constraint and all five readings are continuous. At the separate reset h=v_i=v_d=I=Gℓ=d_ν=0 and d_γ=x²/q_γ. Pure radiation controls start at x_final exp(−hot) with 742's stationary h and G₂=−4h/15, higher moments zero. Start all incoming controls with v_i=v_d=I=0 and d_i=x²(1−h)/q to satisfy the finite-start constraint. Refinement tests this approximation to regular data.

The first coarse run omitted this last d_i term at both hot starts. Its maximum constraint error was 2.10512·10⁻⁸ in the pure radiation control, above 10⁻¹⁰. Dropping a small gradient term allowed a constraint violation to grow. Restoring the required initial term changed the matched Φ difference at .07 from 2.8931·10⁻⁹ to 1.0490·10⁻⁹. The original run is rejected.

## Replay

Run python -B -m experiments.clock_pair_band with NumPy and SciPy. The [driver](../experiments/clock_pair_band.py) uses 742's thermal integrals, x proportional to 1/(a√ρ), and matches x at the final slice. The following maxima are over all five absolute errors per unit seed.

| Control | .01 | .04 | .07 |
|---|---:|---:|---:|
| Regular, final fraction | 2.33272·10⁻⁹ | 2.33259·10⁻⁹ | 2.33228·10⁻⁹ |
| Regular, .40 | .000851366 | .000851295 | .000851138 |
| Incoming, same bath | 4.206·10⁻¹¹ | 4.461·10⁻¹¹ | 5.023·10⁻¹¹ |

At revision efd938c the maximum constraint residual at accepted steps is below 2.8·10⁻¹⁷ and maximum grid movement below 6.8·10⁻¹⁴. The omitted top moment is set to zero at both truncations. Agreement under joint refinement is a numerical check only.

**Judgments.** Conditional computed supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-pair-band.md). The matched and same-bath comparisons pass. The .40 template fails at all three wavelengths. The fitted dark law has no effect on the passive metric and ordinary GR with the same material reproduces these readings. The thermal prescription and initial partition remain supplied. This establishes neither an observational exclusion nor a predictive or explanatory advantage.

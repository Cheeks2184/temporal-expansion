# Independent review of 752 · Transfer across a vacuum corner

**LV2/P1 · Accept as a conditional proved-math supporting corollary.** GPT-6.3 Astra, high effort. I checked [752](../../research/752-clock-vacuum-transfer.md) at `8a17ed7698a001c7e5da2130cca5a485907b0057` against the [registration](../../predictions/clock-vacuum-transfer.md) at `c3b418d`. I tried to force a surface stress, a violation of the compact clock constraints or an endpoint error above 10⁻⁸. None survives on the specified nonzero linear band. This is an analytic review with scalar arithmetic and no new data.

## Which clock and which derivative?

Write T for the displacement of the event in Newtonian conformal time, t=ℋT and primes for d/d ln a. At fixed baryon number per entropy [744](../../research/744-clock-pair-matter.md) makes the coupled density a monotone thermometer. Its perturbation on the displaced leaf in enthalpy units is dγ+3h−3t. Thus t=h+dγ/3. The time coordinate change that straightens the leaf is η̃=η−T. Confusing its generator with the event displacement would reverse the jump.

The normal covector is proportional to −d(η−T). Its coordinate velocity is ∇T, giving θ_d=−k²T, w_d=−t and v_d=−dγ/3. For the rolling side put F=ρ_d+p_d>0. The constant-density condition gives D=δρ_d/F=3t, hence I=D+3w_d=0. Taking w_d equal to the bath velocity would instead require the extra relation vγ=−dγ/3. No normalized dark velocity or density is needed in the vacuum.

The spatial metric on the leaf changes by 2(t−Φ) times the background metric. For the positive expansion convention the change of mixed extrinsic curvature in units of H is

    δKⁱⱼ/H = −(Φ′+Ψ+qt) δⁱⱼ + ∂ⁱ∂ⱼT/ℋ .

The Hessian is shared. Ordinary traces are continuous because their backgrounds and first density derivatives match and there is no impulse. The common x, free fraction and quadrupole give [Ψ]=0 by the slip equation with [Φ]=0. Thus [Φ′]=−[q]t=−q_d t. Independently, the new momentum source is q_d w_d=−q_d t. Setting [Φ′]=0 leaves a residual +q_d t for later minus earlier, even if numerical rounding hides it. In a fixed-time expansion of the moving pressure step there is also a term −[p]T δ(η−ηₘ). Since [p]=F, integrating the spatial Einstein equation gives [∂ηΦ]=−4πG a²FT, exactly the same jump. That distribution represents displacement of a finite step and introduces no physical surface layer.

## Constraints and the compact lift

Combining energy and momentum gives the residual

    C = x²Φ + Σ_ord qᵢ(dᵢ+3vᵢ) + q_d I .

The last term is absent before the corner and zero at launch. On each open side differentiate using [743](../../research/743-clock-pair-band.md) and [745](../../research/745-clock-pair-gravity.md). For Kᵢ=dᵢ+3vᵢ or K_d=I, the terms in 3(dpᵢ/dρᵢ)Kᵢ cancel the corresponding background derivatives of qᵢ, including dp_d/dρ_d=−3s along the rolling history. The weighted momentum differences sum to zero and 3Σqᵢσᵢ=x²(Φ−Ψ). This leaves C′=(2q−3)C on either side. The h row enforces momentum throughout.

The clock lapse needs a separate check. The field perturbation obeys ℋδφ/(∂ηφ̄)=w_d. The clock-gauge lapse perturbation is Ψ−w_d′−q w_d=−sI by Euler, where s is [745's](../../research/745-clock-pair-gravity.md) sound speed squared. It vanishes at the corner. This uses the derivative of the **rolling clock**. The photon-temperature foliation need only coincide with it on this leaf. On that leaf δ ln dV=3(t−Φ) integrates to zero. With uniform N and ρ_d, the pointwise flux relation C_top NP=Nρ_d of [751](../../research/751-clock-vacuum-corner.md) holds with C_top=Q/W. The [label lift](../../research/175-compact-scalar-lift.md) uses dU=NP dV. Later linear clock leaves retain zero mean for each nonzero harmonic, so both integrated constraints persist. A smooth interpolation of the small trace deformation into the earlier topological slab can be supported near the corner and preserves invertibility for sufficiently small amplitude. This says nothing about a second-order homogeneous correction.

## Independent bound on the two incident histories

At equal a and k the reset x²/qγ is independent of total density. Each history uses its own x in Gℓ and its own ℋ in wᵢ. Comparing the two backgrounds directly gives a stronger check than deleting the dark density twice. Up to aₘ, the rolling density differs from its value at aₘ by at most ρ⋆ R aₘ⁶/2. By the neutrino floor in 745, ρ⋆/ρ_ord≤5·10⁻²⁸ there. Hence

    |Δρ_total|/ρ_ord ≤ 2.5·10⁻⁷⁶,       q_d ≤ 7.5·10⁻⁷⁶ .

Put u=2.5·10⁻⁷⁶. The ordinary weights change in absolute sum by ≤2u, f by ≤u, q and r by ≤5u, x by ≤.07u and x² by ≤.0049u. The sound speeds agree. In 745's weighted maximum norm the h row changes by ≤(5+2+1.5)u, ordinary velocity rows by ≤(5+2+.0049/4)u, and angular rows by ≤(10+.07)u including diagonal damping. Density rows cost ≤.0098u. Thus the ordinary matrix difference is below 10⁻⁷⁴, uniformly in angular order. The only additional driving is q_d v_d, bounded by 1.5·10⁻⁷² using the same incident norm ceiling 2000. The 1.5 logarithmic norm estimate applies to the vacuum subblock as well. With the tail in c₀, bounded streaming and variation of constants give

    ‖ΔYₘ‖ ≤ 1000 ln(100) (2000·10⁻⁷⁴ + 1.5·10⁻⁷²) < 10⁻⁶⁷ .

Even 752's looser inputs give 9.211·10⁻¹⁹ or less. At the corner the [750](../../research/750-clock-pair-surface.md) comparison state includes [749's](../../research/749-clock-pair-restart.md) ordinary compensation. Including it costs below 10⁻⁵⁴. Both outgoing states have I=0 and Δv_d=−Δdγ/3 using the **outgoing** bath difference. They now share the entire propagator. The reading costs for Φ, Ψ, ordinary velocity, relative velocity and I are respectively ≤1, 2.5, 2, 2 and 1.5. Using 752's conservative initial difference gives 9.02·10⁻¹¹ + 2.5·1000·2·10⁻¹⁸ = 9.0205·10⁻¹¹, safely below the stated bound. Both matter calibrations enter through the same inequalities, each compared to itself.

## Prior art, relevance and judgments

I searched for sharp cosmological transitions, perturbed trigger surfaces and vacuum-to-fluid matching with free radiation. [Deruelle and Mukhanov, Eqs. (3.1)–(3.4)](https://arxiv.org/pdf/gr-qc/9503050) give the general surface transformation and both fundamental forms. [Niedermann and Sloth, Eqs. (82)–(85) and Appendix A](https://arxiv.org/pdf/2006.06686) already obtain the triggered fluid density and velocity and continuity of ordinary species including the angular hierarchy in synchronous gauge. Their trigger ratio δq/q̇ corresponds to minus the proper event displacement. I found no matching finite-band estimate for this compact clock and calibrated thermal reset. Worth recording for P1 because it replaces the auxiliary compensated comparison by a conserved two-phase trajectory. The junction law itself is prior art.

- **Empirical viability remains open.** Relative to continuous rolling with each identical ordinary reset, the five linear readings pass at a=10⁻⁶ for 0<x_final≤.07. This internal tolerance gives no absolute CMB or thermal-history validation against flat ΛCDM.
- **Predictive superiority is unsupported.** GR with the same piecewise stress, initial distribution and trigger reproduces the transfer exactly. The bound against continuous rolling permits a small difference. No withheld measurement was scored.
- **Explanatory superiority is unsupported for this switch.** Common gravity and ordinary matter suffice for the junction equations given the stresses. The modification retains the rolling law, scales, winding and charge and supplies the relative boundary term, one transition and a thermal selection rule with calibrated vacuum density. Flat ΛCDM requires a constant density and no clock launch. Deriving the selected surface and a controlled state through kinetic onset remains open.

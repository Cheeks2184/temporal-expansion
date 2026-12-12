# 733 · Projecting continuous momentum without losing the radiation shear

**LV2/P1.** [Protocol 8977f70](../predictions/clock-curvature-kinetic.md). The angular damping used in [731](731-clock-curvature-opacity.md) does not by itself describe exchange of momentum between different energy bins. Here all radiation is massless with a common reference temperature scaling as a⁻¹. Allow multiple species and a fully momentum-dependent linearized collision law. Use the Newtonian scalar convention of [450](450-collisionless-clock-margin.md) and the entropy weight of [482](482-weak-launch-norm.md). For context see [Oldengott et al.](https://arxiv.org/abs/1409.1577) on energy-dependent scattering and [Gavassino](https://arxiv.org/abs/2404.12327) on the possible absence of a collision gap. No spectral gap will be used.

## Which directions carry conserved energy and momentum?

Write y for momentum divided by the common temperature, n for the unit propagation vector and μ for its cosine with the wavevector. For an equilibrium f_j(y) put m_j=−df_j/dy>0. Take perturbations δf_j=m_j g_j and the radial inner product

    (g,h)=4/E Σ_j d_j ∫ y² m_j g_j* h_j dy,    E=Σ_j d_j ∫ y³ f_j dy.

Here d_j counts internal states, E is finite and y⁴ f_j vanishes at both boundaries. The entropy metric applies directly for Fermi, Bose or classical equilibrium with fixed dimensionless chemical potentials. The common radial vector e_j=y/4 has unit norm by integration by parts. Its inner product with g is exactly fractional directional energy. Use the Legendre convention g=Σ(−i)^ℓ(2ℓ+1)g_ℓ P_ℓ(μ) with normalized angular average. Let Q project off e in the monopole and dipole only. Then

    g₀=e δᵣ+(Qg)₀,    g₁=e (4xw/3)+(Qg)₁,
    F₂=(e,(Qg)₂),     S=3F₂/x².

The radial complement includes relative densities and velocities, spectral distortions and the independent projections of conserved number modes. For example the number invariant 1 in 734 has a thermal component and a complementary monopole 1−e(e,1). Both are collision invariants there. No temperature ansatz for Qg is made. Use scalar-preserving collision operators with no output in the two removed components, zero action on their span and dissipative action on the full entropy space. The first property expresses conservation, the second follows for common temperature and velocity equilibria. For bounded dissipative operators it also follows from conservation by testing the quadratic form on arbitrary multiples of a removed direction plus a fixed vector.

## Exact linear projection

The linearized redshift source in Newtonian gauge is proportional to −y f_j′(y) times a monopole and dipole, so it projects to zero. Streaming is multiplication by −ixμ in log time. It preserves the radial direction and maps the removed dipole into a monopole and quadrupole. Only the latter survives. Write H=Qg and let E₂ denote e in quadrupole coefficient two and zero elsewhere, of angular norm √5. Then

    H′=−ix QμQ H + K H + (8/15)x²w E₂.

Indeed the coupling of dipole to quadrupole is 2x/5. All other angular and radial components stay in H. In particular one cannot drop the projected monopole or dipole when K mixes radial profiles. The two removed equations are just radiation energy and momentum conservation with the actual F₂. With the constraints this gives [729](729-clock-curvature-streaming.md)'s Φ,Z equations with f=1 and the same dark rows. The term involving relative velocity in 729 disappears because H already contains it.

Assume a strongly measurable locally norm-integrable family of bounded operators on compact positive x intervals. Alternatively allow K=−λ(x)A for a fixed nonnegative self-adjoint A on Q space and λ≥0 locally integrable there. Use the contraction propagator exp(−A∫λ d ln x) and bounded perturbation iteration for the projected streaming and finite-dimensional couplings. Spectral truncations A↦min(A,n) converge strongly in those propagators uniformly on each compact time interval for each vector, by bounding the spectral tail. The integral iteration converges uniformly by its factorial bound, giving the same norm inequalities for the mild solution. No assumption on the integrated rate down to x=0 enters.

## Two norm estimates

For the absolute solution take h=Φ−Z and L²=|h|²+(9/8)‖H/x²‖². For differences of solutions of the same law take X²=x⁴|ΔΦ|²+(9/8)‖ΔH‖². Because (H,E₂)=5F₂* and (45/8)(8/15)=3, the cross terms cancel exactly. Projected streaming is skew and collisions have nonpositive real part. It follows that

    (L²)′/2 ≤ −2L²−|h|²+|h| |Z+Z′|,
    D⁺X ≤ √5.6 x² |ΔZ|,     x²|ΔΦ±ΔS|≤√2.6 X.

The derivative inequality for mild solutions is understood in integrated form. Initialize earlier resets with H=0, i.e. the same fractional temperature perturbation for every species, and use 731's metric and clock initialization. Its small-x bound L≤.355 holds with the D term deleted. The comparison and Cauchy argument there use only the two displayed bounds and Z′=−x²(Φ+S)/6. The same uniqueness argument applies with no separate D,d. This selects a bounded branch with Z→−1, bounded H/x², Φ,V,I, and proves the same five error tolerances for the finite reset. Bounded H/x² excludes independent constant chemical or relative entropy perturbations. Such an assumption is stronger than bounded total energy and momentum.

## Why dissipation does not erase the need for initial conditions

Two noninteracting classical species with the same background and opposite isotropic temperature shifts have H≠0, zero total stress perturbation and zero metric response. Free streaming preserves the exact cancellation and the angular norm, so H/x² is unbounded to the past. They can be added to the selected branch if only bounded occupation perturbations in the entropy norm and the same total curvature are required. Dissipation alone, which includes zero, cannot justify selection by geometry.

**Judgments.** Conditional proved-math supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-kinetic-projection.md). The common equilibrium background and the suppressed incoming nonthermal modes are physical inputs. The projection derives the same-law error estimate, without specifying how the bounded branch is prepared. GR with the same kinetic matter has identical metric behavior and the same passive scalar supplies the same dark readings. No empirical, predictive or explanatory preference follows. A separate test must exhibit actual redistribution satisfying the hypotheses.

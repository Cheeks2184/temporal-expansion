# Independent review of 745 · Finite rolling gravity

**LV2/P1 · Accept as a conditional proved-math supporting corollary.** GPT-6.3 Astra, high effort. I reviewed [745](../../research/745-clock-pair-gravity.md) at `9e981f93ed203030a7e51e4e39c4672ed97863f3` against the [protocol](../../predictions/clock-pair-gravity.md) at `0aac06b`. A mismatched launch at equal comoving k, an unpropagated constraint, or an uncontrolled infinite tail could defeat the 10⁻¹⁰ test despite tiny dark abundance. All three checks pass analytically. No numerical job or sky data entered this review.

## Conservation and the constraint

Take primes in ln a, wᵢ=ℋθᵢ/k², vᵢ=wᵢ+h and h=1+Φ. For positive plateau and R>0, the dark enthalpy F=ρ_d(1−s) is positive throughout. Since s′=−6s(1−s), ρ_d′=−3F and p_d=−sρ_d, one has p_d′/ρ_d′=−3s and F′/F=−3+9s. The rest-frame sound speed squared s in [409](../../research/409-finite-abundance-matching.md) then gives δp_d/F=sD+12sw_d for D=δρ_d/F. Energy conservation cancels the background dilution, giving D′=−12s(D+3w_d)−x²w_d+3Φ′. Momentum conservation gives w_d′=−(q+9s)w_d+δp_d/F+Ψ. Thus I=D+3w_d obeys

    v_d′=−qv_d+sI+M,
    I′=−9sI+3(M−qv_d)−x²w_d.

Here M includes q_d v_d. Omitting the finite change of F′/F would spoil the cancellation. The velocity equation uses Φ′+Ψ=M−qh and the slip S=Φ−Ψ=3fG₂.

For each ordinary species put Kᵢ=dᵢ+3vᵢ and bᵢ=cᵢ². Put K_d=I and b_d=−3s. Both sets of equations give

    qᵢ′=(2q−3−3bᵢ)qᵢ,
    Kᵢ′=3bᵢKᵢ+3(M−qvᵢ)−3σᵢ−x²wᵢ.

Only neutrinos carry shear, so 3Σqᵢσᵢ=3fF₂=x²S. For L=ΣqᵢKᵢ the momentum terms cancel in the weighted sum. It follows that

    L′=(2q−3)L−x²(S+M−qh),
    C=L+x²Φ,    C′=(2q−3)C.

This independently verifies the Hamiltonian constraint, including the dark term q_d I after combining density and momentum. The momentum constraint is the h evolution itself. At the reset Φ=Ψ=−1 and Φ′=1, so the momentum vanishes and C=q_γd_γ−x²=0. At fixed k, Friedmann gives x²=(1−β)x₀² and q_γ=(1−β)q_γ₀, where subscript 0 denotes the spectator history. Thus both initial vectors coincide exactly. Fixing equal endpoint x instead would change this argument.

## Normalization and physical domain

The [ideal bath](../../research/622-clock-thermal-rate.md) decouples before the reset. Even the massless upper limit 11/2 on the photon and pair entropy degrees of freedom gives aTν≥(4/11)¹ᐟ³ T₀ with T₀=2.7255 K. This follows since positive electron mass lowers the equilibrium entropy per momentum state. Thus Tν>160 eV/z, where z=a/10⁻⁶. Three massless pairs alone give ρν>(7π²/40)160⁴ z⁻⁴ eV⁴>10⁹ z⁻⁴ eV⁴. Consequently β≤5·10⁻²⁰ z⁴=B and 1−s≤10⁻³⁶ z⁶≤B. This does not require the last digits of a thermal quadrature.

For either [744](../../research/744-clock-pair-matter.md) normalization, ω_b+ω_c<.15 and 3H₁₀₀²/(8πG)<9·10⁻¹¹ eV⁴ with H₁₀₀<2.14·10⁻³³ eV. At launch the rest density is below 1.35·10¹⁹ eV⁴ while photons alone exceed 4·10²⁴ eV⁴. With Tγ≥Tν, ρν/ρ_photon≤21/8. Hence q_γ≥(1−β)·1.5/(2+21/8)>.3, even dropping the coupled pressure in the numerator. Also 1.49<q≤2, so x′=(q−1)x>0 and d_γ≤.0049/.3<1. The ordinary sound-speed bound follows independently by differentiating the thermal momentum integrals at fixed physical momentum. The ratio of pressure to energy derivatives averages p²/(3E²) with positive weights. Baryon loading only reduces it. Equal a fixes this sound speed in both histories given the stipulated entropy and matter densities.

The two velocity readings are the dimensionless quantities of [743](../../research/743-clock-pair-band.md), namely U=Σ_ord λᵢvᵢ−h and V=v_d−Σ_ord λᵢvᵢ, with λᵢ=qᵢ/Σ_ord qⱼ. Their weights coincide. Each history uses its own ℋ in wᵢ and its own x in Gℓ. A dimensional velocity divergence would need the factor k²/ℋ restored. The mode must be nonzero and an exact vacuum has no normalized I or V.

## Infinite hierarchy and margins

In the weighted coordinates of 745 the state space is a finite maximum-norm block times c₀ for 2Gℓ. Streaming is a sum of bounded weighted shifts, with coupling to the finite block only through the quadrupole. The coefficients are continuous in operator norm on this interval. The integral equation therefore has a unique solution in this space from the zero tail. For small positive t all diagonal entries of Id+tA are positive uniformly in ℓ. Its induced norm is bounded by one plus t times the supremum of signed diagonal plus absolute off-diagonal row sums. This directly controls the infinite system without passing a truncation limit through a derivative.

The h row gives −1+1.5f. The ordinary velocity bound is 4/3+.0049/4, the dark velocity bound 1.5s and the density rows cost at most .0098. The I/1.5 row is bounded above by −9s+(12+.0098)/1.5<0. The quadrupole costs at most −.98+32/15+.042<1.2 and the higher rows at most −.98+.07. Thus both propagators have growth bound exp(1.5ΔN). With the common unit source in h and initial norm below one, the spectator norm is below 2 exp(1.5N).

For a separate margin check, Σ|Δqᵢ|≤2β+q_d≤3.5B, including the new dark slot. This also bounds |Δr| and |Δq|. The changes in f, x and x² cost at most B, .07B and .0049B. In units of B the h row then costs at most 8.5, ordinary velocities at most 7+.0049/4, dark velocity at most 8.5, ordinary densities .0098 and streaming rows at most 7.07. The I/1.5 row costs at most 9+(21+.0098)/1.5<24. Thus even 24B suffices in place of 50B.

At N≤ln 10⁴, exp(1.5N)≤10⁶ and ∫₀ᴺ B dN≤5·10⁻²⁰/4. Variation of constants gives state difference E≤48·10⁶·5·10⁻²⁰/4=6·10⁻¹³. Φ costs E, U and V each cost 2E and I costs 1.5E. For Ψ the separate change of the slip coefficient matters. Its error is at most 2.5E+1.5B‖state₀‖≤1.65·10⁻¹². Using the note's 50B instead gives 3.275·10⁻¹² for the same worst bound, inside its quoted 3.4·10⁻¹² and the registered 10⁻¹⁰.

## Prior art, relevance and judgments

I searched for conformal Newtonian neutrino hierarchies, early dark-fluid perturbations and initial conditions, and logarithmic-norm error bounds. [Ma and Bertschinger, equations 47–50](https://arxiv.org/pdf/astro-ph/9506072) give the shear and streaming normalization. [Ballesteros and Lesgourgues](https://arxiv.org/abs/1004.5509) analyze dark perturbations with nonadiabatic sound speed and early initial data. [Söderlind](https://portal.research.lu.se/sv/publications/the-logarithmic-norm-history-and-modern-theory/) reviews the stability method. I found no matching uniform five-reading bound for this specific compensated thermal reset. The method and fluid dynamics are established. The extension of 409 to changing thermal weights, matter and untruncated shear is worth recording because it removes a concrete approximation uncertainty from P1.

- **Empirical viability remains open.** The spectator approximation passes against finite linear gravity for this prescribed reset on 10⁻¹⁰≤a≤10⁻⁶ and 0<x₀,final≤.07. This does not certify the incoming state, finite hierarchy used in earlier computations, physical heating, nonlinear evolution or a sky observable.
- **Predictive superiority is unsupported.** Einstein gravity with identical stress and launch gives the same transfer. Flat ΛCDM has no intrinsic rolling readings. No withheld observation distinguishes the models here.
- **Explanatory superiority is unsupported for this comparison.** Both calculations use the same Einstein law, thermal history, matter, harmonic and compensated data. The restricted description supplies the volume premise, plateau, transition and rolling initial state. GR given the same nonzero-mode constitutive law and scales reproduces the result. Small abundance and stability explain why feedback can be neglected on this interval. They derive neither the dark inputs nor the initial partition. A bound on incoming data and their transport is needed to extend this result to the full template comparison.

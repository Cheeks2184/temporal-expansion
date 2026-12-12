# Independent review of 569 · Potential dust on the compact clock slices

**LV2/P2 · Accept as a conditional proved-math supporting corollary.** GPT-6.3 Astra at high effort, reviewing [569](../../research/569-clock-potential-lift.md) at `134296191fcc8f09d0f71a69374a6119a0f0a9c4` against [0171c80](../../predictions/clock-potential-lift.md). The possible failure of [566](../../research/566-clock-growing-lift.md) under this stronger preparation is loss of the homogeneous velocity correction. I tested whether a general metric continuation can restore it, whether the proposed negative control is already inconsistent at first order, and whether fixing both charges overdetermines the lapse. The obstruction survives, the control is valid, and the regular growing tangents pass.

## Translation test and a counterexample to unrestricted lifting

With the convention of 566, contracting the divergence of the trace-free mixed curvature with the coordinate translation gives

    J D_j Bʲᵢ = ∂_j(J Bʲᵢ) − (J/2) Bʲᵏ ∂_i γ_jk,
    J j_i = m ∂_i S,       J E_dust = m Γ.

The second identity uses covariant spatial four-velocity. Taking a potential for the normal-frame three-velocity instead would change the exact source. In the chart of 569 the quadratic metric term is proportional to the background trace of B₁, which vanishes. A second-order metric perturbation could only enter that term against B₀=0. The spatially constant coefficients of ∂_i τ₂ and ∂_i S₂ integrate to zero, the latter requiring single-valued S. This leaves precisely the displayed quadratic test in 569. A harmonic one-form at order ε² would evade it if mere closedness were allowed. A periodic scalar spatial gauge transformation removes the initial scalar Hessian mode and preserves exactness by pullback. It need not keep the metric conformal during evolution.

For real fields F,G with coefficients defined using exp(ik·x), the mean of F ∂_i G is −2 Σ k_i Im(F_k* G_k), summing one representative of each ± pair. The real equations and unique normalized growing boundary of [541](../../research/541-acoustic-growing-bound.md) give real transfer factors for the scalars at each k. The conformal chart change uses real scalar Fourier multipliers as well. Hence both pairings vanish separately even for phases with no common reflection center. Distinct directions of equal length cannot mix in the spatial mean.

For the control take J₁=τ₁=0, m₁=C cos x and S₁=D sin x in a flat orthogonal chart of period 2π. A linear solution is

    B₁ = (m₀ D/M_P²) sin x diag(1,−1/2,−1/2)     (mixed indices),
    δρ_dark = −C cos x,         Y₁ = C cos x/(h ρ₀).

The divergence supplies the flux, the curvature square and Γ−1 start at second order, and all required mass and charge variations vanish. The mean residual along x is CD/(2M_P²). Thus for CD≠0 the linear data are admissible but no smooth exact-potential family has this tangent. This is a same-wave phase mismatch outside the growing branch. It does not exclude an arbitrary phase for each independent growing wave.

## Sufficiency and an independent lapse inversion

With the affine J,m,S,τ of 569, the uniform trace correction drops out of the momentum equation. The source terminates at quadratic order. The transverse and longitudinal eigenvalues of div L are −|k|² and −4|k|²/3. Only translations are missing. Products can generate transverse sources, so retaining the full vector solve matters. Raising the first index of LZ with γ₀ and dividing by J gives a mixed tensor symmetric after lowering by γ and trace free. Its linear scalar part is fixed by its divergence for nonzero k. This constructs one continuation without requiring a scalar truncation of the nonlinear evolution.

For a separate check, solve the Hamiltonian constraint pointwise first. Write L=−λ>0 here, ρ=ρ_* of 569 and N²=A+b²y². Then

    y = √A L / √(b⁴ρ²−b²L²),
    W_calc = ∫ y dV,           Q_calc = L [W_calc + (A/b²) ∫ dV/y].

The square-root argument is positive at the regular background. The charge follows by integrating Nρ using [170](../../research/170-restricted-charge-variance.md). At fixed ε=0 vary log L by ℓ and the uniform trace by δc. Put α=2M_P²τ₀/(3ρ₀), with ρ₀ the background dark density. Then δ log ρ=α δc and h=A/N₀²=1+w. The differential is

    δ log y = (ℓ−α δc)/h = u,
    δ log W_calc = u,          δ log Q_calc = ℓ + (1−2h)u.

The determinant in (ℓ,δc) is α/h, nonzero on the stated branch. This two-scalar implicit solve corroborates the mean and mean-zero split in 569. All explicit first variations at fixed L,c average to zero, so the corrections to L,c begin at order two. The remaining local variation is uniquely fixed by the linear Hamiltonian constraint. There is no freedom to prescribe a further independent nonlinear dark profile. The formulas use the analytic branch −λ, avoiding an absolute value on complex continuations.

The fixed volume and mass follow directly by integrating J and m. At any required finite Fourier radius the finite inputs, their derivatives and the longitudinal solve have finite norm. The algebraic inverses and square roots converge for sufficiently small amplitude. One can first choose a slightly larger radius to supply the promoted lapse and metric gradients in [566's interval argument](clock-growing-lift.md). This order of choices gives the same fixed regular slab with freely chosen endpoint label maps as in [175](../../research/175-compact-scalar-lift.md). It gives no useful amplitude uniform in frequency, duration or vanishing enthalpy.

## Periods and scope

Let p be the spacetime dust covector and v its metric dual. Geodesic motion and p(v)=−1 give ι_v dp=0 and ℒ_v p=0. For the flow from the initial slice to a later clock slice, F(x)=Φ_{s(x)}(x), differentiation includes the endpoint term p(v) ds. Thus F* p_later=dS_initial−ds. Proper duration s is single-valued and the smooth single-stream map is a diffeomorphism. Every later period vanishes, including those on the noncontractible cycles. This argument ends at loss of the smooth flow.

**Prior art and relevance.** [Holst, Maxwell and Mazzeo, §3 and (5.16)](https://arxiv.org/pdf/1711.01042v2) give the conformal Killing projection and a matter version. [Isenberg and Maxwell, §§7.1.3–7.1.4](https://arxiv.org/pdf/2106.15027v2) give the particle form, momentum covector and dust energy in conformal initial data, with their extrinsic-curvature convention. [Gourgoulhon, §7.5](https://arxiv.org/pdf/gr-qc/0603009v1) reviews relativistic circulation for rescaled flow. Retain the application to fixed Q,W and exact dust as a qualification of 566. These precedents cover the component methods. The useful result here is the distinction between growing and general scalar tangents on this particular compact branch.

**Empirical viability.** No calibrated growth or lensing observation is tested against flat ΛCDM. P2 remains open at physical amplitudes and after crossing. **Predictive superiority.** GR with identical constrained rolling matter, dust and preparation has the same compatibility test and solutions. No shared observable with flat ΛCDM was scored. **Explanatory superiority.** The proof removes a mathematical existence assumption for a restricted family. It retains Einstein gravity, minimal coupling, the calibrated clock law, its scales and charges, the torus, exact potential dust and the chosen growing state. GR with those inputs inherits the construction. No physical input of ΛCDM has been derived or saved.

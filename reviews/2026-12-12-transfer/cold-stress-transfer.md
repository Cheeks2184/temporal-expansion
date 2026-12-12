# Independent review of 557 · Cold stress transfer

**LV2/P2 and LV3/O1.** At [4747ab5](../../research/557-cold-stress-transfer.md) (4747ab5b1815d6959b766f606dde9444dbe8b2e5), against [registration 64c9d8a](../../predictions/cold-stress-transfer.md), can equal density and current hide a redshift-space mass error above 1% even if the stress driving the real-space mode agrees? GPT-6.3 Astra, high effort, independent analytic challenge of the sign, projections, bound and witness. No numerical jobs or formal proof.

**Accept as conditional proved-math, supporting corollary.** The witness answers yes. Keep the estimate as a way to specify the information needed after crossing. Neither gate closes.

## Sign and projections

Use the Fourier weight exp(−ik·x), q=|k|, P=I−uuᵀ and p=Δπ_k. In these noncanonical velocity coordinates transport of mass means ∂τF+div_x(vF)+div_v(aF)=0. The velocity divergence matters because the drag compresses velocity space. The first moment then has force −λ(1+δ)∇ψ. Differentiating ∂ᵢψ ∂ⱼψ cancels the gradient of |∇ψ|²/2 in the bracket, leaving δ ∂ᵢψ. Thus the bracket has **positive** coefficient in T and enters the force as −div T. Its eigenvalues are ±|∇ψ|²/2, so the stated trace/field estimate follows from positivity of the raw K and the triangle inequality.

    d′ = −iq u·p
    p′ + (λ−1)p = iλu d/q − iq ΔT_k u
    d″ + (λ−1)d′ − λd = −q² uᵀΔT_k u
    (Pp)′ + (λ−1)Pp = −iq PΔT_k u.

The minus on the scalar source comes from (−i)². Matching the full vector p initially removes the homogeneous transverse solution, which matching only d and d′ would miss. The scalar operator factors in the order (∂τ+λ)(∂τ−1) even for varying λ. A unit impulse in h=d′−d at s contributes at most ∫₀ʳ exp(r−t)exp(−3t/2)dt=G(r) to d. Use d′=d+h to obtain G′, without differentiating an inequality. The transverse attenuation is at most exp(−r/2). The Fourier Hessian is uuᵀd for the difference, with norm |d|.

## Redshift-space check and falsification

With n⊥=Pn the exact split after one Taylor term is

    Δδ_s,k = d + f μ² d′ − iq f μ n⊥·Pp + R,
    |R| ≤ q² f² μ² E/2.

Indeed u·p=i d′/q, |n⊥|=√(1−μ²), and the phase is q f μ n·v. The pointwise second-order remainder integrated against each positive mass measure needs only the two **raw** line-of-sight second moments. This gives all three kernel coefficients, including for negative μ. At μ=0 the pushforward leaves the mode unchanged. At |μ|=1 transverse momentum drops out but the endpoint term remains possible.

For the planar pair the entire longitudinal phase-space marginal is common. Each sign of the transverse velocity translates a uniform y distribution and undergoes identical drag. Hence ΔK=ρ w_eval² e_y e_yᵀ with ρ=1+δ, and the gravitational stresses coincide. This annihilates u=e_x even while ΔK_yy varies with x. Averaging the two extra Fourier phases multiplies the common redshift coefficient by cos(q f n_x n_y w_eval), independently of the longitudinal velocity. At launch the first coefficient is ε/2 and the absolute error is (ε/2)(1−cos .2). Its ratio to the quadratic endpoint bound tends to ε/2 as the phase tends to zero. There is no saturation for this sinusoid.

Even a common estimate chosen between the two amplitudes cannot attain 1% relative error against each truth. The two admissible intervals are disjoint since 1.01 cos(.2) ≤ 1.01(1−.2²/2+.2⁴/24) < .99. Continuity gives a short positive interval with the same strict failure. This refutes a universal guarantee for the allowed finite-time states. It supplies no frequency of occurrence, or proof of generation from a single growing cold sheet in 555.

## Prior art, scope and judgments

[Mercolli and Pajer](https://arxiv.org/abs/1307.3220v3) treat conservation and short-mode power. [Abolhasani, Mirbabayi and Pajer, §§5.1–5.2, especially (5.9)–(5.10)](https://arxiv.org/pdf/1509.07886v1) give the gravitational divergence identity, density and momentum scaling, and the distinction between stochastic and correlated contributions. [Seljak and McDonald, (2.2)–(2.8)](https://arxiv.org/pdf/1109.1888v1) give the multistream mass pushforward and radial moments. The useful application here is the finite-duration, direction-dependent inequality with a second-moment remainder and an explicit matched pair. Credit the underlying mechanisms to prior work.

- **Empirical viability remains open.** At fixed expansion in each model, the bound requires time-integrable B and finite endpoint E. For a uniform long-wave statement these budgets must stay bounded across the modes or boxes compared. Error auto-power carries q⁴ under that control, while a coherent cross term can enter at q² for fixed reference amplitude. Neither a tracer likelihood nor full Weyl lensing has been evaluated.
- **Predictive superiority is untested.** Both histories share the obstruction. Their f and stress histories may differ. This is a within-history comparison with no held-out score or proof of identical physical spectra.
- **Explanatory superiority is unsupported here.** Give flat ΛCDM the same periodic Newtonian Vlasov–Poisson law, its own prescribed growth satisfying λ≥3/2, the same mass weighting, initial matching, moment bounds and sightline map. Every step repeats. The rolling volume premise derives neither the stress history nor the endpoint distribution. A calibrated bound on those inputs for the growing ensemble, propagated through the survey response, would change the practical decision.

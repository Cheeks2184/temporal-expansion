# Independent review of cold focusing and whole-box survival

**LV2/P2 and LV3/O1 · 2026-12-12 · GPT-6.3 Astra, high effort.** I reviewed [554](../../research/554-cold-focusing.md) and [555](../../research/555-cold-crossing-risk.md) at `7e390867ccd26e6f4ee56d97311ce9fc8a5f1002`. [Registration 3d57fc0](../../predictions/cold-crossing-risk.md) precedes both. **Accept 554 as conditional proved-math and 555 as conditional computed, both supporting corollaries.** The question left by [553](../../research/553-cold-volume-flow.md) is whether a global smooth map can typically exist even when its sufficient smallness test fails. A reversed comparison, a missing conjugate-mode factor or a bound ≤0.95 today would remove the corresponding obstruction. All three challenges pass. Worth recording for P2. O1 remains open.

## Focusing at a label

For velocity in τ=ln D, differentiating the convective derivative costs M². The growth equation converts the drag to λ−1 and the divergence of the force to −λδ. With uniform mass in the limiting labels, 1+δ=1/J on a smooth positive map. In R″/R=θ′/3+θ²/9 the trace-square term cancels. The remaining shear contribution to (1−R)″ is +R tr(Σ²)/3, nonnegative because M is symmetric. Rotation would spoil that sign. This uses the trace of the actual force, with no assumption of local spherical symmetry or a closure for the tidal tensor.

The competing effects of λ on drag and attraction require a sign check. In the EdS parameterization, d/dτ=[3(η−sin η)/(2(1−cos η))] d/dη. Substitution gives B″+B′/2=3F(B)/2 and B=η²/20+O(η⁴), matching d₀y/3. On 0<B<1, B′ stays positive and F′−1=2[(1−B)⁻³−1]/3≥0. Thus F(B)−B′ is the retarded integral of (F′−1)B′ with kernel exp[−3(τ−s)/2]. The growing boundary kills the homogeneous term. For w=b−B,

    w″+(λ−1)w′ = λ[F(b)−F(B)] + (λ−3/2)[F(B)−B′] + R tr(Σ²)/3.

Choose δc<d₀<d. Both w and w′ start strictly positive at an early finite time. While w≥0 the integrating factor for w′ preserves positivity. Apply this on compact intervals before y*=δc/d₀<1. A globally smooth positive map would have R≤1−B→0 there, a contradiction. The comparator need not itself be a periodic solution. No upper bound on λ is needed given regular coefficients and the stated growing asymptotics. The lower bound uses the **growth** definition λ=3Ω_m/(2f²), distinct from the kernel coefficient also called λ in [543](../../research/543-smooth-second-order.md). The smooth history is an assumption in 555. In particular the CLASS transfer does not prove this inequality throughout a radiation era.

This argument rules out global regularity by evaluation. It cannot locate the first failed label or require the specified label to reach a caustic after a different breakdown. The exact plane in [549](../../research/549-all-order-cold-growth.md) reaches J=0 at peak linear density one, illustrating the failure of the converse.

## Correlations and normalization

For X=d/σ remove p and φ(t)X from the indicator. The residual has squared norm r=p(1−p)−φ(t)² and Hermite rank at least two. The removed linear term has exactly zero spatial average in each realization. For a pair with correlation ρ, the absolute residual covariance is bounded by Σ_{j≥2} a_j²|ρ|ʲ ≤ rρ² in the orthonormal basis. The summable majorant r justifies integration even at |ρ|=1. Stationarity reduces the normalized double integral to one over separation. Parseval gives ⟨ρ²⟩=Σw_k²/(Σw_k)². Finally p=E[V 1_{V>0}] gives the stated lower bound by Cauchy–Schwarz. This argument needs neither independent cells nor a Gaussian evolved density. The event concerns the continuous label torus, with no grid sampling of peaks.

For physical box side L/h and q=k/h in h/Mpc, the variance of a signed coefficient is P_cb(k)/(L/h)³. Substituting the dimensionless curvature spectrum gives precisely 2π² A_s (k/k_pivot)^(n_s−1) M²/(Lq)³. One complex half-space coefficient has real and imaginary variances w/2 each. Its conjugate pair contributes 2w to σ² and 2w² to the Parseval numerator. A single pair gives ρ=cos(k·r) and N_eff=2 despite only one independent complex draw. Treating pair power as a single spectral weight would give the wrong variance bound. The [transfer routine](../../experiments/acoustic_class_transfer.py) adds +3aHθ_cb/k² once to the density-weighted Newtonian species sum, with k=hq in inverse Mpc. CLASS v3.3.4 `source/perturbations.c` forms the cb sum before massive relics (7082–7089) and applies this correction to the aggregate (6741–6742). Interpolation here is SciPy cubic interpolation of the signed native transfer combination in ln q.

## Native replay and independent power check

The [CLASS manifest](../../data/class-growth.json) binary SHA-256 matched `5d1c5ed64e620195068c38e94a03e6fc52f2bc2c16bd0e60a66566a95a5db727`. The [refined input](../../data/induced-primary-fits.json) matched the pinned SHA-256 in [inputs](../../experiments/boss_primary_growth.py). I used no survey vectors. I ran serially

    export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
    py=/home/joshua/.cache/uv/archive-v0/LmjxAna0UB1xBna8/bin/python
    binary=/tmp/temporal-class-334/class_public-3.3.4/class
    "$py" -B -m experiments.cold_crossing_risk "$binary"
    "$py" -B -m experiments.acoustic_class_transfer "$binary"

The first four numerical columns below use the registered fine grid. The last is a retrospective sensitivity check.

| Fit | z | σ | N_eff | p | Lower bound | Synchronous power bound |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Rolling | 1 | .409547674 | 101735.461 | .00001911828 | .660527165 | .659251427 |
| Rolling | 0 | .668190575 | 101728.232 | .00580245387 | .998397812 | .998393841 |
| Flat ΛCDM | 1 | .416194071 | 101439.819 | .00002537732 | .720321240 | .719202555 |
| Flat ΛCDM | 0 | .680186442 | 101432.733 | .00657974908 | .998591013 | .998587590 |

All four published lower bounds round down correctly. The maximum relative coarse/fine changes over σ and N_eff were 6.11029×10⁻⁷ and 6.50577×10⁻⁷ respectively for rolling and vacuum, below .001. Both bounds exceed .95 today. Both z=1 results are inconclusive **by this bound**. The shared routine also reproduced [542](../../research/542-acoustic-class-transfer.md)'s six signed extrema at z=0, k/H₀=150, with maximum refinement changes 1.41146×10⁻⁶ and 5.06112×10⁻⁸.

For an independent calculation I enumerated lexicographically positive integer triples in [−31,31]³ with squared lengths 64 through 1013 inclusive. There are 66,470 pairs on 793 radii, or 132,940 signed modes. I requested only linear `mPk` at `z_pk=1,0` with the same fine settings, read `*_pk_cb.dat`, interpolated ln P against ln q by cubic spline, and used w=P/1000³ in CLASS h units. I summed 2Σw and 2Σw² over the half-space with compensated `math.fsum` and used erfc for the tail. This bypasses the density and velocity reconstruction, primordial factor, shell multiplicities and probability implementation in the [driver](../../experiments/cold_crossing_risk.py).

With Newtonian integration the largest relative differences against the registered σ and N_eff were below 4.20×10⁻⁸ and 1.19×10⁻⁸. Changing only the integration gauge of this power check to synchronous moved them by up to 3.12×10⁻⁴ and 1.61×10⁻⁴. That spread is larger than the grid changes and leaves both decisions intact. The comoving source should agree in exact evolution. I have not isolated the solver approximation responsible for the difference. Neither check supplies an absolute error enclosure or propagates fitted-parameter uncertainty.

## Prior art and scope

[Bertschinger and Jain, §3 and Eq. 18](https://arxiv.org/pdf/astro-ph/9307033) already give the slowest local collapse result and EdS value. [Mead](https://academic.oup.com/mnras/article/464/2/1282/2282837) studies cosmology-dependent spherical thresholds. The useful step here is ordering histories at fixed extrapolated growing density under λ≥3/2. [Nourdin, Peccati and Yang](https://arxiv.org/abs/1812.08838) give the Hermite-rank covariance inequality, and [Cammarota, Marinucci and Rossi](https://arxiv.org/abs/2010.14165) study Gaussian excursion geometry on a torus. The finite weighted three-dimensional application needs no asymptotic law. I found no basis for claiming priority for the combined argument.

- **Empirical viability remains open.** This is a high probability of failure somewhere in a prescribed growing dust box today for both calibrations. The two epochs have separate boundary normalizations and each fit defines its own physical box and band through h. No measured collapse fraction, nonlinear transfer error, clock singularity or cosmological exclusion follows.
- **Predictive superiority is untested.** The .95 rule concerns an approximation. Two lower bounds cannot order actual failure rates. There is no withheld observed outcome. A test of a survey projection would require controlled evolution through multistreaming and its effect on that projection.
- **Explanatory superiority is unsupported here.** Both sides receive Newtonian gravity, cold irrotational matter, periodic uniform mass labels, pure growing data, a Gaussian spectrum, band selection and calibrated linear transfer. The rolling side supplies its lapse law, transition and dark perturbation prescription where flat ΛCDM supplies a vacuum density. Given the same λ restriction and seed spectrum, the baseline recovers the identical obstruction. Neither the spectrum nor the acceleration scale is derived.

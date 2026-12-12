# Independent review of the calibrated acoustic phase with dust

**LV2/P2/P4 · 2026-12-12 · GPT-6.3 Astra, high effort.** I examined [note 539](../../research/539-acoustic-dust-feedback.md) and the [certificate](../../experiments/acoustic_dust_feedback.py) at `e92957d75c705664b91e4849cd49a0559412a742` against [registration b628d46](../../predictions/acoustic-dust-feedback.md). **Accept the bound with one required sign correction in the derivation.** The phase system and certificate survive. This is a conditional proved-math result with a computed enclosure, a supporting corollary worth recording. It answers whether the external phase comparator survives one linear Einstein–dust coupling. Both gates remain open.

## Sign challenge and constraints

Line 24 has a false identity. It should read

    (ln(bs))′ − 9ℋx = −ksd.

With N = ln a, g = r/m and ℓ = −5−3x, one has w = (ln J)_N = 1+3x+gℓ/4 and (ln s)_N = −3+3x−gℓ/2. Thus (ln(bs))_N = 9x−w. At β=0 and a=1 the printed left side divided by ℋ is 11.75, while the right side is −3.55. Differentiating −bsD supplies **+**9ℋx bsD from D′. Its combination with −(bs)′D is ksd(dy−p), which cancels the +ksd p in d y′. No change to lines 19–22 or the code is needed.

I used ∇² → −k², θ = ∂ᵢvⁱ and the inverse displacement of [530](../../research/530-expanding-clock-hessian.md). The spatial covariant velocity is ∂ᵢπ = a vᵢ, so u = −π/a. In the clock frame the positive lapse-gradient insertion contributes −β(k/a)² times the lapse perturbation to the density, with no linear shift or shear response. The pressure to density ratio is therefore s². In Newtonian gauge δp/F = s²D+9ℋxu because p′/ρ′ = −3x. For e = δρ/F, conservation gives

    e′ = −k²u + 3Φ′ − 3ℋ(s²+3x)D,
    D′ = −k²u − 9ℋxD + 3(Φ′+ℋΦ) − 3(A+B)u.

The momentum constraint leaves 3B(u_m−u), while the dust equation gets 3A(u−u_m). As an independent closure check put C = AD+BD_m and S = Au+Bu_m. Then

    C′+ℋC = −k²S,
    S′+2ℋS = A(s²D+9ℋxu)+(A+B)Φ.

With Φ = −C/k² the first identity gives the momentum constraint. The second yields Φ″+3ℋΦ′+(2ℋ′+ℋ²)Φ = A δp/F, the spatial Einstein trace. This checks both signs and leaves no free scalar potential at the nonzero k. Dropping the perturbed Einstein equations on a prescribed metric leaves −3(A+B)u in D′. Its phase contribution is −3(A+B)s y/k. In the coupled case this becomes −3Bs y/k−3bsBT/k², exactly the difference +3As y/k and the dust term in the note. Fixing Φ to zero *after* constraint elimination would miss this distinction.

## Independent error test

In the phase equation the potential force is −kbΦ(1,d). Its dark part has Euclidean operator norm AL²/(ks), from the outer product of (1,d) and (d,−1). The dust part costs bBL/k per unit dust infinity norm. The other dust return costs 3bsB/k². Conversely the two forcing rows for dust have norms 3A/(kb) and AL/(bs). The signed dust row sums are 1+3A/k² and B−ℋ. With H≥H(2)>0.502 and B≤0.465 the factor 3 is sufficient in the specified dimensionless variables. The zero dust launch is essential to Y≤3c₁X. Taking suprema of the integral equations bounds every initial phase direction and every intermediate endpoint.

I also checked the decision without an interval grid or the imported potential routine. Combine V+3A **before** taking absolute values. With n = −Ḣ/H², z = 1+3x and x_N = −6x(1−x), expand

    P = (V+3A)s²/ℋ²
      = z(5−n) + 3x_N + g[ℓ(3−n+6x)−3x_N]/4
        − g²ℓ²/16 − 3x(1−g)B/ℋ².

Here A+B = nℋ². For 0≤g≤1, 0≤n≤1.5, 0<x≤0.85 and |ℓ|≤7.55 the upper bound is 17.75+1.125. A lower bound is 3.5−4.5−7.55·8.1/4−7.55²/16−3·0.85·1.5 > −24. The explicit background gives 0.30<F<0.87 by the extrema of √x(1−x), and 1/s²≤209/17+2.25/0.30<4.45². Hence |w|≤3.55, L+3s/k<1.001 and √(F/s)<2.

Using b=a²√(F/s), dη=da/(a²H), 0.5<H≤1 and k=15000 gives the following sufficient bounds. Here α* replaces s|V|+3As in α by s|V+3A|.

    α* ≤ (24·4.45 + 0.87·4.45·1.001²)/k,
    b₁ ≤ 0.93·2·1.001/k,     c₁ ≤ 1.001.

In particular the c₁ integrand in a is √(F/s)(L+3s/k)/(2a²H), and ∫₁² da/a² = 1/2. Thus R* = α*+3b₁c₁ < 0.007752 and R*/(1−R*) < 0.007813. This coarser analytic test independently clears the registered 0.01 threshold.

I loaded both Python modules directly from the examined Git revision with one numerical thread. The two grids returned 0.0020161328883902007 and 0.0009365838954807213. I checked the positive denominators, outward integer square roots, nonnegative cell rounding, dη weight and maximization after summing a at fixed β bin. These are upper enclosures of the map error. Their difference is not a measured discretization error or an estimate of the true phase shift.

## Prior art and judgments

[Ma and Bertschinger, equations 23 and 30 and the numerical discussion](https://arxiv.org/pdf/astro-ph/9506072) already give the Newtonian constraints and conservation laws and discuss algebraic elimination. [Hu, equations 8–11](https://arxiv.org/pdf/astro-ph/9801234) gives the rest-frame closure and integrated sound horizon with a time-dependent effective speed. Here [430](../../research/430-acceleration-radiation-transfer.md) supplies the k-dependent response and [537](../../research/537-acoustic-retimed-phase.md) the retimed oscillator. The useful addition is the finite operator bound with induced dust for that specified response.

- **Empirical viability remains open.** The future interval 1≤a≤2, one k, isolated quadratic term and zero initial dust perturbations supply no absolute growth or lensing test against flat ΛCDM.
- **Predictive superiority is unsupported.** The registered tolerance passes against the β-dependent rotation for every allowed constant β. A matched Einstein material ties this transfer. ΛCDM has no corresponding dark launch and no withheld measurement was scored.
- **Explanatory superiority is unsupported.** Give both descriptions Einstein gravity, the same dust, background, velocity frame, shear, rest-pressure kernel, phase calibration and launch. Conservation and the constraints then give the same map. The supplied coefficient, validity of the isolated operator and initial state still require independent justification.

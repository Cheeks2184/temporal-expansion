# Independent review of the all-order cold growth certificate

**LV2/P2 · 2026-12-12 · GPT-6.3 Astra, high effort.** I reviewed [549](../../research/549-all-order-cold-growth.md) at `11fd73c9d8776634a5bff3d9282b0707642f04b0` against [registration dd25abc](../../predictions/all-order-cold-growth.md) and the [two smooth histories](../../research/543-smooth-second-order.md). **Accept as a conditional proved-math supporting corollary.** A missing ordering factor, a divergent past integral or loss of invertibility below the threshold would defeat the certificate. All three checks pass. A separate challenge below shows that even with both distinct waves present at A=0.1, one omitted harmonic exceeds the allowance. That extension is my derivation and still needs independent review.

## Amplitude recursion and convergence

Writing Θ=fU and dividing its Euler equation by f² gives the coefficient −(f′+cf)/f²=1−λ on U by the growth equation, where the prime denotes d/d ln a. The positive growing rate in 543 makes the time change regular. For the linear propagator G, exp(s−τ)G(τ,s) is nonnegative and fixes (1,1), even for time-dependent λ. Thus every row is a probability vector, giving the complex component bound without a commutation assumption.

Set wₖ=K/|k| and Mᵢ(p)=wₚ max(|δᵢ,p|,|Uᵢ,p|). On the full ordered sum the map (i,p,j,q)↦(j,q,i,p) preserves the output. Averaging the source **vectors** along this involution, including its fixed points, costs at most

    Mᵢ(p) Mⱼ(q) max{(|q|+|p|)/(2K), |k|/(2K)}.

This follows by bounding the two continuity products separately. Replacing their kernels by a common symmetrized α while retaining only Uᵢ,p δⱼ,q would generally fail. The support bound gives n/2. Both raw kernels vanish at zero output, which is removed before weighting. The estimate is uniform in small generated wave numbers. Long input waves still cost K/|p| in S.

For n≥2 the retarded integral of exp(τ−s)exp(ns) is exp(nτ)/(n−1). A free growing contribution at degree n would violate this past scaling. I checked the recursion with exact rational arithmetic through degree 30 against n^(n−1)/n!. Analytically, integration of (1−B)B′=B/t with B/t→1 yields the stated inverse, with radius 1/e by Stirling. Each fixed spatial derivative order r costs at most n(nK)^r after unweighting. Polynomial factors preserve summability strictly inside this radius. The differential equation gives locally uniform convergence of the time derivatives by the same source bound and bounded λ. This establishes a classical solution analytic in seed amplitude. No conclusion at the endpoint follows from this derivative argument.

## Flow and truncation

For transport velocity u, ∇u has rank-one Fourier multipliers −k⊗k/|k|² on U, with div u=−U. The divergence bound therefore needs no dimension factor. Irrotational advection is a gradient, so the zero-mean velocity choice is preserved. Integrating the speed and Lipschitz bounds from the past gives respectively Σ cₙtⁿ/(nK) and Σ cₙtⁿ=B. Finite-start maps hence converge uniformly as the starting time retreats, by the displacement tail times exp B. The lower separation bound exp(−B) survives this limit and applies to every lattice translate. Surjectivity follows by compactness from the finite-start maps. The integrable gradient gives the variational equation from the identity, hence J=exp(−∫U dτ) along trajectories and (1+δ)J=1 by continuity. This settles the classical flow objection without assuming positive density from a small pointwise series bound.

For equal-length distinct cosine modes take K equal to their length and count each of the four Fourier coefficients once. I obtain B(0.2)=0.2591711018 and B/(1−B)−0.2−2(0.2)²=0.0698393522. At t=0.4 the majorant fails. Neither calculation measures an actual mixed-wave error.

For the plane, integrating Poisson gives acceleration proportional to X−q with the attractive sign, since the integrated density excess is q−X. The sine displacement fixes the uniform force constant by symmetry. For 0≤A<1, mass conservation converts the positive nth complex coefficient to the uniform phase average of exp[−in(θ−A sin θ)], giving Jₙ(nA). The real cosine doubles it. The first two alternating terms bound the third-harmonic ratio below by 0.01118671875 and 0.0439875 at A=0.1 and 0.2. As a numerical cross-check, direct averaging on 4096 equally spaced phases gave 0.011186861 and 0.043996567. The series inequality supplies the proof.

## Additional challenge with two nonparallel waves

Could the second wave cancel the planar violation? At A=0.1, consider 3p with |p|=|q|=K and p≠±q. Only three +p inputs contribute at cubic order, giving real amplitude 9A³/8=0.001125 from the plane. Even orders cannot contribute. To bound all cancellations, retain the output in the weighted induction above. For a uniform random step on ±p,±q, let Pₙ(k) denote the probability that n independent steps sum to k. Then Mₙ(k)≤cₙtⁿPₙ(k) by convolution of the two step distributions, allowing paths through zero as an overestimate.

In the p,q basis, the sum and difference of the two step coordinates are independent fair signs. Thus for odd n≥5,

    Pₙ(3p) = binom(n,(n+3)/2)² / 4ⁿ ≤ 441/16384.

The ratio to the next odd term, Pₙ₊₂/Pₙ, is [(n+2)(n+1)/((n+5)(n−1))]², maximal probability occurring at 7 and 9. Unweighting and counting the conjugate cost 6. Since 0.26 exp(−0.26)>0.2 by the cubic Taylor lower bound for the exponential, the entire higher-order correction is bounded by

    6 (441/16384) [0.26 − 0.2 − 0.2² − (3/2)0.2³ − (8/3)0.2⁴]
    = 3087/5120000 < 0.000604.

The omitted 3p amplitude therefore exceeds 0.000521, above 0.0025A=0.00025 uniformly in the nonparallel angle. This argument leaves p+q and the two-wave A=0.2 case open.

## Prior art, relevance and judgments

[Hartmeier and Garny, §2](https://arxiv.org/pdf/2308.06096#page=6) give the growth-time Eulerian kernels and propagator. [Rampf, Villone and Frisch](https://arxiv.org/abs/1504.00032v2) bound Lagrangian time analyticity in ΛCDM. [McQuinn and White, §2](https://arxiv.org/pdf/1502.07389#page=10) establish the single-stream planar solution and [Chiang and Coles, §3](https://arxiv.org/pdf/astro-ph/9905250#page=5) give the Bessel harmonics. Retain 549 for the explicit weighted Eulerian amplitude threshold and truncation test shared by both histories. I found no identical bound in these sources. The planar formula itself is established.

- **Empirical viability remains open** for both histories. The finite-support dust construction lacks calibrated primordial data, other clustering species, physical short-scale control and a comparison with observed growth or lensing.
- **Predictive superiority is unsupported.** Both histories admit the same sufficient criterion and planar obstruction at matched linear amplitude. Equal criteria do not imply equal general nonlinear fields or a result on withheld data.
- **Explanatory superiority is unsupported.** Ordinary GR with the same smooth background, Poisson coupling, periodic dust, irrotational velocity and retarded growing preparation recovers the proof. ΛCDM supplies its vacuum density and the rolling model its normalization and transition. The estimate derives none of those inputs or the growing preparation.

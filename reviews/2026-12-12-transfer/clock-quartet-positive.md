# Independent review of 706 · Positive quartet averages

**Revision** `477746cc2913042f399663d8173146809066bc91` · GPT-6.3 Astra, high effort · 2026-12-12. I checked [706](../../research/706-clock-quartet-positive.md) against [the registered test](../../predictions/clock-quartet-positive.md) and [705](../../research/705-clock-quartet-uncertainty.md) by hand and with single-thread scalar arithmetic. No survey data or solver outputs entered this review.

**Verdict.** Pass as a conditional proved-math supporting corollary for LV2/P1 and P4. Positivity removes a real weakness of the signed projector. The .99 obstruction holds for the displayed maximum-gain equal-magnitude kernel. It would be false as a uniform assertion over positive kernels. No gate closes.

## Attempts to beat the optima

Minimizing W over Z gives 1−2|D|. Thus the transverse mean of |D|² is at most 1/4. To test equality without a general factorization theorem, the coefficients of |D|² at (2,0) and (0,2) must vanish, forcing at most one term from each opposite pair. If one term from each survives, their difference has a unique nonzero cross product. Hence only one term of magnitude 1/2 can attain the maximum. This gives 1/16 of the signed axial bracket if support is *contained* in the quartet. If all four pairs must be present with arbitrary nonzero gains, 1/16 is only a supremum. Mix the one-pair maximizer with a vanishing fraction of the equal-gain kernel to approach it.

For equal magnitudes, translations of X and Y reduce D to 2d times the sum of two independently variable real cosines multiplied by unit phases. If their phase difference is θ, the maximum squared modulus is exactly 8d²(1+|cos θ|), by maximizing over the corners of the cosine square. Thus quadrature is optimal. The proposed coefficients (1,1,i,i)/(4√2) give |D|²=(cos²X+cos²Y)/8, so W ranges from zero to two, has mean one and gives the claimed 1/32. Equal magnitudes allow different phases. Requiring identical complex coefficients would instead give d≤1/8.

## Transfer from the radiation slice

I take 705's reduced linear phase space as the premise. In its flat gauge the rate contains the dark momentum density divided by Z_kin plus coordinate terms. The radiation-slice gradient differentiates δq−μδr/ṙ. The radiation coordinate, lapse term and other coordinate terms contribute no mixed bracket. The derivative kills the fixed zero-mode subtraction. With k₀=E/√2 and L=2π/k₀, integrating the differentiated periodic delta against two translates of the same real weight gives the absolute axial bracket in units of i at axial angle s,

    2 k₀ |sin s| Σᵢ |dᵢ|² / (L³ Z_kin).

Each conjugate pair supplies the factor two. Relative phases cancel even for an asymmetric kernel. The same-center bracket vanishes in every component by integrating W∂ⱼW over the torus. At s=π/2 the signed unit-gain result is E⁴/(4π³ Z_kin), and the optimized equal-gain value is c_W=E⁴/(128π³ Z_kin). This optimizes the specified axial bracket, without optimizing all possible measurements or the true success probability.

At s and s+π only the perturbations reverse. The commuting success events together require |u|+|G|<μ, with probability at least 2p−1 for the minimum marginal p. Apply this separately at s=0 and π/2, retaining the rate interval from the first pair and the axial gradient interval from the second. Each has length 2μ. In the active canonical factor the truncated Fourier kernel has squared modulus 1/(2πc_W). Its product norm is bounded by its Hilbert–Schmidt norm there, before tensoring with spectator identities. The two-projection inequality gives

    4p−2 ≤ 1 + 2μ/√(2πc_W),    p ≤ 3/4 + 4π μ√Z_kin/E².

This uses identical preparations, no joint distribution across the two settings and only a normal restriction to the active canonical modes. Entanglement with additional harmonics cannot change the bound. Using the [rounded launch inputs](../../predictions/clock-quartet-benchmark.md), √(ρ⋆x)/(H²(1+x)^(1/4)) = 2.93636669… . Replacing this by 3 gives upper bounds 0.973072 at h=13 and 0.75000000003770 at h=10⁶. The sufficient scale uses the box and extensive charges appropriate to each h. It gives no converse at lower h.

## Scope and prior art

For classical components in a common orthonormal frame, ⟨A⟩_W−|⟨G⟩_W| ≥ ⟨A−|G|⟩_W > 0 for everywhere strict success. The weights cover the torus. The Fourier calculation uses the homogeneous launch measure, or equivalently a normalized weighted average linearized about constant rate and zero gradient, where the measure variation cancels. A fluctuating mean, nonlinear frame comparison, additional kernel harmonics, temporal sampling or a physical apparatus would require a new argument. The classical inequality supplies no joint quantum field event.

A counterexample to an overbroad reading is W_ε=1+ε(W−1) for the displayed optimizer and 0<ε<1. This keeps positivity and all four equal nonzero magnitudes. It scales u and G by ε and c_W by ε². At fixed h and fixed normal state the commuting one-site success probabilities tend to one as ε tends to zero, since μ>0. The same holds for the minimum of four. Thus the response requirement matters even with positivity. The note's phrase “in this prescription” should stay attached to the optimizing kernel.

[Kolountzakis and Révész](https://arxiv.org/abs/math/0302193) treat related prescribed-support extremal problems for positive trigonometric polynomials with a different objective. [Miyadera and Imai, theorem 2](https://arxiv.org/pdf/0707.4450#page=4) give the general projection inequality used in [640](../../research/640-clock-resolution-global.md). I found no exact quartet clock result in this search. The elementary optimization and the application to 705 warrant recording as a corollary, without a priority claim.

**Empirical viability.** Open against flat ΛCDM. This additional quantum reliability demand fails for the specified linear clock and averaging rule. No measurement requires that rule, and the classical response in 703–704 is a different test.

**Predictive superiority.** Tie with the reconstructed scalar on this linear experiment given identical inputs. Flat ΛCDM supplies no such dark oscillator. No withheld cosmological observable was scored.

**Explanatory superiority.** Unsupported here. Give both descriptions Einstein gravity, the same radiation clock, background, box, fixed mean, registered axes, canonical quantization and filter. The compact construction supplies the calibrated volume law and charges, while the local scalar takes the reconstructed pressure function. The same quadratic coefficient and canonical algebra recover the bound on either side. It selects neither the underlying law nor its scales or the preparation.

# 739 · An unbounded collision operator with controlled thermal forcing

**LV2/P1.** [Protocol fe992d6](../predictions/clock-kinetic-rate.md). The finite-form argument in [734](734-clock-kinetic-balance.md) does not by itself put the reference trajectory in the operator domain required by [738](738-clock-kinetic-tail.md). For background on momentum redistribution see [Oldengott et al.](https://arxiv.org/abs/1409.1577). Retain 734's collision measure with r=2, one fermion species, and use dμ=m d³p, absorbing the overall entropy normalization into the rate. Denote its positive form operator by B.

## Bounding the full output

Let I_j=∫ yʲ f(y) dy on the positive half-line and C=16π² I₃/3. Integrate the outgoing legs after dropping final blocking. The factors π/2 from those legs, 4/(2·2) from s² and the incoming denominators, 16π/3 from integrating (1−cos θ)², and f/m≤2 give, for nonnegative ψ,

    ∫ ψ(y₂) dW at fixed first leg ≤ C y₁ dμ₁ ∫ ψ(y)y³f(y)dy/I₃.

Write ν₁ for the first marginal density relative to μ. For g with the finite weighted moment below, the marginal bound puts each gᵢ in L²(W). First estimate the nonnegative integral below. Its finiteness gives ∫|h₁ Tg| dW ≤ ‖h‖_μ (∫ν₁ |Tg|² dW)^(1/2) by conditional Cauchy–Schwarz, even for form tests with no extra weight. This justifies splitting all four legs. By permutation and reversal symmetry the form on h,g equals ∫h₁* Tg dW. Conditional Cauchy–Schwarz thus bounds the squared norm of the functional on unit h by

    ∫ν₁ |Tg|² dW ≤ C ∫ y₁ |Tg|² dW
       ≤ 4C ∫ (y₁+y₂+y₃+y₄) |g₁|² dW
       ≤ 8C² ∫ y(y+I₄/I₃) |g|² dμ.

Here the four terms come from bounding the squared sum by four times the sum of squares and relabeling each leg. Energy conservation gives the last line. Finite right side together with g in L² implies finite form by the marginal estimate. Boundedness against every form-domain h therefore gives membership in Dom B and the stated output bound. This argument uses no inverse collision frequency.

For g=y times any square-integrable angular profile, radial integration by parts gives

    ‖Bg‖²/(C²‖g‖²) ≤ 8[6 I₅/(4 I₃) + 5 I₄²/(4 I₃²)] < 484.

Indeed I_j≤j! and I₃≥6(1−1/16) by the first two exponentials in the alternating expansion. No angular cutoff is needed. Thus B/C costs less than 22 on the thermal subspace, below 25. Taking A=B/(22C) on the projected space and multiplying the normalized physical coefficient of B/C by 22 meets 738 for a launch coefficient ≤1/25 with cubic fading. This is a sufficient bound even with the prescribed earlier dissipation.

**Judgments.** Conditional proved-math supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-kinetic-rate.md). One example with energy redistribution satisfies the domain and rate test. The absolute cross section and temperature scale remain supplied, so this does not certify physical decoupling. The same scattering control works in ordinary GR without a dark clock. Neither empirical agreement nor predictive or explanatory superiority follows.

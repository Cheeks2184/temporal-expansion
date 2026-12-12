# 602 · A small spatial mode obstructs a regular timelike past

**LV2/P1 and P3.** [Registration 535db55](../predictions/clock-offset-past.md). The [one-slice test](596-clock-offset-timelike.md) and [peak calculation](601-clock-offset-peaks.md) cannot establish a past preparation. Use the [local square-root action](576-clock-local-tracker.md) with no direct matter source. Compare [the effective metric](https://arxiv.org/abs/0708.0561) and [loss of timelike scalar gradient](https://arxiv.org/abs/2104.03771). Here the obstruction concerns integrated nonlinear data even on prescribed radiation geometry.

## Exact necessary condition

Use a compact unit-period coordinate torus with zero shift, metric −N² da²+γ_ij dx^i dx^j for 0<a≤a_i. Require N≤2a/Hᵣ, √detγ=L³a³ j with 1/2≤j≤2 and γ≤C_g L² a² I for some fixed finite C_g. L is the comoving side length in natural units. This includes the flat radiation test geometry (j=1, N=a/Hᵣ). Transport coordinates normally from launch. No Einstein equation is used. Let v=N⁻¹∂_aY>0, |DY|<v and 0<Q=1−v²+|DY|²≤1, with spatial norm in γ. Take smooth solutions on positive slices with field label t in the open positive chart.

Normalize total momentum by L³. Spatial flux integrates out of the Euler equation, giving

    P=∫ a³ j V v/√Q dx,      P_a=∫ N a³ j (−V_Y)√Q dx.

Assume P→0 toward the past. For example this holds with bounded integrated normal energy tending to zero, since V(1+|DY|²)/√Q dominates Vv/√Q by Q>0. With launch t≤2d, monotonicity gives the same upper bound throughout. For d=2×10⁻⁸, the [589 force](589-clock-local-offset.md) has −V_Y=6√h H_b(t)V≤13ρ⋆√r Hᵣd, V≥.99999ρ⋆. Hence

    P_a≤52ρ⋆√r d a⁴,     P≤10.4ρ⋆√r d a⁵,
    ∫v dx ≤ 2P/(.99999ρ⋆a³),     ∫|∇_xY| dx ≤ √C_g L a ∫v dx.

Thus every nonzero coordinate Fourier coefficient tends to zero by integration by parts. In fact the bounded monotone limit is spatially constant almost everywhere. Integrating the mean absolute time derivative gives, for n≠0,

    √ρ⋆ |Y_n(a_i)| ≤ 11 B d a_i⁴,      B=√(ρ⋆r)/Hᵣ.

The constant absorbs 10.4/.99999. No random assumption, lower bound on Q, or perturbative expansion enters this necessary condition. The coefficient is in the specified normally transported coordinates.

## Launch probability

Use exactly Y_i=Y_b(t_i)+δq_i/√V(t_i) with homogeneous t_i of 596 in the denominator. This defines nonlinear boundary values by a linear mapping. No velocity or metric completion can remove the necessary condition while retaining these values and the hypotheses. At a_i=10⁻¹⁰ the right side is below 3.508×10⁻¹⁸ eV. For the [594 Gaussian band](594-clock-offset-noise.md), choose n=(8,0,0), inside the shell. At 6 MeV and c=3 the circular complex coefficient has rms

    σ_n = [H_I/(2π)]/√(4π×8³) = 2.90835×10⁻¹⁶ eV.

Since V(t_i)≤ρ⋆ the probability of the required coefficient is bounded by 1−exp[−(11Bd a_i⁴/σ_n)²]<.000146. To remove the t≤2d qualification, the launch must fluctuate by at least 6Bd⁵ in δq to reach 2d, from Y_t≥.998√r t⁴/Hᵣ and t_i⁵≤d⁵[1+3.02(a_i/d)⁴]. Cauchy–Schwarz on all 132940 signed coefficients bounds the expected squared supremum by that count times the point variance. Markov therefore adds at most 132940[1.178 H_I/(2π×6Bd⁵)]²<.000011. Launch outside the lower chart already fails the stated continuation. The total success upper bound is **.000157**, below .01.

## Finite boundary

At A>0 instead assume specified P(A). The same integral gives

    √ρ⋆ |Y_n(a_i)| ≤ √ρ⋆ |Y_n(A)| + 11Bd(a_i⁴−A⁴)
        + 4P(A)(1/A−1/a_i)/(.99999√ρ⋆ Hᵣ).

Both endpoint terms are new data. The earlier coefficient itself is bounded by √C_g L A times the mean speed bound divided by 2π|n| in Y units. These are sufficient allowances in a necessary inequality. They do not construct an extension.

**Judgments.** Conditional mathematical draft pending review. The assumed incoming noise is incompatible with a high probability of this regular timelike past. This does not exclude the finite-start local theory. Its effective domain does not reach the formal past boundary, the scalar can traverse a null gradient, and the thermal sector could change its preparation. No observational likelihood follows. The same GR scalar inherits the obstruction. Vacuum energy needs no clock data. Neither a predictive nor an explanatory advantage is established.

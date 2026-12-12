# 658 · The unstable displacement need not follow the heavy mass to short wavelengths

**LV2/P2.** [Registration 1552c09](../predictions/clock-solid-fixed-mode.md). Use the explicit single canonical clock and tuned solid of [656](656-clock-driven-solid.md) on a prescribed expanding metric. Compare [657](657-clock-solid-relaxation.md) and the [coupled-fluid adiabatic mechanism](https://arxiv.org/abs/0709.1128). Fix a compact interval with H,W positive and g>4/9, smooth background, and fix any nonzero comoving harmonic k. Let v>0 and ε approach zero independently. All estimates below use fixed units and may depend on k and the interval.

## Retaining the fast oscillator

Use ξ,Q,M,b,C from 657. Put J=a⁵M, R=a³kb, L=a³εMk², P=a³, Z=P(C+k²/a²). Then

    (J ξ̇)̇ + Lξ + RQ=0,       (P Q̇)̇ + ZQ + Rξ=0.

Writing A₀=n²A=(ε−4(1−ε)/3)M+3gW−v² gives b=3HA₀/v, C=9H²A₀/v²−3Ḣ. Hence A₀ tends uniformly to Wd with d=3g−4/3>0. The coefficients J,P,vR,v²Z and their first derivatives are bounded and J,P,v²Z bounded away from zero for sufficiently small v,ε.

Take convergent initial displacement and velocity and uniformly bounded |Q|/v and |Q̇|. No particular scalar phase is needed. Add a constant multiple of ξ² to the quadratic energy,

    2E=J ξ̇²+P Q̇²+Z(Q+Rξ/Z)²+(L−R²/Z+c)ξ².

Choose c to make the last coefficient ≥1 in fixed units. This expression is uniformly equivalent to ξ̇²+Q̇²+Q²/v²+ξ² by bounded triangular change of variables. Differentiating the expanded form cancels all terms containing accelerations against the equations, leaving

    2Ė=−J̇ ξ̇²−Ṗ Q̇²+Ż Q²+2Ṙ Qξ+L̇ ξ²+2c ξξ̇.

Thus |Ė|≤constant × E uniformly. On this interval Q=O(v) and Q̇=O(1). The latter need not tend to zero.

Substitute the oscillator equation into the displacement equation:

    (J ξ̇)̇ + (L−R²/Z)ξ = (R/Z)(P Q̇)̇.

On integration to any intermediate time the right side contributes O(v) by parts, since R/Z and its derivative are O(v). No pointwise quasistatic assumption was made. Now J→a⁵W and L−R²/Z→−a³k²Wd, with errors O(v²+ε). Comparison in the first-order integral system for ξ,J ξ̇ by Gronwall gives uniform convergence of displacement and velocity, at cost O(v+ε) plus the initial discrepancies. The limit obeys

    ξ̈ + (2−9g)H ξ̇ − d(k/a)²ξ=0,

since Ẇ/W=−3H(1−3g). The negative stiffness is exactly the maximally rigid cold-solid limit of [256](256-elastic-clock-cone.md).

## Fixed-scale consequence

Start at t₀ with ξ=1, ξ̇=0 and for example Q=Q̇=0. In the limit the velocity immediately becomes positive and stays positive by the equation. Since (2−9g)H<0, set ω=min √d |k|/a over the interval. Then ξ̈≥ω²ξ and ξ(t)≥cosh[ω(t−t₀)] by the positive retarded kernel. Any strictly smaller final gain holds for sufficiently small v,ε in the original matter system. The fractional site-density perturbation is kξ, so the same ratio applies to compression. Initial amplitudes can be scaled down to keep the entire linear trajectory small. A gain above ten is guaranteed in the limit whenever ωΔt>arcosh(10). This is a sufficient scale criterion, not a measured variance.

**Judgments.** Conditional proved-math supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-solid-gravity.md). Taking k fixed first removes a short-wavelength loophole for this classical realization. The result is compatible with ordinary hyperbolicity for each member of the sequence. It gives no uniform error over unbounded k or estimate of the v required at a survey scale. A low-energy theory with the oscillator already above its cutoff needs independent matching of the induced stiffness and initial state. Backreaction on the metric and a physical preparation remain open. Neither the compact dynamics nor the pure causal scalar is tested by this example. Empirical viability, predictive gain and explanatory superiority remain unresolved.

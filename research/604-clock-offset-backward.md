# 604 · Earlier momentum from an exact launch speed

**LV2/P1 and P3.** [Registration a363cb7](../predictions/clock-offset-backward.md). Keep the [finite interval and random field](603-clock-offset-finite-past.md). Remove the incoming momentum restriction. Instead require |j−1|, |N Hᵣ/a−1|≤.0005 throughout and keep the earlier spatial metric ceiling. Set the normal Y velocity at launch exactly equal to its background value everywhere. These are substantive assumptions on geometry and on the completion of the [596 data](596-clock-offset-timelike.md). We allow any smooth evolution satisfying them, including any dependence of geometry on the realization. The key equation is the integrated square-root Euler equation derived in [602](602-clock-offset-past.md).

## Backward estimate

Write b=a_i=10⁻¹⁰, A=.3b, d=2×10⁻⁸, C=ρ⋆√r and B=√(ρ⋆r)/Hᵣ. Pay the [603 tail](603-clock-offset-finite-past.md) of .000011 for exceeding t=2d. Then throughout any admissible continuation V/ρ⋆>.99999999. Also impose ‖δq_i‖₁≤.0002 B d⁵. The point rms is below .000054 B d⁵. Jensen's inequality on the unit torus and the sixth Gaussian moment give a failure probability at most 15(.000054/.0002)⁶<.005812. Neither probability uses independence between these events.

In 596's homogeneous momentum integral the factor H_b(t)t²/Hᵣ≤1.000051 since t≤1.000001d along that background before launch. Thus v_i≤1.2001√r d b². For the prescribed field data Q_i≥1−v_i². Consequently

    0<P(a)≤P(b)≤1.2002×1.0005 C d b⁵.

This uses monotonicity of total momentum and holds even with nonzero initial spatial gradients. Hence ‖v(a)‖₁≤1.203√r d b⁵/a³<10⁻²⁵. Integrating N v backward gives √ρ⋆ ‖Y_i−Y(a)‖₁≤3 B d b⁴. As the homogeneous launch label is at least d,

    √ρ⋆ ‖(Y_b(d)−Y(a))₊‖₁ ≤ .000201 B d⁵,

using 3(b/d)⁴<2×10⁻⁹ and the initial linear conversion. Here Y_b(t) denotes the homogeneous field coordinate at label t. For t<d, [589](589-clock-local-offset.md) gives √ρ⋆[Y_b(d)−Y_b(t)]≥.998 B d⁵(1−t/d)/5. Thus the mean deficit of t/d below unity is <.00101. Timelikeness gives 1−√Q≤v, also when v≥1. Since t/d≤2, the mean of (t/d)√Q is at least .9989.

Insert this lower bound into P_a using −V_Y=6 C Hᵣ t g^(3/2) W(t), W(t)=H_b(t)t²/Hᵣ≥1. Integrate from A to b. The remaining early momentum satisfies

    P(A)/(C d A⁵)
    ≤ [1.2002×1.0005−1.2×.9995²×.9989×.99999×(1−.3⁵)]/.3⁵
    < 2.57.

## Probability and interpretation

Use 2.6 in place of 2 in 603. Its momentum upper envelope 10.4 remains valid. The first spatial allowance increases by 30%, leaving T/σ≤1.3×.412190+.001527. The same variance bound gives lower-tail probability <.000082. The union bound including both earlier exceptions is below **.00591**. It bounds the success probability for the specified past extension. The high probability of a timelike launch in [601](601-clock-offset-peaks.md) is consistent with this small probability of retaining that property into the past.

**Judgments.** Conditional mathematical draft pending review. The momentum conclusion follows from the supplied final speed and the near-radiation geometry. Fractional errors on the order of (A/b)⁵ in the integrated source or final momentum can change it. We have not shown that thermal evolution, Einstein constraints or an arbitrary nonlinear completion meet the hypotheses. The local scalar could survive a loss of clock orientation. A GR scalar given the same action and boundary law inherits this obstruction. No empirical exclusion, independent prediction or explanatory saving follows.

# 579 · Which past condition selects the matched local orbit?

**LV2/P1.** [Registration c48364b](../predictions/clock-local-origin.md). Use the classical [local replacement](576-clock-local-tracker.md) and [field coordinate](577-clock-local-global.md). The potential is non-Lipschitz in its *force* at the lower endpoint. For background on sublinear initial-value problems see [On uniqueness and continuability of the Emden–Fowler equation](https://doi.org/10.1017/S1446788700020127). We use a direct comparison because the Friedmann rate depends on the solution.

## Singular endpoint

Take b=2 for R>0 and b=3/2 for R=0, x=aᵇ, l=3/b, p=1+l and γ=(3−b)/(3+b)=1−2/p. Then xH_b(ln a)→H_* positive. From dY/dψ=√h/H_b,

    Y_b ∼ √r xᵖ / [(3+b) H_*],     V(Y)→ρ⋆,     −V_Y ∼ c Y^γ,   c>0.

The last relation follows from −V_Y/V=6√h H_b. Its logarithmic slope tends to γ by direct differentiation. Write P=a³ρv, U=P/xˡ, ρ=√(V²+U²), L=b x H. For any increasing solution on the regular range,

    Y_x=U/(ρL),       P_x=xˡ (−V_Y)V/(ρL).

Here L²=b² x²(m/a³+R/a⁴+ρ)/(3M²). Bounded scalar density implies P(0)=0 and L→bH_*. Suppose also Y→0 and Y>0 at every positive x. Integrating the second equation gives U=O(xY^γ) by monotonicity. In particular U→0 and ρ→ρ⋆. Thus, along the solution,

    Y_x=(A+o(1))x^(−l)P,      P_x=(B+o(1))xˡY^γ,

where A=1/(ρ⋆ b H_*), B=c/(b H_*). Integrating the first bound gives Y≤C x²Y^γ, hence Y=O(xᵖ).

## No arbitrarily slow onset

Choose any positive A₋<A, B₋<B. On a sufficiently short interval the two derivatives exceed or equal the expressions with these smaller constants. For δ>0 on that interval put

    Y₋=k(x−δ)ᵖ,      P₋=xˡ (Y₋)_x/A₋,       x≥δ.

Then (P₋)_x≤kp(p−1+l)xˡ(x−δ)^(p−2)/A₋. Take k>0 so k^(1−γ)≤A₋B₋/[p(p−1+l)]. The pair is a subsolution of the cooperative power system. Both actual variables are strictly positive at δ. Integrating the monotone right sides up to any proposed first contact preserves the strict initial gaps. Sending δ to zero proves Y≥kxᵖ. No uniqueness assumption at Y=0 enters.

Let m₀,M₀ denote liminf and limsup of Y/xᵖ. In the two nested integrals bound Y(s) between (m₀−η)sᵖ and (M₀+η)sᵖ on sufficiently short intervals. Since pγ=p−2, sending η to zero gives

    m₀ ≥ D m₀^γ,     M₀ ≤ D M₀^γ,     D=AB/[p(p−1+l)].

They coincide at K=D^(1/(1−γ)). Also P/x^(p−1+l)→J=pK/A. In particular these constants equal the matched solution's constants.

## Exact uniqueness on the open branch

Normalize Y=K xᵖ y and P=J x^(p−1+l) w. The integrated equations with zero endpoint values become averages of two functions with probability weights p s^(p−1)/xᵖ and (p−1+l)s^(p−2+l)/x^(p−1+l) on 0<s<x. The respective integrands are

    w/(AρL),        (−V_Y)V/(B K^γ s^(p−2) ρL),

evaluated at Y=K sᵖ y, U=J s^(p−1)w. They converge in C¹ in (y,w) near (1,1) to w and y^γ. Indeed the scaled force derivative follows from its logarithmic slope, the derivatives of ρ vanish in these variables and those of L carry an additional s². For two solutions on a sufficiently short common interval the sup differences therefore satisfy

    Δy ≤ η Δy+(1+η)Δw,       Δw ≤ (γ+η)Δy+η Δw.

Here η can be arbitrarily small after shrinking the neighborhood and interval. Since γ<1, both differences vanish. Ordinary uniqueness continues the matched solution for every regular positive scale.

## Counterexample without the endpoint condition

For any fixed Y₀>0 solve the integrated equations with Y(0)=Y₀ and U(0)=0. The maps are Y₀ plus the integral of U/(ρL), and x^(−l) times the integral of sˡ(−V_Y)V/(ρL). On a small closed sup ball about (Y₀,0) both integrands are uniformly Lipschitz in Y,U, and both integral operators have norm at most x on [0,x]. They form a contraction for small x. The solution has U>0 for x>0 and bounded density tending to V(Y₀)<ρ⋆. Thus bounded energy alone leaves a continuum of histories.

**Judgments.** Conditional proved-math supporting corollary. The [independent endpoint check](../reviews/2026-12-12-transfer/clock-local-origin.md) confirms uniqueness and the alternative family. On the regular increasing branch the formal endpoint plus bounded energy selects the calibrated orbit. Requiring that endpoint is an additional boundary condition. A trajectory held at the endpoint for a finite interval is outside the open field chart. Neither finite-scale preparation nor the early validity of the classical action has been established. No observational score or independent explanation of the chosen dark and spectator scales follows.

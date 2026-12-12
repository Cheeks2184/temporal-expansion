# 720 · Exact square-root dynamics at nonzero rolling speed

**LV2/P1 and P2.** [Protocol 78330bf](../predictions/clock-quartet-finite-roll.md). Use the exact restricted material with [699](699-clock-quartet-launch.md)'s conventions. Keep [717](717-clock-quartet-graph.md)'s prescribed metric Hᵢ⁻²t² times Minkowski, graph t=T(s,X⃗), torus, derivative notation, statistical rule and s interval. No Einstein evolution is asserted. The distinction from the limiting graph is that the density is now computed at finite rolling speed and the initial weight is the exact label volume. For the covariant reduction see [Barvinsky, Kolganov and Vikman](https://arxiv.org/abs/2011.06521) and [175](175-compact-scalar-lift.md).

## The exact two integrals

Set xᵢ=.178·10⁻⁶⁰, X=xᵢs⁶, and label the levels by the solution ψ_s=√xᵢ s⁴/(Hᵢ√(1+X)) for the homogeneous clock in the supplied metric. Keep p=T_s, Y=T/s, D=Y⁵−1, v=∇T and N=ln s. The proper velocity squared and sound speed squared are

    U²=X(1−|v|²)/[(1+X)Y²p²],     c²=1−U².

Dividing the winding measure by its reference density gives B=Y⁴p c√(1+X), ⟨B⟩=1. Thus the positive solution is

    p=Y⁻⁴√[(B²+X Y⁶(1−|v|²))/(1+X)].

Write b=B−1 and P=Y⁶(1−|v|²)/B. Since B/c²=B+X P, the shift-charge law fixes the tension V=ρ⋆/(1+X⟨P⟩). Smooth positive B with unit average admits the spatial label lift leaf by leaf, for example by successive conditional cumulative integrals of this periodic density. The first marginal, second conditional and third conditional have product B and each coordinate winds once. Dependence on s is smooth.

## Exact equation and compatibility

At supplied V(ψ) the scalar equation with its derivative taken at fixed level is

    ∂_t(t²ψ_t/c)−div(t²∇ψ/c)=−t⁴(ln V)_ψ/(Hᵢ² c).

Expanding the derivative of V on the left of the undivided Euler equation combines c and U²/c into 1/c on the right. Under graph inversion the time flux minus the original spatial flux dotted with v is √xᵢ s⁶P/Hᵢ. The spatial flux in the new conservation law is √xᵢ s⁶Y⁶pv/(HᵢB). Therefore, putting λ=−(ln V)_N/X,

    P_N+6P+s div(Y⁶pv/B)=λ(B+XP).

Averaging this equation gives exactly λ=(6⟨P⟩+⟨P⟩_N)/(1+X⟨P⟩), as required by the charge. In the uniform solution p=Y=B=P=1 and λ=6/(1+X). This form prevents dividing a numerical difference of nearly equal tensions by X.

Use D_N=5(Y⁴p−1−D), v_N=s∇p and

    b_N=B[6p/Y−2v·v_N/(1−|v|²)+s div(Y⁶pv/B)/P]−λ(R+XB),
    R=B²/P.

Use s∇Y=v in expanding the derivatives. Choose λ to annul ⟨b_N⟩ by dividing the average first term by ⟨R+XB⟩. Thus the tension obtained from charge satisfies the local equation without another adjustable function. Compatibility holds since (v−∇T)_N=p_Y(v−∇T) with p_Y the partial derivative at fixed B,v,X. At X=0 these are precisely the equations of 717 except that the mean projection must include 1.2⟨D⟩ if the latter is nonzero.

## A uniform error budget in the evolution equations

Retain 717's norm bootstrap d₀,M≤.038. Write M_λ for the radius derivative. The change in the right sides from setting X to zero at the **same** fields, with the full average projection in both, costs less than

    10⁹ X (1+s M_λ)

in the sum of the D,b and three times the vector norms. The D equation alone costs less than 10⁹ X independently of derivatives. Here are loose constants to verify this estimate. Continue X alone to |X|≤.01, using Σv_j² in place of the real square. Y and its inverse through powers ±6 have norm below 1.1 by binomial expansion. The B and inverse B norms are below 1.05. P and its inverse are below 1.2. The root in p can be taken as B times √(1+XP/B)/√(1+X), with both factors and inverses below 1.03. Thus p has norm below 2. The partial derivatives of p and of Y⁶p/B in each of Y,B,v_j are below 50 by the product rule (the latter function is Y² times the two root factors). The last function itself has norm below 3. The average denominator has inverse magnitude below 2 by 717's R estimate. Hence s∇p costs at most 200(1+s M_λ), the divergence term before division by P at most 1000(1+s M_λ), and the projected system below 10⁶(1+s M_λ). For D alone the bound is 100. Cauchy's coefficient bound summed over positive powers gives the displayed estimates for real X≤1.78×10⁻³⁷.

Initially D=−d and b=−u as in 717, now using the exact B. Since ⟨b⟩=0 and ⟨D⟩ starts at zero, its damping equation gives |⟨D⟩|≤10⁹ max X/5. The additional projection term at zero X therefore costs below 10⁻²⁶. These are vector field bounds at a common argument, without a trajectory-distance claim. All new derivative costs fit inside the .20s reserve in the radius derivative. The two scalar inequalities of 717 hold with additive errors below 10⁻²⁵. In particular while d₀≤.038 we have M≤.033 by comparison, so d₀ stays strictly below .038 too. The translation-difference construction works with the expanded equations and the same scalar projection. Spatially algebraic occurrences of v stay unchanged in the approximants. Analytic compactness and compatibility recover the equations as in 717.

## Bounds and limitations

On the same event of probability above .999996, 0<U²<3X and p>0 throughout. The graph covers the same guaranteed slab with |s⁵/t⁵−1|<.040. Integrating ψ_s from zero to the two labels shows that the fractional clock excursion difference relative to ψ(t)−ψ(0) is at most √(1+xᵢt⁶) times that ratio, still below .040 using .038/.962. Also ‖P−1‖<.2 by the bounds above, so relative to the reference decrement

    |V−V_b|/(ρ⋆−V_b)=|⟨P⟩−1|/(1+X⟨P⟩)<.2,    V_b=ρ⋆/(1+X).

This clears the .5 target on each leaf. It says little about a generic history outside the shell preparation.

**Judgments.** Conditional proved-math supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-quartet-finite-roll.md). The two charges and graph prescription determine the level source, closing the finite rolling issue in this test material problem only. The radiation metric, initial graph distribution, reference scale and charge are supplied. A GR scalar given the resulting V and data has the same evolution. No empirical, predictive or explanatory advantage follows. The next issue is a coupled metric with propagated constraints, where changes of the determinant and of the radiation clock enter the winding and flux.

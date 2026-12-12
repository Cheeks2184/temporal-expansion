# 607 · Analytic evolution in reference radiation time

**LV2/P2.** Continue the [606 data](606-clock-boost-constraints.md) under the [same registration](../predictions/clock-boost-constraints.md). The aim is a finite interval with quantitative margins. We use an analytic spatial norm, without assuming a well-posed Sobolev ADM formulation. See [Gourgoulhon](https://arxiv.org/abs/gr-qc/0703035) for the Einstein split and [566](566-clock-growing-lift.md) for the separate small-data argument.

## Metric and ordinary species

Use n=ln x, a=bx, x in [.3,1], dτ=dn/H_* and zero shift. Write γ=(La)² m_s, K^i_j=−H_*(I+B)^i_j, h=H_* a²/Hᵣ, η=−d ln H_*/dn, β=tr B, D=b∂/(L Hᵣ). Here m_s is the spatial matrix, distinct from the constant dust coefficient m. Let ∇ and Ric denote its connection and mixed Ricci tensor with D in place of coordinate partials. The physical derivative in H_* units is xD/h. Primes denote d/dn. Introduce C=Dm_s independently with C′=2D(m_s B). Use C wherever differentiating the metric in the connection, and D C in curvature. Then

    m_s′=2m_s B,
    B′=(η−3)B−β(I+B)−(x/h)² Ric
        + [ΔS+(ΔE−tr ΔS) I/2]/(M²H_*²).

E,S are physical total normal energy and mixed spatial stress. Δ subtracts the *reference* stress of homogeneous dust, radiation and constant plateau density. The equation follows by evolving the mixed expansion tensor Θ=−K via ∂τΘ=−R_spatial−tr(Θ)Θ+[S+(E−tr S)I/2]/M². The homogeneous subtraction cancels all unit-matrix background terms. If using only symmetric spatial variables one may instead evolve the lower tensor B_l=m_s B with the extra 2m_s B² and lower the displayed right side. Its symmetry is preserved on compatible data.

Dust remains normal since the lapse is homogeneous. For δ=ρ_m a³/m−1, δ′=−β(1+δ). Use radiation normal e and covariant J as in 606, now with the spatial covector divided by La and all inner products taken with m_s. Let P denote mixed radiation stress in R/a⁴ units, using the 606 inversion. Then

    e′=−βe−tr(BP)−(x/h)∇_i J^i,
    J_i′=−βJ_i−(x/h)∇_j P^j_i.

In the energy equation tr P=e cancels the isotropic redshift. In the covariant momentum equation the derivative of (La)R/a⁴ cancels the isotropic volume damping. Spatial pressure divergence uses ∇I=0.

## Field equations

Use Z,G,U,S,Y₀ as in [605](605-clock-offset-boost.md), now with the squared norm of the covector G taken using m_s⁻¹ in F. Define T=(t/d)√g(t) W(t), using the fixed spectator coefficients in the local action. The integrated momentum uses the physical volume factor √det m_s, whose logarithmic derivative is β. Local evolution becomes

    Z′=(b/d)⁴ UF/(hx),      G′=D(UF)/(hx),
    U′=−βU+(x³/h)∇_i(G^i/F)+(6x⁵/h) T/F.

Here G^i=m_s^{ij}G_j. In 606's scalar stress use physical covector SG/x, v=S U F/x³ and the same spatial matrix. The D gradient of the Z equation propagates the defining G relation. The products of time-dependent spatial measure with the field flux are fully included. In particular expansion shear does not directly supply a new potential term.

**Judgments.** Conditional mathematical draft pending review. On a real regular solution the auxiliary C relation follows by differentiation. Spatial symmetry follows by evolving symmetric lower variables. Separate stress conservation and Bianchi propagate the initial constraints. The equations alone do not establish the required lifespan, select the compensation or give an observational advantage over vacuum. They are the ordinary GR equations at identical scalar and spectator inputs.

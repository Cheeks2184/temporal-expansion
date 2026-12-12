# 684 · A nonlinear work bound without a homogeneous exterior

**LV2/P2.** [Protocol db3e1c8](../predictions/clock-volume-work.md). Use [proper fluid averaging](https://arxiv.org/abs/gr-qc/0102049) on smooth compact clock leaves. Nonlinear pressure averaging is an established [Chaplygin cosmology issue](https://doi.org/10.1103/PhysRevD.89.103004). Here the constitutive coefficient is global and changes with the state. Assume no spatial symmetry, perturbation expansion, common sound speed margin or protected exterior. Require nondecreasing total proper volume V throughout the interval. Local contraction is allowed.

## Exact energy difference

Use [681](681-clock-interior-budget.md)'s positive λ, sound speed c=λ/(bρ), charge Q and winding W. Write E=∫ρ dV and E_b=Q/N_b for the energy of the homogeneous branch with the same V,W,Q. Thus s_b=W/V, N_b²=A+b²s_b². As in [683](683-clock-exterior-mean.md) put v=(√A/N,c) and v_b=(√A/N_b,c_b), both unit vectors. Now integrate over the **entire** leaf. Exactly

    ∫ρ v dV=(J/√A, λV/b),     ∫ρ v·v_b dV=(J+λW)/N_b=E_b,
    E−E_b = (1/2) ∫ρ |v−v_b|² dV.

This gives a second proof of the density sign of [561](561-clock-average-stress.md) and a weighted measure of local speed deviations. Since P=−p=(λ/b)c, proper variance satisfies

    V Var(P) ≤ (λ/b)² ∫(c−c_b)² dV ≤ 2(λ/b)(E−E_b).

Here λ/b≤ρ pointwise. Also λ≤λ_b by [170](170-restricted-charge-variance.md), so λV/b≤c_b E_b. The mean pressure magnitude obeys ⟨P⟩≤P_b: c(s)=bs/√(A+b²s²) is increasing and concave, and ⟨s⟩=s_b. These brackets use proper volume.

## Expansion scatter pays for both effects

Follow the clock normals with parameter φ. Set Y=Nθ, y=⟨Y⟩=V′/V≥0, σ²=Var(Y), S=∫σ dφ from launch, and e=E/E_b−1. These time integrals are unchanged by common monotone relabeling with the rate transformed accordingly. Dark conservation gives E′=V⟨P Y⟩ and E_b′=P_b V′. With g_b=c_b²,

    e′ + y[(P_b−⟨P⟩)/ρ_b + g_b e]
        = Cov(P,Y)/ρ_b ≤ σ √(2 c_b e) ≤ σ √(2 e).

Here ρ_b=E_b/V. Start from uniform dark data, so e=0. Divide the differential inequality by twice √(e+η) for η>0, drop the nonnegative work terms and integrate, then take η to zero. This yields √(2e)≤S. Substitution into the original inequality and integration gives the stronger joint budget

    e + ∫ [(P_b−⟨P⟩)/ρ_b + g_b e] d ln V ≤ S²/2.

Thus S≤.04 suffices for a fractional total dark energy excess at most .0008 and the same bound on the integrated normalized pressure shortfall. The energy-weighted rms vector difference is at most S since E≥E_b. No pointwise pressure shortfall follows from this time integral alone. In the homogeneous limit σ vanishes and all three terms vanish identically. A net increase of V between endpoints without monotonicity does not justify discarding work on contracting subintervals.

**Judgments.** Conditional proved-math supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-volume-work.md). This estimates a material contribution on an existing solution. It supplies neither S for a realistic initial spectrum nor a constraint on averaged spatial curvature, shear, dust tilt or the luminosity distance. The comparison is with the same homogeneous restricted theory. A vacuum term has no such stress variation and a local scalar with an arbitrary prescribed coefficient lacks the charge identity used above. No observational parity, predictive superiority or explanatory saving is inferred.

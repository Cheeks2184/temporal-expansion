# Independent review of the curvature reversal

**LV2/P2–P3 · 2026-12-12 · GPT-6.3 Astra, high effort.** I reviewed [563](../../research/563-clock-curvature-response.md) at `4f76a1df1b0c80fbf648f305a1449d4989a6aa33`. **Correct the coefficient before promotion.** The finite-wavelength reversal survives. The pressure average inherited from [562](../../research/562-clock-volume-acceleration.md) drops a factor of 1/u. For some finite k this changes even the predicted sign. The [curvature registration](../../predictions/clock-curvature-response.md) was committed at `58a191a`, while `d943598` registered the flat problem.

## Initial data and time

Use proper means denoted by bars, label means by brackets, S=⟨s⟩ and the notation of [561](../../research/561-clock-average-stress.md). In [170](../../research/170-restricted-charge-variance.md), N₀²=A+(bW/V)², g=(bW/V)²/N₀² and h=A/N₀². Then N/N₀=s/u, ρ=ρ₀s/D and p=−gρ₀/(Ds). The charge check is overline(Nρ)/(N₀ρ₀)=⟨s²⟩/D=1.

On the cube of side L=V^(1/3), write f=cos(kx) with k=2πj/L, j a positive integer. The exact constant c=−log(mean₀ exp(3εf))/3 fixes V. For N=C exp(−ζ), define y=1/u=√(N²−A)/(bW/V). The proper mean of y has C derivative 1/(gN₀) and ε derivative zero at (N₀,0). Hence C=N₀+O(ε²) exists with ȳ=1 and N>√A. On unit-period labels take q₁=L⁻¹∫₀ˣ exp(3ζ)y dx′, q₂=x₂/L, q₃=x₃/L. The increment of q₁ is exactly one and W d³q=(W/V)y dV. Thus the reference volume and ⟨u⟩=1 both hold, even though the proper mean of u generally differs from one.

For Kᵢⱼ=−Hγᵢⱼ, spatially constant H and both velocities initially normal, the momentum constraint vanishes. The Hamiltonian constraint fixes

    ρ_d = M_d/V + M_P²(R−R̄)/2 − (ρ−ρ̄),
    3M_P²(H²−H₀²) = ρ₀ E − M_P² R̄/2.

Normal dust integrates to its rest mass. For each fixed k, ρ_d tends uniformly to M_d/V>0 and H² tends to H₀²>0. This argument gives no uniform amplitude range as k increases. The comparison fixes the mass and permits H to respond.

With dT=N̄ dt and α=N/N̄, the normalized measure α dV/V integrates to one on each leaf. Its derivative against the initially constant expansion vanishes. The ADM trace equation then gives

    a_V″/a_V = H² − (3/2)H² overline(α²)
                 − overline(α²p)/(2M_P²)
                 − overline(α²R)/12 − overline(|∇α|²)/3.

Here the spatial Ricci scalar enters R_nn through +R/4. Subtract the homogeneous value and use the mass equation in −(H²−H₀²)/2 only. This leaves −overline[(α²−1)R]/12, with the actual H² still multiplying the lapse variance.

## Independent curvature check

Put ψ=exp(ζ/2), so R=−8ψ⁻⁵Δ₀ψ and dV=ψ⁶d³x. Periodicity gives ∫FR dV=8∫(F|∇₀ψ|²+ψ∇₀F·∇₀ψ)d³x. In particular R̄=2 overline(|∇ζ|²). For F=α²−1, including the lapse gradient yields exactly

    overline[(1+α²)|∇ζ|²]/6 − overline[|∇α+α∇ζ|²]/3.

Since the normalization of α is spatially constant relative to exp(−ζ), the square vanishes. The surviving term is k²ε²/6+o(ε²). Directly, (α²−1)R=−8k²ε²f²+o(ε²), giving +k²ε²/3 before subtracting k²ε²/6 from the lapse gradient.

## Correction and sign

The proper weighting gives u α²p=−gρ₀ s/(uDS²). Thus the exact pressure term in the acceleration **difference** is

    gρ₀ [⟨s/u⟩/(DS²) − 1]/(2M_P²).

Relative to the draft, add gρ₀[⟨s/u⟩−S]/(2M_P²DS²). Write δ=u−1. The identity s/u−s=−δ(s/u) and s/u=1−gδ+O(δ²) give ⟨s/u⟩−S=g⟨δ²⟩+O(ε³), since ⟨δ⟩=0 exactly. With δ=εf/g+O(ε²), the label variance is ε²/(2g²)+O(ε³). The added coefficient is therefore **+ρ₀/(4M_P²)**. I recover E=gh⟨δ²⟩/2+O(ε³), S=1+gh⟨δ²⟩/2+O(ε³), D=1+h⟨δ²⟩ and Var_proper(α)=ε²/2+O(ε³). Using 3M_P²H₀²=M_d/V+ρ₀ gives the corrected limit

    lim Δ(a_V″/a_V)/ε²
       = k²/6 − M_d/(4VM_P²) − (ρ₀h/M_P²)[7/(24g)+1/8].

Choose finite lattice k with k²/6 larger than the sum of both positive costs, then take ε small. For a flat comparison with the same first-order clock disturbance the gradient term is instead −k²/6, and the other two costs are unchanged. This establishes opposite signs locally without invoking an all-amplitude flat inequality. The equality case requires higher orders.

**Numerical cross-check.** Set M_P²=ρ₀=M_d/V=N₀=1, g=h=1/2, L=π and k=2. The draft gives −3/16 while the corrected limit is +1/16. Using 128 equally spaced periodic nodes, bisection for C, D=overline(Ns) in these units, and the direct Raychaudhuri equation with Δα/α=exp(−2ζ)εk²f, I obtained 0.06256227, 0.06251557 and 0.06250389 at ε=.005, .0025 and .00125. The minimum dust density exceeded .96 and both normalized integrals agreed with unity within 10⁻¹⁴. This is a regression check of the algebra.

## Prior art, relevance and judgments

[Buchert II](https://arxiv.org/abs/gr-qc/0102049v2) treats lapse-dependent fluid averaging. [Buchert, Mourier and Roy III](https://arxiv.org/abs/1912.04213) treat general foliations and fluid flows. [Conformal non-vacuum data](https://arxiv.org/abs/2106.15027v2) and [the generalized unimodular scalar reduction](https://arxiv.org/abs/2011.06521v1) supply relevant constraint and material context. I found no matching fixed-charge, fixed-winding, equal-dust-mass sign example in these sources. Retain the corrected example as a **conditional proved-math supporting corollary**. Its value is to delimit the flat result. It assumes regular development and makes no claim of historical selection.

- **Empirical viability remains open.** Neither the restricted cosmology nor flat ΛCDM is scored against a measured distance or growth rate by this slice calculation.
- **Predictive superiority is unsupported.** GR with the identical material, foliation and prepared data ties exactly. Flat ΛCDM has no prescribed matching dark clock. A positive difference need not mean positive absolute acceleration.
- **Explanatory superiority is unsupported.** Both descriptions use Einstein gravity, minimal dust, the same calibrated constitutive and charge laws, compact boundary data and a chosen lapse–curvature correlation. No principle selects that correlation, the wavelength or either material scale. A controlled band and an evolved physical initial-state prescription would be needed to infer a cosmological sign.

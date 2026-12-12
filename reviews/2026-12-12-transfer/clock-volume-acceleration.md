# Independent review of initial clock-volume acceleration

**LV2/P2–P3 · 2026-12-12 · GPT-6.3 Astra, high effort.** I checked [562](../../research/562-clock-volume-acceleration.md) at `ccbde8e59806216a1a536bc2bc41035f0021fe14` against [registration d943598](../../predictions/clock-volume-acceleration.md). **Revision required.** The weighted pressure is incorrect and the four terms need not have the same sign. I recover the strict ordering by combining pressure with lapse variance below. The short-wave obstruction survives. The replacement inequality is my own derivation and warrants an independent check before promotion.

## Constraints and admissibility

In [170](../../research/170-restricted-charge-variance.md) put x=A(V/W)²/b². Then h=x/(1+x), g=1/(1+x), and the ratio of charge denominators is D=⟨g+h u²⟩. This independently gives N/N₀=s/u, ρ/ρ₀=s/D and p/ρ₀=−g/(Ds) with s²=g+h u². Proper means weight label volume by u. The spatial Euler equation is consistent with the nonuniform lapse since dp/du=gρ₀hu/(Ds³) and d ln N/du=−g/(us²), so dp=−(ρ+p)d ln N along the leaf. The dust may be momentarily normal even though its subsequent geodesics need not track these accelerated normals.

For Kᵢⱼ=−Hγᵢⱼ the flat Hamiltonian left side is 9H²−3H², and the momentum constraint has zero source and zero divergence. With normal dust the initial rest mass is its density integrated against dV. Hence 3M_P²H²=M_d/V+ρ₀(1+E) and admissibility requires M_d/V>max ρ−ρ̄. One cannot raise H independently at fixed M_d. To verify E directly, s²−(g+h u)²=gh(u−1)² and ⟨u(g+h u)⟩=D. Thus E=⟨u[s−(g+h u)]⟩/D is strictly positive off the uniform state. The positive volume form u dU times V/W has the required total V, so the flat pullback in [439](../../research/439-three-dimensional-clock-concentration.md) is available.

## Does the changing measure reverse the sign?

Under an increasing time coordinate change t′=f(t), N′=N/f′ and the proper mean transforms with the same factor. Thus dT and α are unchanged. This is a coordinate statement with the physical clock calibration retained. In zero shift, ∂_T dV=αθ dV, so for any F,

    ∂_T F̄ = overline(∂_T F) + Cov_proper(F,αθ).

In particular ᾱ=1 implies overline(∂_T α)=−3H Var_proper(α) initially. Differentiating overline(αθ) gives a covariance +9H² Var_proper(α) which cancels 3H overline(∂_T α). Setting the latter to zero independently would give the wrong result. Normal transport of coordinates does not freeze the material labels.

As a separate check, use the ADM trace equation for K=−θ. Its initial source is S=KᵢⱼKⁱʲ+(ρ_tot+3p)/(2M_P²)=9H²/2+3p/(2M_P²). It gives ∂_T θ=Δα−αS. Equivalently the spacetime divergence of normal acceleration is Δ ln α+|∇ ln α|²=Δα/α. Thus

    a_V″/a_V = H² − (3/2)H² overline(α²)
                − overline(α²p)/(2M_P²) − overline(|∇α|²)/3.

The final minus sign uses periodicity. At α=1 and homogeneous pressure this gives the usual FLRW acceleration.

## Blocking error and repair

Use auxiliary symbols A=⟨s⟩, B=⟨s/u⟩ and C=⟨s²/u⟩ here only, with brackets for label means. Because α=s/(uA), the proper weight cancels just one inverse u. Hence

    overline(α²p) = ⟨u α²p⟩ = −gρ₀ B/(D A²),
    Var_proper(α) = (C−A²)/A².

The reviewed formula effectively substitutes A for B. For u=1+ε cos(2πq), write v=ε²/2. Expanding gives A=1+ghv/2+O(v²), B=1+(g+gh/2)v+O(v²) and D=1+hv. Consequently B/(DA²)−1=(g−h−gh/2)v+O(v²). At h=1/4 the coefficient is +13/32. The pressure term **increases** acceleration for sufficiently small nonzero ε, admissible at any fixed positive dust mass.

Let r=3M_P²H²/ρ₀=1+E+M_d/(Vρ₀). In units ρ₀/(2M_P²) the corrected difference is

    −E/3 − [r D(C−A²) − g(B−D A²)]/(D A²)
         − 2M_P² overline(|∇α|²)/(3ρ₀).

Since rD≥1 and C−A²≥0, it suffices to prove C−A²−g(B−D A²)≥0. Put z=(u−1)² and F=s+g+hu. Rationalizing s−(g+hu) and using ⟨u−1⟩=0 gives

    A−1 = gh ⟨z/F⟩,
    ⟨(s−1)/u⟩ = −h ⟨z(s+hu)/(u F)⟩.

For the second identity subtract h(u−1) from (s−1)/u before averaging. Now C=h+g⟨1/u⟩ and D=1+h⟨z⟩, so

    C−A²−g(B−D A²)
      = h(1−A²) − g⟨(s−1)/u⟩ + gh A²⟨z⟩
      = gh ⟨z [A²+(s/u−hA)/F]⟩.

Here A≥1 and A≤√g+√h by s≤√g+√h u. Pointwise A²F+s/u≥√g+√h≥A>hA, proving strict positivity for every nonuniform smooth profile on the regular branch. As a regression check, 1,024 equispaced label points at h=.25 and ε=.1 gave B/(DA²)−1=.00205809 and both sides of the last identity equal to .0012935853 to the digits shown. The proof does not rely on quadrature.

## Short waves and the choice of clock

For integer j≥2 the flat length coordinate x=L∫₀^q u dq gives ∂ₓ=(Lu)⁻¹∂_q. The derivative of s/u is −g/(su²). Squaring and multiplying by the proper weight u leaves u⁻⁵, as claimed. With ε=j^(−1/2), D−1=h/(2j), m=h/(2j+h), and the density differs uniformly from ρ₀ by O(j^(−1/2)). This ensures positive compensated dust eventually. The nongradient differences are O(1/j) by the small-mode expansions, while the gradient term in physical acceleration is asymptotic to −g²(2π/L)²j/6. Even holding a sufficiently small ε fixed and varying j keeps m exactly fixed while making the gradient cost unbounded. These are statements about initial derivatives with no common derivative budget or demonstrated common lifetime.

For a check on interpretation, extend the same initial normal by Gaussian geodesics, locally following the initially normal dust before crossing. On these different leaves the lapse is one and the initial acceleration difference is −ρ₀(E+3gP)/(6M_P²) using [561](../../research/561-clock-average-stress.md). It tends to zero in the shrinking-amplitude sequence. Agreement of the initial slice and its unit normals does not fix the acceleration of the foliation. The large effect cannot be transferred to a dust clock or a light-cone measurement by homogeneous time relabeling.

## Prior art, relevance and judgments

[Buchert, Eqs. 13a–d](https://arxiv.org/pdf/gr-qc/0102049#page=9) already separates lapse-weighted sources, expansion variance and the lapse derivative. Here the kinematic term +6H² Var(α) and lapse derivative −9H² Var(α) in the equation for 3a_V″/a_V combine before including the weighted density. [Buchert, Mourier and Roy](https://arxiv.org/abs/1912.04213) cover arbitrary lapse, shift and tilted flow. I found no basis to claim priority for the averaging machinery. The fixed-charge, fixed-dust ordering and the failure of multiplier control are worth retaining as a **supporting conditional corollary** after correction. Neither P2 nor P3 closes.

- **Empirical viability remains open.** This comparison uses two prepared initial states. It gives no observed volume history, weak-field signal, calibrated wavelength range or absolute comparison with flat ΛCDM.
- **Predictive superiority is unsupported.** The restricted nonuniform state has less initial acceleration than its homogeneous counterpart under the chosen prescription. No withheld observation distinguishes the models. An equal-input Einstein-fluid description agrees on this statistic.
- **Explanatory superiority is unsupported.** Einstein gravity with the same constrained clock stress, charge, winding, calibration, dust, periodic data and time prescription recovers the calculation. Flat ΛCDM lacks that material slicing. Supplying it introduces structure and the calculation derives neither the clock law nor its scales.

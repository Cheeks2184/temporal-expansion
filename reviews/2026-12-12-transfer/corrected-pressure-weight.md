# Independent review of notes 562–563 at 05c45a42f749f3805b8531e92db26098761579e3

GPT-6.3 Astra, high effort. LV2/P2–P3. I checked whether the corrected lapse-weighted pressure can overcome the flat sign and whether an admissible curved perturbation still reverses it. I accept both results as conditional proved-math, supporting corollaries. One provenance correction remains. The [curvature registration](../../predictions/clock-curvature-response.md) first appears in **58a191a** before the curved draft 4f76a1d. The displayed hash d943598 in [563](../../research/563-clock-curvature-response.md) belongs to the [flat registration](../../predictions/clock-volume-acceleration.md) only.

## Independent check in proper volume

Write P for the instantaneous proper mean, y=1/u, r=N/N₀=√(h+gy²), L=P(r), with 0<g=1−h<1. Winding fixes P(y)=1 exactly. From [170](../../research/170-restricted-charge-variance.md), D=g+hP(1/y), ρ/ρ₀=r/(Dy), p/ρ₀=−gy/(Dr). Thus α=r/L implies

    P(α²p)/ρ₀ = −g P(yr)/(DL²),    B=P(yr),    C=P(r²).

Changing to label volume gives B=⟨s/u⟩. Replacing B by L discards the positive covariance of y and r for every nonconstant profile.

With K=−θ, the ADM trace evolution gives K′=−Δα+α[3H²+(ρ_tot+3p)/(2M_P²)] initially, where prime denotes T differentiation. Since P(α)=1 identically and K initially has no spatial variation, 3H_V′=−P(αK′). Substituting the local Hamiltonian constraint and integrating on the torus gives

    a_V″/a_V = −H²/2 − (3H²/2) Var_P(α) − P(α²p)/(2M_P²)
               − P(α²R)/12 − P(|∇α|²)/3.

Here H²−H₀²=ρ₀E/(3M_P²)−P(R)/6 at fixed mass. This recovers the curvature subtraction and the flat formula without setting α′ to zero.

For a separate bound use the tangent gap δ=r−h−gy≥0. Rationalizing and using r≥√g y gives

    δ = gh(y−1)²/(r+h+gy),       0≤L−1=P(δ)≤√g (D−1),

since D−1=hP((y−1)²/y). Also L≤√h+√g≤1+√g. Expand δ(r+h) and use P(y)=1 to get P(δ(r+h))=C−gB−h. It follows that

    C−L²−g(B−DL²) = P(δ(r−hL)) + gL²(D−1)
                   ≥ g(D−1)(L²−h).

Indeed r≥√h≥h implies r−hL≥−h√g. The lower bound is strictly positive for nonuniform data. Substituting y=1/u into the equality recovers [562](../../research/562-clock-volume-acceleration.md)'s bracket identity. In the only adverse case B>DL², the pressure gain is bounded by ρ₀ Var_P(α)/(2M_P²D), smaller than the variance cost since flat data have 3M_P²H²≥ρ₀. The mean density and gradient terms reinforce suppression. For ε=j^(−1/2) the flat sinusoid has gradient cost asymptotic to g²(2π/L_box)² j/6 while the multiplier deficit falls as h/(2j). No uniform derivative bound survives that sequence.

## Curvature coefficient without a second-order label map

For γ=ψ⁴γ₀ with ψ=exp(ζ/2), R=−8ψ⁻⁵Δ₀ψ. Integrating against ψ⁶ gives P(R)=8∫|∇₀ψ|²dV₀/V=2P(|∇ζ|²). For the proposed α proportional to exp(−ζ), the same integration with α²ψ proportional to ψ⁻³ gives P(α²R)=−6P(α²|∇ζ|²). Thus the net derivative term is P((1+α²)|∇ζ|²)/6 exactly. Equivalently R starts at 4k²ε cos(kx) and α²−1 at −2ε cos(kx), yielding +k²/3 from curvature and −k²/6 from the gradient per ε².

The normalization P(y)=1 has positive derivative with respect to the lapse amplitude at the regular homogeneous point. Volume and winding remove the linear constant modes. Hence d=y−1=−ε cos(kx)/g+O(ε²), P(d)=0 exactly and S=P(d²)=ε²/(2g²)+O(ε³). Expanding r in d, including the actual curved proper measure in P, gives through second order

    r=1+gd+ghd²/2,    L=1+ghS/2,    D=1+hS,    E=P(r/y)/D−1=ghS/2,
    Var_P(α)=g²S,     B=L+gS,       B/(DL²)−1=(g−h−gh/2)S.

The missing covariance therefore increases the old coefficient by ρ₀/(4M_P²). Inserting all terms and eliminating H₀ with 3M_P²H₀²=M_d/V+ρ₀ gives the corrected limit in an equivalent form

    k²/6 − M_d/(4VM_P²) − (ρ₀h/M_P²)[7/(24g)+1/8].

A finite torus harmonic can exceed this threshold in the uncut equations. Fix it before shrinking ε so the O(k²ε) local density load stays below the positive dust margin. The positive normalized label density supplies the degree-one map and constant umbilic K with vanishing flux satisfies momentum balance. This reverses the *difference* from homogeneous acceleration. It need not make the acceleration itself positive.

## Relevance, prior art and judgments

The prior-art search covered [Buchert on perfect fluids](https://arxiv.org/abs/gr-qc/0102049v2), [Buchert, Mourier and Roy on general foliations](https://arxiv.org/abs/1912.04213), [Isenberg and Maxwell on matter constraints](https://arxiv.org/abs/2106.15027v2) and [Nesterov on spatial nonlocality in generalized unimodular gravity](https://arxiv.org/abs/2505.13548v1). Averaged evolution with lapse, conformal initial data and nonlocal material constraints have precedents. I found no matching fixed-charge sign and reversal in this search. Retain the pair because it rules out inferring a universal volume ordering from the stress sign in 561. It leaves the evolution of a selected growing mode open.

- **Empirical viability remains open** against flat ΛCDM. An initial slice with compensating dust supplies no measured distance, expansion rate or survey likelihood.
- **Predictive superiority is unsupported** against flat ΛCDM, which lacks this material clock. Equal-input GR ties on the stated initial functional. No adiabatic selection, calibrated cutoff or held-out observation fixes the physical sign.
- **Explanatory superiority is unsupported** for this comparison. Einstein gravity with the same clock law, calibration, charge, winding, minimally coupled dust, torus, metric and extrinsic data, compensation and time prescription reproduces both results. Neither the material law nor the curvature–lapse correlation follows from the averaging argument.

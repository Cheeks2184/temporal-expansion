# 659 · A growing site compression measured against free dust

**LV2/P2.** [Registration 50e4f12](../predictions/clock-solid-gravity.md). Restore Einstein gravity and positive pressureless matter to [658](658-clock-solid-fixed-mode.md). Use a compact expanding flat rolling solution with g>4/9 on a fixed regular time interval and reconstruct the same one-clock family for this H. Use cosmic time t, reduced Planck mass m, and the synchronous scalar decomposition of [Ma and Bertschinger](https://arxiv.org/abs/astro-ph/9506072). For the elastic response compare [Battye and Moss](https://arxiv.org/abs/astro-ph/0703744). The test concerns a linear entropy perturbation, not an imposed primordial growing mode.

## Equations and constraints

Choose dust-comoving geodesic coordinates. Suppress the common cosine and write the spatial metric increment divided by a² as h k̂_i k̂_j + 6η(k̂_i k̂_j−δ_ij/3). Take the dust contrast δ_m=−h/2 (zero integration constant by choice of spatial labels). With notation from [657](657-clock-solid-relaxation.md) let X=kξ and S=X−h/2. The site number contrast is S. Its difference from δ_m is X, invariant under time re-slicing since both mean number densities dilute as a⁻³. The trace-free strain amplitude is S−3η by varying B. Write ρ_m for background dust energy. For the explicit constant-speed v trajectory U_q=−3Hv, the total density, isotropic pressure and longitudinal excess stress are

    E = ρ_m δ_m + M S + v Q̇ − 3HvQ,
    p₁ = K S + bQ + v Q̇ + 3HvQ,
    Π = (4μ/3)(S−3η).

Here Π is the axial diagonal entry of the traceless stress. These follow from p=|v|²/2+nU_n−U and twice the shear modulus times the trace-free strain. The field and label equations become

    Q̈+3H Q̇+(C+k²/a²)Q = −bS−v ḣ/2,
    (a⁵M Ẋ)̇ = −a³ k² [K S+bQ+Π].

The ḣ term is the perturbed volume expansion. The second equation follows also by subtracting the canonical scalar momentum derivative from total momentum conservation. In the label sector the mixed stress T⁰_i has longitudinal sine coefficient −a²M Ẋ/k and the scalar contributes kvQ. Divergence in the momentum constraint therefore gives the sign below:

    2m² η̇ = −a²M Ẋ/k² + vQ,
    ḧ+2Hḣ = −(E+3p₁)/m²,
    H ḣ−2k²η/a² = E/m².

The middle equation is geodesic Raychaudhuri. To check propagation, energy conservation gives
Ė=−3H(E+p₁)−(ρ_m+W)ḣ/2+M Ẋ−k²vQ/a².
Differentiating the final constraint residual (left minus right) gives −2H times itself using Ḣ=−(ρ_m+W)/(2m²). With constraints and time-time Ricci equation imposed the missing scalar spatial equation follows from the spatial Bianchi identity for k≠0.

## Eliminating the heavy response with gravity present

At fixed k take X=1, Ẋ=h=ḣ=Q=Q̇=0 initially, with η fixed by the last constraint. All amplitudes can be scaled together. For each small positive v and ε these are regular linear data. Write Z₀=C+k²/a². The first-order slow state Y=(X,Ẋ,h,ḣ,η) obeys

    Ẏ=A Y + B bQ + D vQ + F vQ̇,

where the coefficient arrays read off above are uniformly bounded with bounded first derivatives. The fast oscillator energy Q̇²+Z₀ Q² alone is inconvenient. Instead use

    E_* = Q̇² + Z₀ Q² + 2bSQ + c|Y|².

A large fixed c gives equivalence to Q̇²+Q²/v²+|Y|² since v²Z₀ stays uniformly positive. Differentiation cancels the large bS Q̇ term, leaving oscillator terms −6H Q̇²−v ḣ Q̇+Ż₀ Q²+2(bS)̇Q and 2c Y·Ẏ. Each is bounded by a constant times E_* since |Ẏ|≤const √E_* and b,ḃ are O(1/v). Gronwall yields a uniform bound. Now

    bQ = −(b²/Z₀)S − (b/Z₀)(Q̈+3H Q̇+v ḣ/2).

In the integrated equations for Y, integration by parts against B b/Z₀ bounds the last contribution by O(v) including endpoints. As in 658, b²/Z₀→Wd, K→−4W/3, μ,M→W. Thus Y converges uniformly, with O(v+ε) error in fixed units, to the same Einstein system with

    E=−ρ_m h/2+WS,    p₁=−3gWS,    Π=(4W/3)(S−3η),

and zero scalar momentum. This substitution describes integrated evolution. Instantaneous pressure and metric second derivatives need not converge.

## A finite mode

Only now consider large k in the limiting system. Let s=k(t−t₀)/a₀. On any fixed finite s interval use X,X_s,h,h_s,η. Initially η=−a₀²W₀/(2m²k²). The h equation has friction O(1/k) and source coefficients O(1/k²), while η_s=−a²W X_s/(2m²k²). The X equation is

    X_ss + (a₀/k)(2−9g)H X_s = (a₀/a)² [d(X−h/2)+4η].

The bounded matrices converge uniformly, giving h,η→0 and X→cosh(√d₀ s). Choose s=arcosh(12)/√d₀. A sufficiently large **finite** torus harmonic fits the interval and gives X>11. Fix it. Then sufficiently small positive v,ε yield X>10 with the constraints imposed. The order of limits matters. This gives neither a calibrated wavenumber nor a simultaneous limit at a specified cutoff.

**Judgments.** Conditional proved-math supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-solid-gravity.md). The growing compression survives metric feedback and is relational. This is an instability of a particular sequence of elastic replacements prepared with relative number perturbations. It supplies no survey exclusion, no result for arbitrary coupled media, and no empirical, predictive or explanatory advantage over ΛCDM.

**Correction from the 660 replay.** Revision 4ff04e2 divided the entire cosmic-time momentum source by a² in error. The constraint derivative requires −2k²η̇/a² to cancel M Ẋ−k²vQ/a² in the residual. The corrected equation above follows directly from the displayed mixed stress. This factor does not change either limiting argument.

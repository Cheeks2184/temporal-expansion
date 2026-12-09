# How much joint cluster likelihood can the omitted native lens tails carry?

**LV3/D40.** The production budget is fixed at b540b50. At each physical shared nuisance draw consider the twelve exact native lens likelihoods after their uniform log-mass priors and released paired mass draws are integrated. Each lens's integrated likelihood is nonnegative. A derivative floor d=0.33333 for the log aperture mass ratio with respect to log mass, the prior width nine and a shear likelihood at most one give the following uniform bounds. They concern exact integrals before interpolation or quadrature. [Per-lens derivation and release](297-cluster-shell-geometry.md) · [Frozen numerical budgets](../predictions/restricted-cluster-gas.md)

    C = √(2π)/(9d) = 0.8355511137214705,
    δ = C erfc(12/√2) = 2.9686832145 × 10⁻³³,
    0 ≤ lᵢ ≤ Lᵢ ≤ min(C,lᵢ+δ).

Here lᵢ is the true integral clipped to twelve scatter widths and Lᵢ is the full integral. These bounds hold at any positive scatter for the native mass law, including for an empty clipped interval. The paired-draw average preserves the inequalities. For physical draw j let Gⱼ≥0 be its conditional gas likelihood including the registered amplitude and depletion marginalization, and Wⱼ its exact prior-to-mixture ratio. Form the two ordinary importance means

    Z₋ = (1/N) Σⱼ Wⱼ Gⱼ ∏ᵢ lᵢⱼ,
    Z₊ = (1/N) Σⱼ Wⱼ Gⱼ ∏ᵢ min(C,lᵢⱼ+δ).

The full empirical mean lies in this interval. Out-of-domain calibrations contribute zero to both sums and still count in N. A physical point with one or more exact clipped zeros contributes zero below and its positive upper product above. Retain zero in log arithmetic as minus infinity. If all lower products vanish, no finite upper-minus-lower log width follows. The deterministic interval encloses the full *sample mean for these draws*. It also applies to the population expectation when the sums are replaced with integrals against the proposal. A finite-sample bracket by itself has no population coverage guarantee.

Expanding the product difference by replacing one lens at a time shows that each of its twelve terms is at most C¹¹δ. Thus Z₊−Z₋ ≤ 4.93684 × 10⁻³³ times the sample mean of WG on physical points. This is an absolute allowance. Its relative size depends on the gas-weighted lens evidence. A sharper evaluation retains the individual products above. To combine a certified clipped-lens interval [a,b] with tail truncation, use [max(0,a),min(C,b+δ)] after checking consistency. Gas enclosures likewise enter by positive multiplication. An empirical refinement difference alone cannot certify [a,b]. Implement log sums with rescaling, log-addition for the upper factor and outward numerical error allowance if a certified floating-point interval is reported.

With positive lower means, opposing endpoints give 2[log Z_induced,₋−log Z_vacuum,₊, log Z_induced,₊−log Z_vacuum,₋] for the paired contrast. Apply each amplitude width and depletion prior separately. For a joint log-likelihood with per-draw zeros it would be invalid to subtract log lower from log upper before taking the weighted sum. Reproduce the constants with Python's standard math library as C=sqrt(2*pi)/(9*.33333), δ=C*erfc(12/sqrt(2)), and 12*C**11*δ.

**Judgments.** The budget handles full mass support for tail truncation conditionally on exact clipped response or a valid enclosure. The independent native shear interpolation and quadrature across the full shared prior, application to production samples, independent integration precision and an absolute adequacy diagnostic remain open. Neither an empirical nor a predictive preference has been scored. This numerical result has no bearing on the physical input count of the two cosmologies.

# 667 · Timing cost of the squeezed local momentum reading

**LV2/P4.** [Protocol 7a22f45](../predictions/clock-receiver-timing.md). Use [666](666-clock-receiver-squeezing.md)'s smearing and displacement. Take the static, free massless field at two possible measurement times, no sequential measurement. The prior Gaussian state is common and the time is known when interpreting the measurement. Only P(t)=∫wΠ(t) is read. The pair of means differs by c L^(3/2) Δ at either time by assumption. A free displacement initially constant on a slightly enlarged cube with zero field increment achieves this for the short times here by finite propagation. This question concerns phase sensitivity of a proposed instrument.

## Infinite-mode commutator

Measure lengths in L, writing τ for the dimensionless separation and p=√L P. On the rescaled torus let w be the same normalized function on the unit cube. Mode frequencies k are dimensionless. Then

    [p(0),p(τ)]/i = Σ k sin(kτ) w_j²
                   = τ ∫_{S²} ⟨∇w,∇w(·+τn)⟩ dΩ/(4π).

The last identity follows by integrating a plane wave over the sphere, giving sin(kτ)/(kτ), with absolute domination by Σ k²w_j²=3π². No fourth moment is assumed. For τ≤.001 the right side exceeds 29τ for τ>0. Indeed inside the common cube overlap the gradient difference has magnitude ≤3√8 π²τ by the Hessian bound. The symmetric difference has volume at most 6τ, and the squared gradient there is at most 24π². Thus the averaged inner product is at least 3π²−(72π⁴τ²+144π²τ)/2. This crude estimate at .001 gives **less** than 29. Use instead the translation bound 2√3 τ on symmetric difference volume by summing absolute shifts of the three faces in each direction. The corrected expression 3π²−(72π⁴τ²+48√3 π²τ)/2 exceeds 29 throughout.

The product of the two rms widths is therefore at least 29τ/2 by the uncertainty relation. The dimensionless mean separation s=c|Δ|L² lies between 8×10⁻³² and 10⁻³¹. For Gaussian observations .99 success requires each rms below s/4, since the optimal midpoint probability is Φ(s/(2 rms)) and Φ(2)<.99. Hence τ=10⁻⁴⁰ is impossible regardless of Gaussian energy. The commutator is state independent, the probability interpretation is not.

## A finite tolerance

For the state of 666 at τ=0 the initial rms is below 2×10⁻³⁶. Write the difference p(τ)−p(0) as annihilation plus creation parts with coefficient magnitudes √(k/2)|w_j||exp(ikτ)−1|. The homogeneous momentum cancels. As in [665](665-clock-receiver-quantum.md), the annihilation part applied to the state has squared norm bounded by

    D=(EL/2) τ² 3π²,

using the full budget and |exp(ix)−1|≤|x|. The commutator contribution to the creation squared norm is ≤3π²τ using |exp(ix)−1|²≤2|x|. Thus rms drift is at most √D+√(D+3π²τ) by the triangle inequality for centered operators. For 0≤τ≤10⁻⁸⁰ and EL<10⁷³ this is below 6×10⁻⁴⁰. Both readings clear .99 with their own midpoint. No amplitude or frequency cutoff is needed for this formal two-time calculation.

**Judgments.** Conditional proved-math supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-receiver-timing.md). The two example separations bracket a timing problem in the Gaussian local momentum channel. They are not calibrated clock resolutions. Extra observables, a time-dependent readout, different smearing or non-Gaussian states require new analysis. This result is not an observational bound on the compact model, and yields no predictive or explanatory superiority.

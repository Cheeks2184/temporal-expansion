# 587 · A single nonlinear shear radius for the classical helical family

**LV2/P2.** [Registration 0028c98](../predictions/clock-shear-uniform.md). Use the periodic family of [585](585-clock-helical-shear.md) and the positive inverse in [586](586-clock-shear-density.md). Fix 0<n₁≤n₂ finite, positive dust and the regular zero-shear background through n₂. Measure time and length in inverse initial Hubble units. There is an s₀>0 independent of k such that for every 0<|s|<s₀ the local density and mean H are both strictly larger than compact throughout [n₁,n₂]. This concerns the exact classical equations. In particular it does not give bounded short-wave curvature. For the distinction between shear and Weyl control in VII₀ see [Wainwright, Hancock and Uggla](https://arxiv.org/abs/gr-qc/9812010).

## Energy and continuation

In the notation of 586 define λ=2|k|, W=k² exp(4ξ−2n)sinh²(2β), and J=3ξ̇²+β̇²+W. The exact traceless equations are

    ξ̈+3Hξ̇=−2W/3,       β̈+3Hβ̇=−W_β/2.

Indeed R₁+R₂=0 and R₁−R₂=W_β. Hence J′=−6(3ξ̇²+β̇²)−2W and s² exp(−6n)≤J≤s². The expanding root is bounded below on [0,n₂] by dust alone. Integrating gives ξ,ξ̇=O(s²), β,β̇=O(|s|) and λ|β|=O(|s|). Every O constant below may depend on this interval and background but is uniform in λ.

The compact dark solution is fixed by n. In the local homogeneous equations of 576 replace H by the positive constraint root including J/3 in H². On a compact regular tube around the orbit the log field and density equations are smooth functions of n, their state and J, without J derivatives. Gronwall gives O(s²) state error on the tube and closes it for small |s|. In both systems H−H_b=O(s²) and H′ stays bounded by the energy equation. These bounds allow continuation to n₂ for every finite λ. Individual second derivatives can grow with λ.

## A uniform estimate without tracking the phase at large λ

For either solution set X=β̇/s, Y=λ exp(−n)β/s. These are bounded. In n time

    X′=−3X−ω Y exp(4ξ) sinh(4β)/(4β),       Y′=−Y+ω X,
    ω=λ exp(−n)/H.

Use the continuous quotient at zero. Dropping the factor after Y and using H_b yields the reference oscillator of 586 with the same initial data (1,0). The difference solves a system with reference skew rotation, diagonal damping and forcing O(λs²), because ω−ω_b=O(λs²). The Euclidean norm estimate gives an O(λs²) state error. Since J/s²=X²+Y²+O(s²), this gives

    |J/s²−U| ≤ C(1+λ)s².

At large λ use instead (ββ̇)·=β̇²−βW_β/2−3Hββ̇. The identity βW_β/2=W[2β coth(2β)]=W[1+O(β²)] holds by continuity. Thus

    J′+4J=−2[(ββ̇)·+3Hββ̇]+O(s⁴).

The derivative indicated by a dot is in proper time. Multiply by exp(4n) and integrate in n, replacing the dot by H times a prime. Integration by parts costs only bounded H,H′, and |ββ̇|≤C s²/λ. Therefore J/s²=exp(−4n)+O(1/λ+s²). The linear oscillator has the same identity with ξ=0 and a quadratic potential, giving U=exp(−4n)+O(1/λ). No pointwise equipartition was used. Joining the bounds at λ=1/|s| proves

    sup |J/s²−U| ≤ C |s|

over the whole interval for both Hamiltonian sources, including the phase-sensitive intermediate region.

## Closing both signs

Let u be the linear forced solution of 586 with driver U/(6H_b²). Smooth dependence of the local homogeneous right side on its state and the scalar input J, Taylor's theorem and Gronwall give

    ln(ρ_local/ρ_compact) = s²h u + O(|s|³),
    ln(H_local/H_compact) = s²Ωh u/2 + O(|s|³).

For the second formula the two direct geometric contributions cancel to the displayed accuracy by the uniform estimate. Expanding the local state alone would not justify this cancellation. The lower comparison driver exp(−6n)/(6H_b²) gives a continuous strictly positive lower solution on [n₁,n₂]. Since h and Ω also have positive minima, a single small radius suffices. The proof supplies no practical numerical s₀.

**Judgments.** Conditional proved-math supporting corollary. This separates nonlinear responses at matched ordinary density without any assertion for a stochastic tensor spectrum, detector, uncontrolled high-frequency EFT or measured preference. The difference is a consequence of the two supplied evolution laws. It derives no input scale. [Independent review](../reviews/2026-12-12-transfer/clock-shear-uniform.md)

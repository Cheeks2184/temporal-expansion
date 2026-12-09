# Can the native shear likelihood be bounded between mass knots?

**LV3/D40.** The registration at ee003b6 asks whether a whole interval of the original lens mass integral can be bounded without assuming that sampled total χ² is monotone. The [native release](../data/restricted-cluster-inputs.json) fixes the concentration and distances within each individual draw. The [control code](../experiments/cluster_native_lens_draws.hpp) changes the NFW scale radius s with mass, holding characteristic density ρ₀ positive and fixed. The underlying analytic convergence and tangential shear are the projected NFW surface density and excess surface density divided by critical surface density. [Wright and Brainerd](https://arxiv.org/abs/astro-ph/9908213) · [Release implementation](https://github.com/abmantz/fgas-cosmo/blob/759723f51e236f1932648fbe32bd86b207694196/src/lensing.cpp)

## Two monotone functions

At fixed three-dimensional radius r>0 the NFW density and its scale derivative are

    ρ(r;s) = ρ₀ s³/[r(r+s)²],
    ∂ₛρ = ρ₀ s²(3r+s)/[r(r+s)³].

The derivative is positive and strictly decreasing in r. Its logarithmic radial derivative is 3/(3r+s)−1/r−3/(r+s)<0. Projecting along the line of sight therefore gives ∂ₛΣ(R)>0 strictly decreasing in projected radius R>0. Differentiation is permitted on compact positive s intervals by the integrable large-radius tail. The central logarithmic singularity is integrable with the disk area measure. The disk mean of ∂ₛΣ inside R exceeds its value at R. Hence ∂ₛ(Σ̄−Σ)>0 at each measured positive R. This supplies two separate endpoint bounds on κ and γ. It gives no monotonicity of the χ² about measured shears.

On a log-mass bin carry γ∈[γ₀,γ₁] and κ∈[κ₀,κ₁] at each observed radius. In the pinned likelihood the predicted reduced shear is βγ/[1−(β₂/β)κ], for positive moment factors in its native normalization. If the denominator interval omits zero, the extrema of the interval quotient are among the four endpoint combinations. For interval [g₋,g₊], the squared residual from observed g has lower bound dist(g,[g₋,g₊])² and upper bound max(|g−g₋|,|g−g₊|)². Divide by the measured positive variance and sum over observations before exponentiating. If a denominator interval includes zero, give that component [0,∞] in χ²; the other observations can still bound the total from below. This bounds exp(−χ²/2) even near a reduced-shear pole, with the pole assigned its zero-likelihood limit for a positive numerator. The argument needs neither independence between predicted radii nor simultaneous attainability of their endpoints. It uses the release's specific residual sum.

## Integrate the Gaussian without sampling its peak

Set y=ln M and t to the native per-draw log aperture mass ratio. With x=R_ap/s, h(x)=ln(1+x)−x/(1+x), A=x²/[(1+x)²h(x)], the [existing exact Jacobian](297-cluster-shell-geometry.md) is J=dt/dy=0.33333(3−A)>0. Here A strictly decreases with x because xA′/A=2/(1+x)−A<0. The last inequality follows from x²+2x−2(1+x)ln(1+x)>0, whose derivative is 2[x−ln(1+x)]>0. Since x decreases as M increases, J decreases towards the high-mass end. Thus both its minimum and maximum on a bin are known from endpoint values.

For a bin with t₀<t₁ and shear likelihood bounds S₋,S₊, let P be the normal probability of [t₀,t₁] with the specified calibration mean and positive scatter. Its exact contribution to the normalized mass integral lies between

    (√(2π)/9) P S₋/J_max      and      (√(2π)/9) P S₊/J_min.

Sum positive bins, average the actual paired draws and apply the [joint product budget](360-joint-lens-tail-budget.md). The result includes extreme Gaussian tails and an arbitrarily narrow peak within a mass bin. Intervals shrink to the pointwise smooth response under refinement away from poles. For fixed positive scatter, the finite number of pole-containing bins per measurement has vanishing integrated weight as mesh size tends to zero: κ is strictly increasing and t is continuous. Uniform finite-resolution accuracy for every calibration or finite-precision implementation still requires a measured or certified budget.

**Numerical scope.** The release implements closed-form NFW projections with separate branches below and above x=1, and an exact-equality expression at one. Subtraction of individually large terms close to one can amplify rounding. A rigorous numerical implementation needs outward endpoint enclosures, stable evaluation through that branch and bounded Gaussian probability differences in either tail. Agreement at eight holdouts cannot supply these conditions. The proof bounds the mathematical release profile and the mass integral assuming valid endpoints. No production likelihood, finite-computer certification or observational preference is reported. The existing cosmological assessments stand.

The [referee's synthetic binary64 check](../reviews/2026-12-09-transfer/bulk-source-and-publication.md) found severe cancellation at the two representable neighbors of x=1 in the published branch formulas. The limiting analytic profile is regular there. A mathematical enclosure must be distinguished from a guarantee about the literal upstream floating-point output.

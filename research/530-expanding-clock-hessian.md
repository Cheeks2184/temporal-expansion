# 530 · The expanding clock is not a massless minimal spectator

**LV2/P4.** [Protocol 8458f47](../predictions/clock-acoustic-running.md). Prescribe a smooth flat FLRW torus with scale factor a(t)>0. Use the original two-derivative [induced volume law](131-induced-volume.md), positive fixed Q,W and no independent multiplier deformation. Denote x=c²=−p/ρ in (0,1), F=ρ+p, H=ȧ/a. Thus ρ is proportional to c, ẋ=−6Hx(1−x), F=ρ(1−x). This c is also the rest-frame propagation speed. Dots denote background proper-time derivatives. The result concerns nonzero harmonics, with no perturbed metric.

## Moving the slices

Label each clock level by the proper time T of that level in the background. In the perturbed configuration write φ=φ₀(T), t=T+π(T,y), with y fixed comoving spatial coordinates and μ=φ₀′>0. Require 1+π′>0 and a timelike gradient. Primes denote T derivatives. In these coordinates the pulled-back reference form is μ times a spatial Jacobian J of integral W. Varying the invertible spatial map forces λ to depend only on T. Then the action reduces locally in the space of maps to

    ∫ dT λ(T) [ ∫ d³y a(t)³/b √{(1+π′)²−Aμ²[1−|∇π|²/a(t)²]} − μ W ].

Indeed the pointwise multiplier equation sets J to the positive integrand divided by μ. Near the homogeneous map its nonconstant variation is solvable by a periodic divergence with zero mean. At second order the mean equation constrains the homogeneous displacement. We compute the constrained Hessian by varying the augmented action on linearized tangents. A nonzero harmonic has zero spatial integral, hence no linear variation of the integrated constraint or Q. The induced homogeneous corrections multiply the stationary first variation, using fixed-charge endpoint terms or interior variations. This Hessian does not imply that arbitrarily prescribed zero-mean histories solve both global endpoint conditions.

Put D=λa³/b. The linear terms are D(π′/c+3Hcπ), giving (D/c)′=3HDc on the homogeneous solution, also immediate from D/c=−a³ρ. At quadratic order twice the density is

    D [−(1−x)π′²/c³ + (1−x)|∇π|²/(ca²)
        + 6Hππ′/c + (3Ḣ+9H²)cπ²].

Integrating the mixed term by parts cancels the H² term. With T identified with background time, the result is

    S₂ = ½ ∫ dt d³y a³ F/x [π̇² − x|∇π|²/a² + 3xḢ π²].

The kinetic factor is positive. At constant volume this agrees with [419](419-clock-mode-matching.md) via η=−μπ. The equation has a constant spatially uniform formal solution for Ḣ=0, consistent with a rigid translation in static space. This is not an extra oscillator. When Ḣ≤0 the displayed mass squared −3xḢ is nonnegative before time-dependent normalization.

## Conservation check

At fixed matter time, uᵢ=∂ᵢπ. The rest-frame density and pressure follow by varying the clock gradient at fixed level, then translating the background. Since λ is uniform on that level,

    δρ=−ρ̇π−(F/x)π̇,       δp=−ṗπ−Fπ̇.

The Euler equation F∂ᵢπ̇+∂ᵢδp+ṗ∂ᵢπ=0 holds directly. In δρ̇+3H(δρ+δp)+FΔπ/a²=0 the coefficient of π is 3ḢF by differentiating background conservation. The remaining terms give precisely the action equation. This distinction between rest and coordinate perturbations is essential when x varies.

## Bulk logarithm in one acoustic convention

Use acoustic time t, scale B=a/c, H_B=Ḃ/B and scalar ψ=Zπ where Z²=Fc. Then B³Z²=a³F/x. After a time integration by parts the minimal kinetic action for ψ has potential

    m²=−3xḢ−(Z̈+3H_B Ż)/Z.

Use the corresponding canonical measure and local bulk coefficient of [529](529-clock-acoustic-curvature.md). A time-dependent canonical rescaling includes the conjugate inverse rescaling and boundary generator. This calculation assumes the reduced Gaussian prescription, with no assertion about the full nonlinear measure. The omitted finite number of spatial modes have a one-dimensional smooth bulk heat expansion with no logarithmic coefficient away from endpoints.

In Lorentzian curvature convention R_B/6=Ḣ_B+2H_B². Since H_B=(4−3x)H and d ln(BZ)/dt=(1+3x)H, the local combination is

    R_B/6−m² = (1+6x)Ḣ + (5−3x+18x²)H².

For example at constant nonzero H the polynomial in x is positive. A minimal massless scalar in this same acoustic metric instead has R_B/6 alone. The two coincide in the static limit but generally differ in expansion. Up to Euler and total derivatives the fourth coefficient per matter volume is half the square of the displayed combination times c⁻³. This is scale dependence of an effective action on the prescribed histories. It is neither a density correction obtained by metric variation nor an estimate of a finite vacuum energy. General covariance, variation at fixed physical charges and independent matching terms matter for that next step.

**Judgments.** Conditional proved-math supporting corollary. No measured expansion or growth score changes. A scalar given the same kinetic and potential functions recovers the determinant. The time dependence follows here from the volume postulate and fixed charges. It does not select those inputs or a renormalization condition. P4 remains open.

**Methods.** Compare the effective metric and mass in [Babichev et al.](https://arxiv.org/abs/0708.0561) and one-loop curvature treatment in [de Rham and Ribeiro](https://arxiv.org/abs/1405.5213). The specialization is the fixed-sector polynomial. [Independent check](../reviews/2026-12-11-transfer/expanding-clock-hessian.md).

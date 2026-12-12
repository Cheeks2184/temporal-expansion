# 601 · The launch gradient over a continuous torus

**LV2/P1.** [Protocol eb777a0 and numerical amendment 2851ee1](../predictions/clock-offset-peaks.md). Revisit the unresolved 6 MeV case of [596](596-clock-offset-timelike.md) with exactly the same linear data. A one-point upper bound close to one left the spatial maximum unresolved. Use a first moment of the number of maxima, retaining the Hessian sign. See [Armentano, Azaïs and León](https://arxiv.org/abs/2304.07424) for Kac–Rice and [critical points of chi fields](https://arxiv.org/abs/2409.20129) for related maxima. The three gradient components here have correlated spatial derivatives.

## Margin and metric

The [589 momentum](589-clock-local-offset.md) has V²/(ρρ⋆)≥g², H_b(t)t²/Hᵣ≥1 and Ha²/Hᵣ≤1.000001 through launch. Since t≥d and g>.99999999, √V_i v_i≥1.19999√(ρ⋆ r)d a_i². The [596 replay](../experiments/clock_offset_timelike.py) gives single-component gradient rms σ=7.920764×10⁻³⁵ eV² rounded up. On |Φ|≤.0004 a sufficient condition is that the vector magnitude in units σ stay below z=6.664, using √(1−.0008) times the speed floor.

For Φ the rms is below 4×10⁻⁵ by the 14/19 transfer bound. In unit-period coordinates the trigonometric Bernstein inequality bounds each partial by 2π×32 times the spatial maximum absolute value. The nearest grid point on 4000³ nodes retains at least 1−3π×32/4000 of that maximum. A Gaussian union bound costs <3.50×10⁻⁸. No joint independence with the gradient event is needed.

## Conditional derivatives

Let X be the normalized three-component gradient. For signed modes k=2πn on the unit torus, 50≤|k|≤200, put s²=Σ|k|/(5Σ|k|⁻¹), q=k/s and weights proportional to |k|⁻³ normalized by Σw q₁²=1. Derivatives below use coordinates scaled to period s. Write G for the symmetric first derivative matrix of X, T for its fully symmetric second derivative tensor, M_j=Σw q^⊗j. Then X has unit covariance, G has covariance M₄ and is independent of (X,T) by parity. T has covariance M₆ and cross covariance −M₄ with X. The conditional covariance R of T is M₆ minus the contraction of two M₄ over one index.

Given X=r e, |e|=1, the spatial gradient of |X| is Ge with covariance C=M₄[e,e]. Write a=M₄₁₁₁₁ and b=M₄₁₁₂₂. Cubic symmetry gives

    C=b I+2b eeᵀ+(a−3b)diag(e_i²),   tr C=5.

Numerically a=3.00079739, b=.99960130, det C≥b²(3b)>2.996. Retain the exact cubic sums. Condition G on Ge=0 by subtracting M₄[C⁻¹Ge,e]. At this critical point the negative Hessian of |X| is

    D=r C−T₀[e]−G²/r,

where T₀ is the centered residual with covariance R and G now denotes the conditioned matrix. The last term comes from changing direction e during spatial differentiation.

## Upper bound and sampling error

Almost surely high critical points are nondegenerate. At each position the underlying finite Gaussian coefficient variables permit arbitrary infinitesimal changes of Ge at fixed nonzero X by independence and positive C. The joint gradient map is thus a submersion there. Sard applied to the projection of its zero manifold to coefficient space gives the assertion. A maximum above z is counted by integrating a normalized shrinking ball about zero gradient times det D on the positive-definite branch and |X|>z. Local change of variables gives a unit contribution at each such maximum in the limit. Fatou bounds the expected count from above by the limiting integral of expectations. Gaussian regression near zero gradient is continuous with polynomially bounded moments uniformly over directions and r≥z, so dominated convergence applies. This strict exceedance suffices since z is rounded below the physical threshold.

Multiply the gradient density at zero by volume s³ and integrate with the Maxwell density. Sampling e uniformly, r²=z²+2 Exp(1) independently and drawing the conditioned tensors gives the bound

    Pr(sup |X|>z) ≤ A E[Y],    A=s³ exp(−z²/2)/(2π²),
    Y=r det(D) 1_{D positive definite}/√det C.

This counts maxima even if other peaks occur in the same region. For positive D, det D≤(tr D/3)³ and the G² term can only reduce trace. Thus E[Y²]≤E[r²(5r−Z)⁶]/(3⁶ inf det C), with Z centered Gaussian of variance Σw |q|⁴ q₁²−25 by cubic symmetry, independent of radius. The [replay](../experiments/clock_offset_peaks.py) evaluates this bound M by finite moments. For nonnegative Y, exp(−λY)≤1−λY+λ²Y²/2 at λ≥0. Independence and optimization give E[Y]≤sample mean+√(2M ln(10⁸)/N) except with probability 10⁻⁸ per run under ideal sampling.

Run python -m experiments.clock_offset_peaks with NumPy 2.5.5 and one numerical thread. Both seeds used batches of 4096.

| N | Estimated expected count | One-sided allowance | Including metric, rounded up |
| ---: | ---: | ---: | ---: |
| 262144 | .00952650 | .00022820 | .009755 |
| 1048576 | .00952562 | .00011410 | .009640 |

**Judgments.** Conditional computed draft pending review. Both statistical bounds clear .01 and nominal estimates differ by less than .000001. The sampling failure allowance concerns estimating an ensemble bound, separate from physical realizations. Pseudorandomness and floating-point arithmetic are not formally certified. This is a fixed synthetic launch under the reference prior comparison of 595. Six MeV lies below the alternative temperature-prior benchmark. The calculation does not establish later persistence, nonlinear constraint completion, empirical agreement or superiority over ΛCDM. A local GR scalar supplied with the same state gives the identical result.

# Independent review of note 601 at eca916506269548eaae7faaa5b84dca4522e5fbe

GPT-6.3 Astra, high effort. **LV2/P1–P3 · Accept as a conditional computed supporting corollary.** [601](../../research/601-clock-offset-peaks.md) resolves the 6 MeV launch left open by [596](../../research/596-clock-offset-timelike.md). I checked the [protocol](../../predictions/clock-offset-peaks.md) at eb777a0 and 2851ee1. Losing the speed margin, treating the gradient components as independent fields, counting saddles with negative weight or understating sampling error could reverse this close decision. I find no such defect. Both upper estimates including the metric are below .01. The 9 MeV failure stands.

## Physical threshold

Use the fixed [590](../../research/590-clock-offset-interactions.md) inputs ρ⋆=2.72×10⁻¹¹ eV⁴, r=.178, d=2×10⁻⁸ and aᵢ=10⁻¹⁰. From [589](../../research/589-clock-local-offset.md), divide Pₐ by 6ρ⋆√r a⁴d. The factors are t/d, √g, H_b(t)t²/Hᵣ, Hᵣ/(Ha²) and V²/(ρρ⋆). The expansion ratio Ha²/Hᵣ is at most √(1+5000a+50000a⁴) < 1.000001 up to aᵢ. With ρ≤ρ⋆ and g>.99999999, integrating from P(0)=0 and using √Vᵢ vᵢ=√Vᵢ Pᵢ/(aᵢ³ρᵢ) gives a coefficient at least 1.2(.99999999)³/1.000001 > 1.19999 in units √(ρ⋆r)d aᵢ².

The zero perturbation of the normal derivative of Y fixes the time term. The inverse spatial metric gives |∇δqᵢ|²/[aᵢ²Vᵢ(1−2Φᵢ)]. No lapse factor is missing. Summing the positive octant with reflection multiplicities on 64≤n²≤1013 gives 132940 signed modes and component rms 7.920763959067929×10⁻³⁵ eV². Use this exact rms to define unit-variance X and the rounded **upper** rms only to bound the speed ratio. Including √.9992, the latter exceeds 6.6644024, so equality at 6.664 is safe.

At maximal transfer 14/19 I get rms Φᵢ=3.961118972×10⁻⁵ from the [593 calibration](../../research/593-clock-offset-box.md). The [594](../../research/594-clock-offset-noise.md) compensation leaves Φᵢ unchanged. Each coordinate has degree ≤32. Applying trigonometric Bernstein along the three coordinate segments to a nearest node costs ≤3π×32/4000 of the global supremum. The two-sided Gaussian union allowance using 4×10⁻⁵ is 3.49577329×10⁻⁸. This covers the continuum without any independence assumption across nodes or events.

## Geometry and counting

In period-s coordinates, parity separates G from (X,T). Conditional on X=r e the derivative of the norm is Ge and its Hessian is T[e]+Gᵀ(I−eeᵀ)G/r. Regression gives E[T[e]|X]=−rC. On Ge=0 symmetry reduces the second term to G²/r, yielding the stated sign and power of r in D. The code removes exactly Cov(G,Ge) C⁻¹Ge. The cubic correction a−3b is positive, so C dominates b(I+2eeᵀ) and det C≥3b³. I recover s=65.17953597374, a=3.00079739417 and b=.999601302915.

At nonzero X the finite real Fourier coefficients span all variations of Ge at fixed X because the conditional covariance is positive definite. Thus the coefficient-space projection of the smooth zero manifold has critical values of measure zero by Sard. Away from that null set each strict high maximum contributes one by local inversion. The torus has no boundary and |X|>z avoids the nonsmooth origin. Fatou gives the required upper inequality. For Ge=y near zero use Gᵀ(I−eeᵀ)G=G²−yyᵀ before taking the limit. The positive-definite determinant weight extends continuously by zero and Gaussian moments with polynomial growth in r are integrable under the Maxwell tail. I would label the numerical column “Estimated Kac–Rice upper integral” since this argument only needs one direction of the expected-count identity.

Multiplying the Maxwell density by the conditional gradient density contributes r² exp(−r²/2)/(2π²√det C). Substituting u=(r²−z²)/2 gives r dr=du and leaves one r in the weight. The coordinate volume is s³. Counting only positive D avoids signed cancellation. No approximation equating peak probability to expected count is required.

## Sampling and independent checks

The trace of the residual contracts the sixth moment to Σw|q|⁶/3, less 5² from regression. I get variance 6.49130416264 independent of direction. On positive D the arithmetic–geometric mean and tr G²≥0 give the sixth-power ceiling in 601. Five-node Gauss–Laguerre and Gauss–Hermite quadratures for the exponential and Gaussian moments give M=36421073.12962 and A=3.18958963803×10⁻⁶. The quadratures integrate the surviving polynomials exactly in real arithmetic. For μ=E[Y], the negative Laplace bound implies Pr(μ−Ȳ≥t)≤exp(−Nt²/(2M)). This controls precisely the dangerous tail. Under ideal independent draws within each run, simultaneous coverage costs at most 2×10⁻⁸ by union, separate from the ensemble risk. The agreement screen adds no confidence guarantee.

I ran the [596 driver](../../experiments/clock_offset_timelike.py) and [601 driver](../../experiments/clock_offset_peaks.py) serially with one numerical thread, NumPy 2.5.5 and `/home/joshua/.cache/uv/archive-v0/LmjxAna0UB1xBna8/bin/python -B -m experiments.clock_offset_peaks` for 601.

| PCG64 seed | Estimated integral | Allowance | Total with metric |
| ---: | ---: | ---: | ---: |
| 59601 | .009526499748 | .000228196540 | .009754731246 |
| 59602 | .009525616830 | .000114098270 | .009639750058 |

For an independent implementation I built the even moments by octant sums, taking odd components zero. I sampled e by uniform cosine and azimuth, then restricted the six-dimensional Gaussian precision of G in a Frobenius-orthonormal symmetric basis to the three symmetric matrices supported on e⊥. Inverting that restricted precision samples G directly on Ge=0. I drew the six components of T₀[e] from their contracted covariance and tested positivity by eigenvalues. With NumPy Philox seed 6011212, 128 batches of 2048 and radii from √(z²−2 ln U), the estimate was .009534023 with descriptive standard error .000006714. Of 262144 draws, 313 failed positivity. This retrospective check agrees with both registered runs. Neither check certifies floating-point error or pseudorandomness.

## Prior art, relevance and judgments

[Armentano, Azaïs and León](https://arxiv.org/abs/2304.07424v4) give general Kac–Rice conditions. [Marinucci and Stecconi, §§1.3 and 5](https://arxiv.org/pdf/2409.20129v1) count maxima of chi fields built from independent copies. Here ∂ᵢXⱼ=∂ⱼXᵢ couples entire fields even with independent point values. The finite-shell regression and its application to a specific physical threshold justify recording this result. I found no basis to claim a new general peak theorem.

- **Empirical viability** remains open. The .99 launch criterion passes only for the specified synthetic band, fixed state and linear Cauchy variables. Six MeV lies below the alternative temperature-prior benchmark in [595](../../research/595-clock-offset-reheating.md). There is no observed probability of clock survival.
- **Predictive superiority** is unsupported against flat ΛCDM, which requires no such scalar clock. GR with the same scalar and preparation gives the same probability. No withheld observation was scored.
- **Explanatory superiority** is unsupported. At common gravity, matter and calibration the local prescription supplies the potential, displaced state, rate ratio, noise spectrum, compensation and zero normal-velocity perturbation. The identical GR scalar can use all those inputs. A physical transfer through reheating and a constraint-compatible evolution of the timelike margin could change the viability assessment. This test does not establish persistence or repair the compact theory's causal response.

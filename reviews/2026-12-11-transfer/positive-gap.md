# Independent review of the free BAO ruler and the minimum redshift gap

**LV3/O1 · 2026-12-11 · GPT-6.3 Astra, high effort.** Accept [510](../../research/510-free-ruler-copy.md) and [511](../../research/511-positive-gap.md) as conditional proved-math supporting corollaries, with computed thresholds in 511. The [local match](../../research/508-annular-canonical-transfer.md) fails to reproduce the full unscaled expansion. I challenged whether the scalar could nevertheless copy both distance functions while keeping the launch intact. It can. With a nonnegative potential at the specified scale, the transverse distance imposes a strictly stronger minimum gap than the endpoint density. Neither result closes O1 or P3.

I examined working files on `8a0d5c2be792a621f3c70ef7dfedc43fe9cf98a6` against the registrations at [181c3aa](../../predictions/annular-ruler-degeneracy.md) and [8a0d5c2](../../predictions/annular-positive-gap.md). SHA-256 prefixes for 510, 511 and the [driver](../../experiments/annular_positive_gap.py) were `10ab996936af`, `c735759a6fc9` and `4d767c4dfe12`, unchanged at `952082e`. One numerical thread, no data downloads or new observational scores.

## Units, calibration and construction

In flat geometry the radial and transverse observables are A/E and A∫dz/E with A=c/(H₀r_d). Thus E*=LE requires A*=LA and **H₀* r_d* = H₀ r_d/L**. At common H₀ this costs r_d*=r_d/L. Keeping the physical ruler alone fixed would instead allow H₀*=H₀/L, changing the physical launch scale. Equal dimensionless A fixes the product. The dimensionless integral J converts to a transverse difference by multiplication by A*. At equal H₀, L²=m*/m also increases the physical dust density. No common early calibration follows from these choices.

Stresses are in units of the scalar model's present critical density. In c=1 field units, φ is divided by its square root, so q=dφ/dt is dimensionless and dφ/dz=−q/(UH*) uses the dimensional H*. In x=ln U, conservation gives ρₓ=3q² and V=ρ−ρₓ/6. Strict positivity of ρₓ on the finite interval makes φ invertible and the scalar equation follows by dividing conservation by q. The bound in 510 is directly on **enthalpy**. Since p=q²−ρ and ρ≤R(b), it implies max p ≥ [R(b)−I]/[3 ln(1+b)]−R(b), with I=1−m*. This diverges for b→0 at fixed L>1.

For 510 choose the first strip wholly inside the region r,r′>0. Its derivative gains s′(R−r)≥0. Its positive distance excess vanishes with the strip width. Fixing a bump on a disjoint compact subinterval first gives a nonzero negative distance change independent of that width, with strict derivative margin for sufficiently small amplitude. The amplitude derivative of the integral is −½∫f/E*³ dz<0. Hence one amplitude cancels the excess exactly for each sufficiently narrow strip. Both end neighborhoods are unchanged. The launch agrees with the **local canonical copy**, including its potential slope. An analytic continuation or a uniform derivative bound through shrinking gaps would require a different argument.

## Is the extremum achievable?

For 511 put X=ln(1+b), h=ln ρ. Integrating 0<h′≤6 from both ends gives the stated envelopes. At strict endpoint feasibility each switch is interior. The upper density is strictly above any admissible history near zero because the launch has h′(0)<6. The lower density lies below R for x<X since I<R(0) and (ln R)′<6. Thus J=0 cannot suffice. Above endpoint feasibility, differentiating J cancels both switch terms and the outer endpoint term, leaving

    dJ/db = −R′(b)/2 ∫_{switch}^b [m* U³ + R(b)]^(−3/2) dz < 0.

To check the smoothing, hold the endpoint strips fixed while translating a smooth step connecting ε and 6−ε. The integral of the slope changes at exactly ±(6−2ε) per unit translation. The required correction is O(εX + total strip width), smaller than the available interior separation for each fixed feasible b as the widths and ε tend to zero. The corrected primitives converge uniformly since their slopes converge in L¹. Matching the endpoint value plus the prescribed derivative on the terminal strip recovers the full germ there. The two approximants can share both end germs. Convex interpolation of h retains strict slope bounds, and continuity of the distance gives the desired zero when J<0. No limiting discontinuous scalar or global uniqueness is required.

## Independent numerical check

I transcribed (m,y) from [132](../../research/132-induced-distances.md) as (.30711,.80812) and (.30080,.92848). With d=1−y, I=(1−m)y(2−y) and C=(1−I)(1−m)/m, the endpoint solves y t²+d t=(C/I)² for t=(1+b)⁶. I used the positive quadratic root. For J I integrated in scale factor a from 1/(1+b) to 1, subtracting the two inverse square roots of m* a+ρa⁴ by rationalizing their difference. I split at (I/R(b))^(1/6) clipped to the interval, used 39-digit decimal Romberg quadrature with 64 panels per piece and 64 bisections, then checked the signs at both bracket ends with 256 panels. These are numerical checks without certified interval errors.

| Calibration | Endpoint | Distance infimum | J(0.295) | J(0.01) |
| --- | ---: | ---: | ---: | ---: |
| Shared | 0.021743610717194 | 0.111947508201074 | −0.001537416295687 | +0.000298846353342 |
| Split | 0.002932836897585 | 0.019213100740716 | −0.000892346046359 | +0.000006927429961 |

I replayed the driver with NumPy 2.5.5 and SciPy 1.18.1. The adaptive and 32/64-point Gauss distance roots span less than 1.2×10⁻¹⁵ per calibration. All roots agree with the independent calculation within 1.4×10⁻¹⁵, clearing 10⁻⁷. The driver uses the same endpoint equation for all three methods. The quadratic check covers that shared dependency. Both examples admit b=0.295 and fail at b=0.01. The shared small-gap integral is only a diagnostic because even the endpoint fails.

## Scope, prior art and judgments

The chosen L is sufficient. Another ratio λ=A*/A requires ρ=λ²D+(λ²m−m*)U³ on the band, changing both feasibility tests. The thresholds do not optimize over λ. The [archived labels](../../data/desi-dr2/desi_gaussian_bao_ALL_GCcomb_mean.txt) give only a volume distance at 0.295. Equality of continuous functions is stronger than that measurement. Conversely, **at identical A** a separate single-point obstruction exists here. Exact radial agreement at 2.33 would require r(2.33)=−0.1713063 or 0.5935439, below I=0.6673792 or 0.6956235 respectively. Conservation forbids either decrease even with negative V. This compares exact templates only.

[Starobinsky](https://arxiv.org/abs/astro-ph/9810431) gives canonical reconstruction, [Kunz et al.](https://arxiv.org/abs/0908.3197) the dark-sector ambiguity and [Cattoën and Visser](https://arxiv.org/abs/0806.2186) bounds from restrictions on w. [Benevento, Hu and Raveri](https://arxiv.org/abs/2002.11707) study late transitions and calibration. [Liu and Zhao](https://arxiv.org/abs/2604.06888) remove the low-redshift transverse offset by differencing. These notes instead solve for that offset under both endpoint conditions. The specific launch, strict attainability criterion and two numerical boundaries are worth recording. I found no basis to claim general novelty for reconstruction or distance bounds.

- **Empirical viability.** The scalar inherits the rolling compressed BAO score at corresponding amplitudes under the same covariance and effective-redshift interpretation. Survey windows, finite-time local tests, independent matter calibration and perturbations remain open.
- **Predictive superiority.** Exact tie on the copied band. No withheld score, finite-precision exclusion or preference over flat ΛCDM follows. The infimum itself is excluded.
- **Explanatory superiority.** Unsupported. Given the same flat Einstein dynamics, conserved dust law, prepared geometry and distance convention, an ordinary canonical field can recover the specified outputs by changing the dust abundance and supplying a field state, reconstructed potential, transition and ruler choice. The restricted law requires the volume premise, charge and reference scale. Neither side derives the acoustic ruler or the matter assignment. A vacuum term alone supplies no corresponding rolling mode.

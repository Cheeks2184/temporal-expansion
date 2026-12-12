# 710 · A spatially uniform Gaussian clock preparation

**LV2/P1 and P4.** [Protocol 08ea2ec](../predictions/clock-quartet-gaussian.md). At [709](709-clock-quartet-band.md)'s n=64 use the same zero-mean Gaussian fluctuations in all tests, invariant under translations, reflections and cubic rotations. Ask at each fixed center for separate .99 probabilities of the field and rate intervals and of a future timelike filtered gradient. No simultaneous spatial guarantee. See [Weedbrook et al.](https://arxiv.org/abs/1110.3234) for Gaussian covariance and squeezing and [642](642-clock-resolution-evolution.md) for a distinct scalar preparation.

Let d,u,g be standard deviations of the averaged displacement divided by μ/(5H), rate perturbation divided by μ, and each physical gradient component divided by μ. Put h=K/H, q=Φ⁻¹(.995), C=5Hc/(2μ²h³), where c is the commutator magnitude in 709. For each nonzero signed harmonic use t=|k|/K and weights w proportional to its squared filter coefficient, summing to one. Angular brackets here denote this weighted sum.

Translation symmetry separates inequivalent wavevector pairs and assigns equal variances to their real sine and cosine coordinates. Write v for each normalized field-mode variance times the total squared weight before normalization. Then

    d²=⟨v⟩,    u²≥C²h⁶⟨1/v⟩,    g²=h²⟨t²v⟩/75.

The inequality is modewise uncertainty using [705](705-clock-quartet-uncertainty.md). Equality holds for independent pure squeezed pairs with zero symmetric field-rate covariance, extended by arbitrary independent compatible spectator states in canonical coordinates. This counts the two real modes once each. Neither entangling the spectator nor a field-rate shear lowers the bound. The two intervals demand d,u≤1/q. Constant v gives the exact two-interval optimum h≤(1/(Cq²))^(1/3)=12.918834 approximately.

The two-interval Gaussian product also appears in [Lin et al., Table III](https://arxiv.org/pdf/2605.04484v2).

## Timelike reading

Rate and gradient at a center commute by parity. Their symmetric cross-covariance vanishes by reflections and cubic symmetry makes the gradient isotropic. The probability is therefore

    P(u,g)=∫₀^∞ √(2/π) s² exp(−s²/2) Φ((1−gs)/u) ds.

For any λ≥0, Cauchy and the displacement cap imply

    75g²/h² ≥ (Ch³/u)² ⟨√(t²+λ)⟩² − λ/q².

Equality is possible at the corresponding rate variance with v proportional to 1/√(t²+λ), normalized to d=1/q. At h=11.80 and λ=.08 this gives u=.302197, g=.156843 and P=.99006769. The same normalized v at smaller h decreases both u and g. For monotonicity in u one must account for the negative numerator tail. Alternatively hold u fixed at the witness value by adding independent Gaussian momentum noise at each mode, which leaves d fixed and decreases g. This proves feasibility for all smaller h.

At h=11.85 partition Ch³q≤u≤1/q into 400 cells. Use the largest u in each cell in the lower bound for g and maximize that bound over zero and 161 log-spaced λ from 10⁻⁵ to 10³. This remains valid at larger h. For each Maxwell interval of width .002 through ten take its left endpoint, the lower g, and the lower u for a positive numerator or upper u otherwise. Weight by the exact Maxwell interval mass, adding 10⁻¹² for the remaining tail. The largest numerical upper sum is below .989301. Thus the relative gap is below .43%. Both tests pass at 1 and 10 and fail at 20, 100 and 10⁶.

Run python -m experiments.clock_quartet_gaussian with NumPy and SciPy. The [driver](../experiments/clock_quartet_gaussian.py) checks both the witness and an exploratory optimized boundary near 11.80422 by integrating instead over the normal rate with the Maxwell CDF. The integrals agree within 10⁻⁸. The upper sums are floating-point computations, without directed rounding. Neither exclusion relies on optimizing the witness.

## Epoch dependence and cost

At fixed n the inverse of C scales as μ²Z/H⁴, proportional to a¹⁴/√(1+x) on the ideal radiation history of [165](165-restricted-early-interactions.md). The field and rate limit thus grows initially as a^(14/3). Without the displacement requirement the minimum ug is Ch⁴⟨t⟩/√75, attained with v proportional to 1/t and freely adjustable overall scale. For the rate interval and timelikeness alone the boundary therefore scales as C^(−1/4), initially a^(7/2). Requiring all three selects a crossover controlled by the displacement cap. These are instantaneous optimizations, with no implied transport of one state.

**Judgments.** Conditional computed supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-quartet-gaussian.md). Neither a sky measurement nor an instability follows. The calibration, filter, canonical prescription, Gaussian symmetries and squeezing are supplied. GR with the matched scalar gives the same test and ΛCDM has no such dark rate. No predictive or explanatory advantage follows. A state that propagates through the radiation epoch and has a controlled stress is still needed.

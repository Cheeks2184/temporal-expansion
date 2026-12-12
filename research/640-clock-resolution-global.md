# 640 · Incompatible clock criteria without a state prior

**LV2/P1 and P4.** [Protocol fff14fe](../predictions/clock-resolution-global.md). Use [638](638-clock-resolution.md)'s fixed homogeneous background, fixed zero mode and linear canonical quadratures at an arbitrary chosen x in [1.25,1.5]. Test either filter separately in any normal quantum state of the active modes, including mixed states and states entangled with spectators. No moment assumption or spatial symmetry of the state is needed. We use the projection probability inequality of [Miyadera and Imai](https://arxiv.org/abs/0707.4450).

## Two necessary criteria

Let A_i=μ+u_W at grid point i. Take the uniform periodic grid with the smallest even side count above 8ℓH. All A_i commute. Their spatial average is exactly μ as an operator because all nonzero Fourier indices in the filter have magnitude ≤4ℓH/(2π), far below aliasing. Require probability ≥.99 that **all** A_i are positive. Also require probability ≥.99 at **each** point of A_i>|G_i| in a separate joint measurement at that point. Here G_i denotes the gradient vector. Different settings can use identically prepared copies.

First sharpen the homogeneous rate bound. For a≤1.5b the integrated field estimate in [624](624-clock-thermal-recovery.md) gives (t/d)⁵≤1+(3.75/.998)(a/d)⁴, hence t/d<1.000001. Use H_b(t)t²/Hᵣ≤1.001, Ha²/Hᵣ≥.9 and V²/ρ≤ρ⋆ in 589's force equation. Integration from rest bounds P by 1.34 ρ⋆√r d a⁵. Since ρ≥.99999ρ⋆,

    μ ≤ 1.35√(ρ⋆r)d a² < .0044 H².

Set T=.02H². On the all-positive event fewer than a fraction μ/T of the rates can exceed T. Therefore averaging over sites, the probability of A_i in [0,T] is at least .99−μ/T. At each point the joint local test implies that the probability of |G_i,1|≤T is at least the preceding local interval probability minus .01. For **any** grid translation i↦j there must be a pair with

    Pr(A_i in [0,T]) + Pr(G_j,1 in [−T,T]) ≥ 1.97−2μ/T > 1.53.

Only the averaged inequality is needed. These probabilities use different settings, with no simultaneous event assigned to the pair.

## A translation with appreciable commutator

Translate along axis one by the grid offset nearest .72/H. Its physical length d_s satisfies .657<d_s H<.783 since grid spacing is below 1/(8H). By the same canonical mode sum as 638, the absolute commutator in units of i is

    c = |Σ_k W_k² k₁ sin(k₁ d_s)|/(ℓ³ Z).

The contributions are nonnegative up to 4H since 4×.783<π. Up to 2H the sine chord bound gives k₁ sin(k₁ d_s)≥.4 k₁²/H. On each complete radial shell cubic symmetry replaces k₁² in the sum by k²/3. In H units, [a,b]⊂(0,2] therefore contributes at least

    c/H⁴ ≥ .999×.4×a² [(b−10⁻⁶)³−(a+10⁻⁶)³] min W²/(18π²)

using the cell count of 638. For the sharp cap take [.75,1]. For Gaussian smoothing take [.5,1] and (1,1.5] with lower powers exp(−1), exp(−2.25). Shrinking the annuli allows half-open boundaries since cells intersecting the shrunken interior have centers strictly inside each shell. Both lower bounds exceed .00070.

## Concentration

For two finite linear quadratures with this nonzero scalar commutator a symplectic change of basis reduces the pair to position and momentum with effective Planck constant c, plus spectator modes and an irrelevant displacement. For the interval projections P,Q one has ‖P+Q‖≤1+‖PQ‖ by taking the row operator (P,Q) and bounding the off-diagonal blocks of its adjoint product. On the one active factor the product norm is bounded by the Hilbert–Schmidt norm of the truncated Fourier transform, √(2T²/(2πc)). Tensoring with the identity preserves the operator norm. Hence the probability sum is at most

    1+T/√(πc) < 1.427.

This contradicts the lower bound. The proof neither replaces a field by a classical random process nor assumes compatible gradient measurements across space. [639](639-clock-resolution-mixture.md) illustrates how one-point reliability alone can evade the conclusion, at the expense of the commuting rate test.

**Judgments.** Conditional proved-math supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-resolution-global.md). The two operational requirements cannot both hold at this resolution on the stated linear background even with arbitrary non-Gaussian fluctuations. The test uses many sites, repeatable ensembles and a fixed spatial mean. It is not a realizable early-universe measurement proposal. Temporal smearing, dynamical geometry, a fluctuating zero mode, nonlinear observables and a purely classical cosmological clock require separate analyses. The same limitation applies to the matched local GR scalar with the same state space. No empirical exclusion or explanation of the measured causal cone follows.

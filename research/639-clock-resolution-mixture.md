# 639 · A non-Gaussian state separates local probability from global orientation

**LV2/P1 and P4.** [Protocol df070f3](../predictions/clock-resolution-mixture.md). Retain the one-time perturbation theory in [638](638-clock-resolution.md). Use the [Fejér kernel](https://chandra.ie.cuhk.edu.hk/courses/Signals-Systems/Lecture_Notes.pdf#page=50) for a finite Fourier construction and the displaced Gaussian states of [Weedbrook et al.](https://doi.org/10.1103/RevModPhys.84.621). All state choices are made separately at each selected time.

## A common state for two measurements

For every nonzero real mode through 4H take a centered pure Gaussian with independent q and u in its Wigner law and variances 1/(2kℓ³Z) and k/(2ℓ³Z). These saturate the canonical uncertainty regardless of the potential curvature. This is a choice of widths, without a ground-state claim. Each filtered fluctuation u_W or G_i has point variance at most 2.2 H⁴. Indeed each sine-cosine pair gives the signed-mode sum with weights ≤1 and k_i²≤k². Bound k by 4H and count cells in the sphere of radius (4+10⁻⁶)H, giving 2(4+10⁻⁶)³/(6π² Z)<2.2.

Let u have a coherent displacement, leaving q unchanged. In physical coordinates X define

    t=32 X₁/ℓ−θ   modulo one,    N=65536,
    F_N(t)=|Σ_{j=0}^{N−1} exp(2πijt)|²/N,
    u_shift=1000 H²[1−F_N(t)].

Mix uniformly over θ in [0,1]. This positive density operator is translation invariant with zero displacement mean. The spatial integral of the shift vanishes in each realization. The lowest nonzero dimensionless wave number is 64π>200, outside [637](637-clock-thermal-uncertainty.md). The largest physical one is below H since ℓH>1.60×10⁷. Thus the sharp filter retains the whole shift, and Gaussian smoothing convolves F_N with a wrapped Gaussian of standard deviation 32/(ℓH)≤2×10⁻⁶. The truncation at 4H does not affect this convolution.

As 0≤F_N≤N with mean one, the added mean kinetic density is at most Z 10⁶ H⁴ N/2. With Z<1.001, H≤1.01Hᵣ/(1.25b)²<10⁻¹⁵ eV, this is below 2×10⁻³⁹ρ⋆. This budget counts the added displacement, not an absolute vacuum energy.

## One position

Except on phase fraction .007, the distance of t to an integer is at least .0035. Even at distance .003, F_N≤1/(4N×.003²)<.424 from the sine quotient. A Gaussian convolution excursion above .0005 has probability at most 2 exp(−250²/2), multiplied by at most N in the average. Thus both filtered shifts exceed 500 H² on the good phases. Conditioning on phase, if each of the four commuting quadratures fluctuates by less than 100 H² in magnitude, the rate exceeds the gradient length. Chebyshev and a union bound give failure at most

    .007 + 4×2.2/100² = .00788 < .01

at any chosen position, for either filter. A Gaussian state with exactly the same first and symmetrized second moments exists by replacing the random displacement coefficients by centered jointly Gaussian ones with their actual covariance. The Gaussian obstruction still applies to that state. The covariance alone does not imply the probability ceiling for arbitrary states.

## Many positions

Even at two prescribed positions, the sharp-filter rate operators commute and the probability both are positive exceeds .984 by the marginal bound. This does not assert that each location's full gradient and the other location's rate commute. Test only the sharp-filter rates on 10N evenly spaced positions along one phase period. For every translate one point has distance ≤1/(20N) to the peak. There F_N≥.9N by the sine quotient. Since μ< H² on the interval, the conditional total mean rate there is below −500 N H². The conditional probability that all the rates are positive is bounded by 2.2/(500N)²<3×10⁻¹⁵ using that one position. Integration over translates preserves the bound. Thus even a commuting necessary condition for a global clock fails.

**Judgments.** Conditional proved-math supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-resolution-global.md). Each one-point probability passes by allowing a small region of large negative rate in each displaced component. This defeats a distribution-free local inference while retaining a global obstruction in the example. The phase distribution, anisotropic structure, energy scale and displacement are supplied artificially. There is no state generation or time evolution claim. A detector with time averaging needs a separate analysis. No empirical preference or derivation of cosmic time follows.

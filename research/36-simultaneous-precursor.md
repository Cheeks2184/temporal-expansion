# Do all lattice sites respond during one early interval?

The [original impulse test](02-causal-propagation.md) supplied an interval separately at each site. Test whether one interval suffices for all sites and whether fixed sensitivity still gives finite detectable range. Keep the infinite conservative nearest-neighbor chain, release a displacement A > 0 at the origin from rest, and put x = Ωt, Ω² = κ/m, d = |n|. The Bessel solution is established. [Schrödinger (1914)](https://doi.org/10.1002/andp.19143491405)

The Laplacian has Laurent symbol z⁻¹(z−1)². Its jth power has coefficient zero at d > j and otherwise (−1)^(j−d) times C(2j,j−d). The [Lean theorem row_pascal](../formalization/Lattice.lean) verifies the signed even row of a zero-extended Pascal triangle for all integer sites. Identifying Pascal's recurrence with factorials and evaluating the infinite time series are written mathematical steps.

In the convergent operator cosine series divide by A and set j=d+k. The result is the alternating sum with positive magnitudes
$$
b_k=\frac{x^{2d+2k}}{k!(2d+k)!},\qquad b_{k+1}/b_k=\frac{x^2}{(k+1)(2d+k+1)} .
$$
On 0 < x ≤ 1 these decrease to zero, strictly after the first pair even when d=0 and x=1. Consequently b₀−b₁ < uₙ/A < b₀−b₁+b₂. At the exceptional endpoint the first lower bound is zero but the strict remainder is positive (indeed u₀/A > 2/9). Thus every site responds at every time in one common interval. The long-wavelength acoustic speed ℓΩ still describes the dispersion slope.

For d ≥ 1 termwise differentiation gives alternating magnitudes 2(d+k)bₖ/x. Their consecutive ratio is the preceding ratio times (d+k+1)/(d+k), at most 2/3 here. Thus each off-origin displacement increases strictly throughout the interval. This supplies the first-crossing interpretation for a threshold. The origin is excluded from the monotonicity statement.

For any fixed horizon X=ΩT, even beyond the early interval, sum absolute terms using (2d+k)! ≥ (2d)! (2d+1)^k. Uniformly to T,
$$
|u_n|/A\le\frac{X^{2d}}{(2d)!}\exp\!\left(\frac{X^2}{2d+1}\right)\longrightarrow0
\quad(d\to\infty).
$$
At any finite horizon a fixed positive absolute threshold therefore admits at most finitely many detectable sites. The [rational replay](../experiments/chain_precursor.py) with threshold A/10⁶ certifies precisely sites −4 through 4 at x=1. The first crossing at site four lies strictly between 11301971/16777216 and 22603943/33554432 in dimensionless time. The factorial upper bound excludes every farther site throughout that interval. The calculation assumes instantaneous displacement readout, calibrated amplitude and zero noise. A bounded measurement error ε widens each displacement interval by ε before thresholding. No experiment or fundamental signal velocity is inferred.

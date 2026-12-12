# 559 · Removing a separable velocity response from pointwise power

**LV3/O1.** [Registration b185faf](../predictions/cold-radial-ratio.md). Assume known geometry and the plane-parallel linear redshift model with constant β=f/b≥0 and an independent identically distributed radial displacement per tracer. After exact shot-noise subtraction, each distinct pair acquires the squared modulus of the characteristic function. Restrict to nonzero response. With x=1/k² and y=k_parallel² this gives

    P(x,y)=A(x) D(y) (1+βxy)²,    0≤xy≤1.

A includes bias and the real-space spectrum. Both nuisance functions are positive. [Seljak and McDonald](https://arxiv.org/abs/1109.1888) treat more general phase-space statistics. Correlations of displacements with environment or pair separation can invalidate the assumed factorization.

## A finite degeneracy and its removal

Choose x₁>x₂>0 and y₁>y₂≥0, x₁y₁≤1. Form the positive square root of the cross ratio P₁₁P₂₂/(P₁₂P₂₁). Then

    R−1 = β(x₁−x₂)(y₁−y₂) / [(1+βx₁y₂)(1+βx₂y₁)].

The derivative has the sign of 1−β²x₁x₂y₁y₂. The branch [0,1] is injective. With y₂>0 distinct positive values β and β′ give identical R exactly when ββ′ x₁x₂y₁y₂=1. Equality of cross ratios is sufficient to match all four powers since the entrywise quotient of the two Kaiser power matrices is then rank one with positive factors. The required relative column ratio can even be obtained from two Gaussian displacement laws. Their power damping ratio is exp[−(s²−s′²)y], with the variance difference arbitrary. Absorb the overall factor and two row weights into the two spectra. The unknown functions are essential to the ambiguity.

With y₂=0 the ambiguity vanishes. In that case β=(R−1)/[y₁(x₁−R x₂)]. For three distinct strictly positive columns, matching both ratios would require two different reciprocal products for one ββ′, also impossible. At β=0 every ratio is one and no other finite β gives that result. These results determine only β. Known bias would fix f. A known matter spectrum plus a transverse power at zero radial wavenumber could fix positive bias. A finite set of strictly positive radial wavenumbers alone can allow a common rescaling of bias and growth even at fixed matter power, because an independent displacement can attenuate all sampled columns equally. See the [review construction](../reviews/2026-12-12-transfer/cold-radial-ratio.md). Small spacings and very large β can make the inversion ill conditioned.

## Failure under a known average

Take β=0 and two positive radial columns. In only the first row of the lower-y column let the measurement mix fraction ε of the higher-y power. Then

    R_obs²=1/[1−ε+ε D(y₁)/D(y₂)].

For Gaussian damping this exceeds one and mimics positive β for sufficiently small ε. The mixing is invertible for ε<1 in the noiseless four-bin example. One must undo it or forward model it. A known window does not leave the raw ratio invariant. Even without mixing, unknown geometry changes which points share k. Measurement noise inside the ratio also requires its own likelihood.

[Blake et al., §2 and Fig. 1](https://arxiv.org/pdf/1108.2637) convolve models with individual WiggleZ region windows and correct the stacked display using the best-fit unconvolved/convolved ratio. That display cannot serve as independent pointwise input. The [535 compression](535-wigglez-growth-geometry.md) likewise supplies neither these powers nor their window response. No new observations have been scored.

**Judgments.** Conditional proved-math supporting corollary after independent challenge. The cancellation is available to both backgrounds at fixed geometry. It removes a specified nuisance from an ideal statistic under strong independence assumptions. It supplies neither a new physical law nor evidence for viability or predictive preference. A usable replacement must identify the needed information from windowed powers with calibrated covariance and test factorization.

# 541 · A regular growing boundary controls dust and Weyl transfer

**LV2/P2.** [Protocol f496a27](../predictions/acoustic-growing-bound.md). Use the [539](539-acoustic-dust-feedback.md) Einstein system at β=0 with the same rounded dust plus rolling background continued to a→0. This is a mathematical continuation, not the hot early universe. Compare to smooth growth with identical H and identical limiting normalization. Unlike the zero launch of [540](540-acoustic-dust-growth.md) the incoming clock is determined by regularity. Compare the dust-frame equations of [109](109-finite-growth.md) and [513](513-finite-mode-copy.md).

## Regular solution

Use primes for d/d ln a throughout this note. Write K=k/H₀≥150, q=k/ℋ, n=−Ḣ/H², b=3Ω_m/2 and f=3Ω_dark(1−x)/2 so n=b+f. Use D for the comoving dark density divided by enthalpy, M for dust comoving contrast, P=−k²u_m/ℋ and z=ℋ(u−u_m). With R=q²+3b the equations become

    M′=P+3fz,       P′=(n−2)P+bM+fD,
    D′=P−9xD−Rz,    z′=−nz+xD.

The smooth pair drops 3fz and fD. The normalized Weyl potential with no slip is W=(M+fD/b)/a, compared with W_s=M_s/a. These variables keep the relative velocity regular before horizon entry.

For each fixed K the coefficients are analytic in a at zero since q²=K²a/(a³H²/H₀²). At zero f=0, b=n=3/2, x=1. The dust matrix has eigenvalues 1 and −3/2. The homogeneous dark block has negative trace and positive determinant. Hence the analytic branch with M/a,P/a→1 exists and is unique. In detail set the eigenvector at order one by solving the two dark rows, then at integer order j≥2 invert jI minus the limiting matrix on the lower-order convolution. The inverse norms are bounded uniformly in j for fixed K. A convergent majorant follows by choosing radius r small enough that this bound times the sum of nonconstant coefficient norms weighted by r to their orders is below one. Apply the same construction to the smooth pair. This selects regular analytic data, without assuming a uniform small-a series radius in K.

## Uniform estimates

On 0<a≤1, x≥0.85, q≥K√a by monotonicity of a³H², and

    f/b = (0.69/0.31) a³ √(x/0.85)(1−x) ≤ 0.428 a⁹,
    f ≤ 0.642 a⁹.

Here 1−x≤3a⁶/17. In variables (M/a,P/a) the homogeneous dust matrix has logarithmic infinity norm max(0,n−3+b)=0. Thus the smooth pair is bounded by one. Bootstrap the full normalized pair by 1.01 and the shifted norm

    E²=D²+(R/x)(z−P/R)²,       E≤5√a/K.

Both hold strictly near zero for each K. Since R′/R=2n−2−9b/R, differentiating E cancels the skew exchange. D has damping 9x, and the shifted velocity has damping n−(ln(R/x))′/2=1−3(1−x)+9b/(2R)≥0.55. Its forcing is −[P′+(n−R′/R)P]/√(Rx). Hence, also in the upper derivative sense at zero,

    E′≤−0.55 E + |bM+fD+(9b/R)P|/√(Rx).

The numerator is bounded by [4.5×1.01+0.642×5/150]a, using 9b/R≤3. Integrating from the past gives E<4.74√a/K. Also |z|≤1.01a/R+E/√R≤6.01/K². Variation of constants for the normalized dust pair therefore bounds its difference from smooth growth by

    ∫₀ᵃ (f/t)(|D|+3|z|) d ln t
      ≤ 0.642 [5/(8.5 K)+18.03/(8 K²)] < 0.00259.

This closes both bootstraps by continuity. No uniform large-q approximation was used.

For the direct Weyl term improve the forcing by using 9b/R≤min(3,13.5/(K²a))≤√40.5/(K√a). The same integration yields

    E ≤ [(1.5×1.01+0.642×5/150)√a/1.05 + 1.01√40.5/(0.55 K)]/(√0.85 K)
      < (1.59√a+0.085)/K.

Thus |W−W_s|≤0.00259+0.428 a⁸ E<0.0074 throughout. These are absolute normalized errors. They need not be fractional errors relative to a late observable.

**Judgments.** Conditional proved-math supporting corollary. The bounds pass the three 0.01 criteria in a dust continuation of the undeformed branch. Smooth growth is an approximation to the same background, not an additional ΛCDM fit. The proof provides no empirical ranking or independent origin for the rolling scale. Radiation, neutrino stresses, physical preparation and momentum cutoff are indispensable for transfer to observations. A matched dark scalar with the same closure and regular mode ties this test.

**Boundary challenge.** The [independent Frobenius check](../reviews/2026-12-12-transfer/acoustic-growing-bound.md) found a dark exponent (−21+√153)/4. Its dust and normalized Weyl perturbations vanish toward the endpoint because the dark enthalpy fraction is O(a⁹). Requiring regular dust and finite Weyl alone therefore does not select this growing branch. Full-state regularity matters.

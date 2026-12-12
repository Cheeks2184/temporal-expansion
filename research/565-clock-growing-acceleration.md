# 565 · A growing perturbation selects the positive short-scale sign

**LV2/P2.** [Protocol 8f22b07](../predictions/clock-growing-acceleration.md). Use [541](541-acoustic-growing-bound.md)'s regular branch in a mathematical dust past. Evaluate the quadratic coefficient of [564](564-clock-volume-general.md), conditional on a differentiable family with these first variations. The limit is taken after differentiation at zero amplitude. It is neither a physical ultraviolet extrapolation nor a statement of uniform finite-amplitude stability.

## Scalar reconstruction

Use M,P,D,z,b,f,n,q,K,R of 541, with g=x=−w, R=q²+3b and primes now d/d ln a. Write R₃ for intrinsic curvature. For a real cosine use the following amplitudes, with quadratic spatial averages carrying a common factor 1/2,

    ℓ=−gD,       L=q²z−P,      t/H=L+3bz,
    |Σ|²/H²=(2/3)L²,      |v|²=q²z²,      R₃/H²=4(bM+fD−L).

The lapse follows from the dark Euler equation. In longitudinal coordinates the divergence of the dark velocity in H units is L. Only the traceless longitudinal velocity gradient contributes to shear. The slicing shift to the dark rest frame gives spatial conformal perturbation −Φ−ℋu, with q²ℋu=L. Thus the Poisson constraint of [539](539-acoustic-dust-feedback.md) gives the stated curvature. Dust density on this slice is M+3z. The linear Hamiltonian constraint then gives R₃/(4H²)+t/H=b(M+3z)+fD. Independently ℓ′=g t/H−3(2+g)ℓ follows from the D equation. The tilt velocity is a sine with the same mean-square factor as a cosine.

## Short-scale comparison

On every fixed late interval 0<a_min≤a≤1,

    J=q² ΔA_V/(H² overline(M²)) = b²/3 − (b/2)(P/M)² + o(1).

Here the denominator uses the actual linear wave in space. The first term comes from curvature-lapse covariance minus lapse-gradient energy. The second comes from dust kinetic energy and stress at fixed rest mass. In the limit P/M tends to the smooth logarithmic growth rate. Its strict upper barrier √Ω_m from [543](543-smooth-second-order.md) implies positivity at fixed finite a. In exact EdS the two leading terms cancel.

To see the required accuracy, start at a_i=K⁻² for large K. On [a_i,1], R is comparable to K²a, with bounded logarithmic derivatives through second order. The estimates of 541 give M,P,D=O(a), z=O(K⁻²), and Rz=O(a). Thus the first derivatives of M,P,D,z are O(a) and the second derivatives of M,P are O(a) directly from the equations. Set

    d₀=bM/(gR),     z₁=−(d₀′+9g d₀)/R,    z₀=P/R+z₁.

The first two derivatives of d₀ and d₀ itself cost O(a/R). Both z₁ and its first derivative are O(a/R²). The pair d₀,z₀ solves the D equation with the actual P exactly. In the z equation its residual is

    z₀′+n z₀−g d₀ = [fD+9bP/R]/R + z₁′+n z₁,

using R′/R=2n−2−9b/R. For e²=(D−d₀)²+(R/g)(z−z₀)² the skew terms cancel as in 541. The residual gives

    e′ ≤ (−.55+C f/√R)e + C a/R^(3/2).

Since f=O(a⁹), f/√R=O(1/K) uniformly. For sufficiently large K take damping .525. The initial error is O(K⁻²). At fixed late epochs its contribution is O(K^(−3.05)), and integrating the remaining O(K⁻³ a^(−1/2)) forcing gives O(K⁻³). Consequently q²ℓ=−bM+O(K⁻¹) and L=O(K⁻²) there. Smooth growth follows by the same variation of constants as 541 with the vanishing forcing bounds, including the interval below a_i. The smooth M is positive and bounded away from zero on the fixed late interval. Substitution in 564 proves the limit. It supplies no explicit finite threshold on K.

## Registered finite checks

Run python -m experiments.clock_growing_acceleration with SciPy. The [driver](../experiments/clock_growing_acceleration.py) integrates the four variables divided by a, launched at (1,1,5/59,2/59). Compare a_i=10⁻¹¹ and 10⁻¹³ with relative tolerances 10⁻¹⁰ and 10⁻¹², absolute tolerances a million times smaller. J uses the entire quadratic expression.

| K | z=1 | z=.5 | z=0 | Largest absolute residual from leading expression |
| ---: | ---: | ---: | ---: | ---: |
| 150 | .01099314 | .01334063 | .00893509 | .00006330 |
| 300 | .01094566 | .01331703 | .00893021 | .00001582 |
| 600 | .01093380 | .01331113 | .00892897 | .00000396 |

All nine signs are positive. All residuals clear .0025 and maximum numerical movement is below 6×10⁻¹³ against .00001. This is convergence evidence at the specified points. A small positive shift relative to the homogeneous acceleration is not a prediction that acceleration itself is positive.

**Judgments.** Conditional proved-math and computed supporting corollary after [independent challenge](../reviews/2026-12-12-transfer/clock-growing-acceleration.md). A regular growing boundary supplies a choice missing in the free-slice examples of 562–563. Dust and rolling matter are both indispensable in the calculation. A GR fluid with the same charge law and preparation ties it. Flat ΛCDM lacks a preferred dark clock and requires an explicit slicing prescription for a comparison. No held-out observation, empirical gain or underlying selection of scales follows.

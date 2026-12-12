# Independent review of 565 · Regular growing clock-volume acceleration

**LV2/P2 · 2026-12-12 · GPT-6.3 Astra, high effort.** I checked [565](../../research/565-clock-growing-acceleration.md) at `0e9cfc00ecdd0abdb5fd971a433f2f8198c284e5` against [registration 8f22b07](../../predictions/clock-growing-acceleration.md). **Accept as a conditional proved-math supporting corollary with computed finite checks.** A surviving incoming wave, wrong clock projection or missing dust mass correction could overturn the sign. I found no blocking error. The conclusion concerns the quadratic coefficient at equal physical volume, charge, label volume and dust rest mass, conditional on a regular family realizing the linear mode.

## Projection independent of the Hamiltonian check

Use primes for d/d ln a and T=t/H. In longitudinal gauge the dark congruence has expansion perturbation in H units L−3(Φ′+Φ). Changing the leaf by the conformal time displacement −u adds 3nℋu from the derivative of the background expansion. The [539](../../research/539-acoustic-dust-feedback.md) momentum constraint gives Φ′+Φ=fℋu+bℋu_m. Hence T=L+3bz. The trace-free expansion is H L times the longitudinal trace-free projector, whose squared norm is 2/3. The relative speed amplitude is k|u−u_m|=q|z|. Its sine has the same mean square as the density cosine.

The induced spatial metric has conformal perturbation ζ=−Φ−ℋu. Thus R₃/(4H²)=q²ζ=bM+fD−L, with **minus** L. The dust density shifts from M−3ℋu_m to M+3z. Adding T gives the required Hamiltonian source b(M+3z)+fD. Dark Euler gives ℓ=Φ−∂ηu−ℋu=−gD. Since g′=−6g(1−g) and D′=−T−9gD, its derivative is gT−3(2+g)ℓ. These checks use both the momentum constraint and the slicing change. The driver's Hamiltonian assertion alone would only test an algebraic identity.

## Preparation and uniformity

At fixed K the two incoming dark coefficients obey 10D₁+(9/2)z₁=1 and (5/2)z₁=D₁, giving 5/59 and 2/59. The dark polynomial λ²+10.5λ+18 admits a divergent mode with λ=(−21+√153)/4. Its dust forcing is O(a^(9+λ)), so dust normalization and a bounded metric would admit it. Full-state regularity in [541](../../research/541-acoustic-growing-bound.md) excludes it. The finite launches approximate this branch. The series at zero need not have a K-independent radius.

On a≥K⁻², the bounds |D|≤5√a/K, |z|≤6.01/K² and |M|,|P|≤1.01a give Rz=O(a) since K²a≤q²≤K²a/.31. Differentiating M′ and P′ once requires only first derivatives of D,z, both O(a). In particular a second derivative of the fast variable D is unnecessary. This suffices for d₀ through two derivatives and z₁ through one. The residual of z₀ has sign +9bP/R² since R′=(2n−2)R−9b. Its fD/R term must be split using D=d₀+(D−d₀) before taking the norm.

In the scaled velocity error √(R/g)(z−z₀), the damping is 1−3(1−g)+9b/(2R)≥.55. The split above costs at most C f/√R times the error plus C a/R^(3/2) in total forcing. With f≤.642a⁹, the first cost is uniformly O(K⁻¹). At aᵢ=K⁻², R is bounded above and below, so the initial norm is O(K⁻²). With damping .525 the forcing integral is bounded by

    C K⁻³ a^(−.525) ∫[aᵢ,a] s^.025 d ln s ≤ 40 C K⁻³ a^(−.5).

The initial term decays as K^(−3.05) at fixed late a. Consequently D−d₀=O(K⁻³) and z−z₀=O(K⁻⁴) there. The normalized dust propagator has nonpositive logarithmic infinity norm. Its integrated forcing from zero is at most .642[5/(8.5K)+18.03/(8K²)] by 541, so neither dust variable retains a finite pre-entry shift.

## Sign and a sharper residual check

Write C=bM+fD−L and U=q²ℓ. In J multiplied by the **amplitude** M², the curvature and gradient terms of [564](../../research/564-clock-volume-general.md) combine exactly to

    −(2UC+U²)/3 = C²/3 − (U+C)²/3.

Here L=q²z−P=O(K⁻²), C=bM+O(K⁻²) and U=−bM+O(K⁻¹). The square removes the possible O(K⁻¹) error. Fixed rest mass gives an extra half kinetic term in normal energy in addition to the full spatial stress, yielding −b(P+L)²/2. Every other term costs O(K⁻²) after multiplication by q². This independently gives an O(K⁻²) residual **against the finite-K P/M expression** on each fixed late interval, without a numerical constant. The two mean-square factors cancel.

For smooth growth rate F the limiting J is b(Ω_m−F²)/2. At y=√Ω_m the growth Riccati residual divided by y is (y−1)/2<0. The past integrating factor in [543](../../research/543-smooth-second-order.md) therefore gives F<y for every finite a here. EdS cancels algebraically at F=y=1. Pure EdS lacks this material clock, so the cancellation is a limiting check. The positive margin need not persist uniformly toward a=0. Differentiation at zero amplitude precedes the short-wave limit.

## Replay and independent evaluation

I ran the [registered driver](../../experiments/clock_growing_acceleration.py) with one numerical thread, `/home/joshua/.cache/uv/archive-v0/LmjxAna0UB1xBna8/bin/python -B -m experiments.clock_growing_acceleration`, SciPy 1.18.1 and NumPy 2.5.5. All nine signs passed. Maximum absolute residuals at K=150,300,600 were 6.329499×10⁻⁵, 1.581257×10⁻⁵ and 3.952444×10⁻⁶, each below .0025. Maximum movement was 5.483×10⁻¹³ or less against .00001.

Separately I integrated [513](../../research/513-finite-mode-copy.md) in (M,M′,D,qz)/a by RK45 from a=10⁻¹² with relative and absolute tolerances 2×10⁻¹² and 5×10⁻¹⁹. I recovered T from −D′−9gD and evaluated the Raychaudhuri expression before eliminating curvature via the Hamiltonian constraint. In units M_P²H², the background, linear and quadratic mean increments of ℰ+S, stripping the common mean square at quadratic order, are

    B₀ = 2b+(3−2b)(1−3g),
    B₁ = 2b(M+3z)+2f(1+3g)D,
    B₂ = 3b q²z²+(3−2b)(1−g)(7+9g)ℓ²/(2g).

The last term follows from [561](../../research/561-clock-average-stress.md). I used

    3 M² J/q² = 2(T+3ℓ)²/3 − 3ℓ(T+3ℓ) + Tℓ′
               − 2L²/3 − q²ℓ² − (B₂+2ℓB₁+ℓ²B₀)/2.

The largest absolute discrepancy from the fine driver was 1.46×10⁻¹⁴ or less. These are numerical regressions, without a certified integration error or a finite threshold valid for all K.

## Prior art, relevance and judgments

[Buchert, Mourier and Roy](https://arxiv.org/abs/1912.04213) treat general fluid averaging including tilt. [Behrend, Brown and Robbers](https://arxiv.org/abs/0710.4964) evaluate perturbative averages in Newtonian gauge for EdS and ΛCDM. [Sapone and Kunz, Eq. 17](https://arxiv.org/pdf/0909.0007#page=4) give the small-scale pressure balance in a matter-era approximation. I found no identical fixed-charge, equal-volume growing-mode sign in these works. The useful addition is connecting the regular dust boundary to the sign after the tilt cancellation. Retain it as supporting evidence for P2.

- **Empirical viability remains open** against flat ΛCDM. The formal dust continuation supplies no thermal preparation, physical cutoff, nonlinear lifetime or observed acceleration.
- **Predictive superiority is unsupported.** The registered comparison checks an internal approximation. No withheld observation distinguishes it from a matched Einstein-fluid theory, which ties on this diagnostic.
- **Explanatory superiority is unsupported.** Giving GR the same dust, rolling stress and lapse law, charge, periodic labels, calibration and full growing state reproduces the result. Regularity fixes incoming coefficients under that premise. It derives neither the premise nor its scales. Flat ΛCDM needs an additional choice of observer and slicing for this comparison.

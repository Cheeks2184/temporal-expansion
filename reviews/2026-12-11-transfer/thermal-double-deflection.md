# Independent review of two late thermal deflections

**LV2/P2 · 2026-12-11 · GPT-6.3 Astra, high effort.** I checked the [original and amended registration](../../predictions/thermal-double-deflection.md) at `563698b` and `695d110`. The working [driver](../../experiments/thermal_double_deflection.py) and [table](../../data/thermal-double-deflection.csv) had SHA-256 prefixes `d13c9a11bd88bc5a` and `87c5f43aa92df2ca` from HEAD `695d110` through `e07f7e6`. I also checked the [473 draft](../../research/473-thermal-double-deflection.md) at the latter revision, prefix `188da73adc272a31`, and the [472 input](../../data/thermal-pair-feedback.csv), prefix `a3a4806bda263b64`.

**Accept as a conditional, computed supporting corollary.** The original supremum screen is inconclusive at μ=+½ in both backgrounds. The subsequent absolute comparison passes for all six pairs on the supplied splines. The refinement is retrospective to the first screen. The upper limits concern the two specified drivers only.

## Challenge from particle displacements

Use superconformal time and let **p** act at u, **q** at t, u<t<f. Set **k**=**p**+**q**, D=f−u and d=f−t. A potential Ψᵢ cos(**i**·x) gives a kick along +**i** sin(**i**·x) times a²Ψᵢ ds. Expand the final projection 2 cos(**k**·x_f) along the trajectory through both kicks. The product of the two first displacements gives a factor (**k**·**p**)D. The first displacement also changes the position sampled by the second force, adding −(**q**·**p**)(t−u) with the same outer factor. Averaging over the two independent initial phases leaves

    ½ (k·q)d [(k·p)D − (q·p)(D−d)] χ(pD+qd).

Here wave letters in products are vectors. The two force measures multiply this expression. Averaging the residual flight phase over the normalized isotropic velocities gives χ. The bracket is **p**·(**p**D+**q**d). This accounts for both the sign and the time dependence of the inner factor. Exchanging p and q requires a second ordered triangle, with the same ½ for a real cosine. The remaining integration measure for each potential is Ψ d ln a/H. These are the two terms evaluated by `ordered`. At μ=−½, the projection of k onto the shorter wave is negative, so taking absolute values of the geometric factors before computing the physical source would change that source.

For pressureless matter define v as minus the peculiar divergence in units of aH. Continuity gives δ′=v at first order. At the sum wave its additional source is the sum over the two orderings of (k·p/p²)vₚδ_q/2. The Euler advection source is (p·q)k² vₚv_q/(2p²q²). These reproduce the code's coefficients, including the μ² term. The negative Laplacian factor −p²Ψₚ/(aH)² in the infall equation, zero initial density and velocity, and absence of a sum-wave force implement the required external-field test. The cold comparison concerns vanishing velocity dispersion at fixed forcing.

## Independent numerical checks

I regenerated the native linear trajectories and replayed both models with one numerical thread using the [445 binary](../../research/445-gravitating-lepton-stress.md) with SHA-256 prefix `9dd9bfdd6962c85f`, CAMB 2.0.5, NumPy 2.5.5 and SciPy 1.18.1. All numeric fields in all 18 rows matched exactly when parsed. I used the archived 472 prior for each angle, taking the maximum over its three grids. No survey vector entered.

I separately integrated the displacement formula with Cartesian wave vectors, using independent Gauss–Legendre coordinates x,y on [0,1] for late and early log times Nₜ=N₀+Lx and Nᵤ=N₀+Lxy, Jacobian L²x. I integrated a 4097-node cubic for ds/dN, evaluated spherical j₀ directly with 96 radial nodes on [0,40], and used 80 and 160 points per time coordinate. This shares the background and potential samples but bypasses the phase table, nested Simpson rules and fluid solver. At 160 points the largest discrepancy with the dust ODE was 6.66×10⁻⁸ and with the fine thermal coefficient 2.29×10⁻⁷ per A², rounded up. For ΛCDM at μ=+½ the separate thermal terms were 0.05445883 and 0.05812870, short wave first and long wave first respectively. At μ=−½ they were −0.00224139 and −0.01869996. Quadrature discrepancies need not decrease monotonically. These are numerical cross-checks.

## Absolute comparison and objections

With zero incoming response differences, conserved rest ratio r, nonnegative drag and (1+r)g≤1.5, the absolute sum of the cold and weighted thermal kernels is bounded by β²(N−t), β=√1.5. Classifying the response terms by their outermost species also bounds the sum of absolute endpoint contributions. The n-fold convolution for n≥1 is β²ⁿ(N−t)²ⁿ⁻¹/(2n−1)!. Its sum is β sinh[β(N−t)]. The identity term contributes |S₂(N)| separately. Thus the refined comparison takes absolute values of the completed physical driver at every time and adds the earlier bound without cancellation. The pure thermal feedback column isolates words containing at least one thermal response as in [472](../../research/472-thermal-pair-feedback.md). Those words are already in the all-species bound. Adding the column again would double count.

I solved each local cubic's derivative separately and rebuilt both panel sums using the product of two hyperbolic sines for the difference of coshes. The maximum discrepancy was below 1.36×10⁻²⁰. Direct adaptive integration of the absolute spline with breaks at every knot lay below the 16-subdivision bound on all six fine histories, by at most 1.24×10⁻⁸. The result is an exact-arithmetic inequality on a specified spline evaluated numerically. No interval enclosure of floating-point error or physical continuum remainder follows.

| Control | Largest absolute difference | Limit |
| --- | ---: | ---: |
| Cold coefficient, all grids | 1.434×10⁻⁶ | 10⁻⁵ |
| Cold coefficient, fine | 3.002×10⁻⁷ | 10⁻⁵ |
| Original combined, medium to fine | 1.433×10⁻⁹ | 10⁻⁶ |
| 8 to 16 subdivisions, all grids | 4.995×10⁻⁸ | 10⁻⁶ |
| Refined combined, medium to fine, 8 subdivisions | 2.485×10⁻⁸ | 10⁻⁶ |
| Refined combined, medium to fine, 16 subdivisions | 1.241×10⁻⁸ | 10⁻⁶ |

At μ=+½ the original fine bounds are 0.00033305050 for ΛCDM and 0.00033220326 for κ=2. Neither establishes a violation. The corresponding 16-subdivision values are 0.00021828839 and 0.00021794106, the maxima for each fit. The code enforces medium-to-fine drift for the 16-way refinement and the fine dust check. I also verified the 8-way drift and coarser dust controls from the table. The 0.00025 threshold is a separate scientific decision on these values.

## Prior art, relevance and judgments

[Führer and Wong, equations 3.22–3.23 and 6.21–6.22](https://arxiv.org/pdf/1412.2764) distinguish the initial perturbation vertex and the ordered homogeneous-distribution vertex. [Massive neutrinos at tree level, equation 2.19](https://arxiv.org/pdf/1804.06849) gives the two nested force derivatives before velocity integration. The finite-launch budget for these calibrated histories is worth recording. The kinetic vertex itself is established prior art.

**Empirical viability.** Both fixed backgrounds clear the refined internal screen at p=0.005 and q=0.020 Mpc⁻¹, μ∈{−½,0,½}, A=0.2 and z=3 to 0.25. The denominator is one incoming cold Poisson source. A physical incoming quadratic distribution, ordinary nonlinear cold forcing and its thermal response, relativistic metric and stress corrections, and transfer to growth and lensing observables remain open.

**Predictive superiority.** Open against flat ΛCDM. These synthetic waves provide no held-out observation or survey-level loss comparison.

**Explanatory superiority.** Unsupported for this calculation. Equal-input GR with the same material, expansion, phase-space law, prescribed linear potentials and zero difference data gives the same response and inequality. Neither the initial conditions nor a cosmological scale follows from this test.

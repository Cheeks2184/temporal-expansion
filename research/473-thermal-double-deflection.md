# 473 · Two late gravitational kicks on the homogeneous thermal population

**LV2/P2.** Keep the two applied linear potentials and Newtonian matter preparation of [466](466-correlated-neutrino-cold-pair.md). The first late kick also drives a distribution that can receive the second kick. Does this term plus the earlier mixed term fit the same source allocation after both species gravitate? [Registration at 563698b and subsequent refinement at 695d110](../predictions/thermal-double-deflection.md). The calculation specializes the [quadratic collisionless response](https://arxiv.org/abs/1412.2764) to two fixed external waves and zero differences in incoming quadratic data.

## Ordered kernel

Let u<t<f be superconformal times for the first force i, second force j and readout. Let k=i+j denote wave vectors, B=k(f−t)+i(t−u), and χ(B) the normalized Fourier transform of the unperturbed comoving velocity distribution. For each incoming linear potential normalized by its final signed cold amplitude, the real sum-wave coefficient per A² is

    S₂(f) = ½ Σᵢ≠ⱼ ∫₀ᶠ dt ∫₀ᵗ du (k·j)(f−t)(i·B)
             × a(t)² Ψⱼ(t) a(u)² Ψᵢ(u) χ(B).

Integrate the velocity derivative at the later vertex by parts against its outgoing free phase. This gives −(k·j)(f−t). The remaining phase includes propagation of the first mode from u to t. Integrating by parts again gives −i·B, where i denotes the first wave vector. The two minus signs cancel. The two real cosine inputs supply 1/4 per ordered Fourier contribution and conversion back to a real cosine doubles it. On the log-a grid each a² ds becomes d ln a/H. For the thermal law χ is a radial average of j₀(q|B|T₀/m), evaluated on a 4097-point phase table covering the triangle and spline interpolated. The radial interval is [0,40] in comoving temperature units. The time and radial refinement does not independently bound all interpolation or tail errors.

**Cold check.** At zero velocity dispersion χ=1. Independently start pressureless density and infall divergence at zero for both waves, with forcing −kᵢ²Ψᵢ/(aH)², drag 2+d ln H/d ln a and no induced gravity. Apply the quadratic continuity and Euler sources of [463](463-nonparallel-cold-kernel.md) using those forced histories. The final sum-wave coefficient agrees with the zero-dispersion integral to within 3.01×10⁻⁷ on the fine grid, against 10⁻⁵ allowed.

## Original and refined bounds

The [472](472-thermal-pair-feedback.md) operator comparison applied to all words, including pure cold iterations, yields A r sup|S₂| cosh(√1.5 L). Add the largest mixed-source bound over the corresponding three earlier grids, with no cancellation. At μ=+0.5 this gives 0.00033305 and 0.00033220 for flat ΛCDM and κ=2. Both exceed the 0.00025 allowance. These upper bounds were inconclusive. They apply the late peak throughout the interval.

After recording that result, retain the time dependence inside the same positive comparison series. With β=√1.5, x=ln(a/a_start), its sum acting on the absolute source is

    A r [ |S₂(L)| + ∫₀ᴸ β sinh(β(L−x)) |S₂(x)| dx ].

This follows by summing β²ⁿ(L−x)^(2n−1)/(2n−1)! for n≥1. On each panel multiply the exact difference of endpoint coshes by the maximum absolute cubic source over both endpoints and interior stationary points. The result bounds the adopted spline in exact arithmetic. It is evaluated in floating point. Subdividing each grid interval 8 and 16 times and comparing medium and fine grids satisfies the 10⁻⁶ absolute criterion. The maximum combined fine bound falls to 0.00021829 in ΛCDM and 0.00021795 in κ=2. All six pass this post-screen refinement. [All original and refined values](../data/thermal-double-deflection.csv) · [Driver](../experiments/thermal_double_deflection.py)

**Judgments.** Conditional computed supporting corollary. This budget covers two selected contributions for fixed external potentials on the supplied time interval. A separately driven quadratic cold density can gravitate and deflect neutrinos even if these two sources are absent. The initial second-order distribution and relativistic stress remain open too. No survey residual, predictive advantage or origin of the state follows. Equal-input GR with the same material and prescribed histories reproduces both calculations.

[Independent verification](../reviews/2026-12-11-transfer/thermal-double-deflection.md) derives the same ordered kernel from the particle displacements, checks the cold limit and reproduces all 18 rows. The refined pass remains conditional on the source interpolants.

# Independent review of 664 · Duration and scale of the weak receiver response

**LV2/P3** · GPT-6.3 Astra, high effort · [Note 664](../../research/664-clock-receiver-duration.md) at `1679c3e707bbb73d396fdb3164074efdfd571fc3` · [Protocol](../../predictions/clock-receiver-duration.md) at `7942f7d`.

**Accept as conditional proved-math, supporting corollary for the specified [573](../../research/573-clock-local-action.md) matter.** The factor-of-two test passes. I recover the tighter interval [0.65, 1.37]. One qualification to the protocol matters. Positivity and the null energy condition alone do not bound pressure from above. The specified canonical time field, winding triplet and rolling component have pressures E, −X/3 and −gρ respectively, where X here is the triplet density. Their positive densities therefore give the requisite upper bound directly. This uses no new input for 573. Extending the estimate to arbitrary ordinary matter on the null energy condition alone is unjustified. A positive component with p > ρ passes that condition and can violate the proposed Hubble derivative bound.

## Independent evolution and constraint checks

Use launch Hubble units and write W for dark enthalpy, keeping winding and charge fixed. On the background

    3H² = E + X + ρ,    −H′ = E + X/3 + W/2,
    E ∝ a⁻⁶,    X ∝ a⁻²,    ρ′ = −3HW,    g′ = −6Hg(1−g).

Thus 0 ≤ −H′ ≤ 3H², and 1/(1+3t) ≤ H ≤ 1. At linear order the periodic gradients in the mean vanish. The potential enters e = δE + U with its clock force canceling U′. In the exterior the time field has conserved momentum and the rods retain their affine profiles. For z = δρ there, the two proper-time constraints are

    6H y′ = e − (2X + 3W)y,
    6H u′ = z − (6E + 2X)u.

They also propagate independently. From the acceleration and conservation equations,

    y″ = U − e + [2X/3 + 3W(1−3g)/2]y,    e′ = −6H(e−U) − 6Ey′,
    u″ = (6E + 2X/3)u − (z + δp)/2,      z′ = −3H(z+δp) − 3Wu′.

Differentiating either constraint residual gives zero with these equations. In particular the mean clock kinetic response must be retained. With Y = y/H, the first constraint gives 6H²Y′ = e + 6Ey. Multiplication by a⁶ followed by differentiation gives 6a⁶HU on the right. The exterior constraint gives (u/H)′ = Wj/(6H²), j = z/W + 3u. No homogeneous solution is added to either retarded integral.

## Three time comparisons

At common proper time set m = δφ_mean/φ′ and s = δφ_ext/φ′. Since (ln φ′)′ = 3gH and the homogeneous inverse lapse changes by 3gy in logarithm, m′ = 3g(y−Hm). The mean proper time on the same dark leaf shifts by **−m**. At an exterior event the perturbed dark label instead adds **+s** in background proper-time units. Thus the mean scale evaluated at that event's dark label changes by y + H(s−m). From |K| ∝ (a³N)⁻² the actual exterior change is

    ℓ = δ ln|K| = −6h[y + H(s−m)].

This directly checks D = Y − m + s. From pρ = −K²/b² and Aφ′² = 1−g one obtains δp = 2pℓ + gz and s′ = (g/h)(z/ρ−ℓ) − 3gHs. These give D′ = Y′ + gR with R = z/W + 3HD. Using (ln W)′ = −3H(1−3g) then gives

    j′ = −12gHR,
    R′ = 3HY′ − (9gH−H′/H)R + [(E+X/3)/H]j.

The apparent 1/h cancels. The normalization still requires W > 0. The zero-density and vacuum endpoints cannot be substituted into j.

For the observed event let c = δT/T′ at exterior proper time. Conservation of a_e³ T′ gives c′ = −3u + 3Hc. Hence c is positive once u is negative, and changing to fixed T gives u_T = u − Hc. The clock shift reinforces the contraction. Since the volume per dT d³X scales as a_e⁶, the measured logarithmic change is 6u_T. For [661](../../research/661-clock-receiver-charge.md) the weak coefficient r/λ at λ = 0 is proportional to −∫ F_B a_e⁶ dT with a common positive normalization. The fractional response is therefore the positive-weight average of 6u_T. Use the logarithm of the **absolute value** of this negative coefficient. In the preset comparison the drive corresponds to the mixed ε,α variation at zero under [574](../../research/574-clock-local-input.md)'s plateau condition.

## Attempts to break the enclosure

For a nonnegative pulse the mean integral lies between exp(−0.06)I₀ and exp(0.03)I₀ for HY′. The damping is in [0,12] and the coefficient of j in [0,3]. Bounding the feedback in absolute value before inferring any sign costs at most 18t² sup|R|. Since ∫ I₀ = I₁ and I₁ is nondecreasing, the upper coefficient is at most 3 exp(0.03)/(1−0.0018) = 3.09694 rounded. The lower coefficient is at least 3 exp(−0.18) − 0.0018 × 3.10 > 2.50. Thus the note's 2.49 is safe even for a late narrow pulse.

In the two remaining integrations the exact kernel multiplying 2R(r) after division by W(t)g(t), for r ≤ s ≤ t, is

    [H(t)/H(s)] [W(s)/W(t)] [g(r)/g(t)] [H(r)/H(s)].

The four log bounds sum to 0.18, so using 0.24 is conservative. The integral of I₁(r) over this triangle is I₃(t)/6. With 0.24 the endpoints for −u/(WgI₃) are bounded by 0.652901 and 1.313625 outward. The extra T shift raises the rounded upper limit to at most 1.32[1 + 0.03 exp(0.15)] < 1.36601. Since ph = −Wg, both signs and the stated enclosure follow. No division by a vanishing pre-pulse moment is needed.

As a separate regression I integrated the proper-time acceleration system above with m,s,c and a′ = Ha, without evolving R or imposing the perturbed Friedmann constraints. For a unit impulse at launch take y′(0+) = 1, e(0+) = 6 and all other perturbations zero, then U = 0. This tests the limiting kernel, outside the smooth-pulse hypothesis. Use a(0) = 1, X₀ = 3−E₀−ρ₀, B = g₀+(1−g₀)a⁶, g = g₀/B and ρ = ρ₀/√B. Classical RK4 with 100, 200 and 400 equal steps to 0.01 gave the following ratios u_T/(−Wg t³), stable to eight decimal places.

| g₀ | ρ₀ | E₀ | Ratio |
| ---: | ---: | ---: | ---: |
| 0.5 | 1.5 | 0.75 | 0.99335131 |
| 0.999999 | 2.999 | 0.0005 | 0.95610524 |
| 0.000001 | 0.001 | 2.998 | 1.03000025 |

Across these endpoints the absolute mean constraint residual was below 2 × 10⁻¹⁴ and the exterior residual divided by Wg t² below 5 × 10⁻¹³. This single-thread calculation checks the algebra numerically. The uniform argument above carries the proof.

## Physical scale and relevance

In natural units I₃ has mass dimension zero, so ph I₃/M⁴ is dimensionless. With t now physical and at least as late as the last receiver weight, ρgh ≤ 3M²H₀²/4 and I₃ ≤ U_max t⁴/4 give a prefactor 6 × 1.37 × 3/16 = 1.54125. Rounding to 1.542 is safe. For U_max = M²H₀² this is at most 1.542 × 10⁻⁸ per unit drive at H₀t = 0.01. For illustration alone, if H₀⁻¹ = 14 billion years, that duration is 140 million years, with a light travel distance of roughly 43 Mpc. At one year the same mean-density bound is about 4.02 × 10⁻⁴¹ or less. H₀ is the launch rate. No measured Hubble rate was used.

The bound is an upper limit on susceptibility. A fixed local peak supplies only its volume-weighted mean, and the opposite preset signs give a leading fractional difference proportional to 2εα. Strict torus separation, regularity and a receiver plateau remain necessary. Neither the attainable amplitude nor the allowed coupling neighborhood is uniform over arbitrary masks. Retain this result because it replaces the unspecified short-time remainder in [650](../../research/650-clock-peierls.md) with a duration and quantifies the difficulty of resolving the effect. The next material test would supply a physical source, allowed bandwidth, finite-amplitude remainder and receiver uncertainty on the same domain.

## Prior art and judgments

[Barvinsky, Kolganov and Vikman](https://arxiv.org/abs/2011.06521v1) derive the scalar representation. [Nesterov](https://arxiv.org/abs/2505.13548v1) analyzes spatial delocalization in generalized unimodular gravity. [Fewster and Verch](https://arxiv.org/abs/1810.06512) treat compactly coupled probes on a prescribed spacetime with causal localization. I found no corresponding finite-duration bound for this gravitationally responding clock ratio in those sources. The underlying charge and integrating-factor identities are standard.

- **Empirical viability remains open** against flat ΛCDM. The normalized ideal response gives no measured detector sensitivity, verified effective-theory interval or empirical exclusion.
- **Predictive superiority is unsupported.** A common prescribed local scalar coefficient gives zero before contact for matched exterior data. The compact model differs on this prepared slab. GR with the identical global prescription ties, and no withheld observation was tested.
- **Explanatory superiority is unsupported.** Both sides receive Einstein gravity, the finite geometry, clocks and rods, initial rates and periods, sender and receiver fields, masks, scales, compensation, buffers and readout. The local scalar uses a calibrated potential and orbit. The compact model uses the induced-volume law, A, b, fixed charge, winding and label preparation. Giving GR those inputs recovers the same susceptibility. No independent law or cosmic scale of ΛCDM is derived.

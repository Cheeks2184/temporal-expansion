# 593 · A simultaneous early field bound on a calibrated Fourier band

**LV2/P1.** [Registration 690644b](../predictions/clock-offset-box.md). Use the signed lattice and Gaussian prescription of [555](555-cold-crossing-risk.md) with primordial transfer one. Keep the fixed rolling [primary calibration](../data/induced-primary-fits.json) for h, A_s and n_s. This is a synthetic radiation and dust test. It does not evolve the primary solver's full material content. The finite launch picks Ψ_i=ℛ/(1.5+.4f) from the leading radiation curvature Φ_i+Ψ_i/2 in [450](450-collisionless-clock-margin.md), in a convention fixing the sign of ℛ. The finite constraints need not give exactly that conserved curvature. Set Z=U=0 to isolate the metric-driven response, retaining the ordinary and angular prescription of [592](592-clock-offset-gravity.md).

## Tightening for the specified launch

Work per unit Ψ_i by linearity. The [591 norm](591-clock-offset-forcing.md) can now use μ=6.2 x⁴ throughout since the initial norm is zero. This change affects the estimate only. First use 592 unchanged, giving |Ψ|≤1.11 and |Φ′|≤.25. Thus the norm satisfies

    N′ ≤ √μ N + S_Y [2.775 x⁴ + (9×1.11+7.5×.25)x²/√6.2].

At a≤d integration gives N/S_Y≤exp(√6.2/2)[2.775/4+11.865/(2√6.2)]<11. At a≥d the damping for N/S_Y is at least 5−√6.2, preserving 11. Set X=Z/(.198 S_Y). Since W<2.5, |Z′|/S_Y≤27.5+2.775. The two one-sided derivatives of X at the switch and the ordinary derivatives elsewhere are bounded by 86/.198. Pointwise |δq|/L_t≤|X| for the full superposition since t≥max(a,d) and the multiplier depends only on time.

## No independent cells or time discretization

Write σ² for the primordial point variance divided by (.198×1.5)². At each spacetime point X and X′ are centered real Gaussians with standard deviations at most 11σ and 86σ respectively. At any fixed spatial position the path starts at zero. If |X| reaches .045, its absolute variation while |X|≥.04 is at least .005. Integrate |X′| on this set, take expectations and use Cauchy–Schwarz and the two-sided Gaussian tail. The probability at that position is at most

    ln(10⁴) 86σ √2 exp[−(.04/(11σ))²/4] / .005.

Cover the torus by a conceptual grid of J=10⁹ per side. In unit-period coordinates every Fourier coefficient has magnitude ≤the spatial sup norm, so each partial derivative is bounded by 2π×32 times the signed mode count times that norm. Nearest-node interpolation thus retains at least 1−3π×32×132940/J>.9 of the maximum at any fixed time. The continuum event |X|≥.05 implies a grid crossing of .045. Sum the previous probability over J³. The intentionally loose covering needs no simulated phases or independence of grid sites.

## Replay and decision

[Run](../experiments/clock_offset_box.py) python -m experiments.clock_offset_box. The positive-octant count with reflection factors agrees with the shell sum on 132940 signed modes and the variance to within 10⁻¹⁰ relative. Using 6.39493×10⁻³⁰ eV per inverse Mpc as in [113](../experiments/early_transfer_weight.py), maximum u is .062241 or less. The curvature rms is 5.37581×10⁻⁵ rounded up, 11σ<.001992, and the union bound on failure is below 7×10⁻¹⁶ using unrounded values. This passes .99 for each fixed background and f, without a simultaneous probability over those parameters.

**Judgments.** Conditional computed supporting corollary. The finite linear band passes the field-excursion test under this imposed preparation. Independent scalar noise, short waves outside the band, nonlinear excitation and a physical start mechanism remain open. Flat ΛCDM requires no such field margin. GR with the identical reconstructed scalar reproduces it. No empirical preference, predictive victory or explanation of the launch follows.

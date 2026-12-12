# 660 · Equal initial compression at a finite cosmological wavelength

**LV2/P2.** [Protocol bf74df4](../predictions/clock-solid-finite.md). Retain the rounded [534 background](534-acoustic-phase-band.md) and [659 equations](659-clock-solid-gravity.md). Reproduce with Python, NumPy and SciPy via python -B -m experiments.clock_solid_finite. The [driver](../experiments/clock_solid_finite.py) integrates proper-time velocities using a as independent variable. The mode k=150 H₀ is about 0.050 h/Mpc in conventional units. Physical wavenumber drops from 157.895 to 150 H₀. This uses the linear classical two-sector action without a measured cutoff.

Start at a=.95 with equal fractional dust and site compression and zero relative velocity between sites and dust. The scalar carries momentum when Q is nonzero. With Q=−v/(3H) and Q̇=0 the dark density contrast in enthalpy units is also one. This is not a primordial adiabatic solution. In the control Q=0, that last ratio is 1−δ² with δ=v/√W(.95). Both start with h=−2 and ḣ=0, determining η by the constraint. Numbers are linear transfer coefficients per unit initial contrast, freely rescalable.

| δ | Initial √C/H₀ | X today, matched | Dust today | X today, Q=0 | Dust today |
| --- | ---: | ---: | ---: | ---: | ---: |
| .003 | 1197.47 | 2397.208 | .913801 | 2344.718 | .915702 |
| .03 | 119.77 | 75.753 | .995486 | 45.175 | .997539 |
| .3 | 12.18 | 1.104 | 1.000171 | −.032954 | 1.000195 |

C is scalar potential curvature, not a physical mixed pole. The limiting cold model (ε=v=0 after elimination) gives X=2662.848 and dust=.904500. Both smaller speeds exceed the factor-ten criterion for both preparations. The fastest misses for both. This does not prove stability at other wavelengths.

**Failed control retained.** With the momentum equation printed at 4ff04e2, divide the driver's η rate alone by a² before the common change of independent variable. The first cold row gave X=2662.839 with relative refinement below 1.2×10⁻⁹ but normalized constraint residual .054479, failing the registered limit. The [659 correction](659-clock-solid-gravity.md) restores stress conservation in the constraint derivative. After correction the largest constraint residual is below 8.46×10⁻¹¹ and maximum normalized endpoint change below 1.11×10⁻⁹. No decision criterion changed.

**Judgments.** Conditional computed supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-solid-finite.md). This makes the [coupled instability](https://arxiv.org/abs/0709.1128) concern concrete in a specific reconstructed replacement. Neither the restricted theory nor ΛCDM contains this elastic degree of freedom. No initial amplitude, data exclusion, predictive gain or explanatory saving follows.

The optional NumPy/SciPy regression in [test_clock_solid_finite.py](../tests/test_clock_solid_finite.py) guards the corrected constraint and representative endpoints. The dependency-free test environment skips it.

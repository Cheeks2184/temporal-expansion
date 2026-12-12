# 547 · Cancel quadratic tracer selection with one lensing leg

**LV3/O1.** [Protocol 2ce5fe9](../predictions/mixed-lensing-bispectrum.md). Consider a projected contrast after the [546](546-velocity-selection-span.md) obstruction. Use ideal flat-sky Limber theory, the tree bispectrum from Gaussian initial conditions, smooth dust gravity and no stochastic contributions to the mean. Compare [projected clustering and lensing bispectra](https://arxiv.org/abs/2507.07968) for context. Here we require the mixed three-point functions themselves. A galaxy auto-bispectrum and two power spectra do not supply them.

## Linear matching

Write κ for Born convergence with positive lens kernel W(χ) and linear matter δ₁. In flat geometry in light units W=(3/2)Ω_m0 H₀² χ a⁻¹∫_χ^∞ n_s(t)(1−χ/t)dt for normalized radial source density. Assume the same Poisson relation and weight multiply the second-order dust density. Neglect source clustering, intrinsic alignments, magnification of the tracer sample, post-Born corrections, velocity projection beyond leading Limber, and scale-dependent transfer between lensing and matter.

Select a finite radial band I with nonzero tracer density n_g and known nonzero transverse linear response b. Weight the tracer projection G by W/(n_g b) there and zero elsewhere. Preserve this normalization. Thus both legs have linear kernel W on I. The tracer quadratic kernel relative to W is an arbitrary symmetric T, including its bias normalization. This requires finite weights and time-local projections. If b is scale dependent, one radial weight generally cannot do this for all multipoles. For a smooth taper one must match the lensing kernel on the taper too. In the ideal Limber integral two G legs already restrict all three distances to I. The convergence outside I will still contribute variance.

## Ordered fields

For a closed transverse triangle define

    B_* = B_{κGG} + B_{GκG} + B_{GGκ} − 2 B_{GGG},

keeping the three external multipoles in the same order. For the second-order insertion on leg i let j,k be the other legs. The two linear power factors are P_j P_k at the same distance, with transverse wavenumbers |ℓ|/χ. In the first three terms the insertion contributes one F₂ and two T's. The last term subtracts two T's. Thus

    B_* = ∫_I dχ W³/χ⁴ Σ_i 2 F₂(j,k) P_j P_k.

This cancels each quadratic tracer kernel before integration even if it varies with distance. The fixed-power difference between full growth and the EdS shortcut is this expression with F₂ replaced by δ(1−μ_jk²) of [543](543-smooth-second-order.md). It is strictly positive for noncollinear triangles with positive overlapping support on the stated late histories. For equilateral triangles the fractional shift relative to the shortcut is 21/8 times the W³P²/χ⁴ weighted mean of δ, since the shortcut F₂ is 2/7. This tests the density correction. The peculiar-velocity correction e in 544 has dropped out. Linear matching has not made a new velocity measurement.

## Counterexamples

If the tracer linear weight is W t and its quadratic weight W T, the combined insertion becomes t²F₂+2t(1−t)T. A small mismatch can dominate a small density correction if T is uncontrolled. Matching selected auto-powers generally does not enforce field-level equality. An important exception uses exact noise subtraction, deterministic t and known in-band matter power S. Then C_GG−2C_κG+S is the integral of (t−1)² with positive weight W²P/χ² over I. If the two measured spectra both equal S exactly, t=1 almost everywhere on that support. See the [independent review](../reviews/2026-12-12-transfer/mixed-lensing-bispectrum.md). If the κ field itself has an extra quadratic kernel U on I, the combination returns F₂+U, indistinguishable here from a change of the matter response. A departure from Limber also permits distinct radial arguments and removes the simple support restriction. A sharp narrow bin is especially vulnerable.

**Judgments.** Conditional proved-math supporting corollary. An ideal mixed observable breaks the tracer-only equivalence for the *density* effect with calibrated linear weights. It costs source distributions, geometry, a linear tracer response and a lensing relation to matter. Neither measurement precision, native survey feasibility, preference over ΛCDM nor explanatory economy is established. The Gaussian variance cost of using the full convergence projection remains to be tested.

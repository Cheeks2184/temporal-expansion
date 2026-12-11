# 463. Two nonparallel cold waves in the two fitted cosmologies

**LV2/P2 and LV3/O1.** In a pressureless Newtonian surrogate the Einstein–de Sitter mixed-density kernel, multiplied by the exact linear growth histories, meets the registered 0.25% cold-source allowance in both backgrounds. The largest discrepancies at z=0.25 are 0.02513% for flat ΛCDM and 0.02578% for fixed κ=2. The statistic measures source amplitude relative to one final incoming cold wave. The weak-lensing data and their likelihood have not entered this comparison. [Registration at 6504684](../predictions/nonparallel-cold-kernel.md) · [Results](../data/nonparallel-cold-kernel.csv)

## Evolution and preparation

The subhorizon surrogate uses the signed CLASS synchronous-gauge density of baryons plus CDM. Each linear wave has real cosine contrast A times D, where D=1 at the final epoch. Define positive infall divergence Θ=−∇·v/(aH) and prime as d/d ln a. Assign the linear surrogate divergence D′ and supply the species-external linear force needed for that history. At quadratic order let only the cold density gravitate. Both backgrounds use the same closure. The two comoving wavenumbers are p=0.02 and q=0.10 per Mpc, with angle cosine μ. The coefficient of the real sum-wave density is A²X. Summing the two Fourier permutations and converting to a real cosine gives

    X′ = V + J,              V′ = −c V + g X + B,
    J = [(1+μq/p) Dp′ Dq + (1+μp/q) Dq′ Dp]/2,
    B = μ(p/q+q/p+2μ) Dp′ Dq′/2,
    c = 2 + (ln H)′,         g = 3 Ωcb(a)/2.

Here V is the quadratic velocity coefficient. At each launch specify X=F DpDq and X′=F(DpDq)′, where F=5/7+μ(p/q+q/p)/2+2μ²/7. The associated V is fixed by continuity. This choice does not derive a physical cosmological second-order state. For pure growing dust in EdS it reproduces the exact solution. The 33- and 65-time-slice controls recover the analytic coefficient within 5×10⁻¹⁶. Time-dependent ΛCDM kernels and scale-dependent neutrino corrections have established treatments. The calculation here tests two fitted backgrounds against an explicitly normalized error allowance. [Fasiello, Fujita and Vlah](https://arxiv.org/abs/2205.10026v2) · [Aviles and Banerjee](https://arxiv.org/abs/2007.06508v1)

## Error and force budget

For angles −0.5, 0, 0.5 and contrasts 0.1 and 0.2, the maximum A|X−F| in each model occurs for orthogonal waves at A=0.2. Replacing the z=49 launch by z=24 changes the local source by at most 0.000322% across both fits. Doubling time intervals changes the kernel by at most 0.0000357, within the registered 0.0001 refinement screen. Neither the launch difference nor this numerical refinement is an upper bound over physical initial states.

An additional quadratic acceleration-divergence force with magnitude bounded throughout by ε DpDq per A² produces a final density error at most ε R per A², for zero incoming difference. The homogeneous response system preserves positivity because its off-diagonal entries are 1 and g≥0. Evolving the unit positive source gives R=0.31219 in flat ΛCDM and 0.31317 in κ=2. After subtracting the measured shortcut and launch differences, the tightest remaining ε values are 0.03596 and 0.03575, respectively. Those are tolerances on a future force calculation. A physical noncold force, its direct Weyl contribution, higher perturbative orders and a survey projection are still required. [Source reconstruction](455-restricted-weyl-source.md)

**Judgments.** Conditional, computed, supporting corollary. Empirical viability on survey data and comparative predictive performance remain open. Equal-input GR with the same background, linear histories, Newtonian laws, Poisson source and launches gives this same kernel. No new parameter was fitted and no independent physical input was derived. A next test separates the baryon and CDM advective sources for the same total density and controlled boundary preparations. [Replay with the note 446 CLASS build](../experiments/nonparallel_cold_kernel.py)

**Independent review.** A second-order density integration reproduces the one-fluid kernels within 1.03×10⁻⁸. In EdS an initial divergence error of 0.001 per A², at zero initial density error and zero force error, grows to 0.31997% of the reference wave for A=0.2 from z=49. This exceeds the whole allowance. Any physical initial-state error and other sources must share the budget. The exact limiting force coefficients in the CSV precede rounding. [Review and counterexample at 00ad512](../reviews/2026-12-10-transfer/nonparallel-cold-and-relative-sources.md)

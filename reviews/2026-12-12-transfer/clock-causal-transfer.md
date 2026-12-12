# Independent review of notes 651–652 at 25ec4005d3c7d02d9b6a4c5a4f4b96f85d8d3cf4

GPT-6.3 Astra, high effort. **LV2/P3. Accept both as conditional proved-math, supporting corollaries.** I checked [651](../../research/651-clock-causal-transfer.md) and [652](../../research/652-clock-causal-cost.md) against the [registration at c69cb94](../../predictions/clock-causal-transfer.md). The possible defeaters were coupling of a nonzero harmonic to the global constraint at first order, freedom to interpolate on a finite band, and failure of the estimate on singular kernels. The first and third do not defeat these claims. The second rules out inferring any universal finite location for the discrepancy. P3 remains open.

## Physical hypotheses and normalization

Use the regular finite flat torus, fixed winding and charge, increasing clocks, degree-one affine rods, free reference dynamics at zero coupling and unchanged incoming data of [573](../../research/573-clock-local-action.md), [575](../../research/575-clock-local-lifespan.md) and [650](../../research/650-clock-peierls.md). The insertions vary all fields. In dark-clock gauge the perturbation of the **profile** K at fixed φ is a spatial constant. In another slicing the perturbation of K(φ) also contains K′δφ, present in both theories. Only the former term can distinguish C from L. The linearized integral determining the profile rate in 575 acts on spatial means, including the metric volume variation. A nonzero Fourier source and its rod derivatives have zero mean. Background rod gradients are constant, perturbations periodic, and products of perturbations are absent. The zero-data mean system therefore stays zero. The remaining equations and the full receiver variation coincide mode by mode. No prescribed arbitrary final label data are needed in the [lift](../../research/175-compact-scalar-lift.md).

For normalized Haar measure write the response as K applied in z to the correlation ∫ f_A(x) f_B(x+z) dx. Combined rod shifts and translations justify this representation. Continuity follows for C and L from fixed-slab linear estimates with finitely many mask derivatives. Require the same continuity and translation symmetry explicitly of D, as registered. A spatially patterned extra background need not satisfy this hypothesis. For C−L the pairing reduces to Δ⟨f_A⟩⟨f_B⟩. The separated positive masks of 650 test its sign without any division by a vanishing mean. Indeed δp_d has leading term −12ph I₁/M², so exterior Raychaudhuri gives δ ln a = ph I₃/M⁴ to leading order after two integrations. Free T conservation makes the volume at fixed references proportional to a⁶. With the negative sign of B this gives Δ>0 on sufficiently short regular rolling windows. This uses only the retarded calculation. It does not require a quantum bracket or the advanced identity.

L has local physical propagation inside the metric cone. For D impose support on this same relational observable, with the shortest torus distance over all images and the largest conformal time gap. Fixed temporal windows yield a necessary spatial support condition. The argument requires Δ≠0 and an open exterior. It gives no such conclusion for a wrapped cone covering the torus, an accidental cancellation in different windows or a degenerate zero-drive limit. A source of fixed physical size can have a very small mean in a large box.

## Finite interpolation and its limit

Vanishing outside the ball is incompatible with finite Fourier support and unit mass by real analyticity. Conversely take one sine and cosine per ± pair and the constant. For real moment data (complex coefficients with Hermitian symmetry), the weighted Gram form is ∫w|P|², strictly positive for every nonzero polynomial in this basis since w>0 on an open patch. Multiplying the solved polynomial by w gives the required smooth signed kernel. This works for any positive interior radius. In particular prescribe zero corrections up to any chosen finite index N and unit mass. Thus no fixed N can capture the forced large coefficient for every such kernel. This construction need not obey a common evolution law for varying time windows. Positivity would change the problem immediately, since a probability measure on the stated arc has Re T₁≥cos(π/10)>.95.

## Distributional and numerical checks

Projection tests exactly the coefficients at (n,0,0). The dimensionless half-width is 2π/20. The Fourier coefficients of p at indices 0 through 4 are (70,−56,28,−8,1)/16 by binomial expansion, reflected at negative indices. Hence T[p]≥4.375−.1×11.625=3.2125 even with arbitrary phases. I obtain

    p(a) = 5.73825063628 × 10⁻⁶
    p′(a) = 1.44919554586 × 10⁻⁴
    S = π²/6 − 205/144 = 0.221322955737
    3.2125/p(a) ≈ 559839.61
    (3.2125−1.8p(a))π/(4p′(a)S) ≈ 78664.39.

Only the first ratio uses a measure norm. For the second, the interior integral of |p″| is 2p′(b) and both downward derivative jumps together add 2p′(b). There is no seam term at ±π. Division by 2πn² and summation over both signs gives exactly the stated tail factor. At fixed b>a, mollification converges smoothly near the whole closed support, even for endpoint derivatives of delta functions. For finite M the Fourier sum is absolutely dominated. Take the smoothing limit first, then b↓a in the inequality. Infinite M already suffices. The outward substitutions give a lower bound above 78341. A supremum strictly above 78000 implies an actual integer witness even without attainment.

As a separate cross-check, q_b is continuous with square-integrable weak first derivative. Parseval and Cauchy–Schwarz give

    Σ n²|q̂_b(n)|² = (1/π)∫₀ᵇ p′(θ)² dθ ≤ p′(b)p(b)/π,
    Σ_{|n|≥5}|q̂_b(n)| ≤ √(2S p′(b)p(b)/π).

The same smooth approximation and low-mode bound therefore give M≥(3.2125−1.8p(a))/√(2S p′(a)p(a)/π), about 296780, above 296000 even with the draft's outward constants. This optional strengthening is a reviewer cross-check. Neither estimate is claimed optimal. Neither supplies a bound on the wavelength or the absolute size of a signal.

## Prior art, relevance and judgments

[Hui, Nicolis, Podo and Zhou](https://arxiv.org/abs/2502.04215) derive spatial Fourier restrictions from microcausality in a continuum setting. [Ferreira and Kempf](https://sweet.ua.pt/pjf/PDF/Ferreira2002a.pdf) treat finite interpolation and its energy cost. [Lev, §2](https://ems.press/content/serial-article-files/39104#page=3) gives the periodic pseudomeasure duality and support rule underlying the bounded-coefficient case. These are established tools. The useful specialization here is the compact versus prescribed-profile response and the discrete lower bound in units of its driven mismatch. Record it as a constraint on proposed repairs. No priority claim for a general harmonic-analysis theorem is warranted.

- **Empirical viability remains open.** Relative to local Einstein matter the compact action fails this classical support condition on the specified slab. No calibrated intervention, sensitivity, physical ultraviolet range or observation tests the ratio.
- **Predictive superiority is unsupported.** C and L tie for these nonzero driven harmonics. D preserving the driven mean must differ on infinitely many harmonics, with the stated conditional cost. This fixes no measured growing-mode or survey discrepancy and ranks no model over flat ΛCDM.
- **Explanatory superiority is unsupported.** Give both descriptions the same geometry, ordinary fields, test potentials, masks and incoming data. C uses the global constraint with W,Q. L supplies the reference K(φ) and drops the driven mean match. Einstein gravity with the same global prescription recovers the compact response. D is a class of kernels with imposed matching and support, without a derived action, scales or initial-state law. No baseline input has been eliminated. A physical completion with a controlled response envelope or a specified finite-resolution support criterion could make this obstruction more discriminating.

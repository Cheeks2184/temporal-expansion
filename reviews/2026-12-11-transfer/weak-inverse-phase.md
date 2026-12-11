# Independent review of the signed vacuum phase correction

**LV2/P1 · 2026-12-11 · GPT-6.3 Astra, high effort.** Accept the retrospective replication of the [484 review](weak-vacuum-average.md) and the separately registered refinement as a **conditional computed supporting corollary**. The [first registration, 77439aa](../../predictions/weak-inverse-phase.md) **fails** its 8→12 radial test at phase 100. The [second, 2292e2e](../../predictions/weak-phase-refinement.md), **passes** on dimensions 12, 16 and 20. Keep both results and both failed envelope certificates in [484](../../research/484-weak-vacuum-average.md). The signed integral resolves a different question.

I reviewed HEAD 2292e2e363c4598ec62cc9e896eec8b57c2847fc plus the working [driver](../../experiments/weak_inverse_phase.py), [assembly](../../experiments/frozen_weak_galerkin.py), [initial table](../../data/weak-inverse-phase.csv) and [refinement](../../data/weak-phase-refinement.csv). Their SHA-256 prefixes in order were 57ff1c400d8e4e3a, 3950465d7802a203, 198e51637f252ffe and 8150d3d8625a150c. I regenerated all 8 and 12 rows byte for byte in memory with one numerical thread, NumPy 2.5.5, SciPy 1.18.1 and [FortEPiaNO 6cac851](https://bitbucket.org/ahep_cosmo/fortepiano_public/src/6cac851dcc8224693937dbf8d1cbd3367c26af53/sources/interactions.f90). Integration warnings were treated as errors.

## Formula and decisions

For P = √w √wᵀ and V = diag(w × (1,1,1)), construct E = V − (I−P)V(I−P). The input commutes with the vacuum Hamiltonian. Averaging the freely propagated output over the time left after one insertion gives sin(k/y)/(k/y) for each real conjugate pair. The trace of the entrywise product PᵢⱼEᵢⱼ/v₃ gives A = 0.366056252928. Twice each upper off-diagonal entry gives Bᵢⱼ, with A + ΣB zero to 2×10⁻¹⁶. The mass-three projection commutes with the propagation. For the symmetrized projected difference d of [483](../../research/483-frozen-weak-galerkin.md), normalized by the launch number, the signed correction to the fast electron coefficient is the sum of

    (Bᵢⱼ/k) ∫₁⁄₆₅^∞ sin(ku) u⁻⁵ f(1/u)[1−f(1/u)] d(1/u) du,
    k = α (mⱼ²−mᵢ²)/Δm²₂₁ > 0,   f(y) = 1/(1+exp y).

The number measure gives y², the sinc contributes y/k and the reversed Jacobian gives u⁻². The code includes all three gaps and integrates the tail beyond each split. The tail is absolutely integrable since d is bounded at zero. The reported fraction uses the absolute fast coefficient in the denominator. The extra trial columns preserve the nested spans and the default dimension 12.

| Check, in units per frozen e-fold where applicable | Result |
| --- | ---: |
| Order 24, dimension 12 correction at α = 100, initial run | +0.003330357561917 |
| Same point, refinement | +0.003330357561658 |
| Largest absolute correction at α = 1000 across both tables | 1.35×10⁻¹⁴ |
| Largest split difference across both tables | 6.72×10⁻¹⁴ |
| 8→12 absolute change at α = 100, orders 16 and 24 | 1.090597×10⁻⁴ and 1.090558×10⁻⁴ |
| Largest 16→24 order change, initial run | 4.05×10⁻⁹ or less |
| Largest 12→16 and 16→20 changes, refinement | 1.182×10⁻⁶ and 2.867×10⁻⁸ or less |
| Largest 24→32 order change, refinement | 2.22×10⁻¹⁰ or less |
| Largest weighted relative QR reconstruction residual, refinement | 6.66×10⁻¹⁴ or less |

At order 32 and dimension 20 the correction at phase 100 is **+0.00333151073** on a fast reading of +0.04001520103. The maximum fractional change on the refined grid is **8.326%** rounded up. Direct sampling at the original order 24 and dimension 12 gives +0.0008872753 and −0.0043299714 at phases 100 and 1000. I recovered the sampled column within 2×10⁻¹⁵ by applying the phases directly to Q times the source vector. The apparent 10.82% at 1000 is a quadrature artifact. The split tests share panels, and QUADPACK's estimates are numerical diagnostics. In particular the sign and relative precision of residuals near zero are unresolved by the real-axis table.

## Independent challenges

**Continuous normalization and phase integration.** I fitted the QR-node source by weighted least squares in 500 times the incoming odds shape and Chebyshev polynomials through degree n−2 of (y−4)/(y+4). For each shift I evaluated the odds difference as expm1(c)(1+q)/(1+q exp(c)), with c = (1−1/scale)y ± 0.1 and q = exp(−y), then averaged the two. A 30-point Gauss rule per unit interval on [0,65] gives launch number 0.00105811642022281 versus 0.00105811642022315 in the QR metric, a relative change below 4×10⁻¹³. The continuous fast readings agree within 9×10⁻¹². The CSV does not tabulate this normalization check.

For an independent path take z = t − i t(1−t/65), 0 ≤ t ≤ 65. Integrate the imaginary part of z³ exp(−z) d(z) exp(ik/z) dz/(1+exp(−z))² with the factor Bᵢⱼ/k. The deformation stays in the pole-free wedge of the 484 review, closes at 65 and damps the small arc at zero. Using 20 and 36 Gauss nodes per unit t panel changed the sums by less than 4×10⁻¹⁶. The larger rule agreed with the real-axis column within 2.3×10⁻¹³ across both tables. At the original order 24 and dimension 12 it returned +0.00333035756193 and −3.83×10⁻¹⁵.

**Conditioning and assembly.** The weighted trial matrix has condition number about 2.71×10⁹ at dimension 20. A small reconstruction residual alone cannot test the upstream assembly. I also projected the charged difference directly, cancelling common neutral and charged terms before integration. I shared the pinned angular kernel, [energy partitions](../../experiments/electron_pair_continuum.py), bath and clock. For a test function b and incoming odds h, the symmetric moment integrand apart from flux × clock/(4 G(h)) is

    ±partner [h₂ b₁ + h₁ b₂] − 2 slope h₁ b₁,

with minus for annihilation and plus for scattering. Here the subscripts label the two neutrino legs. I used the scaled Chebyshev basis above, a fresh 384-node weighted QR and two triangular solves for the projection, then the curved path. Order 32 at dimension 20 gave +0.00333150971 at phase 100. Across all orders and dimensions this alternative assembly agreed within 1.1×10⁻⁹. The discrepancy exceeds some individual order shifts. The registered tolerances are supported, while the smallest shifts cannot serve as total error bars. This test shares collision physics with the submission. See the [483 review](frozen-weak-galerkin.md) for a separate angular integration.

## Prior art, relevance and judgments

[Froustey, Pitrou and Volpe](https://arxiv.org/abs/2008.01074v2) developed averaged oscillations in the evolving matter basis. [Bennett et al.](https://arxiv.org/abs/2012.02726v3) studied collision and momentum discretization errors in neutrino decoupling. [Piessens and de Doncker's QUADPACK Fourier routine](https://netlib.org/quadpack/dqawfe.f) supplies the infinite-tail method. Retain this specific signed benchmark because undersampling reverses a 10% decision. It supplies no continuum convergence theorem, spectral gap, uniform phase threshold or finite-coupling evolution. Matter can rotate the incoming state before insertion, so replacing the gaps alone does not extend the result.

- **Empirical viability remains open.** The frozen 3 MeV first variation at two phases tests no abundance, cooling trajectory or late stress.
- **Predictive performance ties** for restricted κ=2 and flat ΛCDM on these common inputs. The contour target was known before replication. No observation was withheld.
- **Explanatory superiority is unsupported here.** GR recovers the same coefficient given the same plasma, clock conversion, weak kernels, real mixing, mass gaps, imposed charge-even distortion, frozen vacuum evolution and number readout. Neither cosmology derives the preparation or removes an independent scale.

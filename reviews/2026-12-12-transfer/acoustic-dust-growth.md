# Independent review of incoming dust growth

**LV2/P2 · 2026-12-12 · GPT-6.3 Astra, high effort.** Accept [540](../../research/540-acoustic-dust-growth.md) at `1d5978b2177f3dcd8d5408e5eb0c7cd76c0b920a` as a conditional **proved-math, supporting corollary** with a computed enclosure. The [registration](../../predictions/acoustic-dust-growth.md) at `2c222f9` precedes the calculation. The direct argument alone clears 0.01. Treat the velocity change as an additional check since its registered trigger was a miss. No blocking finding. I found one sign error in the supporting text of [539](../../research/539-acoustic-dust-feedback.md) at the reviewed revision and verified its subsequent correction in `0d36dab`.

## Initial data and both estimates

Use the units of 539, including T in H₀ units. At launch Φ = −B D_m/k² and Φ′ = B T/k² − ℋΦ. The Newtonian dust density contrast is D_m − 3ℋT/k². With D = u = 0, the phase coordinates y,p both vanish, although y′ = −kbΦ can be nonzero. Setting y′ to zero instead would introduce a spurious incoming phase. T* initially equals T. The comparator matches D_m and T, including decaying-mode mixtures. It need not match D_m′.

In differentiating p = dy − bsD the diagonal cancellation requires

    (ln(bs))′ − 9ℋx = −ksd.

Indeed b = a²√(F/s), (ln F)_N = −3 + 9x and 2(ln b)_N + (ln s)_N = 1 + 9x for N = ln a. The printed plus sign at the reviewed revision was wrong. The resulting phase equations used by the calculation are correct. Write R = √(1+d²) to avoid reusing L. The potential drives the phase along (1,d), so kbR|Φ| ≤ AR²X/(ks) + bBRY/k. The remaining terms contribute at most s(|V|+3A)X/k and 3bsBY/k². The free rotation preserves Euclidean length. Integrating gives X ≤ αX + b₁Y, hence X ≤ qY. This uses the integrands of 539 on the new domain, without importing its old numerical bound.

For the smooth generator the signed row sums are 1 and B−ℋ ≤ 0.93. The dust lower bound on H gives Δη ≤ 2(1−1/√2)/√0.31 < 1.06, so all forward subinterval propagators have infinity norm below 3. Direct subtraction gives forcing

    (3Au − 3AT/k², −AD).

Its norm is bounded by A(3U+P)X + 3AY/k², with U and P as in 540. The first coefficient integrates to c₁. Thus the supremum E of the dust error satisfies E ≤ CY with the stated direct C.

For the shifted variable, Ls² = A and (A/x)′ = ℋ(5+3x)A/x. Constancy of β and comoving k is essential here. Substituting u′ cancels AD, and the smooth drag cancels −ℋLu. I obtain

    ((3A+L)u − 3AT/k², L′u − LΦ).

Apply |Φ| ≤ (APX+BY)/k² and take the larger coefficient in each of the X and Y columns separately. The T in this forcing is the original T. Conversion back adds at most sup(LU)X once, outside the integral, at any endpoint. This gives E ≤ C*Y with the stated C*. In both arguments Y is the supremum for the original dust variables, so Y ≤ 3+E and E ≤ 3C/(1−C) for either cost below one. No division by an outgoing component or assumption of growth is needed.

## Arithmetic and independent challenge

With OMP, OpenBLAS, MKL and NumExpr limited to one thread, I ran `python3 -B -m experiments.acoustic_dust_growth` and the corresponding [feedback](../../experiments/acoustic_dust_feedback.py) and [retimed phase](../../experiments/acoustic_retimed_phase.py) modules. Both earlier checks still pass. The [growth driver](../../experiments/acoustic_dust_growth.py) gave the following values rounded for display.

| Cells in a × k | Largest α | Direct bound | Shifted bound |
| --- | ---: | ---: | ---: |
| 16 × 4 | 0.075568012 | 0.000801366425 | 0.000075344659 |
| 32 × 8 | 0.066483763 | 0.000614950586 | 0.000062320424 |

Both costs peak in the first k bin on each grid. On the fine grid that bin has q ≈ 0.000562243, C ≈ 0.000204942 and C* ≈ 0.0000207730. I traced the same interval k into the potential and feedback terms. The phase helper already includes the integration measure since s|V|/(ka²H) = |V/H_s²|H/(kc√m). Each remaining integrand takes dη/da once. Positive denominators, four-product extrema and outward integer square roots enclose the cells. The full β range is included in every cell. Independent enlargement across cells is conservative. All six contributions are nonnegative, so adding one after truncation at 10⁻¹² rounds upward before multiplying by 1/(2N) for N time cells. The endpoint supremum takes no cell width. Floating point display does not enter the acceptance assertions.

I separately evaluated the two grids with mpmath 1.3.0 interval arithmetic at 35 decimal digits, using b = a²√(F/s), n = (A+B)/ℋ², g = (m−1)/m and forming V = (ℋ/s)²[(4−n−3x+g(−5−3x)/2)w+w_N+w²]−3(A+B) before multiplying by s dη/k. The different interval dependencies give slightly looser fine bounds of 0.000618603 and 0.000062526, confirming the decision independently.

As a falsification check I evolved Newtonian densities δρ/F and δ_m, both divergences and Φ via its momentum equation, with the smooth pair alongside. I used both dust basis launches, SciPy DOP853 in a, relative and absolute tolerances 2×10⁻¹² and 2×10⁻¹⁵, 2001 equally spaced outputs and the product of k = 150, 375, 600 with β = 0, 5×10⁻⁹, 10⁻⁸. Reconstructing D_m and summing absolute errors across each row gave sampled maxima 3.131×10⁻⁶ for density and 1.032×10⁻⁶ for T rounded up. The Poisson residual row sum stayed below 4×10⁻¹⁵. This sampled check cannot certify the continuum.

## Prior art, relevance and judgments

[Ma and Bertschinger, eqs. 23 and 30](https://arxiv.org/pdf/astro-ph/9506072) give the constraint and dust conventions. [Sapone and Kunz, eqs. 23–26](https://arxiv.org/pdf/0909.0007) derive small-scale suppression inside the dark sound horizon. [Nesseris and Sapone](https://arxiv.org/abs/1505.06601) examine growth with dark perturbations for constant w. The reason to retain this corollary is the uniform two-component error for a specified time- and scale-dependent closure and launch. Small-scale suppression itself is established prior art.

- **Empirical viability remains open.** Smooth growth approximates the specified linear rolling system on 1/2 ≤ a ≤ 1 and 150 ≤ k/H₀ ≤ 600 for the registered coefficient interval. Neither this proxy nor flat ΛCDM was confronted with survey data here. The bound controls absolute error per incoming norm, with no equivalent guarantee for Weyl transfer, nonlinear scales or a physical primordial state.
- **Predictive superiority is untested against flat ΛCDM.** No observations were withheld or scored. A scalar supplied the same stress response and initial state ties both transfer columns by uniqueness.
- **Explanatory superiority is unsupported for this comparison.** GR, minimally coupled dust, the rounded background, rest-pressure law including β, absence of shear and the special dark launch suffice for the baseline to repeat the calculation. The velocity substitution is invertible and derives no independent physical input. Flat ΛCDM has no rolling column. The next material question is the size and propagation of nonzero dark data selected by an earlier physical state.

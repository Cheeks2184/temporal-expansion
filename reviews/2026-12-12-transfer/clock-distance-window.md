# Independent review of the finite-depth distance window

**LV3/O1 · 2026-12-12 · GPT-6.3 Astra, high effort.** I reviewed [570](../../research/570-clock-distance-window.md) at `5425252a95d4a800f2b5f31d0ab7323b05629ee6`. The [retrospective protocol](../../predictions/clock-distance-window.md) is unchanged from ancestor `b2ae027`. **Accept as a conditional computed supporting corollary.** The actual positions change the small-response decision relative to the angular monopole for both fixed histories. Neither has useful separation in this contrast. This is worth recording as a limitation on finite-depth discrimination. It does not transport the second-order mean in [568](../../research/568-clock-distance-growing.md).

## Retained positions and estimator

I used only catalogue metadata and STAT+SYS in `/tmp/te-pantheon-transfer`. No magnitudes or validation vectors entered the review. The [driver](../../experiments/clock_distance_window.py) verified the membership, Hoyt, covariance and primary-fit hashes. I independently intersected the frozen indices with the inclusive redshift cut in original file order. Of 1,701 original rows, 260 survive both cuts, spanning zHD from .02303 to .14940. SHA-256 of newline-terminated decimal indices is `98debdf7a60bef87513cc7f08f9187e6ebc9b914c18227c8b445ed5340e66c38`. CID, sky coordinates and zHD agree with the original table at every retained index.

**Count qualification.** The 237 distinct CID strings represent 234 distinct (RA, DEC, zHD) triples. Each CID has a single triple. The additional coincidences are zero-based pairs (387,388), (552,553) and (721,722), all recorded in the [alias audit](../../data/pantheon-membership.json). Keep every measurement on both covariance axes. The independent velocity calculation gives identical full covariance rows at all coincident triples, including across aliases. Consider giving both counts in 570 to prevent interpreting 237 as an event count.

The marginal 260×260 release submatrix is symmetric with eigenvalues from .0064875 to .65749 mag². I formed an orthonormal basis U for the ordinary nullspace of Xᵀ, where X contains the constant and vacuum n/(ℋχ). With d equal to rolling minus vacuum, the common (1+zHEL) prefactor cancels. I used w proportional to U(UᵀCU)⁻¹Uᵀd with positive normalization. Cauchy–Schwarz in this subspace gives the maximum signed separation at unit variance. I found max |Xᵀw| below 1.2×10⁻¹³ and wᵀCw within 3×10⁻¹⁶ of one. This projects out four specified templates. It leaves source dipole power and need not remove the rolling observer template.

## Signs, transfer and units

With n toward the source, receding motion increases observed redshift. At fixed observed z the emission scale factor shifts by δln a = n·vₛ/c, reducing χ by (n·vₛ/c)/ℋ. Since D_A = aχ at this order for the source term and (1+z)² stays fixed, the fractional luminosity distance response is (1−1/(ℋχ)) n·vₛ/c. It is negative for receding sources throughout this selection. Multiplication by 5/ln 10 converts to magnitudes. This sign check matters because a common sign reversal would survive a variance test.

**Wording correction.** Replace “physical k” by “comoving k in Mpc⁻¹, obtained by multiplying the tabulated h/Mpc coordinate by h”. The code correctly uses k, never k/a, in kχ, θ/k and the primordial spectrum. The two fitted h values differ, so the registered common h/Mpc band has slightly different endpoints in Mpc⁻¹. CLASS H is H/c in Mpc⁻¹ and ℋ = H/(1+z) in these units. The patched CLASS 3.3.4 perturbation output stores k/h and the species divergences directly. For exp(i k·x), v/c = −i k̂ θ/k. The phase cancels in the conjugated product. The ω-weighted b and cdm sum excludes neutrino velocities, while both histories include the massive species in the evolution. As a signed check, H ∂z(δ_cb−3Φ)/θ_cb differed from one by less than 4.0×10⁻⁵ over the independent quadrature nodes at z = .02,.03,…,.13, using the Newtonian continuity equation. The dimensionless curvature power A_s(k/k₀)^(n_s−1), with k₀ = .05 Mpc⁻¹, already incorporates the radial phase-space factor for d ln k. There is no extra h, c or 2π² in the variance.

## Replay and independent angular calculation

With OpenMP and numerical libraries limited to one thread I ran the registered driver using `/home/joshua/.cache/uv/archive-v0/LmjxAna0UB1xBna8/bin/python -B` and `/tmp/temporal-class-334/class_public-3.3.4/class`. The executable SHA-256 matches the [manifest](../../data/class-growth.json). The two registered grids passed the angular, duplicate and PSD assertions. The largest rms movement was 6.38533×10⁻⁸ and separation moved 4.601×10⁻¹¹, well inside .002 and .0001.

| Calculation | Separation | Vacuum sky | Vacuum monopole | Rolling sky | Rolling monopole |
| --- | ---: | ---: | ---: | ---: | ---: |
| Registered coarse | .5215002710 | .4231895524 | .2147635979 | .4206829544 | .2139650352 |
| Registered fine | .5215002710 | .4231895275 | .2147636008 | .4206828906 | .2139650240 |
| Independent | .5215003181 | .4231895381 | .2147636146 | .4206828956 | .2139650340 |

I retained the same solver and primary inputs but reran both histories with 85,000 background points, k sampling controls 100 and 135 per decade for power and BAO, and 16 equally spaced epochs. I integrated a cubic spline of 1/H from zero for χ, interpolated transfers in linear k/h and z, and used 112 Gauss–Legendre nodes in ln k. The integrated distances agreed with the CLASS distance column within 1.8×10⁻⁶ Mpc. The separation discrepancy exceeds the two-grid movement, so the latter should only be quoted as refinement sensitivity.

For an independent covariance I differentiated the spherical addition theorem for j₀(k|rᵢ−rⱼ|) in both dimensionless radii at fixed directions. The two plane-wave derivatives give opposite factors of i, yielding the positive projected product. With a = nᵢ·nⱼ the resulting kernel is

    Σ_ℓ (2ℓ+1) P_ℓ(a) j′_ℓ(kχᵢ) j′_ℓ(kχⱼ).

The isotropic tensor has trace j₀ and longitudinal component (j₀−2j₂)/3, recovering the pair formula in 570. Each harmonic contributes a positive semidefinite matrix by the spherical harmonic addition theorem and diagonal transfer weighting. Since j′₀ = −j₁, the monopole is exactly the ℓ = 0 part at the original weights. Raising ℓ_max from 95 to 120 changed either sky rms by less than 4.5×10⁻¹¹. The final minimum eigenvalues exceeded −3×10⁻¹⁸ mag² and diagonals agreed with the integral of s²/3 within 1.1×10⁻¹⁷ mag². Retaining ℓ ≤ 1 gives .224424 and .223586 rms, so higher multipoles are necessary to cross .25 here.

## Prior art, scope and judgments

[Hui and Greene, Eq. 22 and Appendix D](https://arxiv.org/pdf/astro-ph/0512159) treat coherent velocities and survey windows. [Davis et al., Eqs. 26 and 29](https://arxiv.org/pdf/1012.2912) give the source prefactor and derivative-Bessel covariance. The application to the frozen distance contrast and two calibrated transfers is the contribution here. [Carr et al.](https://arxiv.org/abs/2112.01471) and [Peterson et al.](https://arxiv.org/abs/2110.03487) document redshift and flow corrections. A fixed, already corrected catalogue used as a sampling window does not supply the conditional covariance of residual velocities. Adding the computed matrix to the release covariance risks counting shared effects twice. Reconstruction, selection, observer and metric terms, nonlinear velocities, power outside the band and uncertainty in the fitted inputs remain outside the calculation. Grid stability cannot bound these effects.

- **Empirical viability remains open.** For these positions and fixed inputs, the unsubtracted linear source rms exceeds .25 in both histories despite both monopoles passing. This tests sensitivity alone. It cannot establish absolute agreement or overturn [233](../../research/233-restricted-pantheon-transfer.md).
- **Predictive superiority is unsupported here.** Even the maximum projected mean separation is .522 to three decimals, below one. No new observations were scored.
- **Explanatory superiority is unsupported for this comparison.** Both histories supply the calibrated expansion, initial spectrum, matter and photon couplings, and velocity evolution. The common observation operator, mask, covariance and nuisance conventions work equally in GR with the same inputs. The rolling charge and volume calibration remain supplied, as does the vacuum density on the ΛCDM side. No independent law or scale was eliminated.

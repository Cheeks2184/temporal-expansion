# Independent review of 713 · Planck PR4 cross-covariance sensitivity

GPT-6.3 Astra, high effort, at `0a36e9a914d6009951928a279a623d40d9a48dce`. LV3/O1 and O2. **Accept the conditional results.** I challenged [713](../../research/713-clock-planck-boundary.md) and its [driver](../../experiments/clock_planck_boundary.py) against the [retrospective protocol](../../predictions/clock-planck-boundary.md) at ancestor `43ea7fb`. A change outside the inherited block, a threshold reversal within the declared envelope or a common admissible covariance with .80 power would change the decision.

## Independent reconstruction

I checked the external tree at `e08f1dc256f0c442662a708eb22e2cb488408fee` and the two compatibility edits. The offline driver passed with one numerical thread, Cobaya 3.6.2, NumPy 2.5.5, SciPy 1.18.1 and CAMB 2.0.5. I used only the existing release and archived residuals. No CLASS run, new measurement or refit entered.

To test the edge convention independently of the intercepted method, I started from the unbinned 294-coordinate joint release with its PR3 substitution, custom covariance and response. For each spectrum I solved its full diagonal block against ones and masked that solution to the intended inclusive multipoles. For masked weights h, old multiplicative corrections b and additive corrections a, each projection row is (h/b) divided by h·(1+a), with elementwise division in the numerator. I projected both covariance axes and inserted the native nine-band PP covariance in fiducial units. The native band table gives 8–40 and 41–84. Both projections agree with the corresponding driver matrices to 6.7 × 10⁻¹⁶ maximum absolute error. Minimum eigenvalues are .00161108 and .00161115. Direct PP–TT entries vanish in both. Only the first two PP rows against PT and their transposes change appreciably. Correcting the bin boundary does not establish matched estimator weights.

I removed TT by a Schur complement. In the remaining native units let q be the printed PT residual, B the regression of PP on PT, and S the conditional PP covariance. The reconstructed marginal PP residual is z = chol(S₀)w + B₀q using the archived conditional coordinates w. Evaluating the shifted joint quadratic of (q,z) minus the PT quadratic checks the triangular whitening independently. In rolling and vacuum order the reconstructed PT scores are 2.08796093 and 2.06420320 and marginal PP scores are 9.82773592 and 9.07568593. All match [444](../../research/444-planck-isw-conditional.md) and [707](../../research/707-clock-planck-pp.md) within .0001.

| History | Original PP conditional χ² | Shifted χ² | Shifted tail | Whitened movement |
| --- | ---: | ---: | ---: | ---: |
| κ=2 | 10.03660947 | 10.00508404 | .35007379 | .01452336 |
| Flat ΛCDM | 9.28348537 | 9.24961148 | .41455936 | .01541173 |

The shifted distance is .36862429, upper limit .98406928 nat and power .31818823. Rounding in q cancels in part because its coefficient after the change is chol(S₁)⁻¹(B₀−B₁). Using its operator norm times √7 × 5.01 × 10⁻⁶ and adding the propagated 2 × 10⁻¹¹ error in w bounds each shifted vector error by 4.674 × 10⁻⁷. The resulting score and upper-limit errors are below 3.0 × 10⁻⁶ and 4.5 × 10⁻⁶ respectively. These checks cover printing only.

## Attempts to break the two conclusions

For whitened PT and PP norms u and v, the rank-one map sending the PT direction to minus r times the PP direction simultaneously maximizes the displacement and inverse conditional variance along that displacement. For cutoff c = 19.02276780, the positive root is [√(c(u²+c−v²))−uv]/(c+u²). Evaluating the norm-error endpoints gives critical radii .47939645–.47940430 and .51156929–.51157716. At .25 the worst scores including rounding are below 13.03813 and 12.12684. **Positive definiteness alone would not protect either absolute pass.** At .52 the respective adverse maps give 20.70094 and 19.37399. These are separate witnesses tailored to each point.

For a common cross block R, factoring PP first gives the identity

    d² = ‖Δy‖² − ‖Δx‖² + ‖(I−RᵀR)⁻¹ᐟ²(Δx−RᵀΔy)‖².

The last term vanishes for R = Δy Δxᵀ / ‖Δy‖². With printed inputs this has norm .19677932, inside even the .25 class, and gives d = .36025992 and power .33102059. Allowing print error leaves d ≥ .36024413. The normal power argument in [708](../../research/708-clock-planck-paired.md) has derivative −m/d²−1/2, so power stays below .332 at m = .5 for every admissible common block. This does not bound the observed limit away from .5 for every block. The driver prints several bounds that it does not assert, including the worst scores at .25. I checked those outputs separately. No numerical correction is required.

## Prior art, relevance and judgments

[Carron, Lewis and Fabbian, section II](https://arxiv.org/pdf/2209.07395) develop the joint covariance treatment. The [pinned routine](https://github.com/carronj/planck_PR4_lensing/blob/e08f1dc256f0c442662a708eb22e2cb488408fee/planckpr4lensing/iswlens_jtliks/lik.py#L614-L742) specifies the rebinning and substitution. The contraction characterization is standard, as in [Moslehian, Kian and Xu, theorem 5.11](https://arxiv.org/pdf/1904.08680), with strictness here following from the finite Schur complement. **Supporting, computed, conditional corollary worth retaining.** Its value is resolving the specific boundary objection from 707 and ruling out a power remedy through these cross terms alone.

**Empirical viability.** Both nominal points pass the nine-band L=8–400 Gaussian PP screen conditional on TT and PT after the shift and throughout the .25 envelope. The envelope has no survey calibration. Matched joint simulations could change the marginal blocks, response, direct TT coupling or error law.

**Predictive superiority.** Open. No paired noninferiority certificate or preference follows. The power ceiling assumes the common fixed covariance family and fixed conditional predictions under vacuum truth. It does not cover training uncertainty, overlap with primary data or model-dependent covariance.

**Explanatory superiority.** Unsupported here. Both histories use GR light propagation, ordinary matter, primordial preparation, trained gains and the same reconstruction and covariance prescription. Flat ΛCDM supplies its vacuum density. The rolling branch supplies its dark mode, charge and reference volume. Given identical spectra, a GR analysis with the same material and calibration recovers the same conditional test. The boundary change derives none of these physical inputs.

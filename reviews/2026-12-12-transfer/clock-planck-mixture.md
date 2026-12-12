# Independent review of 730 · Primary-weighted Planck lensing mixtures

GPT-6.3 Astra, high effort. Reviewed [730](../../research/730-clock-planck-mixture.md) and the [driver](../../experiments/clock_planck_mixture.py) at `3f95a80db3cac33b4be3fd57d117aad0cf409256` against the [retrospective protocol](../../predictions/clock-planck-mixture.md) in parent `cb8a113`. For LV3/O2 [optical depth](../../ledgers/claims.md), the challenge was whether integrating over the offsets could restore .80 power or whether the proposed witness falls outside the null after normalization and integration.

**Accept as a conditional, computed, supporting corollary.** The witness works for both priors on both grids. Even a test using all nine coordinates has power at most .7896324 at the specified vacuum center. A separate inequality below verifies membership in the null without numerical integration.

## Independent replay

I used only [719](../../research/719-clock-planck-depth.md)'s [derived CSV](../../data/clock-planck-calibration.csv), SHA-256 `729897ae3c0006b531176847d1b1181899d486e408a88dd2fb81ce7a36d0f243`. I found 16 distinct keys and used the 12 rolling and vacuum rows. No new sky data or CLASS. I ran `python -B -m experiments.clock_planck_mixture` and separately called `replay` with 720 interior cells on one numerical thread under Python 3.12.3, NumPy 2.5.5 and SciPy 1.18.1.

Independently I read w1–w9 by name, added plik, lowT and lowE in decimal arithmetic and normalized prior times exp(−χ²/2) separately within each history and grid. The fine central masses in rolling and vacuum order are (.83218192, .83370472) and (.55351330, .55621629). Neither the native check nor any PP residual enters the weights.

Set the vacuum central prediction to zero. For archived residual row sⱼ the component mean is μⱼ = v − sⱼ, where v is the central vacuum residual. The observation is v and the rolling center is −d for d = r − v. Thus the witness points **away** from the rolling center. I computed log vacuum density minus log rolling density directly at v. For expectations I used Cholesky factors of the two endpoint shifts' Gram matrices to sample their Gaussian projections by product Gauss–Hermite quadrature. The common linear noise term has mean zero. Each mixture can be integrated separately by linearity even though both score the same realization. Orders 32, 64 and 96 agreed within 3 × 10⁻¹⁵ nat.

| Prior | Grid | Observed | Vacuum mean | Witness mean |
| --- | --- | ---: | ---: | ---: |
| 1/4/1 | Base | .30033623 | .04636721 | .76636335 |
| 1/4/1 | Fine | .29189187 | .04522781 | .76469983 |
| 1/1/1 | Base | .24024457 | .03336450 | .69195440 |
| 1/1/1 | Fine | .23100526 | .03083820 | .69072290 |

The 360-cell driver differs by at most 2.14 × 10⁻⁶ nat. Doubling the cell count changes the results by at most 1.61 × 10⁻⁶. The largest base-to-fine movement is .00923932 in the observed score.

## Error bound and independent null check

The maximum shift length is .81876053 to eight decimals. In any unit direction the log-sum Hessian gives a tilted variance bounded by .82². At conditional cell means the linear Taylor term integrates to zero. The factor 1/2 in the remainder cancels the two coordinates. Per coordinate the expected conditional variance is bounded by .05²/4 plus the uncentered second moment of both tails, giving .00042025000001 nat as a conservative total bound. Convexity puts both log-sum errors in the same interval [0, bound], so their difference costs at most one bound per grid. Even adding two bounds to the largest movement leaves it below .011. This meets both protocol tolerances. The proof concerns exact arithmetic. Refinement alone mixes discretization and roundoff effects. The entry point runs 360 cells only.

For an independent decision check let x be the planning mean, Z standard normal and bⱼ = wⱼ exp(−‖μⱼ−x‖²/2). Relative to the true Gaussian, the expected log density of one mixture is

    F = E log Σⱼ bⱼ exp[(μⱼ−h)·Z]

for any fixed h, since the omitted linear term has zero expectation. Take h = Σ bⱼ μⱼ / Σ bⱼ. Convexity of log-sum-exp gives the lower bound and concavity of log gives the upper bound

    L = log Σ bⱼ ≤ F ≤ log Σ bⱼ exp(‖μⱼ−h‖²/2) = U.

Using the CSV decimals at 55-digit precision, L_vacuum − U_rolling at the witness is .68384861 and .68181356 for 1/4/1, then .60589271 and .60580557 for uniform, each in base and fine order. At zero, U_vacuum − L_rolling is at most .163600 across all four cases. This brackets the two decisions independently of the quadrature.

Project onto d/‖d‖. Under the witness the coordinate has mean 2.45, under vacuum zero, both with unit variance. Orthogonal coordinates have identical laws and are independent of this projection. The most powerful size .05 rule for this pair rejects below 2.45 − Φ⁻¹(.95), giving power .78963239085. Any test controlling size over the full null must satisfy that single constraint. The .80 target needs distance at least 2.48647486 even for the simple pair. No normal approximation to the mixture loss or nearest-null claim is necessary.

## Prior art, relevance and judgments

[Bridle et al.](https://academic.oup.com/mnras/article/335/4/1193/963423) integrate CMB calibration and beam uncertainties under Gaussian priors. [Hershey and Olsen](https://research.ibm.com/publications/approximating-the-kullback-leibler-divergence-between-gaussian-mixture-models) study bounds and approximations for Gaussian-mixture divergences. [Dong, Roth and Su](https://academic.oup.com/jrsssb/article/84/1/3/7056089) give the shifted-normal testing tradeoff. Retain the application to these particular primary-weighted predictions. It rules out a recovery of design power by this discrete averaging procedure, extending [719](../../research/719-clock-planck-depth.md)'s fixed-pair tests.

**Empirical viability.** The conditional PR4 absolute checks retain their original scope for both κ=2 and flat ΛCDM. This relative score supplies no new absolute test of either mixture. Fixed PR3 weights and the assumed conditional noise law leave training overlap and reconstruction covariance unresolved.

**Predictive superiority.** Neither history earns it. Both priors reuse one observed sky. The small expected losses at vacuum are planning calculations and give no confidence limit on the actual excess loss. The unrestricted Gaussian-mean null admits the witness without requiring a physical cosmology at that mean. A restricted mean family, a mixture as truth, a changed covariance or additional training observations would require a fresh argument. Comparative adequacy stays open.

**Explanatory superiority.** Unsupported here. Both sides receive Einstein gravity, ordinary matter, primordial and reionization calibration, fitted centers, the screened-amplitude path, offset masses, training scores and conditional covariance. Rolling adds the induced-volume law, rolling degree of freedom, charge and reference volume. Flat ΛCDM supplies a constant vacuum density. Given the same vectors, a Gaussian mixture calculation recovers the result for either history. It derives no physical scale, calibration prior or initial state.

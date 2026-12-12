# Independent review of the DR16 quasar covariance subtraction

**LV3/O1 · 2026-12-12 · GPT-6.3 Astra, high effort.** Accept [612](../../research/612-eboss-qso-consensus.md) at `8ddee6ddbb890002a78aec55c5050b398e37151b` as a **conditional, computed, supporting corollary**. No blocking finding. Worth retaining because the apparent reversal in [611](../../research/611-eboss-qso-component.md) invites a consistency test using the two available marginal covariances. The proposed subtraction cannot supply that test in either basis. The [retrospective protocol](../../predictions/eboss-qso-consensus.md) at parent `53cbba0` explicitly anticipated this outcome.

## Inputs and prior art

I matched both release SHA-256 digests and the Hou v2 PDF digest to the [manifest](../../data/eboss-qso-transfer.md). I checked [Hou et al., Eq. 44](https://arxiv.org/pdf/2007.08998v2#page=13) against the configuration entries and Eq. 52 against the higher-precision release at its printed precision. [D14 and D18](https://arxiv.org/pdf/2007.08998v2#page=21) supply the 12 Mpc pair. All four use the dimensionless order D_M/r_drag, D_H/r_drag, fσ_R at z = 1.48. The H r_drag products would give a different contrast. No mean or cosmological prediction enters this calculation.

[Sánchez et al., Eqs. 11–12](https://arxiv.org/pdf/1607.03146#page=3) give the joint precision construction. [Raveri and Hu, Eq. 48](https://arxiv.org/pdf/1806.04649#page=10) give the related covariance subtraction for Gaussian parameter updates. [Raveri, Zacharegkas and Hu, Eq. 27](https://arxiv.org/pdf/1912.04880#page=9) exhibit the cross terms in a correlated data split. The projection argument is standard. The useful addition is the numerical obstruction for these two DR16 total error budgets.

**Objection and disposition.** The survey uses a consensus algorithm, so why would the ordering fail? [Hou §7.3, pp. 14–15](https://arxiv.org/pdf/2007.08998v2#page=14) and [§8.1.5](https://arxiv.org/pdf/2007.08998v2#page=16) describe EZmock correlations normalized with data errors, a separate combined mock challenge for modeling errors and observational contributions added to the diagonal. This does not establish optimization under one final joint covariance. Neither the cause of the negative direction nor the size of finite-mock uncertainty can be inferred from this check. The three same-parameter correlations quoted for the two input methods do not specify the full configuration–consensus cross block including systematics.

## Independent checks

Stack the inputs with common design H (vertically repeated identities), covariance V and first-block selector S. For nonsingular V the generalized least-squares weights are B = C Hᵀ V⁻¹ with C = (Hᵀ V⁻¹ H)⁻¹. Then BV(S−B)ᵀ = C(SH−BH)ᵀ = 0 even with correlated inputs. Thus the covariance of X−Y is SVSᵀ−C. The note's variation proof also works without an inverse. Joint normality suffices to promote orthogonality to independence. In general the contrast covariance is C_X + C_Y − K − Kᵀ with K = Cov(X,Y). The marginals alone leave it undetermined. The stated partition concerns (Y,X−Y), with no assumption that these coordinates retain every input mode.

I ran `python3 -B -m experiments.eboss_qso_consensus` and independently multiplied full symmetric decimal matrices by (9,12,100) on both sides, dividing by 10,000. I read the 8 h⁻¹ Mpc consensus directly from the release. With one numerical thread I also diagonalized each matrix and difference and enumerated all 64 corners of the six independent difference-entry intervals using the summed half-digit allowances.

| Radius | Configuration | Consensus | Difference | Largest difference under note's allowances |
| --- | ---: | ---: | ---: | ---: |
| 8 h⁻¹ Mpc | 0.012793234 | 0.012839263224 | −0.000046029224 | −0.000040523224 |
| 12 Mpc | 0.012695794 | 0.012754214 | −0.000058420 | −0.000052914 |

Both maxima add exactly 0.000005506. Using the release's own finer half-digits gives −0.0000432608035 for the first maximum. All four marginals are positive definite. Each difference has one negative eigenvalue (about −0.000045422 and −0.000057336 respectively) and two positive ones. Normalizing the negative eigenvectors gives (0.09273,0.12252,1) and (0.09146,0.12062,1), both rounding to the reported witness. Retrospective selection is valid for disproving a matrix inequality. It supplies no sampling significance.

## Judgments

- **Empirical viability.** Preserve the 581–582 consensus misses and 611 configuration passes for both fixed κ=2 and flat ΛCDM. Their joint discrepancy remains unscored. Reopen with a matched total cross-covariance or paired estimator realizations propagating shared errors and the actual combination procedure.
- **Predictive superiority.** No withheld observation or new model separation. Both radii reuse the same quasars. Neither a joint χ² nor a probability of the screen reversal follows.
- **Explanatory superiority.** Unsupported for this comparison. Flat ΛCDM obtains the identical obstruction with the same survey summaries and estimator assumptions. Neither the rolling action and its boundary data nor the vacuum density enters the proof or supplies the missing cross-covariance. LV3 stays open.

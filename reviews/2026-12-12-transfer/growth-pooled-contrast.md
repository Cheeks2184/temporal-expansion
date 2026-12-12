# LV3/O1 · Independent review of the pooled growth contrast in 737

GPT-6.3 Astra, high effort, 12 December 2026. I reviewed [737](../../research/737-growth-pooled-contrast.md), the [driver](../../experiments/growth_pooled_contrast.py) and the [668 refactor](../../experiments/growth_common_null.py) at `1d16c08099e50f1821404e0b4486ec0d7ec8a650` against the [retrospective protocol](../../predictions/growth-pooled-contrast.md) at `657a2f7`. The question is whether the DR16 contrast forces rejection of common growth normalization for every allowed covariance.

**Accept the conditional mathematical and computed result with two minor reporting corrections.** The answer is no for unrestricted overlap, even with mutually independent DR1 bins. The only primary crossing at zero overlap is rolling with slope marginalized and a sufficiently small DR1 correlation cap. The protocol asks for the cost of equal treatment. The note gives the cost relative to inverse variance only. Include the arithmetic comparison below to remove ambiguity. Also replace “both grids” with “three archived DR1 runs” (coarse, fine, fine with doubled filter sampling). DR16 stays fixed throughout.

## Challenge to the covariance and weights

Let tᵢ = wᵢsᵢ and R = (1−e)I + e11ᵀ. For nonnegative weights each off-diagonal term in the pool variance increases with its correlation. R simultaneously attains their upper bounds and has eigenvalues 1−e and 1+5e. For unrestricted overlap append a unit-variance external coordinate with cross vector −Rt/√(tᵀRt). It is the negative standardized pool itself. This construction saturates Cauchy–Schwarz without assuming that every individual bin can be perfectly anticorrelated with DR16. Zero cross vector gives the other case. Mixing the joint correlation with arbitrarily little identity preserves the cap and approaches any singular endpoint through positive definite matrices.

I reconstructed each estimator directly from the release covariances. With growth index g and retained nongrowth indices u, use the row a with a_g = 1/p_g, a_u = −Σ_gu Σ_uu⁻¹/p_g and zero elsewhere. Then b̂ = 1 + a(y−p) and s² = aΣaᵀ. This drops slope before regression when omitted. Let C contain the seven original independent blocks, H embed the seven rows, and U = CHᵀ diag(1/s). For joint residual correlation T the lift C + U(T−I)Uᵀ preserves every block because the columns of C⁻¹ᐟ²U are orthonormal on disjoint supports. I evaluated the contrast directly in these 27 coordinates. Across 288 constructions every block matched to 10⁻¹⁵ and the smallest eigenvalue was above −10⁻¹⁶.

The extremizers are specific to each contrast. I challenged the conclusion with **one common positive definite covariance** across both histories, both slope treatments and all runs. Construct U once with slope retained and set T to identity except T_ELG,E = T_E,ELG = −0.20. This leaves DR1 blocks independent, hence satisfies every cap. The four fine inverse-variance scores in note order are 2.365667, 2.430077, 2.293539 and 2.341169. All runs stay below 2.431. This is a feasible counterexample to compulsory rejection, with no claim that the surveys have this correlation.

For e < 1 I enumerated all 63 nonempty supports without assuming a prefix. On each face of size k the stationary weights are proportional to dᵢ[dᵢ−eΣdⱼ/(1−e+ke)] for dᵢ = 1/sᵢ on that face. I discarded negative solutions, minimized the quadratic over the remaining faces and checked the inactive gradient inequalities. Strict convexity gives uniqueness. At e = 1 minimizing the weighted mean error selects ELG alone here. These weights and the directly lifted scores agree with the driver within 10⁻¹⁴. This optimization uses only errors and the cap. It does not maximize the observed gap.

## Numerical audit

I checked the eight SHA-256 values against the [galaxy](../../data/desi-dr1-galaxy.sha256), [DR1 QSO](../../data/desi-dr1-qso.md) and [DR16](../../data/eboss-qso-transfer.md) records. I ran the requested module with one numerical thread, the supplied interpreter and the three local paths, then independently read those files, [643's archive](../../data/desi-dr1-amplitude.json) and [649's rounded predictions](../../research/649-clock-growth-conventions.md). No CLASS or new sky data. The 668 module printed identical output before and after the refactor.

All eight displayed means and 32 primary scores round as printed. The two-sided four-test cutoff is 2.497705474412. Root finding gives the sole inverse-variance crossing at zero overlap for rolling without slope, with critical caps 0.0316780983, 0.0316809537 and 0.0316809537. Rejection requires a strictly smaller cap. At e = 0 that score is 2.529353. The primary unrestricted maximum on the fine run is 1.906116. Arithmetic weighting never crosses (maximum 2.458273 rounded upward across runs). The largest score ranges over the three runs in note order are 0.0001925194, 0.0000030025, 0.0001840511 and 0.0000024166 rounded upward. All discrete decisions repeat.

The table gives the largest fine-run increase in standardized gap from switching to minimax weights across the four rows and both overlap assumptions. Values are rounded to six decimals.

| Cap | Active bins | From inverse variance | From arithmetic mean |
| --- | ---: | ---: | ---: |
| 0 | 6 | 0 | 0.114931 |
| .10 | 6 | 0.030453 | 0.139551 |
| .25 | 5 | 0.157184 | 0.288541 |
| 1 | 1 | 1.457337 | 1.627757 |

At cap one the ELG-only scores range from 2.25561 to 2.37142 with unrestricted overlap and 3.17717 to 3.34002 with zero overlap. These are the reused [668](../../research/668-growth-common-null.md) pairs. The four-test correction applies to the primary weights at a specified covariance assumption. It does not account for inspecting multiple designs, assumptions or earlier analyses.

## Prior art, relevance and judgments

[Cocci and Plagborg-Møller, Lemma 1](https://arxiv.org/pdf/2109.08109#page=11) give the sharp worst-case linear standard error with known marginal variances. It recovers the free-overlap step for the pool and external estimate. [Valassi and Chierici](https://arxiv.org/abs/1307.4003v3) explain why increasing correlations can reduce uncertainty when BLUE weights change sign. [Koch](https://arxiv.org/abs/2102.06172) treats missing correlations for multivariate tests. The useful addition here is the survey-specific cap threshold and weight sensitivity. Retain as a **supporting corollary**. Reopen with credible residual cross-covariances and validation of a common multiplicative template response.

- **Empirical viability remains open.** For the fixed rolling and flat ΛCDM histories the pooled diagnostic cannot force separate normalizations under free overlap. At unity the rounded 649 inputs still give DR16 full / conditional χ² of 10.2664 / 9.6741 and 9.1584 / 8.6396 respectively, above [581's](../../research/581-eboss-qso-transfer.md) 7.815 / 3.842 gates. A contrast cancels a common shift and cannot certify absolute adequacy.
- **Predictive superiority is unsupported.** Both histories reuse the same known compressions and trained predictions. No withheld test selects one, including the isolated zero-overlap crossing.
- **Explanatory superiority is unsupported for this comparison.** Both sides supply fixed geometry, growth templates, calibration, within-bin errors, a shared amplitude response and the same assumptions about Gaussian noise and overlap. Flat ΛCDM recovers the entire pooling and covariance argument by substituting its own predicted means. The rolling field, charge and reference volume supply no independent derivation of the amplitude, covariance or calibration here.

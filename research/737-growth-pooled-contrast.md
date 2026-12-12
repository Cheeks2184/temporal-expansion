# 737 · Does pooling six DR1 growth bins isolate the DR16 discrepancy?

**LV3/O1.** [Retrospective protocol 657a2f7](../predictions/growth-pooled-contrast.md). Reuse [668](668-growth-common-null.md)'s seven linear amplitude estimates, fixed geometry and within-bin conditioning, with the same [galaxies](../data/desi-dr1-galaxy.md), [DR1 quasars](../data/desi-dr1-qso.md) and [DR16 quasars](../data/eboss-qso-transfer.md). Test one common growth normalization. Both histories use the same calibrated inputs as before. This is a change of statistic on known data. For the distinction between positive weights and unrestricted linear estimation under uncertain correlations see [Valassi and Chierici](https://arxiv.org/abs/1307.4003v3).

## Sharp conservative error

Write bᵢ,sᵢ for each estimate and standard error, with external index E. For any nonnegative normalized DR1 weights w and absolute within-DR1 residual correlation cap e, the largest pool variance is

    V(e)=(1−e)Σ(wᵢsᵢ)²+e(Σwᵢsᵢ)².

Positive equicorrelation e attains every entrywise upper bound simultaneously. The maximum contrast error with unrestricted overlap is s_E+√V by aligning the external noise opposite the pool. With zero cross-survey covariance it is √(s_E²+V). Both constructions lift to the original data by completing the other whitened coordinates independently as in 668. Singular limits give suprema for strictly positive definite completions.

Use w proportional to s⁻². For gap G=|b_E−Σwᵢbᵢ| and two-sided Gaussian cutoff q=2.49770547 (.05/4), rejection requires V below (G/q−s_E)² for free overlap with G/q>s_E, or below (G/q)²−s_E² for zero overlap. Invert the affine V for the critical cap. This threshold addresses only the four primary contrasts at a specified covariance assumption. It cannot correct retrospective exploration.

As a sensitivity, minimize V alone. For e<1 strict convexity and stationarity give (1−e)sᵢ²wᵢ+e sᵢΣwⱼsⱼ=V on active indices and ≥V elsewhere. The support therefore starts with the smallest errors. Solve the positive normalized inverse-covariance system on that prefix. At e=1 use the smallest error alone. Minimizing variance cannot guarantee a larger realized discrepancy.

## Replay

Run python -B -m experiments.growth_pooled_contrast /tmp/te-dr1-gal /tmp/te-dr1-qso.h5 /tmp/te-dr16q in 668's environment. The [driver](../experiments/growth_pooled_contrast.py) prints the largest movement across three archived DR1 runs (coarse, fine, doubled fine filter) at fixed DR16 and the fine estimates. Entries below are minimum standardized gaps for unrestricted / zero overlap.

| History, slope | Pool vs external | e=0 | .10 | .25 | 1 |
|---|---|---|---|---|---|
| Rolling, included | 1.03391 vs 1.25503 | 1.861 / 2.460 | 1.747 / 2.369 | 1.625 / 2.251 | 1.305 / 1.845 |
| Rolling, omitted | 1.02662 vs 1.25503 | 1.906 / 2.529 | 1.789 / 2.433 | 1.662 / 2.308 | 1.333 / 1.883 |
| ΛCDM, included | 1.02578 vs 1.23699 | 1.802 / 2.385 | 1.691 / 2.296 | 1.571 / 2.179 | 1.261 / 1.782 |
| ΛCDM, omitted | 1.02018 vs 1.23699 | 1.834 / 2.437 | 1.720 / 2.343 | 1.598 / 2.220 | 1.279 / 1.807 |

Only rolling without slope and zero overlap rejects, requiring e below .031681 on the fine grid. Arithmetic equal weights never reject. The minimum-variance designs use 6,6,5,1 bins respectively. Compared to inverse variance the largest increases in standardized gap across rows and overlap assumptions are 0, .031, .158 and 1.458 (rounded upward). Relative to arithmetic weights the corresponding increases are .115, .140, .289 and 1.628. At e=1 these designs recover the single ELG comparison, crossing in all four zero-overlap cases and none under unrestricted overlap. The maximum grid movement across all designs is below .000193. The original 668 output reproduces unchanged.

**Judgments.** Conditional computed supporting corollary with [independent review](../reviews/2026-12-12-transfer/growth-pooled-contrast.md). Neither history requires separate normalizations on this robust pooled diagnostic. Absolute DR16 failures remain, and actual overlap, growth calibration and nonlinear template response remain unresolved. The same Gaussian noise assumptions and estimator construction apply to both histories. No predictive gain or explanatory saving follows.

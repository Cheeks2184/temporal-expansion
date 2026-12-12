# Independent review of 572 · Redshift correction and velocity cost

**LV3/O1 · GPT-6.3 Astra, high effort · revision f12d59ed81ea49895cd729f0b4e99eda2971aaf0.** Accept [572](../../research/572-clock-distance-flow.md) as a conditional computed, supporting result for the [registered design](../../predictions/clock-distance-flow.md) at 9b44a95. A spurious second direction or an invalid lower bound could have reversed the decision. Neither did. The catalogue-specific cost is worth recording as a limit on this compression. The optimization method is standard.

## Are both directions resolved?

At fixed heliocentric prefactor, dχ/dz = 1/H in the chosen units and dz/dt = (1+z)δ at zero. Thus the sign and factor in f follow directly. This differentiates the distance prediction with weights, sample, templates and covariance held fixed. A common unknown amplitude gives two conditions if **each** prediction must be invariant. Invariance of the model difference alone would give only one. Neither condition controls a finite change or the stochastic residual after flow reconstruction.

I replayed the [driver](../../experiments/clock_distance_flow.py) on one numerical thread with the specified CLASS 3.3.4 binary (SHA-256 `5d1c5ed64e620195068c38e94a03e6fc52f2bc2c16bd0e60a66566a95a5db727`), NumPy 2.5.5, SciPy 1.18.1 and the hash-checked D40 inputs. The mask gave 260 rows and 237 identifiers. No magnitudes or blinded vectors were used. I reused 570's transfer and velocity matrices, independently formed δ as log1p((zCMB−zHD)/(1+zHD)), and formed the second direction as δ times the **difference of the inverse ℋχ factors** times 5/ln 10. Reconstructing both original columns agreed within 4.1×10⁻¹⁶ per entry.

The raw cosine of the two flow columns is 0.9999999084. Replacing the rolling column by the difference and normalizing each whitened column reduced the seven-column condition number from 6172.46 to 16.13. The smallest singular value was 0.11057. After projecting out the first five nulls, 20.005% of the normalized difference's norm survived. An SVD projection gave L′ = 0.484680574126 and L′/L = 0.92939659119. The minimum variance at the original response is 1.15770484147, leaving 0.07686305977 of squared radius. Dropping the second direction would give 0.979782813 retention for the vacuum null alone.

**Numerical caution.** The driver's largest absolute equality residual was 9.08×10⁻¹⁰ coarse and 4.65×10⁻¹⁰ fine, within the 10⁻⁹ gate with little coarse margin. For portability I recommend the rescaled difference basis above and a final check in the original columns. The independent solve below gave residuals below 2.3×10⁻¹² on both grids. No tolerance relaxation is needed.

## Independent lower bound in catalogue coordinates

Write Xᵀw = b for the six nulls and fixed signal, rescaling b with the columns, and R = .9⁻². For any λ ≥ 0 with M = A_vac + λC positive definite and any vector ν, the worst variance is bounded below by

    2 bᵀν − (Xν)ᵀ M⁻¹ (Xν) − λR.

Add λ(wᵀCw−R) and 2νᵀ(b−Xᵀw) to the vacuum variance and minimize freely over w. This argument needs neither a null-space QR nor a nonsingular velocity covariance. I solved M V = X, (XᵀV)ν = b, w = Vν and varied λ until wᵀCw = R. On the fine grid λ = 0.352236262364, the smallest eigenvalue of M was about 0.002527 and ‖Mw−Xν‖₂ was below 2×10⁻¹⁶. At the printed λ = 0.35223626 I kept w and ν fixed and recomputed M and r = Mw−Xν. Expanding the dual about w gives the conservative bound

    2 bᵀν − wᵀMw + 2 wᵀr − ‖r‖²/λ_min(M) − λR.

This still gave variance 0.0979444054110, or rms 0.312960709053.

The independent vacuum and rolling rms values were 0.312960709053 and 0.311001928157. The driver's feasible upper rms exceeded the independent lower by less than 9×10⁻¹². The fine weights on coarse matrices gave 0.31296073730 and 0.31100198916. Reoptimizing between grids moved the worst rms by 2.84×10⁻⁸ and L′ by 1.16×10⁻¹¹. Original and 571 sensitivities reproduced to the displayed precision. These are floating-point checks, without a formal rounding enclosure.

As a retrospective challenge, I also dropped one flow condition at a time on the coarse grid. The same vacuum dual gave rms 0.2637984 for the vacuum null alone and 0.2638276 for the rolling null alone. Even these weaker designs miss .25 on that grid. The precise two-null cost depends on resolving both directions.

## Prior art and judgments

[Carr et al., Tables 1–2 and §5](https://arxiv.org/pdf/2112.01471) distinguish the redshift frames and group quantities. [Peterson et al.](https://arxiv.org/abs/2110.03487) compare actual group and coherent-flow corrections. [Remazeilles, Rotti and Chluba, equations 31–33](https://arxiv.org/pdf/2006.08628) give a precedent for derivative nulls and their variance penalty. I found no matching bound for these two histories and this mask.

- **Empirical viability.** The .25 design fails for the stipulated unsubtracted source matrices and 90% retention. Absolute adequacy of either cosmology remains untested here.
- **Predictive superiority.** The original separation 0.52150027 already misses one. No independent residuals were scored and neither history earns a preference.
- **Explanatory superiority.** Unsupported here. Given the same redshift processing, survey covariance, geometry and power calibrations, flat ΛCDM admits exactly the same derivative and constrained-weight construction. The rolling premise derives none of those inputs. A validated residual velocity covariance or a different physical window could change the design decision.

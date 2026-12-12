# 572 · Can a common contrast reject the applied redshift correction?

**LV3/O1.** [Retrospective registration 9b44a95](../predictions/clock-distance-flow.md). Keep [570](570-clock-distance-window.md)'s files, retained rows, covariance, CLASS transfers and four nulls. Use only one more column, zCMB, from the same hash-checked release. [Carr et al., Tables 1–2](https://arxiv.org/pdf/2112.01471) distinguish the observer correction, host motion and group choices. The log difference here includes whatever rounding and group conventions enter the released pair. No velocity field is inferred from it.

Hold zHEL fixed. Set x=ln(1+zHD), δ=ln(1+zCMB)−x and perturb x by tδ. The model modulus depends on the product (1+zHEL)χ. Its derivative at t=0 is

    f=(5/ln 10) δ/(ℋχ).

This is a derivative of the predicted distance at changed input redshift. The source Doppler covariance instead describes velocities at fixed observed redshift. They are separate diagnostics. Nulling both f vectors removes first-order dependence for each model even if the true coefficient is unknown. This is stricter than nulling their difference. It neither removes arbitrary flow errors nor controls the finite change at t=1.

Project out both columns as in 570. If the new unit-noise separation is L′, the least variance at fixed original response L is (L/L′)² by Cauchy–Schwarz in whitened coordinates. Multiply the new matched contrast by L/L′, then apply [571](571-clock-distance-robust.md) with remaining squared radius .9⁻²−(L/L′)². All seven linear constraints are imposed before optimizing the two unsubtracted velocity variances.

**Result.** The original weight has derivatives −.448061 and −.447575 in vacuum and rolling order. The 571 optimizer gives −.400009 and −.399514. The expanded null space retains L′/L=.929397 before spending its remaining variance. The whitened seven columns after unit normalization have condition number 6172.46. On the fine grid the vacuum lower certificate at λ=.35223626 gives .312960709 rms. The feasible solution gives .31296071 and .31100193. The registered .25 threshold is therefore impossible under both nulls and the 90% retention requirement, even with freely signed linear weights. The one-unit distance discrimination question was already settled by L=.52150027.

Run python -m experiments.clock_distance_flow /path/to/class /path/to/D40. The [driver](../experiments/clock_distance_flow.py) reproduces 571 as a control. Worst rms changes by less than 3×10⁻⁸ and L′ by less than 2×10⁻¹¹ across the two grids. The covariance is used once. No magnitudes enter.

**Judgments.** Conditional computed supporting corollary. The [independent dual calculation](../reviews/2026-12-12-transfer/clock-distance-flow.md) reproduced the bound. To reduce cancellation the driver now uses the column difference and normalizes whitened columns. Both grids preserve the original nulls within 4.6×10⁻¹². This limits a common observation design. Neither history is excluded, no independent preference was tested and both require the same supplied redshift processing and power calibration. Reopen with an independently validated residual velocity covariance or a different physical survey window.

# 486 · Removing two lensing calibration directions

**LV3/O1.** The [asymmetric cuts](485-unwise-asymmetric-cuts.md) suggest testing each sample alone. For n=3…7 take its first n ACT cross bands and covariance C inflated by 399/(398−n). Let W be the inverse Cholesky factor and X the linear density and magnification columns at the nominal vacuum point. Let U be an orthonormal basis of the left null space of WX. The contrast Z=UᵀW has ZX=0 and ZCZᵀ=I. Thus it removes two full amplitude directions, even if a fit matching the data in those directions would require unphysical bias. It does not cancel source-distribution changes, nonlinear bias, transfer uncertainties or a change of cosmology. Related compression principle in [Alsing and Wandelt](https://arxiv.org/abs/1903.01473). [Registration at 86a4d63](../predictions/unwise-shape-only.md).

For each nonlinear target matrix T from [470](470-unwise-nonlinear-nuisance-shape.md), maximize ‖ZTx‖ over the four corners of the sample rectangle. Add the maximum ‖Ze‖ over the 2ⁿ vertices of the componentwise 10% error enclosure in [467](467-unwise-joint-source-allowance.md). Convexity and the triangle inequality suffice for this synthetic sum. A large upper bound alone cannot demonstrate physical failure. The target ranges remain bounded while the linear nuisance response is removed without bounds.

| Sample and n | Contrasts | Larger nonlinear norm | Off-grid | Sum |
|---|---:|---:|---:|---:|
| Blue 3 | 1 | 0.46979 | 0.25804 | 0.72782 |
| Green 3 | 1 | 0.03343 | 0.12664 | 0.16007 |
| Green 4 | 2 | 0.17725 | 0.13503 | 0.31228 |
| Green 5 | 3 | 0.50931 | 0.16763 | 0.67694 |

Only Green through ℓ=201 and 251 passes 0.5. They are nested alternatives. Leakage is below 2.1×10⁻¹⁴. [Independent verification](../reviews/2026-12-11-transfer/unwise-shape-only.md) using an unwhitened null basis reproduces [all ten rows](../data/unwise-shape-only.csv). Counting only n−2 fixed contrasts for the precision correction instead gives 0.16048 and 0.31307. Both pass. [Driver](../experiments/unwise_shape_only.py)

**Judgments.** Conditional computed supporting corollary. The two prescriptions could share errors. No observations were scored, no prediction won and no fundamental scale was derived. A change parallel to the discarded directions is invisible. Check both fixed cosmologies for a surviving shape difference before considering the validation vector.

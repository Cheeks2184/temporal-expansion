# 620 · DR1 quasar growth conditional on the measured distances

**LV3/O1.** [Original screens](../predictions/desi-dr1-qso-shapefit.md) and [full-power mapping d48fb0f](../predictions/desi-dr1-full-pivot.md). [Input and replay](../data/desi-dr1-qso.md). The [public likelihood](https://github.com/cosmodesi/desi-kp-cosmological-likelihoods/blob/7d51f4f86dc3bee6bf10f1a684913c943a89a844/dr1/cobaya/desi_shapefit_bao_all.py#L147-L196) and [independent source check](../reviews/2026-12-12-transfer/desi-dr1-df-definition.md) identify the observable. The full linear cb spectrum, including wiggles, enters the pivot, with no explicit slope factor.

## Transfer

Use the [619](619-desi-dr1-pivot.md) trial cb velocity and density rms. At z=1.4905017757527006 the [driver](../experiments/desi_dr1_full_pivot.py) computes the reference with cosmoprimo DESI and CAMB as in the release. It gives r_d h=99.081652, D_V/r_d=26.028529 and D_H/D_M=.42278273. In each model's own h units form s=r_d h/(r_d h)_fid and

    X = (σ₈,θcb / σ₈,cb) √[P_cb(.03/s)/s³],      df = X/X_fid.

The two solvers give fiducial df=.999898 on both grids against unity. The maximum relative prediction movement was below 1.91×10⁻⁷. Only after these checks did the reader open the third mean and covariance entries. As in [581](581-eboss-qso-transfer.md), apply inverse Cholesky distance first. The final signed coordinate is model minus estimate conditional on the two distance residuals. Its square is included in the full score.

| Fixed history | qiso | qap | df | Conditional pull | Full χ² |
| --- | ---: | ---: | ---: | ---: | ---: |
| Rolling | .993935 | 1.007912 | .990061 | −1.47647 | 2.22110 |
| Flat ΛCDM | .995281 | 1.007610 | .994327 | −1.45667 | 2.19521 |

Both satisfy 7.815 full and 3.842 conditional. The [618](618-desi-dr1-qso.md) rounded-reference stress also passes with full scores 2.22489 and 2.19916. For those two references score changes under refinement are below .00000859. The [independent replay](../reviews/2026-12-12-transfer/desi-dr1-growth.md) covers all six reference combinations with changes below .00000867 and unchanged decisions. The measured ratio 1.111643 is higher than both predictions. Model separation is .07162 covariance units. Precision of numerical integration is distinct from accuracy of the shared tracer and nonlinear response model.

**Judgments.** Conditional computed supporting corollary. This is a descriptive agreement with the released three-coordinate marginal at two fixed trained points. It does not erase the [eBOSS consensus miss](581-eboss-qso-transfer.md). Catalogues and estimators differ, and shared cosmological modes and DR2 training preclude treating the scores as independent. There is no propagated parameter uncertainty, nonlinear recalibration or established comparative predictive advantage. The rolling theory derives no new normalization of the tracer or ruler. Explanatory superiority remains unsupported.

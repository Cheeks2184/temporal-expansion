# LV3/O1 · Independent review of DR1 template shifts in 654–655

GPT-6.3 Astra, high effort, 12 December 2026. Reviewed [654](../../research/654-desi-dr1-mock-shifts.md) and [655](../../research/655-desi-dr1-joint-stress.md) at `96f5827cdc88a1b43a77612afc6f447be10573b9`. The [growth](../../predictions/desi-dr1-mock-shifts.md) and [joint](../../predictions/desi-dr1-joint-stress.md) protocols at `3d107a4` and `5348e66` precede the respective results. Both reuse observations. The question is whether either stress overturns the simultaneous DR1 decisions at unity or leaves a common amplitude meeting the unchanged [649](../../research/649-clock-growth-conventions.md) requirements for **every** allowed shift.

**Accept both as conditional computed supporting corollaries.** The calculations pass. They qualify the fragility of the amplitude adjustment. Neither demonstrates a bias, a model exclusion or a relative likelihood. Keep the two tests together as one robustness check on the existing data.

## Prior art and transfer of units

[Brieden, Gil-Marín and Verde](https://arxiv.org/abs/2106.07641) introduced the ShapeFit compression. [DESI 2024 V §5.3](https://arxiv.org/pdf/2411.12021v5#page=38) motivates the .2 scale for distance and growth, with larger shape effects. I verified the hashes of that paper, the [release implementation](https://github.com/cosmodesi/desi-kp-cosmological-likelihoods/blob/7d51f4f86dc3bee6bf10f1a684913c943a89a844/dr1/cobaya/desi_shapefit_bao_all.py#L147-L196) and [Gsponer et al. v2](https://arxiv.org/pdf/2509.08057v2#page=28) against the project manifests.

Gsponer et al. §§4.1–4.3, 5.3–5.4 and 6.2 use 25 complete Abacus-2 realizations at baseline truth. Five grids reuse those realizations. The low-σ₈ case changes only the template. Their MAP shift subtracts the expected value in each analysis and then differences the secondary and baseline residuals. The denominator in Eq. 6.2 uses DR1-like statistical uncertainties from a separate procedure with 1,000 EZmocks, fibre assignment, angular cut and covariance rescaling. It differs from both the uncertainty on the mock mean and the packaged spectrum plus reconstructed BAO covariance.

All 24 entries of [the transcription](../../data/desi-dr1-mock-shifts.md) agree with Table 4, including the printed .15 and .45. Growth in increasing redshift order is .08, .02, .13, .08, .12, .07. The paper fixes n and varies m, interpreted as m+n. It fits f at fixed template amplitude and interprets it using the reference rms. Table 4 labels growth fσs8 while Appendix A Table 5 prints fσ8. Neither supplies the released df shift. The release uses a ratio of f√Ap with full density power at the rescaled pivot, and a smooth logarithmic slope difference for dm. Using the Table 4 numbers on release widths is an explicit proxy. No common signed vector, covariance of the shifts, coverage probability or calibration under rolling truth follows. In particular, the .2 growth-only box and the joint box are not nested.

## Independent reconstruction

One numerical thread, no CLASS run or additional sky data. I checked the [five galaxy hashes](../../data/desi-dr1-galaxy.sha256), [QSO hash](../../data/desi-dr1-qso.md), labels in each observable, covariance and window, identity windows, redshift ordering and positive definite symmetric covariance. I used the [archived predictions](../../data/desi-dr1-amplitude.json) from the reviewed revision, SHA-256 `885521b3df52402632bf93603adcd624010b61024f0efdefa9f81a9206f3d613`. The numerical review is conditional on these predictions and the [previously checked DR16 endpoints](clock-growth-conventions.md).

The release uses x = qiso = (AB²)^(1/3) and y = qap = A/B, with A parallel and B transverse in ruler units, consistent with the directions in Gsponer et al. Eqs. 2.3–2.4. Thus A = xy^(2/3), B = xy^(−1/3). The two Jacobian rows at the observed center are (A/x, 2A/(3y)) and (B/x, −B/(3y)). I contracted each row with the original covariance including the cross term. For parallel and transverse shifts u,v I used

    δx = x (u/A + 2v/B)/3
    δy = y (u/A − v/B).

I also recovered x from the weighted log mean of positive A+u and B+v and y from their ratio. I applied the last two Table 4 columns in slope, growth order, swapping them for the released df, dm order. The original scoring covariance stays fixed. Each full or conditional score at fixed b is a convex quadratic in affine displacements. The endpoint or vertex check therefore covers each affine box. Intersection over tracers suffices because each test uses only its own tracer. Nonlinear inversion has only a vertex check here.

Independently of the project Cholesky routines I inverted each retained covariance to W, dropping dm **before** inversion for the marginal test. For prediction minus shifted measurement r I used rᵀWr and (Wr)ᵢ²/Wᵢᵢ. Index i is slope in 636 and growth in 643. Only predicted df scales with b. I bracketed both roots of the larger score excess on [0,1] and [1,2] for each case. The .05/12 upper-tail cuts are 15.27330837, 13.22899872 and 8.20971623 in four, three and one dimensions. Both project drivers then reproduced my results.

| Stress and history | Maximum full / conditional slope at unity | Fine b with slope | Fine b without slope |
| --- | ---: | ---: | ---: |
| 654 rolling | 9.485928 / 3.578233 | .93213353–1.08391848 | .91223500–1.07825975 |
| 654 flat ΛCDM | 9.525989 / 3.242798 | .92932380–1.08018447 | .91377024–1.07527393 |
| 655 affine rolling | 10.032951 / 4.766051 | .92970504–1.08403464 | .91618556–1.08150507 |
| 655 affine flat ΛCDM | 10.113421 / 4.377652 | .92690573–1.08030005 | .91917922–1.07850316 |

Maxima include all three grids. All simultaneous decisions pass. At the pointwise .05 level the 654 full score crosses for ΛCDM in LRG2 only. In 655 both histories can cross for LRG2 full and QSO conditional slope. Exact inversion changes zero of 1,152 individual simultaneous comparisons. Largest endpoint differences are .000030823 across grids and .000058267 between maps, or .000020518 between maps after intersection. All meet the protocols.

QSO binds below with slope, LRG2 without. ELG2 conditional growth binds above throughout, at negative df shift in 654 and at signs (−,+,−,−) in Table 4 order in 655, with either slope sign equivalent when marginalized. Unity passes every case. Unshifted 1.10 passes only rolling with slope. No stressed interval retains 1.10 uniformly.

## Signed decision and scope

All DR1 lower edges lie below unity and all upper edges below the DR16 upper limits. I subtracted the outward DR16 lower-edge ranges [1.094287, 1.094312] rolling and [1.078929, 1.078954] vacuum from the robust DR1 upper edges. These brackets cover both 649 proxies and grids. The following envelopes include all DR1 grids and both 655 maps at the vertices, rounded outward.

| Stress and history | With slope | Without slope |
| --- | ---: | ---: |
| 654 rolling | −.010401 to −.010368 | −.016053 to −.016027 |
| 654 flat ΛCDM | +.001223 to +.001256 | −.003681 to −.003654 |
| 655 rolling | −.010285 to −.010245 | −.012807 to −.012774 |
| 655 flat ΛCDM | +.001339 to +.001379 | −.000451 to −.000418 |

All signs survive ±.0001. A negative entry rules out one b that works for every allowed displacement in that test. It leaves favorable displacements possible. Indeed the unshifted rolling four-coordinate interval overlaps DR16. No allowance was applied to DR16. The slight change of nominal sign in 649 remains unresolved on its original terms.

* **Empirical viability.** Both trained histories pass these simultaneous DR1 screens at unity. Neither repairs the earlier DR16 miss there. The measured joint survey response, training uncertainty and validity of the template under rolling truth remain open.
* **Predictive superiority.** Neither earns it. These are retrospective intersections on reused summaries without cross-survey covariance. A positive width for ΛCDM with slope supplies no held-out score or probability of success.
* **Explanatory superiority.** Unsupported for this proposal. Give flat ΛCDM the same ruler, calibrated transfer, tracer conventions, shift freedoms and adjustable common normalization. It also passes the DR1 screens and retains the positive four-coordinate overlap. Neither background law derives b or the template response. A matched forward analysis under alternative true cosmologies with signed correlated shifts could change the transfer assessment.

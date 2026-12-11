# 470 · Can nuisance freedom absorb the nonlinear lensing signal?

**LV3/O1.** At the nominal flat ΛCDM point a linear matter template fails the 0.5 covariance-unit allowance even when given all four bias and magnification freedoms in the [registration](../predictions/unwise-nonlinear-nuisance-shape.md) at 1e1cb6a. This is a blinded comparison between theory vectors. It uses the ACT–unWISE covariance and windows without measuring residuals against the observed sky.

At each retained quadrature coordinate multiply both signed linear Weyl–cold and Weyl–Weyl spectra by the same CAMB total-matter nonlinear/linear power ratio. The prescriptions are [Takahashi et al.](https://arxiv.org/abs/1208.2701) and gravity-only [HMcode-2020](https://arxiv.org/abs/2009.01858). This assumption keeps the linear species and metric ratios. It omits their differential nonlinear evolution, galaxy-bias operators and baryonic feedback. Use the central selection functions, 512-point integrations, zero-based cross bands 1–7 per sample and C from [467](467-unwise-joint-source-allowance.md). Inside means z≥0.25 and 0.005≤k≤0.2/Mpc within the z≤3 projection. The inside and outside vectors add before taking norms.

Write C=LLᵀ and whiten each 14×4 design by L⁻¹. Columns multiply (b_B,5s_B−2,b_G,5s_G−2). For target T and reference R minimize ‖Tx−Ry‖₂ over the full common box for y, without a prior penalty. Within this rectangle the Gaussian slope penalty is removed. A full Gaussian prior would also have tails outside the rectangle. The resulting distance is convex in x because any convex combination of two minimizing y is feasible and the norm satisfies the triangle inequality. Its maximum therefore occurs at a vertex. Solve each bounded problem and independently enumerate all 81 face assignments, retaining feasible free-coordinate least-squares solutions. All norms agree within 10⁻⁷. Refining the transfer redshifts 65→97 and samples per log k 50→75 changes all reported norms by at most 0.000150.

| Target vs reference | Inside, equal inputs | Outside, equal inputs | Total, equal inputs | Central after refit | Worst after refit |
| --- | ---: | ---: | ---: | ---: | ---: |
| Takahashi vs linear | 1.723 | 1.946 | 3.588 | 2.709 | 9.083 |
| HMcode vs linear | 1.812 | 1.859 | 3.591 | 2.685 | 9.138 |
| Takahashi vs HMcode | 0.141 | 0.087 | 0.114 | 0.0613 | untested |
| HMcode vs Takahashi | 0.141 | 0.087 | 0.114 | 0.0616 | untested |

The central target uses (b_B,s_B,b_G,s_G)=(1.6,0.455,2.3,0.653). Both linear refits reach the lower Blue slope boundary. Both worst cases use (3.9,0.54418,0.7,0.525012) and the linear fit stays at that vertex. The central failures already establish the problem without relying on extreme priors. Both nonlinear prescriptions can share systematic error. Their agreement at the center cannot certify a 0.5 absolute accuracy or justify applying either to κ=2.

**Judgments.** Conditional, computed, supporting corollary. Empirical compatibility remains open. These nuisance fits use synthetic targets and establish no predictive winner. Both templates take the same cosmology, selection and calibration and supply additional empirical nonlinear prescriptions. No explanatory saving follows. Next test a restricted nonlinear response against an independent solver on the projection support or freeze narrower scale cuts before opening sky data. [Components](../data/unwise-nonlinear-bands.csv) · [All fits](../data/unwise-nonlinear-scores.csv) · [Driver](../experiments/unwise_nonlinear_nuisance_shape.py)

**Independent review.** [All 36 fits](../reviews/2026-12-11-transfer/unwise-nonlinear-shape.md) reproduce from the archived designs. A retrospective separating-direction check puts even the minimum distances between the two nonlinear target sets and the linear set above 0.82669 and 0.82008 respectively on this fine grid. This strengthens the restricted decision without a new observation. The independent calculation did not repeat CAMB refinement.

# D40 independent distance-start and instrument review

Reviewed revision `08ba82d25191bccc66dc9f260db634ffe6176763` and the working-tree evaluators recorded below with GPT-6.2 Astra at high effort. The D40 question is whether the jointly refitted vacuum-minus-lapse cost reaches six when full PR4 CamSpec replaces PR3 Plik_lite, with the same common supernova magnitude, DESI DR2, PR3 low multipoles, transfer physics and physical boxes. The protocol calls for independent joint minima agreeing within 0.1 and numerical uncertainty smaller than the margin to six. The CPL comparison has its own convergence check. [PR4 registration](../../predictions/primary-npipe.md) · [Decision rule](../../predictions/primary-planck.md)

| Source under review | SHA-256 |
| --- | --- |
| `experiments/npipe/joint.py` on initial launch | `142e6104031d653a10d2fe62f8b304f26dca6bbdf591300c3df599def31da107` |
| `experiments/npipe/joint.py` with native lower-triangle covariance, amplitude profiling and host-resource retries | `4efd10982e06662fd0e4e515a73ce0b91185ecd6cc9a4fc6e2edb98fa9539b72` |
| `experiments/npipe/joint.py` adding exact acoustic input, physical chart, refined grid and gain search | `de677a00d2a318043cfd8a157bb3f18e62ba53aa08bd22a0e54253a1954a3b81` |
| `experiments/npipe/joint.py` at nominal lapse physical recovery and nominal CPL launch | `f6ca85b77abd6dc5e872afca5ed87e448981a31cf1fee34d8bf7222a1775b52a` |
| `experiments/npipe/joint.py` at refined launches, revision `4941cc9` | `a82711fcbadfe3392238aeeae8e63747bbf718511fd3a9f2f905fe8df7ad7367` |
| `experiments/primary_joint.py` at refined launches, revision `4941cc9` | `2d732690130b7b950a1b635f5513a3937d8f142c8483193b8913c79472066fab` |
| `experiments/primary_joint.py` during nominal runs | `a10aa552049566b3e41142e35eb7ce97b9fcf2e080b9212a618b3cb792d92656` |

## Instrument and prior-art audit

I evaluated the new fitting adapter on the saved native CAMB fixture spectra with the nine nontrivial Cobaya fixture nuisance values, using `CamSpec.residual`, the blocked quadratic form and the two low-multipole terms. The updated adapter’s high-multipole cost was 11341.17043120, Commander was 24.80991467 and SimAll was 395.72014394. All agree with the native replay to the displayed precision and meet the registered 0.10 tolerances. The independent TE, EE and absolute gain penalties were 1.48461553, 1.78089025 and 0.52983841. These enter the joint objective once, outside the three instrument blocks. Applying the initial full asymmetric matrix to the same residual gave 11341.17048544, a shift of +0.00005424. Both pass the published block tolerance. The updated implementation mirrors the native lower triangle. I hashed the 393,229,028-byte float32 cache as `9b9c7459806510e1d37278334e0d5dcd7bf8106bb9b4b218b1e23e2fa3ba484d`. The test checks release ordering, gain conventions and precision application at a non-unit-gain point. The project fits use the registered corrected CLASS Mead 2016 calculation. The native fixture uses CAMB and Mead 2020. [Pinned test fixture](https://github.com/CobayaSampler/cobaya/blob/v3.6.2/tests/test_cosmo_planck_NPIPE.py) · [Native replay](npipe-control.md)

In release order the three TT spectra are 143 auto, 217 auto and 143×217. Each uses its own foreground amplitude and slope. The archives select 9,915 multipole-frequency coordinates including TE and EE. All retained covariance cross terms enter the high-multipole quadratic. The native TT amplitude and slope priors are uniform on [0, 50] and [0, 5]. The relative TE and EE gains have Gaussian widths 0.01 around one. The shared absolute gain has width 0.0025 and the original D40 box [0.97, 1.03]. Analytic common-magnitude profiling retains the full SN precision. Reading the PR3 high-ℓ product while constructing the shared loader adds no PR3 high-ℓ cost to this objective. [Native high-ℓ implementation](https://github.com/CobayaSampler/cobaya/blob/v3.6.2/cobaya/likelihoods/base_classes/planck_2018_CamSpec_python.py) · [Pinned nuisance definitions](https://github.com/CobayaSampler/cobaya/tree/v3.6.2/cobaya/likelihoods/planck_NPIPE_highl_CamSpec)

Rosenberg, Gratton and Efstathiou report a reduced high-ℓ cost of 1.063 for 9,915 coordinates at their PR4 TTTEEE best-fitting cosmology, 4.46 standard deviations above their reference mean. Their §4 attributes much of the excess to a cross-frequency combination in which cosmic variance cancels and the estimated noise matters strongly. This published reference gives context for any absolute excess shared by these joint fits. A check at a published parameter point validates an evaluator; it supplies no model-wide acceptance threshold. [Original PR4 analysis, Table 1 and §4](https://arxiv.org/abs/2205.10869)

## Search and interpretation

I used `--seed distance --iterations 5` for vacuum, lapse and CPL serially, default radius 2, one BLAS/OMP thread, the ordinary CLASS binary from the registered release manifest, and distinct logs `/tmp/pr4-review-distance-{vacuum,lapse,cpl}.log`. The original vacuum and lapse runs each wrote iterations 0–4 before CLASS reported a transient thread-creation failure at iteration 5. The interactive T3 cgroup had 2,768 tasks against a 2,769-task limit. To recover, I used a transient user batch unit with one CPU, 1,800 MB and a 12-task ceiling. I restarted only from my own saved coordinates, using physical h, exact low-EE gain polishing, two local iterations and radius 0.45, and restarted CPL from its original distance start. The recovery logs append `-physical` to the vacuum and lapse names. The distance and parent PR3 starts share the initial foreground coordinates and the same local optimizer. The acoustic search parameter is CLASS's own sound-horizon angle. Physical h is checked on every accepted chart evaluation. The open-slope derivatives are generally one-sided differences of 0.18 search scales, with sign or step changed when feasibility requires. The smoothed low-EE proposal and the raw-bin Powell proposal both face a fresh exact-score check. A shrinking trust radius or identical successive scores alone does not establish stationarity on the SimAll staircase. Agreement from the two seeds tests basin sensitivity under this optimizer.

The frozen statistic compares penalized maxima over all fitted coordinates and the common magnitude. Both CMB reductions see the same underlying sky, and this exercise reuses the DESI data and supernovae. None of the data blocks is held out. The surviving gain, if achieved, is an in-sample model and reduction sensitivity. A six-unit threshold has no associated discovery significance or Bayes factor here. In the lapse vacuum limit the shape becomes unidentified, further limiting a textbook likelihood-ratio calibration. The data cannot by themselves derive a clock law, causal cone or coupling from an independent principle.

A search of the primary literature found two relevant comparisons. Sen and Scherrer's transient generalized Chaplygin background gives this density history for their parameters Aₛ = y₀ and α = −1 − κ. The present stable scalar closure differs from the barotropic one. DES-Dovekie already reported CPL fits with DESI DR2 and a broader CMB data set that includes lens reconstruction. Neither paper supplies a benchmark for the precise D40 combination and perturbations. The novelty of this check is its scoped numerical comparison. [Transient background](https://arxiv.org/abs/astro-ph/0507717v2) · [DES-Dovekie analysis](https://doi.org/10.1093/mnras/stag632) · [Local equivalence derivation](../../research/103-mixed-bao.md)

## Distance-start results

The nominal physical-chart recovery gave vacuum 12612.845595 and lapse 12605.573117. Their difference is +7.272479. The signed contributions (vacuum minus lapse) are −0.894366 high ℓ, +0.141389 low TT, −0.128807 low EE, +1.640727 DESI, +6.530975 supernovae and −0.017440 calibration penalties. The lapse shape reached y₀ = 0.620281 and κ = 5.999663, close to the upper boundary at 6. The common-magnitude supernova block supplies most of the gain at these joint fits.

The parent’s nominal PR3-start results (12612.452920 and 12605.540926) differ by 0.392676 for vacuum and 0.032191 for lapse. The vacuum spread exceeds the registered 0.1 tolerance. At the parent’s h = 0.68212789464 and h = 0.68212505881 with other inputs fixed, the nominal high-ℓ cost changes by −0.65485. The refined-grid change is −0.00342. Switching off nonlinear corrections gives −0.65497 and −0.00376. This local finite-difference failure is distinct from the 0.000054 fixture change on mirroring the native precision matrix. The fixed-h checks are the parent’s independent calculations in `/tmp/pr4-h-{replay,linear}-ec6f475.log`.

The CPL distance start completed five nominal iterations at 12601.003639, with w₀ = -0.812706, wₐ = -0.683663, and exact CLASS acoustic input 1.041820713402. The parent’s 12600.974463 differs by 0.029176. The two CPL starts meet the 0.1 screen. CPL reaches a lower cost than lapse by 4.569478 in my nominal fits. Both models vary two late-time shape parameters. [Independent frequency contrast and absolute-fit caveat](../../research/147-pr4-temperature-null.md) · [Nominal and refined precision comparison](../../research/148-pr4-precision.md)

## Refined-grid decision

I used the full note 122 refined CLASS precision settings, the physical-h chart and the native gain-step profile, radius 0.55. Each search started from its own nominal distance-family point. The two-step independent fits give **6.776911** for vacuum minus lapse. Taking the best refined point across both starts for each model gives **6.778929**. The parent’s PR3-start pair gives 6.789488. The separate endpoint spreads are 0.010559 for vacuum and 0.002018 for lapse. Both pass 0.1. Even pairing opposite ends of the two observed ranges changes the contrast by at most 0.012577 across all four pairings. The shift from my nominal gain to my refined gain is 0.495568, below the refined margin of 0.776911 above six. These comparisons quantify observed numerical sensitivity. They give a finite-search result with no global error bound.

| Refined distance-start block | Vacuum | Lapse | Vacuum minus lapse |
| --- | ---: | ---: | ---: |
| CamSpec high ℓ | 10546.620210 | 10548.043087 | -1.422877 |
| Commander TT | 22.672938 | 22.534042 | +0.138896 |
| SimAll EE | 395.947637 | 395.983350 | -0.035713 |
| DESI DR2 | 13.068305 | 11.394311 | +1.673994 |
| DES-Dovekie | 1634.628871 | 1628.208244 | +6.420627 |
| Three gain priors | 0.128018 | 0.126034 | +0.001984 |
| Total | 12613.065978 | 12606.289067 | +6.776911 |

The corresponding high-ℓ costs per retained coordinate are 1.06370 and 1.06385, close to the collaboration’s rounded 1.063 and both high under the nominal residual model. At these joint fits the CMB terms sum to a lapse disadvantage of 1.320 before gain priors. Replacing the Planck high-ℓ reduction therefore preserves the six-unit **joint** screen under the common SN magnitude. The refined independent fit has κ = 5.992819, close to the allowed upper limit of 6. Releasing the nearby magnitude or changing the physical box defines a different comparison.

**Empirical viability.** Compared with flat vacuum in the common-intercept, primary-CMB + DESI + SN domain, the lapse histories attain comparable CMB residuals and improve the joint cost. The known frequency residual excess also affects vacuum. The PR4 absolute residuals and the absence of a registered absolute joint goodness-of-fit reference restrict the statement to this numerical screen.

**Predictive superiority.** Open for independent observations. All three cosmologies and the nuisance parameters were refitted. The previously measured PR3 gain motivated the substitution, and the alternative reduction observes the same sky. The preset threshold gives a descriptive sensitivity verdict. The independent future-BAO test and an independent nearby photometric calibration can change the predictive assessment.

**Explanatory superiority.** Unsupported by this comparison. A baseline with the same expansion, scalar stress, ordinary-matter coupling and initial conditions can reproduce these observables. The fits derive no independent law of time or causal propagation. A special background and its closure still require physical motivation.

**Relevance.** Supporting for D40. The conditional joint screen survives this foreground/covariance substitution on the better-resolved spectra. The nominal vacuum start discrepancy, shared sky, foreground noise excess, near-boundary lapse shape and SN calibration sensitivity limit the result. The independent computation is a new model comparison using a published re-reduction, with published antecedents for both the background history and CamSpec analysis.

The refined distance-family CPL endpoint is 12600.964513 after one physical-coordinate polishing iteration. It improves on the refined vacuum and lapse costs by 12.101466 and 5.324555. The parent’s refined CPL iteration 2 reached 12600.927831, giving an independent-start spread of 0.036682 at the time of review. Both nominal and refined CPL pairs pass the 0.1 screen.

## Replay of the physical coordinates

I started three fresh CLASS runs with `--refined --physical --score-only --initial` and the saved parameter vectors. The reevaluated distance-family vacuum-minus-lapse difference is 6.781602. The largest change in individual total is 0.004213. Coordinate order is h, ωb, ωcdm, ln(10¹⁰As), ns, τ, model-specific shape, three TT amplitudes, three TT slopes, TE gain, EE gain and absolute gain. Lapse shape is y₀, κ. CPL shape is w₀, wₐ.

| Model | Search endpoint | Direct replay | Difference |
| --- | ---: | ---: | ---: |
| vacuum | 12613.065978 | 12613.066456 | +0.000478 |
| lapse | 12606.289067 | 12606.284854 | -0.004213 |
| cpl | 12600.964513 | 12600.964543 | +0.000030 |

~~~json
{"vacuum": [0.6809742684984232, 0.022278094234988634, 0.1177754030897009, 3.0357556439027977, 0.9672471956238049, 0.05392882118531005, 18.415376759897576, 12.251393502311618, 9.177779644708338, 0.9953247347552555, 1.4115394921342879, 1.5326266349423519, 0.9975230997624661, 0.9984767839274431, 1.0005212131125196],
 "lapse": [0.6669511865506457, 0.022304496558470787, 0.11738752365548254, 3.0356920753241545, 0.9680740279974843, 0.054303912299314375, 0.6393119795121915, 5.992818779360789, 18.343117181637812, 12.1801274388403, 9.107179726614259, 0.9958058892389072, 1.4191791819070492, 1.5429013217693845, 0.997605137713479, 0.9986046772402566, 1.0005545886353153],
 "cpl": [0.6727941750040106, 0.022191046467819865, 0.11902410869854851, 3.0323487000053646, 0.964302786757706, 0.05097775297583114, -0.8127060164673541, -0.6836626676806197, 18.579672893175022, 12.405879939084098, 9.33975085526764, 1.0058851623299152, 1.4083499675195121, 1.5363501369218004, 0.9969152992808402, 0.9982089912989528, 1.000274469244865]}
~~~

SHA-256 values for the local files in `/tmp` follow.

~~~text
e1514a0e31d1e8043cb15826f6231d9defa2e9358480524b94790dde33492415  pr4-review-distance-vacuum-refined.log
8c0ab8779a501ffbf8f3502882897e50b5c8e6cdb50bfc90b7b4e83c9df398a8  pr4-review-distance-lapse-refined.log
eb2f194ec1c9e443019bad04664e6849d5b3c377b35b994b19c40d70c3de5bee  pr4-review-distance-cpl-refined.log
1703329405566d32967b7bb278795fa0bde4f18b15390fa2897b4982fa74afb8  pr4-review-refined-physical-replay.log
~~~

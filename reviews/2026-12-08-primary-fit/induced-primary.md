# Independent fixed-κ PR3 primary fit

**D40 and D3-E.** I examined the protocol at revision `c614078a4d39a9f1d3ad05c2ef163b5c3282e75b` on 8 December 2026, using GPT-6.2 Astra at high effort. Starting from the archived free-lapse cosmology, I fixed κ at two. The baseline is flat ΛCDM on the same PR3 primary sky, DESI DR2 and DES-Dovekie with one shared magnitude. The registered screen requires a gain of six, cross-start agreement within 0.1 and stability to refinement. [Prediction](../../predictions/induced-primary.md) · [Archived comparison](../../data/primary-fits.json)

**The archived-start gain is 5.799480 at nominal precision and 5.767010 after refined optimization.** The costs of fixing the exponent compared with the archived free-shape solution are 1.440664 and 1.426296, respectively. The archived nominal and refined free-shape solutions score 2645.765144 and 2646.432152.

| Joint-fit contribution | Nominal vacuum | Nominal κ=2 | Refined vacuum | Refined κ=2 |
| --- | ---: | ---: | ---: | ---: |
| Plik_lite TTTEEE | 586.717478 | 588.496214 | 587.293106 | 589.175832 |
| Commander TT | 22.422195 | 22.226453 | 22.395905 | 22.177305 |
| SimAll EE | 396.323491 | 396.451174 | 396.330819 | 396.452150 |
| Shared gain penalty | 0.083031 | 0.103101 | 0.094904 | 0.092834 |
| DESI DR2 | 12.536744 | 10.475695 | 12.594893 | 10.542295 |
| DES-Dovekie | 1634.922349 | 1629.453171 | 1634.915830 | 1629.418032 |
| Total | 2653.005288 | 2647.205808 | 2653.625457 | 2647.858447 |

The three nominal primary-sky components at the joint fits favor vacuum by 1.710677. DESI supplies +2.061049 and DES-Dovekie supplies +5.469177 to the signed vacuum-minus-restricted difference.

**Coordinates.** Order is h, ω_b, ω_c, ln(10¹⁰ A_s), n_s, τ, y₀, κ and A_Planck. The first row retains the published gain before profiling.

- Archived initial point with κ reset `[0.6681596847680348, 0.022533511880568537, 0.11744409976043238, 3.044581391996812, 0.9713654392421949, 0.05722496440642168, 0.6184701803136765, 2.0, 1.0007964907647597]`.
- Nominal solution `[0.672378906269324, 0.022551474648420965, 0.11733221881177662, 3.0448249775734464, 0.971645787771856, 0.05743863264258311, 0.8611212988727966, 2.0, 1.0008027348182544]`.
- Refined solution `[0.6716280741178966, 0.022543360874613918, 0.11733022720020986, 3.0446774833543175, 0.9718726110112191, 0.05745362687585115, 0.8551193781814406, 2.0, 1.0007617180195743]`.

| Derived quantity | Nominal κ=2 | Refined κ=2 |
| --- | ---: | ---: |
| Drag horizon (Mpc) | 147.602768 | 147.612356 |
| Decoupling redshift | 1084.434758 | 1084.442913 |
| Ωₘ today | 0.310838 | 0.311511 |
| q₀ | -0.390035 | -0.382967 |
| Maximum registered early dark fraction | 2.2560912e-06 | 2.2568926e-06 |

All fitted coordinates are interior. The matter fraction lies in [0.05, 0.6], q₀ is negative and the maximum dark fraction sampled between z=100 and decoupling is below 0.001. κ=2 is a fixed equality. At y₀=1 the density is constant and ρ+p=0. The evaluator uses the vacuum transfer on this face.

**Precision and search agreement.** With both nominal parameter vectors and their gains held fixed, refined vacuum scores 2653.64498234 and the restricted model scores 2647.90827023. The paired fixed-coordinate gain is 5.73671210. The absolute restricted objective rises by 0.70246211. Subtracting that fixed restricted point from the archived *refitted* refined vacuum instead gives 5.71718709. The new restricted refit recovers 0.04982276 and gives 5.76700985 against the refitted vacuum. The archived-start nominal and refined gains fall 0.20052 and 0.23299 short of six.

The lead's separately initialized distance family scored 2647.18205741 in the acoustic search chart and 2647.18735029 when replayed in physical coordinates. The physical-coordinate spread from this review is 0.01845783, comfortably inside the registered 0.1 tolerance. Taking the better nominal physical score gives G=5.81793756. The lead's nominal point replayed at refined precision gives 2647.87474170, which is 0.01629423 above this review's refined optimum. That particular lead number holds all coordinates fixed. These results support a **failed common-magnitude PR3 six-unit screen** for κ=2, despite a lower joint score than flat ΛCDM. Both published digits and spread describe finite numerical searches. A materially better newly identified basin would require reassessment.

**Component replay.** I independently built the CLASS input from each restricted solution. I scored its lensed spectra in unmodified Cobaya v3.6.2 using each gain, added the gain penalty once and recomputed DESI and DES-Dovekie by integrating a shape-preserving interpolation of c/H. This gives 2647.20580780 and 2647.85844718. The largest absolute disagreement across the twelve component checks was 3.31×10⁻⁷ (DESI). The two vacuum and two free-shape control replays agree with their archived components within 10⁻⁵. At both precisions the entire observation vector from the y₀=1, κ=2 face is bit-for-bit equal to the vacuum vector at the corresponding vacuum parameters. The calibrated, lensed transfer and the exact vacuum substitution were tested in the same solver. [Native replay conventions](primary-decision.md) · [Likelihood data and checksums](../../data/primary-planck.json)

**Numerical recipe.** The binary SHA-256 was `40ac1cb0def17c654fb30c7e77ae0b350c5d6fa3635727569ad00e0d7514b61b`. All recorded searches used this original executable with one CLASS/OMP/BLAS thread. The nominal search recomputed one-sided physical responses each iteration. The refined search began at the nominal endpoint, formed its own refined responses and updated the linear map along accepted directions using the exact refined spectra. The nominal/refined searches stopped after five/three iterations, respectively, with zero improvement on the last proposals. The refined calculations used the authorized 1.95 GB cap after the original 1.4 GB trial exhausted memory. The published refined settings change the lensing and perturbation grid together. Neither this sensitivity check nor the independent scoring bounds all physical solver errors. [Precision settings](../../experiments/primary_transfer.py) · [Archived vacuum transfer limitation](../../research/122-primary-transfer.md)

### Independent calculation and objections

I wrote a seven-coordinate physical-parameter search. Every CLASS call uses the literal exponent 2, including spectral derivatives and trial steps. The finite differences approximate vectors of observables. A smooth local minimization and proposals on the released EE staircase supply trial coordinates. The actual nonlinear CLASS calculation, common-gain profile and native staircase score decide acceptance. The gain penalty enters once. This is an independent start and optimization driver using the project's joint evaluator. Finite local searches can miss a better feasible basin. The archived vacuum and free-shape optima are precision-matched controls.

The ordinary six-parameter cosmology, one massive neutrino (0.06 eV), adiabatic initial conditions, minimally coupled matter, flat Friedmann geometry, BBN prescription, HMcode 2016 and Planck foreground marginalization are common inputs. DESI uses each of its 13 released distances once and each theory's own drag ruler. DES-Dovekie uses 1,820 distances, its full released precision matrix and one profiled absolute magnitude. The calculation takes distinct surveys to have zero cross-covariance. PR3 contributes lensed Plik_lite TTTEEE, Commander TT and SimAll EE with their common gain. No distance prior derived from this sky was added. [Planck Collaboration, likelihood construction](https://arxiv.org/abs/1907.12875v2) · [DESI DR2 BAO and cosmology](https://arxiv.org/abs/2503.14738v3) · [DES-Dovekie calibration](https://arxiv.org/abs/2511.07517v3)

**Empirical viability.** The statistic ranks the two fitted models on these compressed observations. It supplies no simulation-calibrated absolute goodness of fit for the combined low-multipole, high-multipole and distance likelihoods. The vacuum limit is exact. The shared-magnitude and split-magnitude experiments answer separate questions. The restricted split-magnitude *primary* result cannot be inferred from the common-magnitude fit or from the distance-only experiment. [Distance calibration comparison](../../research/132-induced-distances.md) · [PR3 transfer limitations](../../research/122-primary-transfer.md)

**Predictive superiority.** Geometry specifies κ=2 before this restricted primary fit, while both the distance-only result and the broader family's fit to these same observations were known. Six common cosmological coordinates, the single gain and the remaining shape were estimated using the full joint dataset. Nothing was withheld. The change against the broader family measures the in-sample cost of its restricted shape. The threshold supplies neither odds nor a detection significance.

**Explanatory superiority and prior art.** At fixed present density and transition, the induced volume postulate derives the logarithmic slope and dark scalar rest speed together. The transient generalized Chaplygin background has published antecedents. Agreement with that history alone does not identify the perturbation law. The covariant constrained action with the same square-root function, conserved charge, reference-volume calibration and ordinary couplings recovers the stress and the same observables; a matched scalar can reproduce the transfer. Against a free-shape lapse this saves a shape input conditional on the volume postulate. Against GR plus Λ the charge fixing the present dark density, transition scale (fitted through y₀), rolling scalar, reference structure and matter metric remain costs. The empirical score supplies no new derivation of the normalization, ordinary clocks or a universal cone. The joint-origin question D3-E stays open. [Sen and Scherrer, transient branch](https://arxiv.org/abs/astro-ph/0507717v2) · [Barvinsky, Kolganov and Vikman, covariant equivalence](https://arxiv.org/abs/2011.06521v1) · [Induced-volume premise and cone](../../research/131-induced-volume.md)

**Relevance.** This is a direct test of the one free shape coordinate retained by a law that fixes the exponent. It is decisive for the registered D40 descriptive screen under the tested common magnitude and transfer settings. Its relevance to D3-E is supporting. This PR3 likelihood has neither PR4 foregrounds nor ACT data.

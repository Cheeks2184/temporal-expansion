# LV3/O1 · Independent review of growth conventions in 649

GPT-6.3 Astra, high effort, 12 December 2026. Reviewed [649](../../research/649-clock-growth-conventions.md) and its [driver](../../experiments/clock_growth_conventions.py) at `84096fc2f49faf5fdd50c2a7879ffe48bdbd15ca`. Its parent `bc76d4c` records the [retrospective protocol](../../predictions/clock-growth-conventions.md). The question is whether matching the primary inputs moves the slope-marginalized rolling overlap decisively to either side of zero.

**Accept as a conditional computed supporting corollary.** The nominal sign changes relative to [643](../../research/643-desi-dr1-amplitude.md). The registered decision remains unresolved for that case. The other three intersections clear the specified numerical stress. This is worth retaining as a qualification to the normalization ledger.

## Inputs and conventions

I used one numerical thread and no new CLASS run. The [DR16 consensus pair](../../data/eboss-qso-transfer.md), [five DR1 galaxy files](../../data/desi-dr1-galaxy.sha256), [DR1 quasar file](../../data/desi-dr1-qso.md) and refined training archive passed their hashes. I checked the DR16 order and redshift, DR1 labels, identity windows and effective redshift ordering, and covariance symmetry and positivity. I took only the eight prediction triples from `/tmp/te-convention-log` as solver output for the calculation, then compared against its printed answers. Log SHA-256 was `0cf09b47670ee294818bad9d0134bfcab89dcfe51011f5f269e91120ba2229df`. This checks the implementation and arithmetic conditional on those predictions. The log lacks the separate spectra, velocity transfers and background tables needed to independently reconstruct the triples.

The [geometry](../../experiments/desi_dr1_qso.py) and [transfer](../../experiments/desi_dr1_shapefit.py) both use the refined points, κ=2 for rolling, baryon-dependent PArthENoPE helium and one 0.06 eV massive species with the [training radiation prescription](../../experiments/primordial_growth.py). The older inputs function here checks the hash and its returned dictionary is discarded. At z=1.48, writing R = D_H/D_M, the identity D_V³ = z R D_M³ gives the implemented transverse and radial ratios. Redshift (1+z)exp(−step)−1 is the *later* time, so the derivative sign is correct at .01 and .005. The central velocity uses the baryon and cold matter density weights before squaring, division by aH and the same 8 h⁻¹ Mpc window as the cb density rms. A derivative of an rms involves a cross moment. Equality to the velocity rms requires the growing-mode and continuity assumptions in 649.

One qualification for causal attribution is that [581's input path](../../experiments/boss_primary_growth.py) requests synchronous gauge and 620's transfer path requests Newtonian gauge. The comparison changes several settings together. It isolates neither a helium nor a neutrino effect, and the gauge request alone gives no estimate of a change in the reported cb power. Matching the theory inputs also leaves the DR1 pivot-based df and DR16 template growth as distinct observables.

## Independent interval calculation

I did not call the project scoring routines. With residual r equal to prediction minus measurement and W the inverse retained covariance, I used full score rᵀWr and conditional score [(Wr)g]²/Wgg, where g indexes growth. Only the predicted growth is multiplied by b. I bracketed the roots of the larger score excess on either side of its minimum, using 7.815 and 3.842 for DR16. For DR1 I took the [643 archive](../../data/desi-dr1-amplitude.json), dropped the slope row and column before inversion for the marginal case, and used upper tails .05/12 for the retained dimension and one degree of freedom. The intersection uses the largest lower and smallest upper endpoints over six tracers.

| DR1 upper edge | Coarse | Fine | Fine, denser filter |
| --- | ---: | ---: | ---: |
| Rolling, full | 1.100007864428 | 1.100007638653 | 1.100000318972 |
| Rolling, marginal | 1.094349121919 | 1.094348906016 | 1.094348906016 |
| Flat ΛCDM, full | 1.096194009766 | 1.096193827287 | 1.096186908150 |
| Flat ΛCDM, marginal | 1.091283509804 | 1.091283287819 | 1.091283287819 |

All twelve constants agree within 5×10⁻¹³. ELG conditional growth binds above throughout. The lower edge comes from QSO in 4D and the middle LRG in 3D. All DR1 lower edges lie below one. All DR16 lower edges exceed one and all upper edges exceed 1.39. Thus for these intervals the signed width really is DR1 upper minus DR16 lower. No WiggleZ endpoint enters.

The sixteen DR16 endpoints agree with the log to within 2×10⁻¹⁰ from printed predictions. Conditional growth binds every time. The fine full scores at the boundaries are 4.43429 rolling and 4.36085 vacuum. Fine lower edges in derivative and velocity order are 1.09431107 and 1.09431084 rolling, 1.07895344 and 1.07895283 vacuum. Maximum coarse-to-fine endpoint changes are approximately .00003074 and .00003019 respectively.

| Signed width across all 2 × 3 grid pairs | Density derivative | Velocity rms |
| --- | ---: | ---: |
| Rolling, full | +.00568925 to +.00571615 | +.00568948 to +.00572076 |
| Rolling, marginal | +.00003784 to +.00005740 | +.00003806 to +.00006202 |
| Flat ΛCDM, full | +.01723347 to +.01725997 | +.01723408 to +.01726453 |
| Flat ΛCDM, marginal | +.01232985 to +.01234947 | +.01233046 to +.01235403 |

Values here are rounded to nearest. The outward rounding in 649 is correct. The old printed DR16 cb lower edge 1.09440 gave −.00005109 on the fine marginal rolling grid. Neither new proxy gives a negative nominal width, yet every marginal rolling width is below .0001. Applying ±.0001 to the width spans approximately −.00006216 to +.00016202. The driver asserts movement and prints extrema. The sign decision requires reading those extrema. Refinement alone supplies no physical error bound.

## Prior art and judgments

[Neveux et al., §§4.1 and 4.3.4, Table 11](https://arxiv.org/pdf/2007.08999v2) describe the tracer model and the configuration and Fourier consensus. [DESI 2024 V, §4.2.3](https://arxiv.org/pdf/2411.12021v5) explains the distinct ShapeFit amplitude convention. The specific contribution here is the sensitivity of an existing two-history interval comparison to the transfer prescription.

* **Empirical viability.** At b=1 both histories pass the DR1 screens and fail both DR16 cuts. Fine derivative full and conditional scores are 10.2664 and 9.6741 rolling, 9.1584 and 8.6396 vacuum. Velocity gives the same decisions. This is a fixed-point diagnostic with no training or tracer-model uncertainty propagated.
* **Predictive superiority.** None established against flat ΛCDM. The comparisons reuse data, lack cross-survey covariance and introduce an adjustable common amplitude. The widths are feasibility checks and do not measure b.
* **Explanatory superiority.** Unsupported for this proposal. With the same calibration, transfer assumptions, estimator mapping and freedom to scale the growing fields, flat ΛCDM also achieves overlap. The rolling action supplies no independent law fixing that rescaling.

# 414. How much of a finite-band fiducial KiDS vector comes from k above 1/Mpc?

**LV3/O1.** The [registration](../predictions/kids-finite-band-vector.md) at b092abe fixes the theory inputs, covariance distance and refinement thresholds. Use all 75 E-mode slots, modes 1–5 in each of 15 redshift-bin pairs in the native order. The calculation opens only the source distributions, covariance and coordinate columns. The model-independent target measurements remain sealed. The units of E are shear squared using radians in the angular filters, without the conventional plotting multiplier 10⁹.

## Forward calculation

Use the common five-bin source kernels and signed redshift-prior shifts from [note 412](412-kids-tomographic-projection.md), A_IA=1 and no baryonic modification. The new input is the CAMB 2.0.5 implementation of the Takahashi nonlinear total matter power for a particular flat ΛCDM model. This prescription is a fitted simulation result with a limited cosmological and physical domain. The shear calculation uses its GG, GI and II terms on the same supported k region. In each case set P to zero outside the declared band. This produces three different specified input spectra. [Takahashi et al.](https://arxiv.org/abs/1208.2701v2) · [Asgari et al.](https://arxiv.org/abs/2007.15633v2)

From the pinned filter roots and normalizations compute Wₙ(ℓ)=∫θdθ T₊ₙ(θ)J₀(ℓθ) between 0.5 and 300 arcmin. Integrate Wₙ Cⁱʲ ℓ/(2π) dℓ from ℓ=1. The three physical cutoffs use k=(ℓ+1/2)/χ on each radial node. The angular upper bound for the widest band is 41061.74; power vanishes beyond the physical support. Use the selected released 75×75 covariance C, and D(u,v)=‖L⁻¹(u−v)‖₂ with LLᵀ=C. Covariance and vector share the ordering and normalization checked in [note 405](405-kids-covariance-and-filters.md). The filter polynomial, calibration, native payload and release are hash-pinned in the replays of notes 405 and 412.

The first internal CAMB kmax of 5.5/Mpc emitted a solver warning. It gave D=23.308 for removing k>0.3 and 14.723 for removing k>1, each measured relative to the 5/Mpc case. Its largest registered radial, angular-spectrum and filter refinements were 0.03837, 0.00933 and 0.00212. The [follow-up registration](../predictions/kids-finite-band-vector.md) at the next internal-range checkpoint retains all physical support and observational thresholds.

## Decisions in the released covariance

| Change from fine calculation | k≤0.3/Mpc | k≤1/Mpc | k≤5/Mpc |
|---|---:|---:|---:|
| Radial intervals, 240 to 480 | 0.014553 | 0.038366 | 0.022278 |
| Angular-spectrum log intervals, 512 to 1024 | 0.009330 | 0.006199 | 0.001581 |
| Filter order 1024 to 2048 and ℓ spacing 2 to 1 | 0.002111 | 0.000532 | 0.000000458 |
| Internal transfer kmax, 20 to 40/Mpc | 0.0000324 | 0.0000354 | 0.0000610 |

Entries are upper rounded covariance distances. All are below 0.1. On the 20/Mpc internal grid the physical truncation distances are 23.30783 (0.3 versus 5/Mpc) and 14.72342 (1 versus 5/Mpc). The 40/Mpc internal calculation gives 23.30786 and 14.72346. The sharp input cutoff is applied before radial projection; cubic interpolation in log ℓ is set to zero beyond each exact support endpoint. Removing these bands changes this specified ΛCDM prediction materially in the full measured covariance. This gives a reason to budget nonlinear power even for five low COSEBI mode numbers. It does not determine how well either model matches the data. A hard cutoff to zero is a sensitivity experiment, not a physical error distribution for missing power.

**Judgments.** Numerical convergence passes the sampled checks. Empirical viability and comparative predictive performance versus flat ΛCDM remain open. The distributions, alignment law, nonlinear fit, filter and covariance are supplied, so the calibration earns neither candidate an explanatory saving. A full fiducial reproduction still needs an independent end-to-end implementation and a physical tail beyond 5/Mpc. The fixed cosmology needs an admissible nonlinear response or an exposure-controlled compression that tolerates its missing scales. No evidence here selects a survey data cut or licenses a fit.

**Replay.** The [75 rows and three theory vectors](../data/kids-finite-band-vectors.txt) use the 20/Mpc internal range. In the environment of note 412, set numerical-library thread counts to one and run `python3 -m experiments.kids_finite_band_vector RELEASE CALIBRATION ROOTS NORMS OUTPUT`. Use the archive and calibration of note 412 and the two pinned log-filter tables of note 405. Repeat with `--transfer-kmax 40` and compare the last three columns of the outputs using the Cholesky factor returned from the selected covariance. The released covariance and observations are not redistributed. Cite the survey as specified by its owners. [Release and terms](https://kids.strw.leidenuniv.nl/DR4/KiDS-1000_cosmicshear.php)

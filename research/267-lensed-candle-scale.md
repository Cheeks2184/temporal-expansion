# What does a lensed standard candle measure after removing the mass sheet?

**LV3.** The [registration at ad12735](../predictions/restricted-lensed-candle.md) fixes SN H0pe, the two trained cosmologies, one geometry-only statistic and its precision criterion. This is a retrospective measurement design. Only the cluster mean and host redshift enter the calculation. Primary-source discovery also exposed published aggregate estimates and example event summaries; none were scored or used to choose the statistic.

## One delay, one standardized image flux

Assume a single thin deflector, geometric optics, distance duality, and photometry corrected to the same standardized rest-frame luminosity L. Denote the absolute delay between two images by Δt and the standardized flux of one image by F. For any representative mass model in a positive mass-sheet family, let Δφ₀ be the absolute Fermat-potential difference and |μ₀| the absolute magnification of that image. The sheet parameter λ rescales these by λ and λ⁻², respectively. Using c_light for the speed of light,

    Δt = D_Δt λ Δφ₀ / c_light,
    F = L |μ₀| / (4π D_L² λ²),
    Y = c_light Δt √(4πF) / (Δφ₀ √|μ₀|) = √L X,
    X = D_Δt / D_L(source) = r_d / [(1+z_s)(r_s−r_d)].

The last expression uses flat FLRW radial comoving distances. X is dimensionless; the measurement Y has units of square root of luminosity. The Fermat difference times square root of magnification is invariant along the given mass-sheet family. Other changes of the cluster mass distribution, additional deflection planes, differential extinction, microlensing or source selection can change the inference. The ratio cancels a common distance scale. A calibrated physical luminosity would leave sensitivity to distance *shape*. With a free standardized absolute magnitude M, the response is ln Y=ln X−(ln 10/5)M+constant. A shift of (5/ln 10)Δln X in M absorbs the entire difference between the two predictions. The multiple images share the same realization of L. Independent measurements of their delays and fluxes do not independently sample its intrinsic scatter.

## Registered shape and precision

The cluster member mean is z_d=0.348 and the higher-precision spectrum of host image Arc 2c gives z_s=1.7834±0.0005. Use the central redshifts for this design. The [published discovery paper](https://arxiv.org/abs/2309.07326v2) supplies these factual inputs. The [project replay](../experiments/lensed_candle_geometry.py) gives X=0.1414469272 for flat ΛCDM and X=0.1421795581 for the restricted endpoint. The signed Δln X is +0.0051661786; doubling the integration from 4096 to 8192 panels changes the contrast by 8.37×10⁻¹¹.

For a single Gaussian ln X with known common variance s², the expected difference in χ² favoring the generating fixed point is (Δln X/s)². An expected six needs s≤0.00210908. If only absolute magnitude is uncertain, its total standard error must be at most 0.00457982 mag. The offset that exactly interchanges endpoints is larger by √6. A joint experiment must include covariance between delay and flux from shared light curves, covariances with lens shape and independently calibrated source luminosity, standardization, attenuation and selection. The unreduced log combination has coefficients (1,1/2,−1,−1/2,−1/2) for the logs of delay, flux, Fermat difference, model magnification and intrinsic luminosity, respectively. Shared errors propagate with their signs.

The published magnification method compares the SN to the apparent brightness of unlensed Type Ia supernovae at the same redshift, estimated from an unlensed Hubble diagram. That method uses external relative photometry and constrains a different combination from a raw image flux with an independently calibrated physical L. Reusing an empirical magnification as if it delivered this L would lose the source of the calibration and its covariance. The collaboration's published Hubble-constant result is a separate inference. [Pierel et al.](https://arxiv.org/abs/2403.18954) · [Pascale et al., calibration and interpolation](https://doi.org/10.3847/1538-4357/ad9928)

**Judgments.** This calculation gives an expected precision requirement and an exact normalization degeneracy for the specified design. No measured goodness of fit, likelihood preference or explanatory saving follows. Reopen with an independently transportable luminosity and population calibration plus the joint imaging, delay, flux and propagation response, or a separately registered multi-source contrast with a common population model. The frozen eleven-lens likelihood test remains separate.

Oguri and Kawano already distinguished a calibrated absolute magnitude from the expected apparent magnitude of an unlensed comparison population in their discussion of the mass-profile and Hubble-scale degeneracy. The new quantity here is the fixed-endpoint shape contrast and its registered precision requirement. [Oguri and Kawano](https://arxiv.org/abs/astro-ph/0211499) · [Independent integration in scale factor](../reviews/2026-12-09-transfer/lensed-candle-geometry-replay.md)

For clarity about the sign in the numerical report, at fixed X the response of ln Y to δM is −(ln 10/5)δM. At fixed measured Y the *inferred* ln X instead changes by +(ln 10/5)δM. The variance conversion uses the square of this coefficient.

The [referee's calibration control](../reviews/2026-12-09-transfer/lensed-candle-matched-dust-and-publication.md) supplies an unlensed apparent flux F₀ in the same detector units. Then c_light Δt √(F/F₀)/(Δφ₀ √|μ₀|) measures D_Δt, provided the individual standardized luminosities agree and relative calibration is transported. That external population input changes the observable and carries its own uncertainty.

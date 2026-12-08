# Can spectral aging identify a change of clock standards over cosmic time?

## Decision before fitting

Compare the paired-time observable of the single-metric FLRW model to the 13 published high-redshift supernova aging rates. Use the measurements in rate space, including all rows of the published high-redshift subset, with their quoted uncertainties. Compare the fixed reciprocal-redshift prediction and the fixed unit-rate prediction. As a sensitivity test, give each hypothesis its own common high-redshift normalization and repeat the comparison. This latter fit deliberately discards the absolute calibration against nearby spectral templates. Distinguish rejection of one prediction from discovery of a time degree of freedom. The choice of published sample and models is retrospective.

## A ratio in which geometric propagation cancels

Suppose emitted waves and neighboring emissions travel along the same metric null path, using geometric optics. Comoving emission and observation give $G=d\tau_o/d\tau_e=A_o/A_e$. Let $\nu_{A,e}$ be the local proper frequency of the atomic line used to measure redshift. Its received frequency is $\nu_{A,e}/G$, so the laboratory-inferred line redshift is
$$1+z_A=G\nu_{A,o}/\nu_{A,e}.$$
Let $P$ be a dimensionless spectral phase and $q_e=dP/d\tau_e$ its source rate. An observer converts phase to template days using a local rate $q_o^{\rm tpl}$ at the same phase. The apparent aging rate is $R=q_e/(Gq_o^{\rm tpl})$. Measuring observer time by ticks of a local reference divides both the local template calibration and the received phase rate by that reference frequency, which cancels. Therefore
$$
(1+z_A)R=\frac{q_e/\nu_{A,e}}{q_o^{\rm tpl}/\nu_{A,o}}.
$$
A multiplicative change common to the emission line and the source phase rate cancels. The transformation $(G,\nu_{A,e},q_e)\mapsto(hG,h\nu_{A,e},hq_e)$, $h>0$, preserves the pair $(z_A,R)$ for a fixed receiver. This is an observational degeneracy of this pair. Assigning arbitrary $h$ at each event may fail a specified theory's dynamics. Relabeling the lapse also preserves all these observables by [A1](01-lapse.md). Multiple co-moving lines with known distinct sensitivities could test differential changes. Host peculiar velocities, host/ejecta differences, spectral template evolution and exposure averaging can alter the comparison. For finite spans the local differential argument requires nearly constant propagation and material factors or integration over the observations.

## Test using reported spectral ages

Blondin et al. compared 35 spectra of 13 distant supernovae with a library of nearby spectra. The reported rates are template-inferred spectral days per observed day. Ten redshifts came from the host and three from spectral fitting. This table does not resolve the response of a single atomic transition $A$ and does not calibrate a microscopic phase response $q$. It tests the phenomenological use of aging as a clock. Nearby template ages include a small time-dilation correction, assessed by the authors as negligible for their precision. The 13-object subset includes SN 1996bj and 1997ex, which appear in earlier publications. Reusing earlier results for these objects would double count data. [Blondin et al., §§3–4, Tables 3–4](https://doi.org/10.1086/589568)

Use all high-redshift rows, $0.283\le z\le0.621$. In rate space set $f_b=(1+z)^{-b}$, $b=0$ or 1. Conditional on independently Gaussian tabulated rate errors and fixed redshifts, compare $R_i=B f_b(z_i)$. A transferred local clock has $B=1$. A deliberately free common high-redshift calibration gives $\hat B=\sum w_i f_i R_i/\sum w_i f_i^2$, with standard error $1/\sqrt{\sum w_i f_i^2}$ at fixed $b$. This is a specific alternative distribution of source rates. Shared covariance or redshift-dependent evolution requires a different fit.

| Assumptions on the distant sample | Unit rate shape | Reciprocal-redshift shape |
| --- | ---: | ---: |
| Calibrated clock, fixed amplitude, $\chi^2$ (13 dof) | 123.687 | 3.654 |
| Free common amplitude, $\chi^2$ (12 dof) | 5.122 | 3.473 |
| Best common amplitude and standard error | $0.715\pm0.026$ | $1.016\pm0.037$ |

The fixed results agree closely with the publication's 123.4 and 3.6, computed before rounding the inputs. The reciprocal law with transferred calibration fits the sample. A fixed, unevolving emitter with unit observed aging rate is strongly disfavored. Once a separate distant calibration is admitted, much of the model discrimination is lost: the difference between the profiled fits is 1.65 in $\chi^2$ at equal parameter count. These are different, nonnested shapes. That difference is not a one-degree-of-freedom significance. The fitted constant is about 29% below the local unit rate in template days. Under a no-dilation propagation law, interpreting this deficit physically requires a corresponding change in source aging or template transfer. The fit does not supply a physical cause or independent evidence for such an offset. The small $\chi^2$ at 13 dof calls for caution about error sizes and shared templates. No cross-object covariance or calibrated common-offset prior was published in Table 3.

The DES photometric-width exponent is a separate population statistic using different data and a different estimator. Its consistency with cosmological time dilation also depends on source-width evolution, bandpass matching and selection. It supplies no direct prior on $B$ in this spectroscopic fit. The retained distinction for future work is whether a specified scalar predicts a change in $q/\nu_A$ after accounting for spectral evolution and the transition or template used to establish redshift. [White et al., §§4–5 and Appendix A](https://arxiv.org/abs/2406.05050v2)

[Figure with all 13 reported rates and their marginal uncertainties](spectral-aging.png). The dashed line represents the free-amplitude constant fit only over the high-redshift sample. Extending it unchanged to the nearby normalizing population would give a nonunit aging rate there.

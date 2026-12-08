# Can the six transverse distances alone impose the full-screen rarity threshold?

Independent falsification cell, 8 December 2026. Reviewer assignment was GPT-6.2 Astra at high reasoning effort. Examined revision `3cab6edf1dc87934ec876308c4615a73f9af62a8`, including the [registered transverse test](../../predictions/everpresent-transverse.md). D45 could change if the fraction of all labels passing the best possible Gaussian score with the nontransverse coordinates freed cleared 1% on both meshes. The all-coordinate result was known when the follow-up was designed.

**Relevance verdict.** Record the outcome for D45. On both meshes the transverse constraint alone allows more than 1% of labels through the original viability ceiling. The six radial coordinates and the one isotropic coordinate jointly contribute information required for the original rarity decision. This calculation cannot apportion their separate contributions. The result narrows the interpretation of the original screen and leaves the physical finite-ruler question open.

### Independent calculation

I loaded the original DR2 mean and covariance, selected by observable name, and used only the committed `histories` routine for the simulated input. The six transverse entries have zero-based indices 1, 3, 5, 7, 9 and 12. Their effective redshifts are 0.510, 0.706, 0.934, 1.321, 1.484 and 2.33. The corresponding measured distance ratios are 13.58758434, 17.35069094, 21.57563956, 27.60085612, 30.51190063 and 38.988973961958784. The two Lyα rows appear in the reverse order from the five galaxy/quasar pairs. [Pinned data and hashes](../../data/desi-dr2-radial.json) · [Original mean](../../data/desi-dr2/desi_gaussian_bao_ALL_GCcomb_mean.txt)

Write the measured-minus-predicted residual as blocks \(u,v\) for retained and freed entries, and the corresponding covariance as \(C_{TT},C_{TF},C_{FT},C_{FF}\). Completing the square in the full precision norm gives

$$
\chi^2=u^\top C_{TT}^{-1}u+
(v-C_{FT}C_{TT}^{-1}u)^\top
(C_{FF}-C_{FT}C_{TT}^{-1}C_{TF})^{-1}(v-C_{FT}C_{TT}^{-1}u).
$$

The second term attains zero for every transverse residual. Simply setting the seven omitted residuals to zero would condition on those coordinates and generally overstate the lower bound. For transverse shape \(x_i=\int_0^{z_i} [H(z)/H_{100}]^{-1} dz\) I used trapezoids with a linearly interpolated final integrand in each partial cell. The one dimensionless scale \(a=c/(H_{100} r_d)\) per realization takes its optimum \(a=x^\top C_{TT}^{-1}y_T/(x^\top C_{TT}^{-1}x)\). All fitted scales were positive. The smallest was 9.5877 on the coarse grid and 9.5790 on the refined grid. Inserting each optimal freed residual into the full 13-coordinate quadratic reproduced the transverse minimum within \(2.3\times10^{-13}\) across all survivors.

For the full flat-vacuum control I independently integrated the distances by adaptive quadrature and optimized the profiled scale and matter fraction over the registered bounds. The minimum was 10.271041002565 at \(\Omega_m=0.29746182\), giving a fixed ceiling of 16.271041002565. Both meshes use the same 4,096 held-out labels. The first percentage counts every endpoint crash in the denominator. Brackets give two-sided 95% Wilson intervals conditional on this dataset and ensemble law.

| Intervals | Pass / all labels | Pass / survivors | Least χ² | Label of minimum |
|---|---|---|---:|---:|
| 1,999 | 115/4,096 = 2.808% [2.344%, 3.359%] | 115/1,540 = 7.468% [6.258%, 8.889%] | 0.7607956303 | 100581 |
| 3,998 | 107/4,096 = 2.612% [2.166%, 3.147%] | 107/1,326 = 8.069% [6.722%, 9.659%] | 1.2215405157 | 103427 |

**Objection and disposition.** Calling the histories in the numerator physically “rescuable” overstates the result. Each can attain the ceiling mathematically when allowed to select seven arbitrary coordinates after seeing the data. A finite acoustic ruler, observed through one survey with one response model, relates its radial and transverse signatures across the sample. A physical correction must predict those coordinates. The bound also assumes that the collaboration’s fitted transverse dilations and covariance can be transferred to these histories by evaluating \(D_M/r_d\) at the published effective redshifts. Rapid evolution across the pairs entering a tracer bin could alter the fitted transverse dilation, even with ordinary photon propagation. A validated forward fit of the clustering response, or a demonstration of adequate accuracy of the published compression for these histories, could change that interpretation. [DESI DR2 measurement and effective-redshift convention](https://doi.org/10.1103/tr6y-kpc6)

**Prior art.** A search for Everpresent Λ with DESI DR2 and its transverse or radial distance information found Simon’s calibrated-ruler and stress tests for six supernova-selected histories and Walke’s provisional DR2 comparison. Das, Nasiri and Yazdi had studied the seed distribution against supernovae and the CMB. I found no earlier report of this six-coordinate bound with the same held-out labels and denominator. Gaussian profiling is standard. The contribution here is the measured size and scope of this particular relaxation. [Simon's archived analysis](https://github.com/romainsimon/everpresent-lambda-adjudication) · [Walke's validation notice](https://rmwalke.com/research/everpresent-lambda) · [Das, Nasiri and Yazdi II](https://arxiv.org/abs/2307.13743)

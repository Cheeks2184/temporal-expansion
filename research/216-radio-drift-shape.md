# 216. Can a low-redshift radio drift survey distinguish the trained histories?

**LV3.** The high-redshift drift comparison had little reach even with an absolute velocity calibration. The registered lower-redshift alternative uses a published hypothetical full-SKA survey over half a Julian year, with five independent bins and fractional errors set by the survey's fiducial flat vacuum model. The physical observable for comoving source and observer is cΔt[H₀−H(z)/(1+z)]. The training endpoints are the common-calibration PR3 restricted and flat ΛCDM fits of note 153, with the late-time density and massive-neutrino dust convention of note 166. No drift measurement enters. [Registration at 0a8b57e](../predictions/restricted-radio-drift.md) · [Alves et al. forecast](https://doi.org/10.1093/mnras/stz1934) · [Endpoint archive](../data/induced-primary-fits.json) · [Offline replay](../experiments/restricted_radio_drift.py)

| Redshift | ΛCDM shift (cm/s) | κ=2 shift (cm/s) | Difference (cm/s) | Assumed error (cm/s) |
| ---: | ---: | ---: | ---: | ---: |
| 0.1 | 0.04869 | 0.03640 | −0.01229 | 0.00101 |
| 0.2 | 0.08325 | 0.06549 | −0.01777 | 0.00344 |
| 0.3 | 0.10711 | 0.08704 | −0.02007 | 0.00665 |
| 0.4 | 0.12277 | 0.10188 | −0.02089 | 0.01017 |
| 0.5 | 0.13209 | 0.11107 | −0.02101 | 0.01369 |

With both training points fixed and the zero point known, their inverse-variance separation is **13.851**. Removing an unknown common additive velocity of −0.012983 cm/s reduces it to **2.119**. With independent errors the difference between the first and second bins alone has an error of 0.00358 cm/s. The published fractional noise model would require an absolute bin error of about 10 micrometres per second at z=0.1 over the stated half-year. An error model at that level is a design premise. It supplies no measured calibration floor or evidence that a deployed array achieves it.

### A finite change in the comparison cosmology

Keep the κ prediction fixed. The registered vacuum comparison permits 0.50≤h≤0.90 and 0.15≤Ωm≤0.50 with the same physical radiation density. For r=1+z its drift in units of cΔt times 100 km/s/Mpc is h−√[h²(1+Ωm(r³−1))+ωᵣ(r⁴−1)]/r. With absolute calibration, the minimum distance lies between **1.40 and 1.412** in the archived convention. The computed lower bound covers the full rectangle. In each bin drift decreases with Ωm and increases with h, because 1+Ωm(r³−1)<r² on these five bins. Opposite box corners enclose every predicted shift. The sum of squared distances from the five κ shifts to their respective intervals, in error units, bounds the box distance below even if the closest points in different bins need different parameters. A recursive subdivision ended with 784 covering boxes above 1.40, padding the bin endpoints and target shifts outwards by 10⁻¹⁰ cm/s in double arithmetic. A witness at h=0.50 and Ωm=0.28728516 bounds the minimum above. This is a numerical enclosure for the stated design and density convention.

With a free velocity offset, h=0.50, Ωm=0.26312256 and offset −0.003553 cm/s give distance **0.077**. A less extreme witness holds h at the vacuum training value 0.683087; Ωm=0.3305 and offset −0.008151 cm/s give **0.611**. Either witness establishes weak standalone discrimination in the registered box. The chosen finite changes receive no training likelihood penalty. A joint prediction must propagate the actual joint primary-fit uncertainties, survey calibration and peculiar accelerations. No inference about the primary fit at h=0.50 follows.

**Judgments.** Absolute velocity shifts would be promising for the two *fixed* points at the assumed precision. Profiling their common calibration moves this fixed-point comparison into the intermediate range. Allowing the vacuum parameters to vary gives intermediate reach with absolute calibration and weak reach with a free offset. A scalar theory with the same H(z) ties exactly for comoving drift. Empirical viability and predictive superiority remain untested by this design, and it selects no physical clock or vacuum scale. Reopen with an independently grounded calibration covariance or a joint training posterior and specified achievable bin precision. The frozen DESI prediction continues to use its original models.

[Independent calculation, primary-source comparison and boundary checks](../reviews/2026-12-09-transfer/radio-drift-and-brane-momentum.md).

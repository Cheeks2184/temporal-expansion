# eBOSS DR16 QSO consensus input for 581

[Alam et al., published 28 April 2021](https://doi.org/10.1103/PhysRevD.103.083533), [Table III, BAO+RSD](https://arxiv.org/pdf/2007.08991#page=13). 343,708 quasars at 0.8<z<2.2, effective z=1.48. [Hou et al.](https://doi.org/10.1093/mnras/staa3234) and [Neveux et al., Eq. 42 and Table 11](https://arxiv.org/pdf/2007.08999) report the shared configuration and Fourier consensus. Use 13.23 from the table and equation, correcting a dropped leading digit in the Neveux preprint abstract.

Use the [Cobaya mirror](https://github.com/CobayaSampler/bao_data/tree/bb0c1c9009dc76d1391300e169e8df38fd1096db) of the CosmoMC distribution. Download without newline conversion into an empty directory.

```sh
for file in sdss_DR16_BAOplus_QSO_FSBAO_DMDHfs8.dat sdss_DR16_BAOplus_QSO_FSBAO_DMDHfs8_covtot.txt
do
  curl -fsSLO "https://raw.githubusercontent.com/CobayaSampler/bao_data/bb0c1c9009dc76d1391300e169e8df38fd1096db/$file"
done
sha256sum sdss_DR16_BAOplus_QSO_FSBAO_DMDHfs8*
```

Mean SHA-256 cddd6cbbca7dadc910a5e8742f1f2144c066cb347b8ba03ae0bd4876fa06d8ed. Total covariance SHA-256 88f844447fb546792769cdf09b4df7b7a7f77a948f02ef371f54a6f7dddb3d41. No raw redistribution or license grant assumed. Follow [SDSS acknowledgment](https://www.sdss.org/collaboration/citing-sdss/).

The dimensionless measurements in file order are transverse comoving distance / drag horizon, Hubble distance / drag horizon and fσ₈, with combined widths .79, .47 and .045. Use the full total covariance in that order. No additional mock or instrumental error is added. Hou discusses redshift errors, modeling, mock catalogues and observational weights. The consensus includes statistical and systematic errors, without separate matrices in these two files. These are template inferences from the same tracer sample. They cannot be combined as independent with either component fit, the alternative σ₁₂ basis or BAO-only results.

## Alternative radius for 582

[Hou et al. v2, 30 December 2020, Appendix D2.2](https://arxiv.org/pdf/2007.08998v2#page=21). Download the PDF and verify SHA-256 31bb680ff630cecc5c4787d624cf3302ca6cde818b586cb94ecbed73b3dfaafc for the inspected copy. D15–18 give dimensionless (30.21,13.23,.458) with combined statistical and systematic widths (.79,.47,.044) and the total covariance transcribed in the driver. The third coordinate uses a fixed 12 Mpc comoving radius. The table is rounded. D11–14 are configuration-only and are not used. This is the same sample as 581. No article redistribution.

## Individual estimator check for 611

Use the same Hou v2 PDF and hash above. Transcribe Eqs. 41–44 and D11–14, each in transverse, radial, growth order. The two dimensionless distances are 30.66 ± .84 ± .25 and 13.11 ± .49 ± .17. The growth estimates are .439 ± .046 ± .014 and .435 ± .046 ± .012 for 8 h⁻¹ Mpc and 12 Mpc. Errors are statistical followed by systematic. Use each printed total covariance including the mock-derived contributions exactly once. D6 uses H times the drag scale, with different units and signs, and is inapplicable here. [Neveux v2, 7 September 2021](https://arxiv.org/pdf/2007.08999v2), inspected PDF SHA-256 ce5339ef4d461c51a194770ac309f83ddf140cf9f110364fa18bfe3b2d0b0084, Table 11 lists the configuration values in radial-first order and Fourier marginal errors. Section 4.3.4 describes combining them via mocks. The article does not supply the required numerical standalone Fourier full-shape 3×3 matrix there. The power-spectrum covariance and BAO-only 2×2 matrix are different products. No new sample, license or redistribution.

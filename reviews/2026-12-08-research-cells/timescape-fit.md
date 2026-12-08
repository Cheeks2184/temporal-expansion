# Independent tracker-distance replay

Astra 6.2 high. Reviewed 1e947c5. The referee returned the following report.

**The published wall-observer tracker is conditionally disfavored by DESI DR2.** At revision `1e947c5`, its best fit to the 13 distances gives χ² = **59.516** for \(f_{v0}=0.677232\) and \(c/(H_0r_d)=32.0960\). Flat ΛCDM gives **10.271** with the same number of fitted parameters. The difference of **49.245** exceeds the registered threshold of 6. The \(z=0.934\) covariance block contributes 33.71 to the tracker χ². [DESI measurements and likelihood](https://arxiv.org/html/2503.14738v3)

I calculated the transverse distance from Wiltshire’s wall-observer integral, then repeated it with the published antiderivative. The minimized χ² values agreed within \(2\times10^{-12}\). The dressed Hubble rate and Alcock–Paczyński convention follow Eqs. B8 and 51–52. A 1,001-point grid found one minimum. The transverse limits in units of \(c/H_0\) are \(2(1-Z^{-1/2})\) as \(f_{v0}\to0\) and \(3(Z^{1/3}-1)\) as \(f_{v0}\to1\), with \(Z=1+z\). Both matched the numerical implementation. [Wiltshire, Eqs. 38–42, 51–52 and B8](https://arxiv.org/pdf/0909.0749v2)

Maciejewski’s released function reproduces its reported χ² values of **292.892** and **597.564**. Both calculations use the same hyperbolic transverse distance. The second additionally changes the radial distance by a redshift-dependent lapse factor. Substituting Wiltshire’s wall-observer observables substantially reduces the reported discrepancy. At \(z=2.33\), the fitted tracker gives \(D_M/D_H=4.5054\), close to DESI’s 4.5170. [Released implementation, lines 388–414](https://github.com/tommac/lcdm-falsification/blob/fb3a4da8b8ca4fcc79a4a4df0069f6d93a9b4787/anc/check_lcdm_falsification.py#L388-L414)

**Relevance is decisive for this tracker comparison. Novelty is a corollary.** The result assumes one conserved ruler, \(D_H=c/H_{\rm dressed}\), and transfer of the released effective-redshift BAO likelihood to the wall geometry. A clustering analysis with tracer selection and ruler evolution modeled directly in that geometry could change the inference.

# Independent review of the D40 PR4 foreground bound

Reviewed registration `28a9de3576feeccfb13548bc969cccf76e4effea`, [D40 bound protocol](../../predictions/primary-npipe-null-bound.md). Assignment was adversarial mathematical review, independent release replay and prior-art comparison, by GPT-6.2 Astra at high effort. **Accept for the registered descriptive contrast.** Degree 16 gives a uniform lower bound evaluated as 1673.97969274, 8.60816236 above the three-scatter threshold. This is supporting evidence for interpreting CamSpec’s absolute fit.

## Can a member of the foreground family escape the projection?

Write \(t=c+hu\), with \(c=\log(2/3)<0\), \(h=\log 2\) and \(|u|\le1\). For \(0\le s\le5\), expand the last factor in
\[
e^{st}=e^{sc+2.5hu}e^{(s-2.5)hu}.
\]
The prefactor is at most \(e^{2.5h}\). The absolute Taylor remainder of the last factor through degree \(k\) is at most \(e^{2.5h}(2.5h)^{k+1}/(k+1)!\), including both signs of the exponent. Multiplication yields a uniform error \(E_k=e^{5h}(2.5h)^{k+1}/(k+1)!\). Since the prefactor equals \(e^{(s-2.5)c}e^{2.5t}\), every truncated power belongs to the *same* weighted polynomial space for that degree. The three slopes may vary independently.

For the two auto-frequency spectra and the cross-frequency spectrum the absolute contrast weights sum to \(1+1+2=4\). Independent amplitudes up to 50 and a common gain \(g\ge0.97\) give entrywise error at most \(200E_k/0.97^2\) in μK². This includes the negative doubled cross term even if all three errors add coherently. With \(N=LL^T\), whitening transfers this to a Euclidean norm bound \(\epsilon_k=\sqrt{1501}\|L^{-1}\|_F\,200E_k/0.97^2\). The Frobenius norm dominates the operator norm. For every actual foreground, an approximant lies within this distance. If the distance of the whitened data to the entire whitened span is \(d_k\), the triangle inequality bounds the actual residual from below by \(\max(0,d_k-\epsilon_k)\). Free polynomial coefficients only lower the in-span distance. The greatest of the five resulting lower bounds remains valid for the same family.

## Independent numerical challenge

I streamed hashes of the three extracted members against their counterparts in the v1 archive, whose SHA256 matched `1978dd0c148a87678b4cf07340401814a3bc81b5cb87dbdccb76565a3a883e15`. I used the released range offsets to contract all nine raw covariance blocks in 32-multipole row slices with weights (1, −2, 1) in (143×143, 143×217, 217×217) order, accumulating in float64. The projected covariance had zero measured asymmetry and eigenvalues from 20.26419106 to 6617.39359619 μK⁴. I whitened with the covariance eigenvectors and inverse square roots of the eigenvalues, formed weighted Legendre polynomials and projected using the left singular vectors. No project analysis routines entered the calculation. The transfer factor from the eigenvalue sum was 179.6636270744, and the zero-template control gave 2582.372771609.

| Degree | Squared in-span distance | Whitened error bound | Lower bound on Q |
| ---: | ---: | ---: | ---: |
| 8 | 1689.566167 | 474.4854103 | 0 |
| 10 | 1680.057498 | 12.95272417 | 786.004977 |
| 12 | 1676.035227 | 0.2493259362 | 1655.682877 |
| 16 | 1673.982913 | 0.00003935874 | 1673.979693 |
| 20 | 1669.620839 | 0.000000002471 | 1669.620839 |

At degree 12 the in-span distance alone would give a false pass for this degree. Degree 16 survives the error subtraction, with design condition number 37.62. Degree 20 independently clears the threshold. The analytic inequality is exact under its hypotheses. Its numerical evaluation used double precision without directed rounding.

## Statistical objections and relevance

- **Empirical.** Against the released covariance of this signed temperature combination over ℓ = 500–2000, every allowed foreground gives descriptive scatter of at least 3.15711 on the registered scale. The threshold is 1665.37153038. The extent of the margin matters for transfer to other measurement models. For example, a uniform covariance inflation of 0.52% would erase the degree-16 guarantee, because its lower bound scales inversely with that inflation. This observation does not establish that such an inflation is warranted or would bring an actual fit below threshold. A changed frequency response or a broader foreground family would also require a new calculation.
- **Predictive.** ΛCDM, lapse and CPL give exactly the same common-sky cancellation with unit residual relative TT gains. The result holds even if each cosmology chooses different allowed foreground parameters. The contrast and release were already studied. No withheld sky or calibrated tail probability enters this retrospective test, and adding this Q to the full likelihood would reuse its data.
- **Explanatory.** Conventional CamSpec with ΛCDM, the same instrument response, foreground family and covariance recovers this entire diagnostic. All that is required of the cosmology is one common thermodynamic TT spectrum. No independent physical postulate or parameter is eliminated. The baseline already singles out sensitivity to imperfect noise modelling in this combination.
- **Prior art and disposition.** Rosenberg, Gratton and Efstathiou §4 already reported 3.5 nominal scatter units for the same three-frequency combination and 3.1 after subtracting a version smoothed over Δℓ = 61. Section 5 specifies the residual power laws and calibrations. The incremental result worth recording is the simultaneous lower bound for the registered box. Classify its release evaluation as **computed**, with **supporting** relevance and **corollary** novelty. The independent joint-fit and D40 six-unit decision remain separate. [CamSpec PR4 primary paper, §§4–5](https://inspirehep.net/files/4c0c9b27a88bd23baf5f963a9d695fcc#page=7)

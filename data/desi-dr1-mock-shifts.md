# DR1 fiducial-cosmology stress scales

Gsponer et al., [JCAP 06 (2026) 010](https://doi.org/10.1088/1475-7516/2026/06/010), [arXiv:2509.08057v2](https://arxiv.org/abs/2509.08057v2), revised 9 June 2026. Reproduce with curl -fsSL https://arxiv.org/pdf/2509.08057v2 -o paper.pdf and sha256sum paper.pdf, expected 46f4e2654696d19e4d2bb9fb2f76d3131dd3c451803f7f207e6127b2e5505bd8. Inspect PDF page 28, Table 4, with pdftotext -layout -f 28 -l 28 paper.pdf -. No paper or mocks redistributed. Retain DESI attribution and [data release terms](desi-dr1-qso.md) separately.

Dimensionless maximum shifts in units of each paper-specific DR1-like statistical uncertainty (Eq. 6.2 and Appendix A, Table 5). These are results from varying the grid and template with a baseline Planck-like simulation cosmology. They do not simulate the restricted model. Transcribed in the order parallel, perpendicular, slope m+n, growth fσs8.

| Sample | Parallel | Perpendicular | Slope | Growth |
| --- | ---: | ---: | ---: | ---: |
| BGS | .15 | .06 | .21 | .08 |
| LRG1 | .08 | .05 | .23 | .02 |
| LRG2 | .13 | .07 | .18 | .13 |
| LRG3 | .15 | .07 | .45 | .08 |
| ELG2 | .08 | .07 | .31 | .12 |
| QSO | .05 | .10 | .27 | .07 |

Use the printed entries, including .15 and .45 where prose uses strict inequalities. §5.3 fits f with fixed template amplitude and interprets the result after multiplying by the reference rms. The released df [uses a pivot ratio](../research/620-desi-dr1-growth.md). The statistical mocks and the [combined release covariance](desi-dr1-galaxy.md) differ. No joint distribution of these maxima, signs, parameter correlations or probability coverage is implied. A sensitivity calculation that reuses standardized sizes on the release coordinates adds an explicit proxy assumption. Do not add the maxima as new variances.

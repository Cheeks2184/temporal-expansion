# 535 · Joint expansion and growth in WiggleZ

**LV3/O1.** [Registration afd3b60](../predictions/wigglez-growth-geometry.md). Hold the [522](522-boss-primary-growth.md) primary fits fixed. Use [Blake et al. (2012)](https://doi.org/10.1111/j.1365-2966.2012.21473.x), [v2 Tables 1–2](https://arxiv.org/pdf/1204.3674v2), [manifest and numbers](../data/wigglez-growth-geometry.json). The v1 inverse covariance is superseded. No observed BOSS or shear vectors enter. The three redshift slices overlap. The collaboration estimated correlations using 400 lognormal realizations per region and slice. The supplied upper triangle is 1000 times the covariance, with condition number 76.875 after reflection. All diagonal widths agree with Table 1.

Use the full nine dimensionless estimates in the order A,F,G, each at z=(0.44,0.60,0.73). CLASS reports H in inverse Mpc with light speed one. Thus A=√Ωm H₀(D_M²z/H)^(1/3)/z and F=D_M H. Use background Omega_m today, including massive relic matter. G=dσ₈/d ln a uses each model's own 8 h⁻¹ Mpc radius, first total and then cold plus baryon (cb). These are proxies for the fitted growth combination. Do not reuse the paper's derived distances and Hubble rates, which incorporate a physical density prior.

With geometry residual u and growth residual v, both model minus observed, put B=C_vu C_uu⁻¹. Score v−Bu with covariance C_vv−B C_uv. Its χ² plus geometry χ² gives the full score. The separately listed marginal growth score uses v and C_vv. It is not added to the full or geometry score.

| Model | Growth | Full | Geometry | Marginal growth | Conditional growth |
| --- | --- | ---: | ---: | ---: | ---: |
| Rolling | Total | 3.09858 | 1.96900 | 1.31479 | 1.12958 |
| ΛCDM | Total | 2.70875 | 1.79818 | 1.57620 | 0.91057 |
| Rolling | cb | 3.03713 | 1.96900 | 1.35839 | 1.06812 |
| ΛCDM | cb | 2.69757 | 1.79818 | 1.63453 | 0.89940 |

Signed marginal residuals in units of the tabulated widths are

| Model | A | F | G total | G cb |
| --- | --- | --- | --- | --- |
| Rolling | −0.077, +0.070, −0.100 | +0.393, +1.304, +0.648 | +0.543, +0.988, +0.098 | +0.568, +1.019, +0.125 |
| ΛCDM | −0.051, +0.129, −0.041 | +0.337, +1.248, +0.610 | +0.674, +1.147, +0.229 | +0.699, +1.178, +0.256 |

Both full scores clear 16.919 and both conditional scores clear 7.815 for each convention. Growth considered alone reverses the full ordering. The full covariance distances between predictions are 0.42231 and 0.42346. Joint refinement of background sampling, power range, sampling and derivative step changes predictions by at most 3.83×10⁻⁶ fraction and scores by less than 0.000099. Run python -m experiments.wigglez_growth_geometry /path/to/class with [the pinned build](../data/class-growth.json), one numerical thread and [driver](../experiments/wigglez_growth_geometry.py).

**Judgments.** Conditional computed supporting corollary. [Independent extraction and whitening](../reviews/2026-12-11-transfer/wigglez-growth-geometry.md). Both pass this absolute compression check. The Gaussian cutoffs treat rounded covariance as fixed. Cosmic variance, galaxy bias, template dependence, nonlinear damping, redshift-space modelling and finite simulation errors limit interpretation. The A fit marginalizes clustering shape, damping and bias. The F and growth estimates are joint anisotropic fits. Neither equality of the survey response across cosmologies nor independence from the training data is established. No joint score with another survey, formal noninferiority, predictive preference or explanatory advantage follows. Both sides use primary calibration, a linear transfer prescription and the same published compression. A native estimator replay would change the coverage judgment.

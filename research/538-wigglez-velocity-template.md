# 538 · Does a velocity-divergence amplitude change the compressed growth decision?

**LV3/O1.** [Retrospective design da58e8d](../predictions/wigglez-velocity-template.md) on the same [WiggleZ observations](535-wigglez-growth-geometry.md). No new evidence is counted. The [earlier survey method](https://arxiv.org/abs/1108.2637) fits anisotropic clustering, with survey windows and nonlinear modelling. Here only the velocity part of linear theory is tested against the growth proxy. See the [535 review](../reviews/2026-12-11-transfer/wigglez-growth-geometry.md) for why bias, angular weights and geometry cannot generally be held fixed in a survey fit.

At each redshift form Newtonian-gauge CLASS density and divergence transfers δ and θ for cold matter plus baryons by weighting the individual species by their background mass densities. Take the model's CLASS cb power-spectrum rms σ at its own 8 h⁻¹ Mpc. This normalization uses the default comoving density source, even in a Newtonian-gauge run. The template is t=δ/σ, the target is v=−θ/ℋ and the mode amplitude is v/t. It is dimensionless. This prescription is a deliberately specified subhorizon proxy. It is not an assertion of gauge equivalence between individual density transfers and comoving rms.

Fit v≈G t with any nonnegative diagonal weights having nonzero template norm. Then G is the average of v/t weighted by the original weights times t². Independent choices at three epochs therefore give a box of possible amplitudes. Both the joint and conditional scores in 535 are convex quadratics in those three amplitudes at fixed geometry. A convex combination of vertex scores bounds any interior score from above. This implication need not hold for the mode extrema when weights are replaced by a nondiagonal precision matrix.

| Model | Upper k in h/Mpc | G at 0.44 | G at 0.60 | G at 0.73 | Max full χ² | Max conditional χ² |
| --- | ---: | --- | --- | --- | ---: | ---: |
| Rolling | 0.2 | .458532–.458747 | .454326–.454512 | .446116–.446278 | 3.03955 | 1.07054 |
| Rolling | 0.1 | .458561–.458747 | .454353–.454512 | .446140–.446278 | 3.03798 | 1.06898 |
| ΛCDM | 0.2 | .469034–.469254 | .464376–.464566 | .455560–.455725 | 2.70544 | 0.90727 |
| ΛCDM | 0.1 | .469064–.469254 | .464402–.464566 | .455584–.455725 | 2.70434 | 0.90616 |

Run python -m experiments.wigglez_velocity_template /path/to/class with the [535 configuration](535-wigglez-growth-geometry.md). The [replay](../experiments/wigglez_velocity_template.py) interpolates the signed ratio with shape-preserving cubics in log wavenumber. It samples from 0.02 h/Mpc to each upper endpoint, taking 101 then 401 logarithmic samples and refining CLASS as in 524. Geometry is fixed at the eight-decimal 535 predictions. The two grids move extrema by at most 0.00001016. Scores use the unrounded fine-grid amplitudes. No continuum enclosure is claimed.

**Judgments.** Conditional computed sensitivity pending review. All 32 vertices pass the registered 535 thresholds. The subhorizon velocity conversion alone is insufficient to overturn the result in this design. Neither a full survey likelihood, independent validation, predictive preference nor explanation of galaxy bias is obtained. The cold and baryon velocity response, calibration and fitted initial conditions are supplied on both sides.

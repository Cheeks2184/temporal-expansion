# What does the Wuhan–Shanghai tidal response measure?

This retrospective analysis reuses the summer optical clock record examined for [absolute ratio reproducibility](28-external-clock-ratios.md). We use only its 16 within-segment waveform slopes. The question is whether the published tidal response can distinguish a common gravitational clock shift from a species-dependent material response. The baseline is unit response to the differential metric tide. The discriminant for the two effects is the rank after the actual observation windows and segment offsets are applied. The amplitudes, errors and reported overall response were already public. [Original paper, revised supplement §§V–VII](https://arxiv.org/pdf/2610.34250v2)

## What the instrument reports

Use $u_X=-\delta W_X/c^2$ at each station $X$ for the modeled perturbation of clock rate, with geodetic potential $W$ positive in the geodetic convention. Wuhan operates neutral Yb and Shanghai operates Sr. The metric contribution to the fractional Yb/Sr signal is $d=u_W-u_S$. The corresponding beat template has the opposite sign, $h=-f_{1550}d$ with $f_{1550}=193.3992$ THz. The comb and phase-stabilized fiber transfer the Shanghai clock reference to Wuhan. A differential reference or fiber perturbation with the same time dependence can contribute to a measured slope. Model validity includes the optical transfer and the clocks.

The summer template combines the degree-two solid-Earth response to the Sun and Moon with ocean loading, including vertical displacement. It uses a specified zero-tide convention, a 90 s model grid and interpolation to the beat timestamps. A fixed offset drops out of a demeaned waveform; changing station conventions consistently or changing a time-dependent tide constituent is a separate issue. Let $D_j$ apply the complete 1200 s triangular averages with 1200 s stride and then remove the segment mean. The regression is the scalar projection of $D_j b$ on $D_j h$. The absolute ratio instead uses a fixed unit-amplitude correction averaged at accepted times with ratio weights. Neither its reported mean nor its uncertainty supplies another tidal slope.

## What the printed slopes can test

The [Table V replay](../experiments/tidal_response.py) uses the rounded slope $A_j$ and regression standard error $u_j$ for each segment. With fixed weights $w_j\propto u_j^{-2}$ normalized to sum to one it gives $\bar A=0.88076$, with standard uncertainty 0.15195 for independent segments. Unit response differs by 0.78 such uncertainties. Zero response differs by 5.80. The internal residual sum is 31.47 on 15 degrees of freedom under the diagonal, common-response model. The printed within-segment errors themselves assume independent equal-variance residuals of the windowed regression. They do not include an arbitrary common clock or tide-model bias.

For the same estimator and marginal errors, unrestricted positive semidefinite inter-segment covariance permits standard uncertainty as large as $\sum w_j u_j=0.55573$, attained by perfectly aligned standardized errors. The zero-response separation would then be only 1.58 standard uncertainties. The data provide a conditional consistency test of the predicted waveform. The worst covariance is a sensitivity example and the independent calculation reproduces the collaboration estimate.

As a separate check, the two public vector figures retain the plotted centered beats and the solid unit template for each segment. Extracting the 814 blue marker centers and interpolating the solid curve at their abscissas gives 0.87758 ± 0.15193 under the same error assumptions. The dashed fitted line is excluded. Chart rounding and line simplification limit the precision. These plotted pairs permit binned residual diagnostics, while the separate station inputs and accepted one-second beat series remain unavailable in the figure. [Extraction code](../experiments/tidal_figure.py) · [Versioned source archive](https://arxiv.org/src/2610.34250v2)

The longer comparison spans 545.9 hours over 353 days. Its full-template response is 0.95 ± 0.11. It includes the 274-hour summer record and uses an expanded loading model and separate reduction. The reported 1.01 ± 0.13 lunar-group result also shares records. We use neither value as an independent replication or an input to the 16-row fit. [Later author manuscript and Table S1](https://arxiv.org/pdf/2611.14293v2)

## Species rank after projection

As a phenomenological test let $\beta_Y,\beta_S$ multiply the respective *specified* station tides in addition to metric redshift. Define $m=(u_W+u_S)/2$ and
$$
r_j={\langle D_jd,D_jm\rangle\over\langle D_jd,D_jd\rangle}.
$$
When the denominator is positive, the expected slope in this model obeys
$$
A_j-1=(\beta_Y+\beta_S)/2+(\beta_Y-\beta_S)r_j .
$$
The beat polarity cancels because it applies to both measured beat and template. The common-response model $\beta_Y=\beta_S$ reduces to the previous fit. Two coefficients can be identified in the projected means if the calibrated $r_j$ differ between informative segments and the noise model supports their comparison. The combined amplitude is only one row. Table V alone lacks the separate projected station waveforms: adding the same variable waveform to both stations leaves $d$ unchanged and changes $r_j$. For example adding $c_jd$ on the disjoint windows shifts $r_j$ by $c_j$. This illustrates missing information in the summaries; geophysics constrains the actual stations.

For an alpha model one must specify which physical potential sources $\delta\ln\alpha$ and how the common frequency scale responds. If one assumes $\delta\ln\alpha_X=g u_X$, the earlier nominal reduced electronic sensitivities give $\beta_Y=\beta_0+0.31g$, $\beta_S=\beta_0+0.06g$. The common response $\beta_0$ includes any shared dimensional-frequency sensitivity specified relative to the gravitational and propagation model. A common change of sensitivity convention shifts $\beta_0$ and leaves predictions invariant. The loadings become $\beta_0+g(0.185+0.25r_j)$. Coupling a scalar to the tide-generating gravitational potential alone gives different waveforms from coupling it to the total effective clock tide, which includes ground motion. No species-specific or alpha constraint follows from the published combined amplitude without that mapping.

Reopen with accepted timestamps or sufficient filtered cross-products for each constituent and station, the beat projection, a model for time-correlated noise and calibrated transfer systematics. The author manuscript provides segment fits, figures and a model recipe, and offers underlying data on request. These quantities also determine whether a change in the two site responses is distinguishable at useful precision. A separate same-species comparison would remove the mixed-species coefficient difference for that network.

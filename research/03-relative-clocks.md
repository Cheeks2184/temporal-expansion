# Which temporal dynamics can atomic clocks see?

## C1. Identify the observable before fitting

A clock counts phase. For two co-located transitions on a common worldline, $dN_i=\nu_i(X)d\tau$. A homogeneous lapse multiplies both phase rates in coordinate time. Counts yield $R_{ij}=dN_i/dN_j$, independent of the sampling coordinate. Introduce a dimensionless field $X$ and let $\nu_i=\nu_{i0}F(X)\exp(g_i X)$ in local proper-time units. The universal factor cancels. The observable drift in the laboratory's calibrated time is $(g_i-g_j)dX/d\tau$. Neither the normalization of $X$ nor the separate $g_i$ is identified by one ratio. All rate comparisons below use a Julian year as a clock standard.

For a second possible drift $a_\alpha=d\ln\alpha/d\tau$, the response of pair $p$ is $s_p=\Delta K_p a_\alpha+\Delta g_p\dot X$. With positive-definite observational covariance, whitening preserves the rank. Two pairs identify two rates only if $\Delta K_1\Delta g_2-\Delta K_2\Delta g_1\ne0$. More observations of the same pair sharpen one linear combination. They do not change the rank for constant rates. All pairwise ratios of three simultaneous clock frequencies supply at most two independent log ratios by cycle closure. These algebraic statements require specified physical responses. Unrestricted species-dependent coefficients can fit patterns without predicting them.

## C2. Reproduce the PTB constraint

Lange et al. compared the E3 and E2 transitions of ytterbium ions. The archive stores the small **absolute offset** from $R_0=0.932829404530965$ separately for numerical precision. Computing a log by first adding that offset to a binary64 ratio would discard much of the signal. Fit $y=(R-R_0)/R_0=\beta+s(t-t_0)$, equivalent to log-ratio differences to first order about the reference. Here $y<5\times10^{-16}$ and the quadratic log correction is below $2\times10^{-31}$. All 11 rows are included. The intercept represents the arbitrary reference. [PTB release](https://doi.org/10.7795/720.20211028) · [Lange et al., Table II](https://arxiv.org/abs/2010.06620v2)

For independent Gaussian campaign errors of known standard deviations $\sigma_i$, set $w_i=1/\sigma_i^2$. Center $t_i,y_i$ at their weighted means. The slope is $\sum w_i\delta t_i\delta y_i/\sum w_i\delta t_i^2$, with standard error $(\sum w_i\delta t_i^2)^{-1/2}$. Neither the reference ratio nor the overall time origin affects the sign. We use the combined uncertainties supplied by PTB without rescaling them by the observed scatter.

| Quantity | Offline fit |
| --- | ---: |
| E3/E2 fractional drift per year | $(-6.8305\pm7.5046)\times10^{-18}$ |
| Approximate 95% interval per year | $[-21.54,\,+7.88]\times10^{-18}$ |
| Constant ratio $\chi^2$ (10 degrees of freedom) | 8.050 |
| Free drift $\chi^2$ (9 degrees of freedom) | 7.221 |
| AIC change, free drift minus constant ratio | +1.172 |
| Slopes after deleting one campaign at a time, per year | $[-11.04,-1.90]\times10^{-18}$ |

The drift adds one parameter and improves $\chi^2$ by only 0.828. The table reproduces the published signed slope at the precision of the release. A fixed model predicting $+3.0\times10^{-17}$ per year would be about 4.9 standard errors from this fit, under the specified errors and secular signal. This cannot exclude a field with arbitrary response.

**Covariance objection.** The deposit gives a reproducibility term $r$ equal across campaigns, but no full covariance. Moving a fraction $f$ of its variance from the diagonal to $f r^2{\bf1}{\bf1}^T$ leaves the common term entirely in the intercept. At $f=1$ the slope is $(-7.88\pm5.87)\times10^{-18}$ per year. A different stress test gives each of two groups an independent offset of standard deviation $r$, with a split at the median MJD (58267 belongs to the later group). Keeping the same diagonal variances to rounding then gives $(+0.86\pm8.75)\times10^{-18}$ per year. This grouping is hypothetical. Both results include zero. The examples neither estimate the true correlations nor bound all possible covariance structures. Leave-one-out fits share data and do not count as independent validation.

## D1. Cross-laboratory transfer

Specify a constant $\alpha$ drift across both measurement epochs, other dimensionless sensitivities held fixed. Use the PTB paper's calculated $\Delta K_{\rm E3/E2}=-6.95$. Division gives $\dot\alpha/\alpha=(0.983\pm1.080)\times10^{-18}$ per year. This is the same evidence as the first fit. Filzinger et al. include the earlier record when extending its baseline. Treat their combined slope as an overlapping result. [Lange et al.](https://arxiv.org/abs/2010.06620v2) · [Filzinger et al.](https://arxiv.org/abs/2301.03433)

Rosenband et al. measured Al/Hg in an earlier NIST campaign. Their stated sensitivities give $\Delta K=0.008-(-3.19)=3.198$. Training only on PTB predicts a fractional Al/Hg drift of $(3.14\pm3.45)\times10^{-18}$ per year. Their published **absolute** endpoint ratio slope gives a fractional rate of $(-50.34\pm75.03)\times10^{-18}$ per year after division by the mean ratio. Combining the propagated training error with independent measurement error gives a residual of $-0.712$ standard deviations. The zero-drift prediction gives $-0.671$. The nonzero prediction shifts the older observable by just 0.042 of its standard error. This is a retrospective external comparison. We knew the publications when selecting them. It provides little discrimination. The older experiment lacked a first-order Doppler check at its first endpoint. The calculation treats theoretical sensitivities as fixed and omits any correlated theoretical error. [Rosenband et al., Fig. 3A and p. 1811](https://tf.nist.gov/general/pdf/2280.pdf)

## D2. A dynamical realization and its failure as a unification

In natural units consider the covariant action density divided by $\sqrt{-g}$,
\[
\tfrac12 M_P^2 R-\tfrac12(\nabla\phi)^2-V(\phi)-\tfrac14 B(\phi)F_{\mu\nu}F^{\mu\nu}
+\mathcal L_{\rm charged}.
\]
Take $B=\exp(-\zeta\phi/M_P)>0$. With fixed bare charge and slowly varying background, local canonical normalization gives $\alpha\propto1/B$ and $\dot{\ln\alpha}=\zeta\dot\phi/M_P$. This supplies a physical, dimensionless clock response. GR with constant electromagnetic coupling is recovered for constant $B$ and negligible scalar stress, with constant potential absorbable into $\Lambda$. The canonical signs give positive local kinetic energy. The scalar and electromagnetic principal parts use the metric cone for smooth backgrounds with $B>0$. Diffeomorphism invariance conserves the total stress on shell, with exchange possible between the field and matter. No separate microscopic speed or Lorentz symmetry has been derived.

In the free, homogeneous limit ($V=0$, negligible electromagnetic and material source), $(A^3\dot\phi)'=0$ in proper time, so kinetic energy falls as $A^{-6}$ and $p_\phi=\rho_\phi$ in natural units. Its contribution to $\ddot A/A$ in GR is negative. A free rolling field of this kind fails as the sole cause of accelerated expansion. With a potential, couplings, screening or other components, the conclusion must be rederived. Even in the free limit, the clock data constrain a local product; $\zeta$, cosmic initial momentum and the scalar energy density cannot individually be inferred. Radiative corrections, composition-dependent forces, local-to-cosmic field matching and global stability remain open obligations before treating this as a cosmological theory. Comparison with the published clock data is conditional on the atomic response described above. [Bekenstein's covariant varying-alpha model](https://doi.org/10.1103/PhysRevD.25.1527)

### Scalar equation, laboratory time and a discriminating combination

For signature $(-+++)$ and charged matter with no explicit scalar dependence, variation gives $\Box\phi=V_{,\phi}+B_{,\phi} F_{\mu\nu}F^{\mu\nu}/4$. A frozen scalar solves that equation only if the net source vanishes. An exact example is $\zeta=0$, $V_{,\phi}(\phi_0)=0$, constant initial field and zero initial momentum. In the minimally coupled Einstein sector tensor characteristics also follow the metric null cone. Thus D2 predicts $q=1$ in classical vacuum geometric optics, even when $B$ rolls.

The instrument's reference transition realizes $dt_{\rm lab}=(\nu_{\rm ref}/\nu_{\rm ref,0})d\tau$. Reporting a slope per laboratory year introduces $d\tau/dt_{\rm lab}$ relative to a proper-time derivative. The C1 expression uses a reference calibrated at the evaluation epoch. The dimensionless phase ratio itself cancels the lapse exactly.

For two pairs with matched observation windows, form $N=\Delta K_2 s_1-\Delta K_1 s_2$. The pure alpha response cancels for both constant rates and identically weighted linear functionals of the same alpha history, at fixed sensitivities. In D2, taking $X=\phi/M_P$ gives $\Delta g_p=\zeta\Delta K_p$, so $N=0$ identically. Counting the two columns independently here double-counts one physical parameter. The variance is $\Delta K_2^2 C_{11}+\Delta K_1^2 C_{22}-2\Delta K_1\Delta K_2 C_{12}$ for a known slope covariance. A nonzero signal would require another response or a failure of these hypotheses. This closes the proposed extra clock signature for D2. No measured value of $N$ is claimed from unmatched epochs.

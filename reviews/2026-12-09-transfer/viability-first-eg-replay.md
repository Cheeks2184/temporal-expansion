# Independent reviewer report: registered Reyes (E_G) replay

> **Lead disposition.** Source and vacuum checks are retained. The two rows labeled fixed κ=2 below used constant w and are rejected for the rolling theory. See the [registered-model calculation](../../research/402-lensing-velocity-comparison.md). The report below preserves the original replay.

**Reviewed revision:** `913101d3d5f263085c996770f276fc5807faeb90`
**Assignment:** Independent, external point diagnostic of `predictions/restricted-eg-transfer.md`; no full likelihood and no parameter fitting.
**Reviewer:** Luna xhigh test sub-agent.
**Question / ledger scope:** This can change only empirical viability for the late-time growth part of decisive claim D3-A in `ledgers/claims.md`. Because the measurement is historical and known, it is retrospective; it cannot establish predictive superiority. A one-point consistency check cannot change explanatory superiority.

## Sources and measurement convention

The Nature publication reports the principal, scale-averaged value $E_G=0.39\pm0.06$, dimensionless, at effective lens redshift $z=0.32$. The submitted preprint gives the unrounded average $0.392\pm0.065$ over $R=10\text{--}50\,h^{-1}\mathrm{Mpc}$, and also reports a different $0.40\pm0.07$ average over $2\text{--}50\,h^{-1}\mathrm{Mpc}$. I follow the frozen protocol and use only the published principal value and uncertainty for the registered residuals; the other rounded/unrounded figures are precision checks, not alternate targets. Sources: [Nature publication](https://www.nature.com/articles/nature08857), [submitted arXiv preprint](https://arxiv.org/abs/1003.2185) and [full preprint PDF](https://arxiv.org/pdf/1003.2185).

I define signed residual as $(E_{G,\rm model}-0.39)/0.06$; positive means the model prediction is above the observed central value. Both $E_G$ and this normalized residual are dimensionless. The scale interval is in comoving $h^{-1}\mathrm{Mpc}$, not a unit on $E_G$.

## Independent replay

Used the four rounded flat endpoints in table order from `research/132-induced-distances.md`, with pressureless matter and smooth constant-$w$ dark density, zero radiation: shared calibration $(\Omega_{m0},w)=(0.30605,-1),(0.30711,-0.80812)$; split calibration $(0.29809,-1),(0.30080,-0.92848)$. These are fixed points, not refits to the $E_G$ datum.

For each point I integrated the registered growth-rate equation in $x=\ln a$, starting with $f=1$ at $a=0.01$:

\[
f_x=\frac32\Omega_m(a)-f^2-\left(2+\frac{d\ln H}{d\ln a}\right)f,\quad
E^2(a)=\Omega_{m0}a^{-3}+(1-\Omega_{m0})a^{-3(1+w)},
\]
\[
\Omega_m(a)=\frac{\Omega_{m0}a^{-3}}{E^2(a)},\qquad
\frac{d\ln H}{d\ln a}=-\frac32\left[\Omega_m(a)+(1+w)(1-\Omega_m(a))\right].
\]
Then $E_G=\Omega_{m0}/f(z=0.32)$. A fixed-step classical RK4 implementation used only Python 3.12.3 standard-library `math`; each requested maximum step was converted to an integer step count with `ceil(\Delta\ln a/h)`.

| Calibration | Endpoint | $f(0.32)$ | $E_G$ | Published residual / $0.06$ |
|---|---|---:|---:|---:|
| Shared | vacuum | 0.6853953471 | 0.4465306064 | +0.9422σ |
| Shared | fixed κ=2 | 0.6524688319 | 0.4706891502 | +1.3448σ |
| Split | vacuum | 0.6782205750 | 0.4395177778 | +0.8253σ |
| Split | fixed κ=2 | 0.6682258345 | 0.4501472174 | +1.0025σ |

The within-calibration separations are $0.4026σ$ (shared) and $0.1772σ$ (split), both below the registered weak-resolution threshold of $1σ$. All four point predictions meet the registered coarse $|r|\le2σ$ diagnostic. This is not a population-level non-inferiority result.

Numerical controls: repeating with half the integration step changes $f$ by less than $3.4\times10^{-11}$ fractionally in all four cases, well inside the registered 0.001 requirement. For both vacuum endpoints, an independent growth-factor quadrature,
\[
D(a)\propto E(a)\int_0^a\frac{da'}{a'^3E(a')^3},\qquad f=d\ln D/d\ln a,
\]
using composite Simpson integration in $\ln a$ (200,000 panels, lower limit $a=10^{-7}$) agrees with the RK4 growth rate to relative $3.2\times10^{-11}$ and $3.4\times10^{-11}$. The calculation is a reproducible numerical check, not a formal proof.

For a precision cross-check only, using the preprint's unrounded $0.392\pm0.065$ gives residuals $+0.8390σ,+1.2106σ,+0.7310σ,+0.8946σ$ in the same table order; separations are $0.3717σ$ and $0.1635σ$. Thus the publication rounding does not affect the registered qualitative result. I did not substitute the preprint's different broad-window average.

## Measurement transfer and limitations

The theoretical relation $E_G=\Omega_{m0}/f$ is dimensionless and, under GR, follows for a scale-independent growing dust mode with negligible anisotropic stress, smooth dark-energy perturbations on retained scales, and common matter/galaxy velocities. The vacuum and fixed-$w$ models share these assumptions in this point calculation. The source estimator is $\hat E_G(R)=\Upsilon_{gm}(R)/(\beta\Upsilon_{gg}(R))$; the paper uses annular statistics with $R_0=1.5h^{-1}\mathrm{Mpc}$, the RSD measurement of $\beta=0.309\pm0.035$ from a similarly selected LRG sample, and a scale average over $10\text{--}50h^{-1}\mathrm{Mpc}$. The paper states the LRG-based simulation corrections for scale-dependent bias and other systematics are below its statistical uncertainty, and quotes an additional approximately 5% lensing-calibration uncertainty.

That does **not** validate the transfer of this published compression to the κ=2 point. The common estimator normalization and dimensionless definition can be reused under the stated GR limit, but an actual forward comparison must transport the fiducial-cosmology conversions in $\Delta\Sigma_{gm}$, $\rho_c$ in $\Upsilon_{gg}$, distance-to-angle and $h^{-1}\mathrm{Mpc}$ transverse windows, redshift weighting/effective redshift, and the scale-dependent-bias/HOD corrections. The reported $\beta$ also imports its own sample selection and RSD modeling; cancellation of density bias does not prove absence of velocity bias. None of those response terms has been recalculated here. The $R>10h^{-1}\mathrm{Mpc}$ cut suppresses but does not by itself validate nonlinear or scale-dependent corrections for these endpoints.

Accordingly these are comparisons with the published compressed measurement under its reported calibration. **Joint growth/lensing empirical adequacy remains open** pending a forward projection or a defensible bounded correction, as the frozen protocol requires. The measurement alone also says nothing about CMB/early growth, scale dependence beyond the reported window, or the full cosmological likelihood.

## Prior art, relevance, disposition

Prior-art check: the statistic and its model-independent lensing/velocity motivation were proposed by [Zhang et al. (2007)](https://arxiv.org/abs/0704.1932); [Reyes et al. (2010)](https://arxiv.org/abs/1003.2185) introduced the galaxy-galaxy-lensing/annular-clustering realization used here. The approximation connecting the observed statistic to $\Omega_{m0}/f$ and its theory-to-observation uncertainties are explicitly revisited by [Leonard, Ferreira & Heymans (2015)](https://arxiv.org/abs/1510.04287). This replay is a standard GR growth calculation applied to old published data, not a novel estimator or a new cosmological constraint.

**Relevance verdict:** supporting, low resolving power, worth recording as a registered empirical-viability check. The numerical ordering is robust: κ=2 raises the point prediction slightly relative to its matched vacuum endpoint for both SN calibration choices, but both separations are much less than $1σ$. The coarse absolute point diagnostic passes for all four; transfer is unvalidated, so it cannot promote broad LV3 viability. Predictive superiority: not assessed (retrospective, no withheld datum). Explanatory superiority: unchanged/open. No unresolved numerical objection; principal unresolved issue is estimator-transfer calibration.

**Reproduction sketch:**

```text
for (Om,w) in [(0.30605,-1),(0.30711,-0.80812),
               (0.29809,-1),(0.30080,-0.92848)]:
    integrate f_x = 1.5*Om_a - f*f - (2 + Hlog_a)*f
        from x=ln(0.01), f=1 to x=ln(1/1.32) by RK4
    Om_a = Om*exp(-3*x) / E2
    E2 = Om*exp(-3*x) + (1-Om)*exp(-3*(1+w)*x)
    Hlog_a = -1.5*(Om_a + (1+w)*(1-Om_a))
    EG = Om / f
    residual = (EG - 0.39)/0.06
```

The independent vacuum check evaluates the displayed $D(a)$ integral with composite Simpson quadrature in $x=\ln a$, differentiates $D$ analytically at the upper limit, and compares $d\ln D/d\ln a$ with RK4. No repository experiment or fit was modified or run.

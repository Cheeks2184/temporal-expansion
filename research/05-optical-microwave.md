# Optical and microwave clocks as a test of a second coupling

## Question and decision before computing

This retrospective study uses the two signed slopes published by Lange et al. Ask whether they identify a response beyond a change of alpha when the proton-to-electron mass ratio and caesium magnetic moment may also vary. Adopt constant fractional rates and the leading atomic sensitivities for the first calculation. Project out alpha before using the measured slopes. Report both the nuisance combination and its uncertainty for every admissible slope correlation. An external nuclear-moment fit cannot serve as independent validation if its inputs enter this projection.

As a separate sampling diagnostic use the tabulated campaign center dates. Compare the time kernels of inverse-variance slope estimates and construct the worst leakage from an alpha history with a specified bound on its second time derivative. This diagnostic uses the declared statistical-error weights for the microwave series; it cannot recover unreported covariance or within-campaign exposure histories. A nonzero leakage precludes a general history-independent interpretation of a constant-rate projection.

## Constant-rate test

Let $a=d\ln\alpha/dt$, $u=d\ln(m_p/m_e)/dt$, and $h=d\ln G_{\rm Cs}/dt$ in calibrated laboratory time. $G_{\rm Cs}$ is the dimensionless effective nuclear factor multiplying the leading atomic hyperfine expression. A point nucleus model may approximate it by a magnetic g-factor. A finite nucleus can contribute additional radius dependence. With the common Rydberg frequency divided out, the Cs frequency scales as $\alpha^2 F_{\rm rel}(\alpha)G_{\rm Cs}/\mu$ with $\mu=m_p/m_e$. Ignoring recoil and optical nuclear-size response in this leading model, the two log-ratio slopes are therefore
$$
s_o=k_o a,\qquad s_m=k_m a+u-h.
$$
Use $k_o=-6.95$ for E3/E2 from Lange. For E3/Cs use the calculated difference $k_m=-5.95-2.83=-8.78$. Treat both coefficients as fixed. The two response rows have rank two, with a blind direction $(a,u,h)=(0,1,1)$. A model varying only the electron mass in the low-energy matter action, $-m_{e0}\exp(-d_\mu X)\bar e e$ for dimensionless $X$, at fixed proton mass and fixed nuclear factor, produces $u=d_\mu\dot X$ in this approximation. It gives an independent response from a pure electromagnetic coupling. The data measure a product of coupling and field rate. The action would require radiative, equivalence-principle and local-field consistency checks for a cosmological interpretation. Optical field shifts themselves can respond to the nuclear radius. The two-row model must be extended if that channel is appreciable. [Lange et al., Eq. 2 and Table II](https://arxiv.org/abs/2010.06620v2) · [Godun et al., p. 4](https://doi.org/10.1103/PhysRevLett.113.210801) · [Dinh et al., Table II](https://arxiv.org/abs/0903.2090v3) · [Ytterbium nuclear response](https://doi.org/10.1103/PhysRevD.110.055022)

Form $z=s_m-rs_o$, with $r=k_m/k_o=1.26331$. At constant rates $z=u-h$. Table II gives $s_o=-6.8\pm7.5$ and $s_m=-31\pm34$ in units of $10^{-18}$ per year. Their projection is $-22.41$ in the same units. If the slope errors have correlation $\rho$, then $\sigma_z^2=\sigma_m^2+r^2\sigma_o^2-2r\rho\sigma_m\sigma_o$. The full admissible standard-error range is $[24.53,43.47]$. Using the largest standard error gives the interval $[-107.62,62.80]\times10^{-18}$ per year, with at least nominal 95% coverage over all correlations assuming jointly Gaussian errors, valid marginal standard errors, the stated linear model and fixed coefficients. The input numbers are rounded. No new measurement or improvement on the collaboration's sensitivity is claimed.

A fixed $+10^{-16}$ per year composite rate is outside that interval. Zero and $-10^{-16}$ per year are inside. The published $\mu$ drift additionally imports an external constraint on the nuclear response. Combining that inferred value with these two slopes would reuse the evidence. Uncertain theoretical coefficients require a separate treatment (for example, union over justified coefficient ranges). Unknown biases in the slopes are outside this correlation calculation.

## Sampling theorem for temporally varying alpha

For a single free-intercept linear slope fitted at point epochs $t_i$ with fixed positive weights $w_i$, let $c_i=w_i(t_i-\bar t_w)/\sum_jw_j(t_j-\bar t_w)^2$. Two distinct times suffice. For a differentiable history $x$, write $L[x]=\sum_i c_i x(t_i)$. Since $\sum_i c_i=0$, substituting the integral of $x'$ from the earliest epoch gives
$$
L[x]=\int x'(t)p(t)\,dt,\qquad p(t)=\sum_{t_i>t} c_i .
$$
The coefficients change sign only at the weighted mean. Hence every upper tail sum is nonnegative, and $\sum c_i t_i=1$ gives $\int p=1$. Each slope is a weighted average of the instantaneous rate. Its normalized derivative window has piecewise-linear CDF $F(t)=-\sum_{t_i\le t}c_i(t-t_i)$.

Set $x=\ln\alpha$. Outside the affine assumption, the observable is $z=L_m[\ln(\mu/G_{\rm Cs})]+k_m(L_m-L_o)[x]$ to first order. Suppose $x'$ is Lipschitz with constant $M$ across both datasets (years as the unit of time). Integration by parts, with vanishing CDF difference at both endpoints, gives the **sharp** bound
$$
\sup_{\mathrm{Lip}(x')\le M}|k_m(L_m-L_o)[x]|
=|k_m|M\int|F_m-F_o|\,dt .
$$
Equality follows by choosing the almost-everywhere derivative $x''=M\,\mathrm{sgn}(F_m-F_o)$ or its negative and integrating twice. This is the one-dimensional first Wasserstein distance between the derivative windows, with units of time. Matching means alone need not make the distance zero. For uniform windows on $[0,4]$ and $[1,3]$, the means are equal and the distance is 0.5. [Vallender, 1974](https://doi.org/10.1137/1118101)

**Replay on actual dates.** Use all 11 optical dates with combined errors and all 82 microwave rows with statistical-only errors, pooling the two fountains with a common intercept. The microwave table has 35 CSF1 and 47 CSF2 rows, including 25 shared center dates. A diagonal statistical-error slope on the microwave rows rounds to the published value. This agreement cannot establish its systematic model. Using the 68 distinct dates in the union, the two derivative windows have distance **1.82363 Julian years**. The absolute alpha leakage coefficient is **16.0115 years** times $M$. As an illustration, a curvature bound of $10^{-18}$ per year squared permits a false composite slope of up to $1.60\times10^{-17}$ per year for these fits. The adopted curvature bound is illustrative. No such bound has been measured here. The published-slope interval above and this point-epoch diagnostic have different uncertainty assumptions and must be reported separately.

## Decision

The projected rate is empirically consistent with zero under the secular assumptions. It identifies one material response beyond alpha, with a degeneracy between a mass ratio and caesium nuclear structure. No measured departure from ordinary relativity follows. For the next empirical pass, a third line with a known nuclear or molecular response can add rank. For time-dependent histories, obtain matched exposure and covariance information or specify a testable finite-dimensional history and propagate its window dependence. The existing two series cannot provide a model-independent mass drift by themselves.

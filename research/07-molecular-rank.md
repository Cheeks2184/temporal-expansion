# Can a molecular clock separate mass and nuclear drifts?

## Question and decision criteria

The C4 projection leaves a mass-to-nuclear-factor ambiguity. Test the rank obtained by adding a molecular vibrational frequency. This is a retrospective comparison of the older SF6/Cs experiment with the PTB slopes. Before interpreting any fit, specify nuclear-mass scaling, common fractional rates over the different epochs, and how the molecular systematic error enters. A rank gain with inadequate precision or uncalibrated nuclear physics is a useful limit.

## Which mass does the third row measure?

Write $a,u,h$ for the laboratory log rates of alpha, $m_p/m_e$, and the effective Cs nuclear factor as in [the two-ratio experiment](05-optical-microwave.md). Introduce $b=d\ln(M_{\rm eff}/m_p)/dt$, where $M_{\rm eff}$ summarizes the nuclear mass dependence of the vibrational mode in a leading harmonic approximation. In a polyatomic molecule this is a mode-dependent response. Nuclear masses need not all track the proton if binding energies or neutron/proton mass ratios vary.

At leading order in Rydberg units the vibrational frequency scales as $(M_{\rm eff}/m_e)^{-1/2}$ at fixed dimensionless electronic potential. The Cs frequency scales as $\alpha^{2.83}G_{\rm Cs}/\mu$. Thus the SF6/Cs log slope has row
$$
s_f=-2.83a+\tfrac12 u-h-\tfrac12 b .
$$
Shelkovnikov et al. use the Cs magnetic moment in **Bohr** magnetons. Its mass dependence supplies the extra $+u$ in this convention. Dropping it would reverse the sign of the electronic-mass response of SF6/Cs. The leading approximation omits rotational, anharmonic, relativistic and nuclear-size corrections. For the stated approximation, common effects in the physical Cs response cancel when subtracting $s_m$, the E3/Cs slope. An instrumental bias in either experiment survives. [Shelkovnikov et al., Fig. 3 and scaling equations](https://doi.org/10.1103/PhysRevLett.100.150801)

If $b=0$, the three-row matrix in $(a,u,h)$ has determinant $(-6.95)(-1/2)$ in row order E3/E2, E3/Cs, SF6/Cs. The added molecular observable removes the earlier blind direction. If $b$ is free, the three rows identify $a$, $u-h$ and $u+b$, leaving the direction $(0,1,1,-1)$ invisible. In particular the last combination measures the effective molecular mass relative to the electron. The algebraic mass estimator is
$$
u+b=-2\left[s_f-s_m-5.95\,s_o/(-6.95)\right].
$$
The coefficients refer to the same leading atomic and molecular conventions throughout. These cancellations are exact in the chosen linear response model for constant rates across all measurement epochs. The experiments were performed in different years, so a general varying history would require their actual observation kernels and transfer models.

## Test on the reported frequency-ratio slopes

Use the direct reported SF6/Cs ratio slope, $(1.9\pm0.12_{\rm stat}\pm2.7_{\rm sys})\times10^{-14}$ per year, and the two direct PTB slopes. The central leading-order estimate of $u+b$ is $-3.81\times10^{-14}$ per year. The molecular statistical contribution is $2.4\times10^{-15}$ per year. Its estimated uncontrolled systematic contribution alone has scale $5.4\times10^{-14}$ per year, large enough to account for the central departure from zero. The two PTB errors propagated with zero covariance would contribute $6.92\times10^{-17}$ per year. This last number is an illustration, not a measured covariance. No probability law is supplied for the molecular systematic, so these components do not establish a new confidence level. [SF6 source](https://arxiv.org/abs/0803.1829) · [PTB source](https://arxiv.org/abs/2010.06620v2)

The similar numerical value in the original molecular paper reflects reuse of its dominant SF6 data. Its discussion uses other atomic comparisons to interpret the molecular slope. We use only the direct SF6 ratio in this calculation. Under the stated constant-rate and mass-scaling hypotheses the system has enough algebraic information to fit three parameters, but the mass estimate is limited by the molecular systematic. For example, a $10^{-16}$ per year change of the effective mass relative to the electron gives a $5\times10^{-17}$ per year residual in the Cs-cancelled slope after alpha correction. The molecular systematic alone is 540 times that scale. Precision alone would still leave the unrestricted nuclear-mass degeneracy. A productive follow-up needs a transition with a calibrated nuclear response or a quantitative coupling model that fixes $b$.

All three rows are consumed by the three identifiable rates. A fourth independent observable or a parameter fixed by a prior physical prediction is necessary for an empirical goodness-of-fit test of this response law. The SF6 fit used 487 measurements over roughly 2004–2006 with time and fringe periodicity as explanatory variables. Temperature effects and equipment changes enter its systematic budget. Modeling those effects as independent Gaussian noise would add unsupported precision.

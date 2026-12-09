# Independent age replay at the refined fixed endpoints

**Assignment and revision.** Bounded execution result for the registered one-sided HD 140283 age comparison. Tested the fit archive at 24c4b5b. The archive SHA-256 is 7ae8ed8ad8eb5ea3c0c4bf51be48c2296ab97185c49b539f477a675f0082c7f7. Used the local patched CLASS 3.3.4 binary with SHA-256 40ac1cb0def17c654fb30c7e77ae0b350c5d6fa3635727569ad00e0d7514b61b, exactly matching the archive. Numerical threads were set to one and execution was bound to one CPU. The enclosing slice had 697 of 2769 process slots in use at dispatch, historical PID-limit count 30487153 and zero OOM events. Available memory was about 9.8 GB. No measurement data were downloaded.

## Inputs and method

Read the refined vacuum and induced endpoints from [the frozen fit archive](../../data/induced-primary-fits.json). Removed the final Planck calibration nuisance coordinate. The vacuum run used its six physical background coordinates. The restricted run used the six shared coordinates, its fitted \(y_0\), and \(\kappa=2\) exactly.

Generated each solver input with experiments.primary_joint.spectrum_inputs and the same PArthENoPE_880.2_standard.dat BBN helium predictor used in the training pipeline. The fitted values were \(h=0.683086807878808\), \(\omega_b=0.022506408620395307\), \(\omega_c=0.1178865505729428\) for vacuum, and \(h=0.6716280741178966\), \(\omega_b=0.022543360874613918\), \(\omega_c=0.11733022720020986\), \(y_0=0.8551193781814406\) for the restricted model. Both used \(T_{\rm cmb}=2.7255\) K, one \(0.06\) eV neutrino species with \(T_{\rm ncdm}=0.71611\), \(N_{\rm ur}=2.0327983725164924\), and \(N_{\rm eff}=3.046\). The predicted helium fractions were 0.2454734081 and 0.2454864247.

Ran CLASS with no perturbation spectra, lensing=no, background integration tolerance \(10^{-12}\), and 60000 background nodes in \(\ln a\). The solver reports its age in Gyr from its integrated proper-time background variable and the documented conversion 306.601394 Mpc/Gyr. As an independent integration check, I integrated \(H(z)^{-1}\) over \(\ln(1+z)\) from the emitted CLASS background table and added the radiation-era asymptotic tail \(1/(2H_{\max})\). The 60000-row table reached \(z=10^{14}\). This quadrature agrees with the solver age within \(2.7\times10^{-7}\) Gyr, well inside the registered 0.001 Gyr criterion.

| Endpoint | CLASS proper age | Independent background quadrature | Difference |
| --- | ---: | ---: | ---: |
| Vacuum | 13.766492 Gyr | 13.766492008 Gyr | \(-0.000000008\) Gyr |
| Restricted \(\kappa=2\) | 13.770309 Gyr | 13.770309267 Gyr | \(-0.000000267\) Gyr |

The restricted endpoint is older by 0.003817 Gyr.

## Registered stellar-age screen

Bond et al. report 14.46 Gyr for HD 140283, with a total uncertainty of about 0.8 Gyr after including stellar-parameter and composition uncertainty. Their parallax-only error is 0.31 Gyr. The paper notes that the quoted total is approximate because some stellar inputs are correlated, particularly temperature and abundances. Applying the pre-registered Gaussian profile as an illustration gives \(D=0.7515\) for vacuum and \(D=0.7432\) for \(\kappa=2\), or one-sided separations of 0.867 and 0.862 standard deviations. The change in \(D\) is \(-0.00825\), far below the registered six-unit preference threshold. Treat these as conditional Gaussian screens, not measured likelihood scores. [Bond et al. 2013](https://arxiv.org/abs/1302.3180)

## Relevance, prior art, and disposition

Both histories are compatible with this one broad stellar-age estimate. The age is a retrospective external check because the star and its age tension were already known, even though the star was not used to train these endpoints. It does not establish absolute empirical viability from nucleosynthesis through structure formation. It supplies no predictive advantage because the two proper ages differ by only 3.8 Myr against a roughly 800 Myr age uncertainty. GR with the same expansion history has the same proper age and receives the same stellar inputs, so this observation derives no explanatory saving.

Stellar ages remain sensitive to composition and modeling. Guillaume et al. report 13.08 ± 0.85 Gyr with a tailored abundance mixture and a higher age with a solar-scaled mixture. A 2025 TESS asteroseismic study reports 14.2 ± 0.4 Gyr and says its uncertainty omits some systematic effects. These are different analyses of the same star and are not combined with the Bond estimate here. The modern spread is evidence that the stellar error model matters. A future age comparison would need a fixed stellar likelihood that includes these shared composition, parallax, and evolution-model dependencies before applying a cosmological decision threshold. [Guillaume et al. 2024](https://doi.org/10.1051/0004-6361/202451782) · [Lundkvist et al. 2025](https://arxiv.org/abs/2510.11532)

**Judgments.** Empirical viability on this named star-age screen is consistent for both endpoints at the stated conditional precision. Predictive superiority is a tie at this measurement precision. Explanatory superiority is unsupported for this comparison. The result is supporting and corollary-level. It does not revise the frozen DESI forecast.

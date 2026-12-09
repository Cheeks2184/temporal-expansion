# 226. How different are the two trained distances at the 2026 time-delay lenses?

**LV3.** Use the [registered transfer](../predictions/restricted-time-delay-lenses.md) at bc98169 and every primary lens/source redshift pair in TDCOSMO-2026 Table III. This is a retrospective geometry calculation with previously fitted endpoints. Source discovery exposed published ΛCDM summary results before registration. No individual lens-distance residual, nuisance likelihood, published cosmological posterior or external supernova prior enters the calculation. [Primary sample and analysis](https://arxiv.org/html/2610.14781v2#S3.T3)

In flat FLRW write r_d and r_s for the radial comoving distances to the lens and quasar, in Mpc. The main-plane delay distance is r_d r_s/(r_s−r_d); the kinematic ratio D_s/D_ds is r_s/(r_s−r_d). Use the same common matter and late-time neutrino conventions and archived refined primary-fit coordinates as note 166. The [offline calculation](../experiments/restricted_lens_geometry.py) prints all four angular or time-delay distances and the ratio for both endpoints at each of the eleven systems. Doubling the quadrature from 4096 to 8192 panels changed the logarithm of any output by at most 3.64×10⁻⁹.

| Lens | 100 ln[D_Δt(κ)/D_Δt(Λ)] | 100 ln[(D_s/D_ds)(κ)/(D_s/D_ds)(Λ)] |
| --- | ---: | ---: |
| DES J0408−5354 | 0.1171 | 0.0644 |
| HE 0435−1223 | 0.3007 | 0.1369 |
| HE 1104−1805 | 0.0328 | 0.0386 |
| PG 1115+080 | 0.5256 | 0.1541 |
| RX J1131−1231 | 0.7740 | 0.3725 |
| SDSS J1206+4332 | 0.0546 | 0.0656 |
| SDSS J1433+6007 | 0.3094 | 0.0905 |
| J1537−3010 | 0.1625 | 0.1057 |
| B1608+656 | 0.1688 | 0.1338 |
| WFI 2033−4723 | 0.1182 | 0.0961 |
| WGD 2038−4008 | 0.8629 | 0.3008 |

Every main-plane delay prediction is higher at the restricted training point, by about 0.03–0.87%. One free multiplicative distance scale centers these eleven log differences at their midrange, 0.00447866. The smallest possible maximum absolute residual is then 0.00415047 in log distance. A common scale leaves the kinematic ratios untouched. These numbers specify required precision for resolving shapes. They supply no bound on a joint likelihood ratio without covariance and systematics.

**Release and physical domain.** The collaboration's v2 manuscript describes release of the likelihoods upon acceptance. The public collaboration organization identified the eight-lens 2025 package, general hierarchy code and individual products. An executable, versioned 11-lens 2026 hierarchy with the baseline nuisance distributions was not identified in this inventory. The primary analysis uses an external DES-Dovekie matter-density prior for its headline number; that sample overlaps the project training data. Table I lists the mass-sheet population, anisotropy and shape parameters and their scatter. Section III conditions time-delay distance on the lens mass-density slope. The native evaluation must propagate those dependencies, the joint external-convergence distributions and stellar-kinematic predictions. No likelihood package was fetched, so its license, size and numerical convergence are unresolved. [Primary release statement and priors](https://arxiv.org/abs/2610.14781v2) · [Collaboration repositories](https://github.com/TDCOSMO)

The entries are geometric reference distances to the principal deflector and source. Some systems explicitly trace perturbers at other redshifts. The collaboration reports sub-percent effective-distance changes under previously tested cosmological variations for HE 0435 and WFI 2033, and takes the external-convergence prior from a flat-ΛCDM simulation. That published scale can matter for the differences tabulated here. Applying the native release outside its training cosmology requires checking the relevant plane distance ratios and convergence prior or propagating their uncertainty; copying its earlier percentage as a κ-specific correction would be unjustified. [Collaboration discussion, section VI](https://arxiv.org/html/2610.14781v2#S6)

**Decision.** Computed main-plane predictions at fixed endpoints. The registered marginal score and absolute agreement remain open pending the native product and its validation. No observed predictive preference, empirical classification or explanatory saving follows.

The [independent referee](../reviews/2026-12-09-transfer/lens-geometry-transfer.md) verified all eleven redshift pairs and 22 signed contrasts with Simpson integration. DES J0408 also has a secondary source plane; its principal-quasar distance alone is insufficient to ray trace its full imaging data. At fixed dynamical model the ratio D_s/D_ds scales the **squared** stellar velocity dispersion, so the log contrast of the dispersion itself is half the tabulated ratio contrast. These qualifications apply to interpretation of the columns and to the still-open native likelihood.

**Release check, 2026-12-09.** The collaboration's v2 paper states that the likelihoods are to be released upon acceptance. A check of its public repository directory and the paper did not identify the executable 2026 eleven-lens hierarchy with its joint nuisance inputs. The registered score remains open. [Collaboration repositories](https://github.com/orgs/TDCOSMO/repositories?type=all) · [Sample and release statement](https://arxiv.org/html/2610.14781v2)

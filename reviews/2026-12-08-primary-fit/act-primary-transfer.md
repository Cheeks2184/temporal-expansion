# D40 independent review of the ACT DR6 primary transfer

I reviewed the frozen transfer protocol at revision `772910c86f74240f6969c8b9f6845dc0dc9eaf3d` on December 8, 2026 as GPT-6.2 Astra, high effort. D40 asks whether the six-unit PR3 joint lapse advantage transfers to withheld ACT primary spectra at fixed cosmology. The predeclared decision uses refined G = Q(vacuum) − Q(lapse) and thresholds ±6. [Frozen protocol](../../predictions/primary-act-transfer.md) · [Training fit](../../research/127-primary-fit.md)

**ACT leaves the registered six-unit distinction unresolved.** The refined contrast is -0.586142 and the nominal contrast is -0.542106. Their absolute difference is 0.044036, below the distance 5.413858 to the nearer decision boundary. All six profiles have interior optima. The CPL control at refined precision scores 2.317874 units lower than vacuum. The fixed-cosmology control has no registered discovery threshold.

| Precision | Cosmology | Q at unit gains | Profiled Q | A | P | (Q−133)/√266 |
|---|---|---:|---:|---:|---:|---:|
| nominal | vacuum | 166.662080 | 164.829529 | 0.99896474 | 1.00335125 | 1.9516 |
| nominal | lapse | 167.122625 | 165.371634 | 0.99913103 | 1.00332397 | 1.9848 |
| nominal | CPL | 164.641960 | 162.691622 | 0.99863120 | 1.00326838 | 1.8205 |
| refined | vacuum | 166.563162 | 164.752766 | 0.99900495 | 1.00334470 | 1.9469 |
| refined | lapse | 167.073544 | 165.338908 | 0.99917251 | 1.00331727 | 1.9828 |
| refined | CPL | 164.349983 | 162.434892 | 0.99867117 | 1.00326173 | 1.8048 |

The maximum absolute discrepancy with direct FITS contraction is 2.1e-12 at unit gains and 1.6e-12 at the native fitted gains. The largest difference between independently profiled minima is 1.7e-12. All are below the registered 0.01 tolerance. The table gives a descriptive absolute-fit diagnostic for 135 bands and two free instrument gains with estimated, foreground-marginalized covariance. No absolute pass/fail threshold was registered.

## Data provenance and controls

NASA LAMBDA's ACT DR6.02 catalog identifies the March 18, 2025 CMB-only archive as power spectrum data for ACT-lite. I downloaded its 286,990-byte archive and extracted the single 9,581,760-byte FITS file, `v1.0/dr6_data_cmbonly.fits`. The archive SHA-256 is `3f057c2569211ada03759530b74848b322edc3d68d66b6b8c2db0679547dbbd8` and the FITS SHA-256 is `c887dc9178d81f5e5e0ce76eca0cd3c9f089056630ab78a1cc4bb28ff8751c29`. The packaged simulation has a different hash, `9506da7b482c10b60571c5a3805fc392853d50f81244485754566d21b85219ad`. I installed the collaboration's tag v1.0.1, commit `880eacb40d66722eb1c32d7b5621e91662b4d808`, and explicitly pointed its package data path at the measured FITS. The native likelihood module SHA-256 is `6b4c88f9a53ab84715372b968d26a20f75fbd29c15849d34e87eefb0f0bdacfa`. Its package metadata reports 1.0.0. I found no explicit data-specific redistribution license in the archive, FITS metadata or catalog. The raw product was retained only in scratch. ACT supplied the observations and foreground marginalization. LAMBDA/HEASARC supplied the archive. [LAMBDA catalog](https://lambda.gsfc.nasa.gov/product/act/act_dr6.02/act_dr6.02_pspipe_sacc_get.html) · [Data archive](https://lambda.gsfc.nasa.gov/data/act/pspipe/sacc_files/dr6_data_cmbonly.tar.gz) · [ACT likelihood release](https://github.com/ACTCollaboration/DR6-ACT-lite/tree/880eacb40d66722eb1c32d7b5621e91662b4d808) · [LAMBDA acknowledgement](https://lambda.gsfc.nasa.gov/contact/)

The native 600–6500 band-center cuts keep all 45 TT, 45 TE and 45 EE bandpowers. Centers run from 600.5 to 6125.5. Each window table stores integer multipoles 2–8501 and its retained weights have nonzero support from 576 through 6325. I checked all three spectra in each supplied file for full coverage and finite values. The generator reads lensed CLASS CAMB-format μK² Dℓ, carries over the PR3 cosmologies excluding their Planck gain, and selects the same matched fluid and HMcode 2016 inputs as training. The binary's SHA-256 is `40ac1cb0def17c654fb30c7e77ae0b350c5d6fa3635727569ad00e0d7514b61b`. I verified the hash of the running job's binary and inspected the generator. The lead ran CLASS. The lead used a file-backed Wigner workspace at refined precision after the larger run hit the host memory limit. The native scorer checks that every selected window weight above the supplied limit is exactly zero and only then pads the in-memory theory for native indexing. The separate FITS contraction uses only supplied multipoles after a per-band zero-weight check. For each original nominal spectrum, replacing ℓ > 6500 with zeros reproduced the full native Q exactly at both (A,P) = (1,1) and (0.73,1.06). This isolates window coverage. A change of the solver output limit can still affect numerical lensing accuracy below that limit. The nominal–refined contrast comparison includes that difference. The NPZ inputs remain unmodified.

I scored only the foreground-marginalized ACT spectrum with all cross-band and cross-spectrum covariances. The ACT release's example LCDM configuration uses a separate Gaussian dipole calibration prior with width 0.003 on A, adds Planck low-ℓ EE and specifies 600–8500 center cuts. The frozen D40 question uses the class defaults and profiles A over [0.5, 1.5] and P over [0.9, 1.1] with flat weights. The release's Gaussian initialization references carry no penalty in this calculation. The two choices of upper band-center limit retain the same data here. The reported Q values exclude all training likelihood terms, the extra calibration prior, and lensing-reconstruction data. The ACT and Planck sky and calibration overlap preclude independent-sky significance or a sum of these scores with training. [Example sampler](https://github.com/ACTCollaboration/DR6-ACT-lite/blob/880eacb40d66722eb1c32d7b5621e91662b4d808/yamls/act-lcdm.yaml) · [Example likelihood configuration](https://github.com/ACTCollaboration/DR6-ACT-lite/blob/880eacb40d66722eb1c32d7b5621e91662b4d808/yamls/likelihoods/act_lite.yaml)

## Independent numerical check

I used the upstream `ACTDR6CMBonly.chi_square` with bounded two-dimensional Powell minimization. Separately I read the three data tables directly with Astropy, joined each band to its FITS window ID and column index, and contracted that column against the requested multipoles. I whitened the three resulting model columns and the observations with a Cholesky factor of the full 135 × 135 covariance. The legacy SACC file omits the modern ordering column. Its table order gives the same scores as the native SACC reader.

For the independent profile let the whitened model be b x(t), where b = 1/A², t = 1/P, and x(t) is the sum of the TT, TE and EE columns with factors 1, t and t². With whitened data y, define U = y·x and V = x·x. For fixed t the optimal b is U/V clipped to the permitted interval. I checked the physical t endpoints, the clipping transitions U = bV and every real stationary point on each branch. On the interior these satisfy U(2U′V − UV′) = 0. On each fixed-b branch they satisfy bV′ − 2U′ = 0. I evaluated the squared residual directly at candidate minima. Both profile methods used the same two flat boxes. Versions were Python 3.12.3, Cobaya 3.6.2, SACC 2.4, Astropy 8.0.3, NumPy 2.5.5 and SciPy 1.18.1, with a single BLAS thread.

## Prior art and relevance

Louis et al. derived these ACT-lite bandpowers and examined consistency with Planck. Calabrese et al. examined extended models including time-dependent dark energy. The DES-Dovekie reanalysis also used ACT-lite in combined cosmological fits. These studies supply the likelihood or closely related controls. I found no reported test of these three specific saved PR3+DESI+DES-Dovekie cosmologies on this gain-profiled ACT-only statistic. The limited novelty is the project-specific fixed-cosmology transfer calculation. The shared ΛCDM baseline can use exactly the same foreground, covariance and gain assumptions. This empirical comparison supplies no derivation of an independent law or elimination of a baseline input. [Louis et al.](https://doi.org/10.1088/1475-7516/2025/11/062) · [Calabrese et al.](https://doi.org/10.1088/1475-7516/2025/11/063) · [DES-Dovekie reanalysis](https://doi.org/10.1093/mnras/stag632)

## Input spectra

Nominal NPZ spectra contain lensed TT, TE and EE through ℓ = 9001 and refined spectra through ℓ = 6500. These are SHA-256 digests of the actual files scored.

| Spectrum | SHA-256 |
|---|---|
| nominal-vacuum | `d7ae5968e0a64dcb0edd1c5715fa00b9d403b464d382969329384bfae8863476` |
| nominal-lapse | `2b43408668567195349e9118bbc06cd7c42b48e36cdecdd4ab23521e8b27bd07` |
| nominal-cpl | `e968e7e704e1a2bf7069e5934418648f00b68fcfd79f46781e9f6d1530b9eaa4` |
| refined-vacuum | `2a0400876a36a2f1ecca2953b9302a89724b18c0949ada1e0cbcfbc67c2f1d2d` |
| refined-lapse | `ff55aa399cc5a23b50f25aafd0d4df09fef58f07988bac310e041b677debba6d` |
| refined-cpl | `0e465fac5394f585ba47158bdbcfcbf4bf1ec9b1a7bf28b6d11deec1791c4dfc` |

**Disposition.** Compute and record the specified test as a supporting D40 result. The absolute residuals in the table qualify empirical viability on this ACT domain. Predictive superiority by six units remains unresolved and explanatory superiority receives no support from this test. The larger PR3 joint result remains tied to its training and calibration assumptions. A different prediction or calibration analysis would require its own predeclared comparison.

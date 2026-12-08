# Does the lapse history change lensing of the microwave background?

**D42.** At equal primordial amplitude the predicted CMB convergence power is 0.44% to 0.92% lower than in the distance-fitted vacuum at the five registered multipoles. Equalizing the present cb rms reverses the sign and makes the lapse prediction 3.04% to 3.54% higher. Only the equal-present-amplitude case clears the registered 1% intrinsic-contrast threshold. Neither prediction uses an observed lensing bandpower. [Registration](../predictions/lensing-transfer.md) · [Independent CLASS, CAMB and line-of-sight checks](../reviews/2026-12-08-research-cells/lensing-transfer.md)

Use the physical metric to propagate CMB photons from last scattering, retaining the two Weyl contributions including early species stress. Under linear Born lensing in flat space the angular potential is the line-of-sight integral of −2(χ*−χ)/(χ*χ) times the Weyl potential. The convergence power multiplies the potential power by [L(L+1)]²/4. CLASS-format files already multiply raw potential power by L(L+1)/(2π); the remaining conversion to Cκκ is πL(L+1)/2. The growth, comoving distances and source distance all change with the fitted cosmology. In the linear calculation the common-primordial lapse power is multiplied by 1.0400 to equalize the two present linear cb rms values. [Boltzmann inputs](111-primordial-growth.md) · [Lensing transfer implementation](../experiments/lensing_transfer.py)

| Multipole L | Vacuum Cκκ | Lapse Cκκ, common primordial amplitude | Relative change, common primordial | Relative change, equal present rms |
|---:|---:|---:|---:|---:|
| 50 | 2.06978×10⁻⁷ | 2.06067×10⁻⁷ | −0.440% | +3.542% |
| 100 | 1.55478×10⁻⁷ | 1.54640×10⁻⁷ | −0.539% | +3.439% |
| 200 | 8.61327×10⁻⁸ | 8.55329×10⁻⁸ | −0.696% | +3.276% |
| 400 | 3.78093×10⁻⁸ | 3.75021×10⁻⁸ | −0.813% | +3.155% |
| 750 | 1.40970×10⁻⁸ | 1.39670×10⁻⁸ | −0.922% | +3.041% |

A failed vacuum control exposed a numerical error before acceptance. In this CLASS release requesting the lens potential alone leaves the temperature/polarization source flag unset. The default time grid then starts at redshift z_max_pk+1, far below recombination for these inputs. Increasing the resolution of the truncated grid still gives the wrong result. Requesting temperature sources as well includes the full photon path. Denser time, wavenumber and multipole sampling removes oscillatory artifacts around L=100–200. A further independent refinement and a CAMB vacuum control verify the restored projection. An independent tabulated-background PPF approximation reproduces the common-amplitude contrast to 0.001 percentage point. PPF does not implement the exact lapse stress. [Source and numerical comparison](../reviews/2026-12-08-research-cells/lensing-transfer.md)

The independent projection also finds that simply changing the lensing distances at fixed vacuum Weyl power changes the result by +0.08% to +0.16%. The evolving Weyl spectrum more than offsets that change for equal primordial amplitude. The highest multipole draws appreciable weight from shorter physical scales where nonlinear matter and baryons can affect the comparison. A projected linear spectrum is a theory prediction. Its observational reach requires verified windows, covariance and nonlinear sensitivity. [ACT source review](../reviews/2026-12-08-research-cells/lensing-sources.md)

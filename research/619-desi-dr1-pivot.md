# 619 · The smooth pivot is not the release amplitude

**LV3/O1.** [Blinded protocol f231c96](../predictions/desi-dr1-shapefit-theory.md). The [implementation](../experiments/desi_dr1_shapefit.py) reads no measurements. See the [source manifest](../data/desi-dr1-qso.md) for numerical libraries and replay. At z=1.4905017757527006 take f as the ratio of the cb velocity and density rms at 8 h⁻¹ Mpc. Use CLASS linear cb power for density and mass-weighted Newtonian divergences divided by aH, squared and weighted by primordial dimensionless power, for velocity. The derivative of density rms is a numerical check. Use the DESI Table 6 reference, AbacusSummit 000 neutrino density and the shared solver, with fixed fiducial helium .245. The rolling and vacuum models use the 618 training settings.

For this pilot only, divide the model drag length in h⁻¹ Mpc by the CLASS fiducial to obtain s. Use the peakaverage smoothed power at k=.03/s in h/Mpc, with CAMB reference peaks and actual CLASS drag scaling. The filter's Eisenstein–Hu smooth auxiliary approximation warns about massive neutrinos. The input spectrum itself includes them. Take the ratio of f√(P_smooth(k)/s³) to its fiducial counterpart. A second estimate multiplies by exp[m tanh(.6 ln(r_d,fid h_fid/8))/1.2] from DESI V Eq. 4.10, with m the relative logarithmic slope from the two points k(1±.01).

| History | Velocity rms | Density derivative | m | Smooth ratio | Corrected |
| --- | ---: | ---: | ---: | ---: | ---: |
| Fiducial | .375131 | .375131 | 0 | 1 | 1 |
| Rolling | .369209 | .369208 | −.014812 | .990100 | .979079 |
| Vacuum | .375442 | .375442 | −.011717 | .994379 | .985613 |

The fiducial r_d h=99.08460, σ₈,cb=.404325 and velocity meet the .005 fractional checks on both grids. The maximum fractional amplitude movement is .00000730 rounded up. But the [independent code trace](../reviews/2026-12-12-transfer/desi-dr1-df-definition.md) identifies full linear power in the public likelihood even though the slope uses smooth power. Preserve both calculations without testing either against the sky.

**Judgments.** Conditional computed draft pending review. Neither pilot definition establishes the transfer to the observed growth coordinate. The [new calculation](../predictions/desi-dr1-full-pivot.md) must reproduce the unsmoothed prescription. Both models incur the same calibration costs. No empirical, predictive or explanatory advantage follows.

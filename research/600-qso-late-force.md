# 600 · Can the measured quasar proxy be reached by a bounded late force?

**LV3/O1 and LV2/P2.** [Retrospective protocol 73843e6](../predictions/qso-late-force.md). Reuse the [581 covariance and distance residuals](581-eboss-qso-transfer.md) with the [538 velocity projection](538-wigglez-velocity-template.md). This is a sensitivity calculation for the same compression, without a second independent sample. [Manifest](../data/eboss-qso-transfer.md). The [dust argument](599-late-force-memory.md) motivates testing the actual multi-species Newtonian potential rather than identifying density and velocity by approximation.

## Projection

At z_f=1.48 form the 538 template G=−σ_cb θ_cb/(ℋδ_cb) with unmodified Newtonian density, velocity and the cb-comoving rms at 8 h⁻¹ Mpc. Hold the density template, distances and background fixed. Integrate

    I(W) = ∫_{1.48}^{2.5} W(z) a k² Ψ dz/H.

This is the additional aθ for a fractional potential change W and unchanged incoming velocities. For CDM, I(1) should reproduce the full endpoint difference a_f θ_c,f−a_i θ_c,i. Apply an identical additive change to the baryon velocity, holding its other acceleration sources fixed. This deliberately varies only the velocity channel. The [598 smooth profile](598-act-late-weyl.md) is imposed here on Ψ instead of the Weyl average. No equivalence in the presence of slip is assumed.

For each sampled k define J by replacing Ψ with |Ψ| and W by one in I. Then for |W|≤p the changed amplitude is at most G+p g with g=G J/|a_f θ_cb|. Any nonnegative diagonal velocity weighting with positive template norm gives a weighted mean. If L is the least growth passing both 581 covariance tests then a necessary peak is min_k (L−G)/g. Obtain L from the last Cholesky coordinate with the first two fixed. This numerical envelope concerns the sampled projection. It is not a certified continuum quadrature bound.

## Results

Run python -m experiments.qso_late_force /path/to/class /path/to/DR16 with the [538 build](../data/class-growth.json) and [driver](../experiments/qso_late_force.py). Use 16 then 32 redshift panels, one trapezoid from 1.48 to 1.5 and composite SciPy Simpson integration from 1.5 to 2.5. Use cubic interpolation of each transfer in log k on 101 then 401 points at .02–.2 h/Mpc. The transfer settings differ from training in the helium and neutrino convention as in 581. Relative CDM endpoint residuals stay below 2.79×10⁻⁶. All reported extrema and minimum peaks move by less than .000062.

| History | Required L | Unchanged G | Smooth ten percent | Maximum for ten percent | Necessary peak |
| --- | ---: | --- | --- | ---: | ---: |
| Rolling | .405181 | .370338–.370394 | .378214–.378275 | .384849 | .24065 or larger |
| Vacuum | .406255 | .376605–.376662 | .384624–.384686 | .391376 | .20111 or larger |

The peak column rounds the fine-grid estimate down. The coarse minima are .240596 and .201051. Neither calibration reaches the lower edge under the ten-percent envelope. At maximum forcing the [independent covariance check](../reviews/2026-12-12-transfer/qso-late-force.md) gives full scores 7.5122 and 6.5259, both passing 7.815. The conditional growth scores 6.9155 and 6.0031 both miss 3.842.

**Judgments.** Conditional computed supporting corollary. Even a lensing-resolvable imposed shift can be insufficient for the velocity template. A physical change could also alter tracer bias, distances, density, pressure and the normalization used by the survey. The result neither excludes a cosmology nor measures a modified force. Both reference histories use the same imposed perturbation, with no predictive or explanatory gain.

# 570 · A finite-depth velocity window for the fixed distance contrast

**LV3/O1.** [Retrospective protocol b2ae027](../predictions/clock-distance-window.md). [568](568-clock-distance-growing.md) takes the source distance to zero before varying frequency. Here we ask how much linear radial motion survives the actual sky geometry of a nearby distance comparison. This is a separate first-order response, without propagation of 568's second-order mean. See [Hui and Greene](https://arxiv.org/abs/astro-ph/0512159) on coherent velocities and [Carr et al.](https://arxiv.org/abs/2112.01471) on Pantheon+ redshift corrections.

## Frozen positions, redshifts and covariance

Use the [233 endpoints](233-restricted-pantheon-transfer.md), [154 provenance](154-pantheon-transfer.md) and [membership audit](../data/pantheon-membership.json). Retain 260 rows for 237 distinct identifiers at 234 distinct positions after the additional 0.023≤zHD≤0.15 cut. SHA-256 of ordered zero-based indices by line_digest is 98debdf7a60bef87513cc7f08f9187e6ebc9b914c18227c8b445ed5340e66c38. Use CID, RA, DEC and zHD from the Hoyt table, no magnitudes. Marginalize the original STAT+SYS covariance C to these indices before inversion. All retained copies of an event have identical directions and radial coordinates.

Let d=5 log₁₀(χ_rolling/χ_vacuum), since the common heliocentric prefactor cancels. Whiten d by C and remove the span of the whitened intercept and three components of n/(ℋχ) in the vacuum reference. Here n points from observer to source, ℋ=aH in inverse Mpc and χ is comoving distance in Mpc. Map the normalized residual back by the inverse transpose Cholesky factor to get a common row weight w, wᵀCw=1. The separation wᵀd uses fixed fits. Projecting this dipole is a design choice, not an exact marginalization of observer motion for both backgrounds.

## Unsubtracted source Doppler contribution

For each history set s_i(k)=(5/ln 10)(1−1/(ℋ_i χ_i)) θ_cb(k,z_i) √Δ²_prim(k)/k. Here θ is Newtonian-gauge mass-weighted cold plus baryon velocity divergence per primordial curvature, with comoving k in inverse Mpc. A common velocity phase drops from the covariance. For r=χ_i n_i−χ_j n_j, x=k|r|, a=n_i·n_j, b=(n_i·r̂)(n_j·r̂), the angular kernel is

    K_ij=a j₀(x)/3+(a/3−b)j₂(x).

Indeed the product of two projections of the unit wavevector, averaged over azimuth around r, is bμ²+(a−b)(1−μ²)/2. Integrating with exp(ixμ) gives K. At coincidence use a/3. The variance is the integral in ln k of Σ w_i s_i K_ij w_j s_j. Uniform angular averaging at each redshift instead gives the integral of [Σ w_i s_i j₁(kχ_i)]². Its smaller value is the monopole contribution to the actual variance. This replacement keeps the realized radial weights without refitting the contrast.

## Results

| Input | Actual sky rms | Angular monopole rms |
| --- | ---: | ---: |
| Vacuum | .423190 | .214764 |
| Rolling | .420683 | .213965 |

The separation .521500 falls below one covariance unit. Both actual-sky responses exceed .25 even though both monopoles pass. This does not estimate residual redshift errors. The release already applies velocity corrections and carries uncertainties. Neither adding this matrix to C nor using it to revise 233's score is warranted. The source-only design omits observer motion, metric and integrated contributions, velocity reconstruction, nonlinear motions and correlations with sample selection. The ensemble is statistically isotropic with fixed catalogue positions, without conditioning on living in the observed structures.

Run python -m experiments.clock_distance_window /path/to/class /path/to/D40 with the [542 build](542-acoustic-class-transfer.md) and downloaded HOYT and COVARIANCE filenames from the membership manifest. The [driver](../experiments/clock_distance_window.py) uses cubic splines in redshift and ln k, Simpson integration at 257 and 513 log-spaced samples in .05–.20 h/Mpc, 7 and 13 transfer epochs from 0 to .15 and the two 542 solver settings. Maximum rms change is below 6.4×10⁻⁸ against .002 and separation movement below 5×10⁻¹¹ against .0001. Check the angular kernel with 160 polar nodes on four pairs at the upper endpoint, duplicate coherence and positive semidefiniteness to numerical tolerance. The input mask and files are hash checked. This generates no new distributed catalogue.

**Judgments.** Conditional computed supporting corollary. The [independent harmonic sum](../reviews/2026-12-12-transfer/clock-distance-window.md) confirms the four rms values. See also [Davis et al.](https://arxiv.org/abs/1012.2912) for the derivative-Bessel covariance. The nearby window has limited leverage and a material source-only velocity sensitivity on both sides. No independent validation, exclusion, predictive improvement or explanation of the distance scale follows. The next informative step is to bound sensitivity after the actual velocity reconstruction or project out large-response directions before fitting a new sample.

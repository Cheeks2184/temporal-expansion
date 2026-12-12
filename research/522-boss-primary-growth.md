# 522 · Does microwave normalization recover BOSS growth leverage?

**LV3/O1.** [Registration c8dd659](../predictions/boss-primary-growth.md). The [earlier design](186-radiation-witness-growth.md) used a free amplitude and different distance witnesses. Now propagate the two refined [153](153-induced-primary.md) endpoints through linear CLASS with a common neutrino convention. Test the information in the BOSS DR12 consensus growth covariance alone. No observed vector, survey window or training posterior enters.

## Construction

Use [Alam et al., Tables 7–8](https://doi.org/10.1093/mnras/stx721), the [pinned archive and total covariance](../data/boss-dr12-growth-design.json), the [fit archive](../data/induced-primary-fits.json) and the [CLASS build manifest](../data/class-growth.json). The SDSS release and acknowledgment links are in the covariance manifest. Use the three growth entries in redshift order, with total statistical and systematic covariance G. If D denotes the distance block and B the growth-to-distance block, the hypothetical knowledge of the distance **noise** gives residual covariance G−BD⁻¹Bᵀ. This comparison keeps the mean growth difference unchanged. Conditioning on observed distances with model-dependent means would also shift the mean. No claim about that experiment follows.

[Driver](../experiments/boss_primary_growth.py). Set OMP_NUM_THREADS and OPENBLAS_NUM_THREADS to 1 and run python -m experiments.boss_primary_growth /path/to/class /path/to/archive.tar.gz. Use the binary identified by primary_matching in the build manifest with both patches, no matching perturbation injected. The binary differs from the training build. Only the fitted coordinates are transferred. The design uses the [vacuum transfer defaults](../experiments/primary_transfer.py) for neutrinos, helium and recombination in both runs. Set the fitted h, physical baryon and cold densities, primordial amplitude, tilt and optical depth, plus y and κ=2 on the rolling branch. The code verifies both input archive digests and extracts only the covariance member.

Compute σ²(R)=∫ k³P(k)[3j₁(kR)/(kR)]² d ln k/(2π²). Centered differences in ln a approximate its square root's derivative. This equals fσ for scale-independent growth. With scale-dependent growth it is a window-weighted proxy. Use R=8 h⁻¹ Mpc for the first two rows and R=8/0.68 Mpc for the third. The common radius is a sensitivity check only. The covariance is unchanged throughout. Each row uses the same redshifts 0.38, 0.51, 0.61.

| Linear power and radius | Rolling derivatives | Vacuum derivatives | Fixed marginal / conditional separation | Largest profiled separation |
| --- | --- | --- | ---: | ---: |
| Cold plus baryons, own | 0.45773, 0.45753, 0.45369 | 0.46821, 0.46790, 0.46370 | 0.35165 / 0.39068 | 0.00992 |
| Total, own | 0.45580, 0.45559, 0.45176 | 0.46624, 0.46592, 0.46173 | 0.35032 / 0.38921 | 0.00987 |
| Cold plus baryons, common | 0.46164, 0.46144, 0.45757 | 0.46675, 0.46645, 0.46226 | 0.16769 / 0.18620 | 0.00989 |

Profile by projecting the whitened truth onto the competitor ray with nonnegative amplitude. In table order, the marginal directional pairs (rolling truth first) are (0.00833,0.00852), (0.00829,0.00848), (0.00841,0.00849). The conditional pairs are (0.00970,0.00992), (0.00966,0.00987), (0.00979,0.00989). The joint step, k range and sampling refinement moved derivatives by at most 4.37×10⁻⁶ fraction and norms by at most 1.98×10⁻⁵. No control failed.

**Judgments.** Conditional computed supporting corollary. [Independent replay](../reviews/2026-12-11-transfer/boss-primary-growth.md) reproduced the decisions and checked quadrature in physical Mpc. All comparisons have weak resolution under the protocol. Changing smoothing convention matters more here than the total versus cold matter choice. Deprioritize this standalone preference test. The calculation neither checks absolute fit nor transfers the survey estimator. Fiducial geometry, broadband shape, bias and redshift-space modeling, nonlinearity, massive species, window response, overlap with training and initial-state uncertainties still matter. No prediction was scored or law derived from the normalization.

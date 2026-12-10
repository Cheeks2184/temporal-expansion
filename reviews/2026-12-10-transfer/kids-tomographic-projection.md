# Independent review: KiDS tomographic projection

**Reviewed revision:** `38a9364f6a4bb1f2f97760ee14dee59a9037cd6e` (benchmark note 412; frozen protocol `5b9088a`).
**Disposition:** Accept as a computed implementation-equivalence result, with a calibration-version qualification.
**Relevance:** Supporting for LV3/O1 engineering; it is a useful gate before a survey prediction, not evidence of survey adequacy.
**Novelty:** Corollary. It extends the earlier one-pair harmonic check to all fifteen tomographic pairs and the registered shift/alignment toggles.

## Independent reproduction

From the repository root, I ran the registered driver using the supplied pinned files:

```sh
PYTHONPATH=/tmp/te-tomography-cEMM9XAL/python OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 \
  /home/joshua/.cache/uv/archive-v0/cvMpfk87MyQ9ZNXJ/bin/python3 -m experiments.kids_tomography \
  /tmp/te-tomography-cEMM9XAL/release.tgz /tmp/te-tomography-cEMM9XAL/calibration /tmp/te-tomography-cEMM9XAL/k1k.py
```

**PASS**, exit 0, serial numerical thread. Runtime versions were Python 3.12.3, CAMB 2.0.5, Astropy 8.0.3, SciPy 1.18.1, and NumPy 2.5.5. The run emitted one upstream `SyntaxWarning` for an invalid `\i` escape at likelihood source line 405; it completed normally. The verified input SHA-256 values were archive `97729199aeb23238767921f58f36341317aa5251beab99e2575eb35fe78c7bb3`, FITS `a10bfb74664ff484aec4287e2e915d32cf2380a746e55e6bcf869361c80179c9`, likelihood `d6f25753c4cc05b33f3503746b41ec6d0deb9921136992b50f80c4f472969141`, calibration `7a0a36040e065f43131f4a208fbda8f8290868eb9867bd2704a86b00f1cad5f1`; the supplied configuration hash is `f5eac46ef6c78de0cd48ace310278249202008a4867f02c729af1188d1d87f62`.

The three maximum normalized cross-route discrepancies reproduced as `2.43114303e-13`, `2.43114303e-13`, and `3.34374336e-10`; each is below `1e-8`. Each configuration scored 720/750 entries. The only omissions were all fifteen pairs at ℓ=8286.42772855 and 10000. I independently checked the cutoff geometry from the `NZ_SOURCE` redshift endpoint: χmax=8212.347 Mpc, giving minimum k=(ℓ+0.5)/χmax of 1.00908 and 1.21774 Mpc⁻¹ at those two ℓ values, so the registered k≤1 Mpc⁻¹ power is identically zero there. There were no additional pair-specific omissions.

The independent prior calculation used the supplied calibration file with NumPy Cholesky; the independent cutoff check used the endpoint from the FITS `NZ_SOURCE` extension and CAMB's background distance. Both were run with the same interpreter, `PYTHONPATH`, and one-thread environment shown above. The prior check returned `L @ center=(0,0.00199729,0.01299764,0.01100034,-0.00599612)`, `max|LLᵀ−C|=1.36e-20`, and standard deviations `(0.01058348,0.01130487,0.01175074,0.00868965,0.00974474)`. The cutoff check returned `zmax=5.925`, `χmax=8212.347347634399 Mpc`, and `kmin=0.83618,1.00908,1.21774 Mpc⁻¹` at ℓ=`6866.48845,8286.42772855,10000` respectively.

The large alignment-toggle ratio is reproducible and should remain described as a near-zero-normalizer artifact: at pair (1,1), ℓ=6866.48845, the signed change is `+3.75849356e-43` while the unshifted GG normalizer is `1.32047416e-48`, giving `284632.118`. It is not a survey signal-to-noise ratio. The registration discloses this correctly. The prior-shift response also remains nonzero; its largest change is at pair (3,3), with the signed value and normalizer printed by the replay.

## Source, prior, units, and mapping checks

The replay reads the release FITS `NZ_SOURCE` extension only; it does not inspect the `VALUE` column, chains, or MAP products. It hashes the full pinned archive and FITS bytes for integrity. In the pinned K1K source, the shift path applies the lower Cholesky factor to the five sampled coordinates (`k1k.py`, lines 454–485), then evaluates each spline at `z_p + D_z_corr` and renormalizes. A positive argument shift moves an interior feature to lower z. This has the right sign for the published calibration convention Δz=z_est−z_true: a positive estimated-minus-true offset is corrected toward lower redshift. The native method forms `GG + GI + II` (lines 539–572); its IA factor is negative for positive A_IA, so GI has the expected negative sign and II is positive.

The supplied unit-width Gaussian coordinates have centers `(0, 0.181, 1.110, 1.395, −1.265)`. I independently formed the covariance Cholesky factor: `L @ center = (0, +0.00199729, +0.01299764, +0.01100034, −0.00599612)` and `max|LLᵀ−C|=1.36e-20`. Those physical means reproduce the Asgari et al. values `(0, .002, .013, .011, −.006)` to their published precision. The normalized covariance correlations agree with the MICE-SOM correlation values in Hildebrandt et al. The matrix standard deviations are `(0.01058, 0.01130, 0.01175, 0.00869, 0.00974)`: these match the KiDS shear-catalogue summary by Giblin et al. to its printed precision, while differing from Asgari et al. Table 1 in bins 1 (`0.0096`) and 4 (`0.0084`). This does not invalidate the fixed-input code comparison, which uses the pinned K1K matrix, but the exact prior vintage should be reconciled before a full survey score.

The projection’s dimensions also check: `p(χ)` is Mpc⁻¹, the lensing and IA kernels are Mpc⁻², `P(k,z)` is Mpc³, and integration over dχ returns a dimensionless shear angular spectrum. The native prefactors `9/16 Ωm²(h/2997.9)^4` and `3/4 Ωm(h/2997.9)^2`, including the factor of two in `g_i`, expand to the registered lens-product kernel. Pair ordering is correct: the native triangular index (`k1k.py`, lines 641–649) matches the benchmark’s `(i≤j)` combinations and `bin_{j+1}_{i+1}` keys (benchmark lines 22 and 143–144).

Both routes share the same fixed flat ΛCDM background and CAMB linear total-matter spectrum, redshift and ℓ grids, Limber `k=(ℓ+1/2)/χ`, hard k cutoff, shifted source histograms, alignment law, and trapezoidal radial quadrature. Their distinct efficiency integrations and separate-versus-expanded GG/GI/II algebra are suitable independent implementations for this test.

## Strongest objection and scope

This establishes numerical equivalence on a deliberately restricted input, not physical-scale eligibility or agreement with KiDS observations. The power is linear and set to zero above an artificial 1 Mpc⁻¹ boundary; there is no radial-grid convergence, transfer-solver cross-check, nonlinear or baryonic uncertainty, multiplicative shear calibration, COSEBI filtering, selected covariance, or measured residual. Those limits are explicit in note 412 and the frozen protocol. The same projection with the same inputs gives ΛCDM’s spectrum, so there is no comparative or explanatory advantage. No empirical, predictive, or explanatory ledger verdict changes; the useful change is that the source/bin/IA projection implementation gate is independently reproduced.

**Primary prior art checked:** [Asgari et al., KiDS-1000 cosmic shear](https://arxiv.org/abs/2007.15633), especially Table 1 and §3.1; [Hildebrandt et al., KiDS-1000 redshift distributions and calibration](https://arxiv.org/abs/2007.15635), including the SOM-MICE covariance and factor-two uncertainty enlargement; [Giblin et al., KiDS-1000 shear catalogues](https://arxiv.org/abs/2007.01845), whose tabulated calibration widths agree with the supplied matrix; and the [pinned K1K likelihood](https://github.com/brinckmann/montepython_public/blob/7eae7dc49a50d8b3b27e7e4ced6f06fd25671aff/montepython/likelihoods/K1K_COSEBIs/__init__.py).

**Workspace and cgroup check:** The registered replay ran at `38a9364f6a4bb1f2f97760ee14dee59a9037cd6e`. The shared checkout later advanced to `eaff07df6ceb7b53a60bceede346e14d0b812182`; `git diff --quiet 38a9364f6a4bb1f2f97760ee14dee59a9037cd6e..HEAD -- experiments/kids_tomography.py research/412-kids-tomographic-projection.md predictions/restricted-kids-response.md` returned 0, so the tested source, result, and protocol were unchanged. Only this review was added by this assignment; other visible worktree modifications were left untouched.
The same enclosing `/sys/fs/cgroup/user.slice/user-1000.slice/user@1000.service/app.slice/app-t3code.slice` was monitored. Start: `pids.events max 30487153`, `pids.current 374`, `pids.max 2769`. Post-run samples were `pids.current` 393, 398, 403, and 397, with `pids.events max 30487153` and `pids.max 2769` throughout. The event counter did not increase; no fresh PID denial occurred.

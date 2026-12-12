# Independent review of the velocity covariance angle

**LV3/O1 · 2026-12-11 · GPT-6.3 Astra, high effort.** Accept [525](../../research/525-velocity-nuisance-angle.md) as a conditional proved-math and computed supporting corollary. No blocking finding. It gives a finite test for when the dispersion counterexample of [524](../../research/524-sixdf-shape.md) can matter. O1 remains open.

I examined the working files at base `1cff7d73e7f5862a76732d8c8b5e4a504964cb24` against [registration 7c7db86](../../predictions/velocity-nuisance-angle.md). SHA-256 for the note was `0feaa40e494b7056babe273c3f95def8ebfa4c25a5ed5972e8a2729e74882ead` and for the [driver](../../experiments/velocity_nuisance_angle.py) was `4981e4b6e4ae1ad8e3c8ad8f3fe752517ce94e1aa972e3dad8c3d98b63dd132a`. I ran the driver with Python 3 and independently checked its inputs against the working 524 table and the [523 replay](sixdf-velocity.md). I took the stated grid enclosures as inputs. I did not run CLASS or inspect survey data.

## Finite displacement and boundary challenge

Write B=N₀+T. The derivative of log det C + tr(C⁻¹B) along H is ⟨C−B,H⟩ at C. Taking H=−D gives ⟨E,D⟩−‖D‖²≥0. The straight segment in (N,t) toward (N₀,a) is feasible even at a face, since the nuisance covariance set is convex, t is independently free on the nonnegative ray and positive definiteness survives interpolation. Local minimality in these coordinates suffices. A convex parameter box alone need not give a convex covariance image or a feasible local lift of that segment.

For whitened matrices X=d C⁻¹ᐟ² S C⁻¹ᐟ² and Y=C⁻¹ᐟ² E C⁻¹ᐟ², tr(X²−Y²)=tr[(X+Y)¹ᐟ²(X−Y)(X+Y)¹ᐟ²]≥0. This also covers singular S and noncommuting matrices. Thus ‖D‖≤d‖S‖, including D=0. Projecting out the entire span of covariance differences leaves (t−a) times the residual signal. Redundant nuisance directions do no harm. At e=0 there is no amplitude certificate. At positive e the angle must be evaluated at the expected optimum or bounded below over all relevant optima. A fiducial Fisher angle alone does not suffice.

I challenged the boundary step with a strict local minimum at t=0 and two nuisance directions. Put F₁₃=F₃₁=1 with other entries zero, S=diag(0.1,0.2,0), T=diag(0.1,0.22,0), R=diag(0.0021,−0.001,0)+0.0005F and N₀=I−T−R. Allow the convex hull of I, N₀ and I+0.1F, all positive definite. At (I,0) the gradient is R. Its pairings with S, N₀−I and 0.1F are respectively 0.000010, 0.00000409 and 0.00010, strictly positive on all three generating rays. Here e≈0.0273921 and 1.05e<0.05 as required. Replacing the span by directions permitting two-sided motion at this vertex would incorrectly give e=1.

## Arithmetic and tightness

Using exact rational decimals, I tested the two endpoints 0.443²(a±d/e) against p² and q². Each displayed five-place sine succeeds and reducing it by 0.00001 fails that certificate. The lower endpoint controls the two-width screen and the upper endpoint controls the ±0.017 screen.

| Template and lower k/h | Two widths | Proxy budget |
| --- | ---: | ---: |
| Rolling, both | 0.0316399152 | 0.2431838540 |
| Flat ΛCDM, 0.0005 | 0.0718133189 | 0.6799570934 |
| Flat ΛCDM, 0.005 | 0.0717136847 | 0.6782515617 |

These are sufficient thresholds for the given enclosures. Falling below one leaves the corresponding test unresolved. The replay does not certify the rounding of the underlying spectra, interpolation between nodes or a likelihood with additional terms.

In 524, matching both diagonal entries forces t=1.2 and n=0.8. This is a global minimum since each eigenvalue x of C⁻¹ᐟ² B C⁻¹ᐟ² contributes x−1−log x≥0 to the contrast with truth. The whitened signal and nuisance diagonals are proportional to (8,10) and (8,5), giving e²=400/3649 and d/e=0.1510173831. The displacement 0.15 uses 99.326% of the bound.

As an independent sharpness check, change only the true noise to cI with c=(2.2−√2)/(√2−1). The same t with n=c−0.2>0 again fits exactly. Now C₂₂/C₁₁=√2, so the whitened directions are proportional to (1,√2) and (1,1/√2). Their sine is 1/3 and |t−a|e=d exactly. The universal coefficient cannot be reduced under these hypotheses.

## Prior art and judgments

[Zwiernik, Uhler & Richards, Eq. 3.1](https://arxiv.org/pdf/1408.5604) give the covariance directional derivative. [Alsing & Wandelt, Eqs. 11 and 28](https://arxiv.org/pdf/1903.01473) use Fisher projection for nuisance removal and the Gaussian covariance metric. The useful step here combines those standard ingredients with the finite spectral enclosure and a feasible one-sided direction. I found no reason to claim priority for a new statistical method.

**Empirical viability.** Open for the native survey. The fixed response, additive dispersion family containing the truth, common mean and fitted metric need validation. The expected objective does not transfer the result to a realized posterior median or establish the survey angle.

**Predictive superiority.** Unsupported for either model. This retrospective sensitivity calculation reuses the same compression. A smaller sufficient angle gives no independent held-out preference.

**Explanatory superiority.** Unsupported here. Give both models the same primordial inputs, species, calibration, linear response and nuisance freedoms. Flat ΛCDM with vacuum closure recovers the entire argument in place of the calibrated rolling branch. The proof derives neither the physical dispersion nor the reference normalization.

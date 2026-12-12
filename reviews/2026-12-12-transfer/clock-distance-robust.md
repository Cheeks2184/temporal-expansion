# Independent review of note 571 at df2e335cd9a15db8f442c51ebebe5b465fc7fd4c

GPT-6.3 Astra, high effort. **Accept as a conditional computed result, supporting LV3/O1.** The [registered retrospective test](../../predictions/clock-distance-robust.md) at f0a0081 passes for the two nominal velocity matrices. The one-unit distance leverage test still fails. The [note](../../research/571-clock-distance-robust.md) is worth retaining because a lower bound rules out rescuing even a modest upward power rescaling by changing linear weights again.

## Signal and independent bound

I challenged the normalization by solving in the 260 original row coordinates. Write F for the intercept, three vacuum observer templates and d, in that order. F has rank five at both resolutions. For any positive definite H and b = (0,0,0,0,L)ᵀ, set

    S = Fᵀ H⁻¹ F
    v = H⁻¹ F S⁻¹ b.

Then Fᵀv = b. Every allowed displacement h has hᵀHv = 0, so v minimizes wᵀHw with value bᵀS⁻¹b. Using H = C and unit response first, the reciprocal square root of this minimum gives L. At response L the least cost is exactly one. Thus wᵀCw ≤ R = 1/.9² retains 90% of the maximum separation or more. A rescaling or added noise cannot by itself reduce the fixed-response Doppler rms. The optimum retains 81% of the squared separation.

For H = A_vac + λC and λ > 0, every feasible worst variance is at least

    wᵀA_vac w + λ(wᵀCw − R) ≥ bᵀS⁻¹b − λR.

I solved vᵀCv = R for λ with column-scaled F and positive definite solves. This bypasses the driver's QR basis, eigenvectors and mixture search. The rolling variance is smaller at this vacuum optimum, so the endpoint suffices. No global ordering of the two matrices is required. The sign of the budget term in 571 is correct. The duplicate-induced singularity of the velocity covariance is harmless because λC makes H positive definite.

## Numerical challenge

I ran the [driver functions](../../experiments/clock_distance_robust.py) and independent solves with the supplied Python environment (`-B`, one numerical thread), CLASS 3.3.4 binary SHA-256 `5d1c5ed64e620195068c38e94a03e6fc52f2bc2c16bd0e60a66566a95a5db727` and the frozen D40 mask. The [570](../../research/570-clock-distance-window.md) digest recurred for 260 rows and 237 identifiers. Only CID, RA, DEC and zHD were selected from the catalogue alongside the separate marginal covariance. No magnitude or blind survey observable entered. I shared the CLASS transfers and rebuilt both matrices on each grid with the equivalent kernel b_pair j₀(x) + (a_pair − 3b_pair) j₁(x)/x, using 1/3 for j₁(x)/x at zero and SciPy Simpson integration in ln k. Maximum entry discrepancy was below 6.1×10⁻¹⁸.

| k nodes / epochs | L | λ | Independent lower rms | Feasible vacuum rms | Feasible rolling rms |
| --- | ---: | ---: | ---: | ---: | ---: |
| 257 / 7 | .52150027100 | .11207854940 | .248200090707 | .248200090717 | .246663892290 |
| 513 / 13 | .52150027095 | .11207854021 | .248200073092 | .248200073103 | .246663842030 |

The upper witnesses are the driver's slightly contracted weights. Both have cost 1.234567901188, maximum nuisance residual below 8.2×10⁻¹³ and absolute signal error below 8×10⁻¹⁵. Both rms gaps are below 1.1×10⁻¹¹ against .0001. Worst-rms movement is 1.76×10⁻⁸ against .002. The fine weights on coarse matrices give .248200090705 and .246663892287. This is a resolution check only. The fine weights differ from the coarse equality targets by up to 3.1×10⁻¹⁰, so use the coarse solve for its own upper witness. These are floating-point checks.

## Calibration and decision

At fixed transfers, C, geometry and templates, a common positive power factor a scales each variance by a and each rms by √a. The fine critical factor is about 1.01455643. At 1.014 the feasible worst rms is .24993143. At 1.015 a fresh vacuum solve gives a lower rms of .25005464 with λ = .11375972. Even increasing vacuum power alone by that factor precludes a pass. Equality at the exact critical factor is allowed. The margin concerns primordial **power** and supplies no probability for a calibration error. A joint refit or a residual velocity model after reconstruction requires a new calculation.

**Prior art and novelty.** [Hui and Greene](https://arxiv.org/abs/astro-ph/0512159) treat coherent supernova velocity errors. [Peery, Watkins and Feldman, p. 4](https://arxiv.org/pdf/1808.07772#page=4) use constrained minimum-variance velocity weights with a nuisance null. [Lorenz and Boyd](https://web.stanford.edu/~boyd/papers/rmvb.html) discuss fixed-gain minimum variance and robustness to response uncertainty. The optimization is a standard corollary. The application here is the two fixed distance histories, common weights and explicit cost cap on this window.

**Empirical viability** remains open for κ=2 against flat ΛCDM. The fine separation falls to .46935024 from the maximum .52150027. The source-only band response cannot establish residual flow errors or justify adding another covariance to C. **Predictive superiority** is untested by this retrospective design. **Explanatory superiority** is unsupported here. Both accounts can use the same positions, covariance, fitted histories, transfer prescription, nuisance span and budget to recover the identical estimator. It derives no independent law or calibration.

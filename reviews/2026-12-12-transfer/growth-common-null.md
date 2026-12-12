# LV3/O1 · Independent review of the common growth null in 668

GPT-6.3 Astra, high effort, 12 December 2026. I examined [668](../../research/668-growth-common-null.md) and its [driver](../../experiments/growth_common_null.py) at `acbf9d6be9db09a6c21b48b57b8fbc25322e8cdb`. Parent `01d3169` records the [retrospective protocol](../../predictions/growth-common-null.md). The decision is whether the published marginal blocks alone force a rejection of one common amplitude in either trained history under the specified pair screen.

**Accept as a conditional mathematical and computed supporting corollary.** The screen does not reject with arbitrary cross-block covariance. The ELG–DR16 QSO difference rejects at zero residual correlation in all four cases. I found no numerical or algebraic correction needed. It is worth retaining the thresholds because they specify which covariance measurement could change O1.

## Independent numerical check

I verified all eight release hashes against the [galaxy](../../data/desi-dr1-galaxy.sha256), [quasar](../../data/desi-dr1-qso.md) and [consensus](../../data/eboss-qso-transfer.md) records and replayed the driver with one numerical thread. I used only the named files, the three [643 grids](../../data/desi-dr1-amplitude.json) and the rounded fine density-derivative triples in [649](../../research/649-clock-growth-conventions.md). No new sky vectors or solver runs. The replay checks the release order, effective redshifts and identity windows. The DR1 quasar goes last among DR1 bins, before the DR16 quasar at 1.48.

Separately I inverted each retained covariance in release order, dropping the slope row and column **before** inversion when marginalizing. With precision W, growth index g, data y and unity prediction μ, set a = W[g,:]/(W[g,g] μ[g]). Then b̂ = 1 + a(y−μ) and s² = aΣaᵀ = 1/(W[g,g] μ[g]²). This confirms the sign, units and Schur complement of the last Cholesky coordinate. The mean is b when the only mean shift is (b−1)μ[g] in growth. An error in geometry or retained slope generally biases this estimate. In particular the DR1 pivot amplitude and DR16 template fσ₈ require a common multiplicative response assumption.

I minimized t by linear programming with the fourteen inequalities ±(b̂ᵢ−b) ≤ tsᵢ. I solved for each critical correlation independently by root finding on the standard normal pair statistic. All 24 DR16 entries round as printed on the central fine grid. The two-sided cutoff is 3.038074304924. All twelve runs bind on ELG below and DR16 QSO above. The last column uses independent blocks.

| History | DR1 slope | Minimizing b | t | Grid range of t (max−min) | ELG critical ρ | ELG pair at ρ=0 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Rolling | Retained | 1.063867 | 2.331400 | 0.00005038 | −0.170218 | 3.282162 |
| Rolling | Marginalized | 1.060585 | 2.371423 | 0.00000141 | −0.212104 | 3.340016 |
| Flat ΛCDM | Retained | 1.055127 | 2.255608 | 0.00004793 | −0.095181 | 3.177167 |
| Flat ΛCDM | Marginalized | 1.052242 | 2.291385 | 0.00000144 | −0.131466 | 3.228933 |

## Covariance challenge

For fixed b and standardized deviations d, Cauchy–Schwarz gives dᵢ² ≤ Cᵢᵢ dᵀC⁻¹d. The interval intersection argument therefore gives the lower bound t. For r>t the proposed diagonal remainder is strictly positive. Congruencing C ≥ zzᵀ by C⁻¹ᐟ² gives zᵀC⁻¹z ≤ 1. Thus the minimizing b yields distance at most r and profiling can only lower it. At a nonzero binding gap, equality would require perfectly anticorrelated binding errors, so the positive definite **infimum** matters. One cannot simultaneously assign −1 to all pairs. The union bound only needs individual upper bounds on tail probabilities, with no independence assumption. Its stated family covers 21 contrasts per fixed analysis, excluding selection across analyses and prior exploration.

I also checked that the ambiguity survives requiring **one common covariance of the released coordinates** for all four analyses. Let S be the block diagonal 27×27 release covariance, H the seven rows a embedded in their own blocks with slope retained, D the diagonal matrix of s and B = SHᵀD⁻¹. Replace S by

    V = S + B(R−I)Bᵀ.

This preserves each marginal block and gives HVHᵀ = DRD. The columns of S⁻¹ᐟ²B are orthonormal, so the whitened V acts as R on their span and identity elsewhere. This also checks the note's lift. In each separate analysis the proposed near-extremal R at r=t+10⁻⁶ gave a positive definite lift with distance between t and r at the minimizing b.

For a single countercheck take R equal to identity except for the symmetric ELG–DR16 pair at −0.25. The standardized rows are independent of the positive predicted growth. Using this same V throughout, deleting the slope rows and columns where needed, gives residual correlations −0.25 retained and −0.247540 marginalized. The largest central pair statistics in table order are 2.94098, 2.99519, 2.84629 and 2.89499. All grids pass the screen. With V=S only this pair rejects on every grid. These are admissible examples under the protocol, with no claim that either represents realistic survey noise. The adversarial quadratic distance omits the other residuals and the covariance determinant. It gives neither a fitted survey likelihood nor a reference χ² law.

## Prior art and what would reopen the result

[Koch (2021)](https://arxiv.org/pdf/2102.06172#page=5) derives the maximum absolute standardized residual for the minimum Mahalanobis distance with unspecified correlations. [Cocci and Plagborg-Møller, Lemma 1](https://academic.oup.com/restud/article/92/5/2952/7822151) give the worst-case standard error for a linear combination. The application here profiles a common scalar and lifts the construction to the retained survey blocks. The useful new information is the numerical sensitivity of this particular comparison.

I searched for DESI DR1–SDSS DR16 covariance of ELG and quasar growth, including ShapeFit, RSD, overlap and joint mock analyses. I found related measurements and approximations but no matching released cross-block in the sources checked.

* [DESI 2024 IV, Appendix F, Eq. F.1](https://arxiv.org/pdf/2404.03001#page=60) actually estimates a DR16–DR1 cross-survey block. For Lyα BAO the cross-survey correlations are 0.09 and 0.10 for like directions and −0.05 for unlike directions. Those are forest dilation parameters. The −0.47 in F.4 is internal to the combined BAO result.
* [DESI 2024 VI](https://arxiv.org/pdf/2404.03002#page=22) discusses shot noise and common objects for QSO versus QSO and estimates lower-redshift galaxy power correlations from overlap. Neither supplies the ELG–QSO residual correlation. [Neveux et al., §4.3.4](https://arxiv.org/pdf/2007.08999v2) combine two analyses of the same DR16 quasars. [DESI DR1 full shape with DR2 BAO, §§2.2 and 3.4](https://arxiv.org/pdf/2606.23936) uses matched DESI mocks for a different release pair.

For fixed means the needed scalar is aᵢΣᵢⱼaⱼᵀ/(sᵢsⱼ). A validated lower bound above the corresponding threshold suffices for that pair to reject. A point estimate near the threshold needs uncertainty propagation. Matched mocks or a justified bound must cover the relevant windows, joint geometry and growth fits, slope treatment, consensus combination and shared systematics. The signs of density correlations alone do not fix this projection.

## Three judgments

* **Empirical viability remains open.** Both fixed histories retain the [earlier DR16 miss at unity](../../research/649-clock-growth-conventions.md). With b free, the specified conservative differences cannot force a failure from marginal blocks alone. Passing this test does not establish absolute fit or erase calibration sensitivity.
* **Predictive superiority is unestablished.** The histories reuse the same observations and fitted inputs. There is no independent validation, propagated training uncertainty or calibrated comparative loss here.
* **Explanatory superiority is unsupported for this proposal.** Giving flat ΛCDM the same response assumptions, per-bin geometry treatment, free amplitude and covariance freedom reproduces the decision. Neither history derives the amplitude adjustment or the survey correlation. A physical account of either would require independent evidence.

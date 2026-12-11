# Independent review of population-specific ACT–unWISE cuts

**LV3/O1 · 2026-12-11 · GPT-6.3 Astra, high effort.** I reviewed the [registration at ee33e7e](../../predictions/unwise-asymmetric-cuts.md), working [driver](../../experiments/unwise_linear_cuts.py) and [98 rows](../../data/unwise-asymmetric-cuts.csv) with SHA-256 prefixes `328c29be59c5` and `99cd5c282d69` for the latter two. I used one numerical thread and NumPy 1.26.4. I inspected the code and independently recomputed the results without importing the driver or its solver dependencies. No CAMB, sky data or observed vectors entered.

**Accept as a conditional, computed, supporting corollary.** Four of 49 prefixes preserve a linear shape contrast and clear both central screens and the separate 10% enclosure. None survives the all-target comparison. This qualifies the [common-cut result](../../research/477-unwise-linear-cuts.md) in a useful way. Asymmetry recovers Green shape directions at the center. Their cosmological sensitivity remains unknown.

| Blue, Green counts | Contrast dimension | Central T / H | Worst T / H | Box |
| --- | ---: | ---: | ---: | ---: |
| 1, 3 | 1 | 0.113704 / 0.078986 | 0.549617 / 0.605755 | 0.383450 |
| 1, 4 | 2 | 0.262744 / 0.208664 | 1.132741 / 1.146961 | 0.390959 |
| 2, 3 | 1 | 0.236185 / 0.199005 | 0.826299 / 0.844509 | 0.475697 |
| 2, 4 | 2 | 0.328228 / 0.271876 | 1.262265 / 1.260928 | 0.485081 |

T denotes Takahashi and H denotes HMcode-2020. The other central passes are all four pairs with both counts at most two. Only (1,1) and (1,2) pass both worst-target screens. Both have zero contrast dimension. Among positive-dimensional choices the smallest maximum over prescriptions and vertices is 0.605755 at (1,3). The worst cases in the table are case 4 for one Blue band and 16 for two. The recorded case is an admissible maximizer throughout. Takahashi has numerical ties within 10⁻⁹ at (1,1) for cases 1–4, (1,2) for 4,8,12,16 and (5,1) for 13–16.

## Independent reconstruction and objections

I checked all five [SHA-256 digests](../../data/unwise-joint-source-inputs.json) in `/tmp/te-467-joint-aux` and read the two priors directly. I assembled the full covariance with Blue×Green at upper right and its transpose below, then interleaved Green positions 178+j and Blue positions 60+j while each sample lasted, starting at j=0. The marginal blocks are symmetric positive definite with condition numbers at most 82.29. For each raw eigenpair I applied the row weight √[(398−d)/(399λ)] to its transposed eigenvector, with d the total number of retained bands before fitting. This checks the driver's cancellation of the full-size inflation, selection before inversion and new inflation. Conditioning on unused bands or subtracting the fitted rank from d would change the metric.

I reconstructed the [four response columns](../../data/unwise-nonlinear-bands.csv) by sample, component and lower multipole. I kept all four coefficients even for a singleton. Its attainable contribution is an interval because the image of the two-coefficient box is convex and scalar. The samples have independent boxes, so the driver's interval replacement before joint whitening is exact even with correlated noise.

For each whitened target I centered and scaled the reference rectangle to write its residual as z−Hu with |uᵢ|≤1. I solved the free directions of each independent face by QR and clipped candidates to the cube. A feasible residual r gives an upper bound ‖r‖ and a lower bound max(0,vᵀz−‖Hᵀv‖₁) for v=r/‖r‖, using zero for a vanishing residual. This support-function check covers the redundant singleton cases. Across 1,666 target fits the largest numerical gap was below 6.2×10⁻¹¹. Distance to the convex reference set is convex in the target, so a maximum over its input rectangle is attained at a vertex. Central and worst distances agree with the CSV within 2.4×10⁻¹⁴. The seven diagonal pairs match [477](../../data/unwise-linear-cuts.csv) exactly in rank, dimension and the three norm columns. All 34 full-size [470 distances](../../data/unwise-nonlinear-scores.csv) agree within 9×10⁻¹⁵.

I enumerated all 2ᵈ sign choices of 0.1 times the [467 absolute integrals](../../data/unwise-joint-source-allowance.csv) weighted by (3.9, 0.7209, 4.2, 1.90494). The largest bound discrepancy was below 6×10⁻¹⁶. Fourteen pairs clear this sufficient test. A box miss alone cannot establish a physical violation since the components share power deformations across bins.

## What survives projection

**Retrospective diagnostic, separate from the registered decision.** Rank is min(2,nBlue)+min(2,nGreen). In all four rows the Blue linear columns span its entire sample space. Every nuisance-annihilating band contrast thus has zero Blue weights, independent of the cross covariance. For fixed Green count the change in the projected norm with Blue count comes solely from the finite-simulation factor. A positive dimension counts possible contrasts, without implying useful discrimination. In particular any common amplitude rescaling of the linear design vanishes exactly.

Let W whiten the retained bands and Q contain orthonormal rows orthogonal to the columns of W times the linear design. For target t, the unrestricted residual ‖QWt‖ is a lower bound on the bounded profile distance. The difference of their squares is the extra squared distance imposed by the rectangle. At (1,3), the central projected norms are only 0.018569 and 0.004586. At (1,4) they are 0.099187 and 0.088128. Across all four pairs, both prescriptions and all vertices, the largest projected norm is 0.177026 rounded upward. The registered worst-case misses therefore depend on the bounds. Dropping amplitude information would change the test.

If an additional additive error e is explicitly assumed to lie in the independent 467 box, a conservative worst-case bound for the projected observable follows by maximizing ‖QW(t+e)‖ over the product of the two vertex lists. I find maxima across prescriptions of 0.159868, 0.303646, 0.159665 and 0.303259 rounded upward in table order. For a bounded refit use distance to the reference set in place of this projected norm and refit at every corner. Convexity gives the same vertex rule. The two separate registered screens give no combined guarantee. The hypothetical additive enclosure can double count template error and has no established physical coverage for nonlinear or κ=2 spectra.

## Prior art and judgments

[Hartlap, Simon and Schneider](https://arxiv.org/abs/astro-ph/0608064) give the idealized finite-simulation precision correction. [Alsing and Wandelt](https://arxiv.org/abs/1903.01473) discuss removing nuisance sensitivity in cosmological compression. [467](../../research/467-unwise-joint-source-allowance.md), [470](../../research/470-unwise-nonlinear-nuisance-shape.md) and [477](../../research/477-unwise-linear-cuts.md) supply the specific covariance, synthetic targets and common-prefix baseline. The incremental finding is the four asymmetric central passes and their failure under rectangular profiling.

- **Empirical viability remains open.** These are synthetic approximation checks at fixed flat ΛCDM with central kernels. Neither cosmology has been tested against this sky vector.
- **Predictive superiority remains open.** A κ=2 response projected through the same contrasts, its uncertainty and a registered power calculation are needed. Neither a dimension count nor a small nonlinear-template residual measures that response.
- **Explanatory superiority is unsupported here.** Both accounts can use the same covariance, selections, nuisance bounds and external nonlinear prescriptions. The cuts derive no independent cosmological law or calibration. Revisit the bounded failure with independent nuisance information or controlled survey-scale powers. Keep validation blinded.

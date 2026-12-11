# Independent review of matched Green calibrations

**LV3/O1 · 2026-12-11 · GPT-6.3 Astra, high effort.** Accept as a **conditional, computed, supporting corollary**. The question left by [486](../../research/486-unwise-shape-only.md) is whether recovering the two discarded amplitudes can give 0.5 covariance units of linear separation between the nominal flat ΛCDM and restricted κ=2 fits. The [retrospective registration at 77439aa](../../predictions/unwise-perfect-calibration.md) gives a uniform negative answer for three Green bands only. Four bands cross at sufficiently high common bias. Both central calibrations miss. The cuts are nested alternatives.

## Evidence and checks

I examined working files over 76a007b and 2292e2e. SHA-256 prefixes were `b254c738c5b2` for the [driver](../../experiments/unwise_perfect_calibration.py), `ba8cd57252ee` for the [linear designs](../../data/unwise-shape-leverage.csv) and `08b69ad1afae` for the [distances](../../data/unwise-perfect-calibration.csv). I verified all five [release hashes](../../data/unwise-joint-source-inputs.json) in `/tmp/te-467-joint-aux`. I used one numerical thread throughout, without observed vectors, CAMB or CLASS. The unchanged calculate function reproduced the output byte for byte in memory with NumPy 2.5.5 and SciPy 1.18.1. To prevent transitive solver imports I replaced only the unused projected-error cosmology dependency in memory with a function that raises if called.

Independently, with NumPy 1.26.4 and no project imports, I took zero-based indices 60 through 59+n from the 118×118 Green covariance and multiplied the marginal submatrix by 399/(398−n). This cancels the previous 14-band adjustment before applying the selected n-band correction. I read b ∈ [0.7,4.2] and s = 0.653 ± 1.96(0.0653) directly from the Green YAML using the registered slope truncation. The reference b = 2.3 is a sampler reference, distinct from the uniform prior mean 2.45. Write m = 5s−2 ∈ [0.62506,1.90494]. The central m is 1.265.

I whitened by covariance eigenvectors and eigenvalues. For the full separation I used the two-column Gram matrix below. For the [reciprocal shape check](../../predictions/unwise-shape-leverage.md) I separately subtracted the unrestricted least-squares fit of each whitened design to the other's predictions. The first three rows of each four-band design match its shorter copy exactly. Across both resolutions the full CSV agrees within 3.4×10⁻¹⁶ and the eight shape centers and maxima within 1.5×10⁻¹⁴. The largest fine shape maximum is 0.021744 rounded. The largest column refinement is 9.181×10⁻⁷ or less and the largest fractional vacuum discrepancy against the [archived linear columns](../../data/unwise-nonlinear-bands.csv) is 0.000814 or less. This checks the tabulations and their use, leaving transfer generation outside this review.

| Fine Green prefix | Center | Low b, low m | Low b, high m | High b, low m | High b, high m |
| --- | ---: | ---: | ---: | ---: | ---: |
| n=3, ℓ≤201 | 0.270971 | 0.088274 | 0.119340 | 0.454161 | **0.485034** |
| n=4, ℓ≤251 | 0.342944 | 0.111076 | 0.146979 | 0.579324 | **0.614954** |

Over the twenty center and vertex evaluations the largest direct-inverse versus Cholesky-solve difference was 1.12×10⁻¹⁶ or less. The maximum coarse-to-fine shift was 9.010×10⁻⁶ or less. Both registered tolerances pass.

## Critical bias at fixed slope

Let Δ = Xκ − XΛ and G = ΔᵀC⁻¹Δ with diagonal a,g and off-diagonal h. Then d² = a b² + 2h b m + g m². The norm d is convex in (b,m), so a maximum occurs at a vertex. Here a,h,g are all positive, so d increases strictly with either coordinate throughout the rectangle. Solving d² = 1/4 gives the unique positive crossing

\[
b_\ast(s)=\frac{\sqrt{a/4-(ag-h^2)(5s-2)^2}-h(5s-2)}{a}.
\]

| n | a | h | g | b∗ at s=0.525012 | b∗ at 0.653 | b∗ at 0.780988 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 3 | 0.01093057954 | 0.00251654035 | 0.00059926074 | 4.638446 | 4.490883 | 4.343165 |
| 4 | 0.01790216668 | 0.00371537965 | 0.00080527012 | 3.607126 | 3.474005 | 3.340675 |

These are fine-design values. Coarse roots shift by less than 0.000087. Strictly exceeding 0.5 requires b > b∗. For n=4, b above the low-slope crossing suffices throughout this slope interval and b below the high-slope crossing never suffices. The calculation specifies the necessary common calibration value. It gives no measurement of that value or of the attainable precision.

## Which priors inherit the ceiling?

For a noiseless target Xκx at x=(b,m), any refit of XΛ over a set containing x can choose x. Its minimum residual is therefore at most d(x), in either direction. The same argument covers a nonnegative calibration penalty vanishing at x. A penalty centered elsewhere need not obey this absolute objective bound. For any common probability law π supported on the rectangle, the distance between prior mean vectors is at most Eπ d ≤ max d by convexity. Correlation between b and s is allowed.

There is also a distributional bound **if** the conditional measurement model is Gaussian with the same fixed C. Put Pᵢ(dy,dx)=π(dx) N(dy | Xᵢx,C). The chain rule for relative entropy, dropping the nonnegative conditional divergence of x given y, gives in either direction

\[
2D_{\rm KL}(P_\kappa^Y\Vert P_\Lambda^Y)
\le 2D_{\rm KL}(P_\kappa\Vert P_\Lambda)
= E_\pi\,d(x)^2 \le (\max d)^2.
\]

Thus for n=3 the marginal divergence is at most 0.117630 nats. For n=4 a point mass at the upper corner already exceeds 0.5 in d. This bound concerns average information. Even a single fixed nonzero Gaussian mean difference gives a log likelihood ratio affine in y with unbounded support. A realized score, model-dependent calibration weights, a changed conditional covariance or additional cosmological information from the calibrator all fall outside the asserted ceiling.

**Objection to extending the rectangle to the release prior.** The Gaussian slope has tails. At b=4.2 the n=3 crossing is s≈0.904901, outside the rectangle but inside the Gaussian support. The uniform pointwise ceiling therefore requires the stated cut. As a separate retrospective check, under independent uniform b and untruncated Gaussian s, E d² = a E b² + 2h E b E m + g E m². Using E b² = (0.7² + 0.7×4.2 + 4.2²)/3 and Var m = (5×0.0653)² yields RMS separations 0.305599 and 0.387475. These still bound √(2 KL) for the respective Gaussian mixtures. They do not constrain every externally selected calibration.

## Prior art, relevance and judgments

[Farren et al.](https://arxiv.org/abs/2309.05659v2) give the ACT–unWISE measurement and broader nuisance treatment. [Hartlap, Simon and Schneider](https://arxiv.org/abs/astro-ph/0608064v2) derive the finite-simulation precision correction under Gaussian sampling. [Alsing and Wandelt](https://arxiv.org/abs/1903.01473) discuss nuisance projection and [Nielsen and Sun, theorem 6](https://arxiv.org/pdf/1812.08113) give a general mixture bound by joint convexity. The useful incremental result is the different calibration requirement of the two Green prefixes for these particular fits. The inequalities are standard.

- **Empirical viability remains open.** No measured residual was evaluated. The error allowance in 486 applied after projecting out both amplitudes at the vacuum reference. Restoring those amplitudes requires a new full-vector error budget for both fits.
- **Predictive superiority remains open.** The retrospective 0.5 screen gauges separation, with no assigned detection significance or preferred model. For four bands, independent bias and slope constraints and controlled nonlinear, redshift and reconstruction responses would be needed before a prospective validation.
- **Explanatory superiority is unsupported here.** Either model obtains the same bound with the same covariance, windows, tracer law, source distributions, calibration information and respective fixed transfer columns. The calculation derives no independent scale, initial condition or tracer calibration.

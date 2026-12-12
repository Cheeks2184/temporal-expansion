# 651 · A causal completion cannot preserve all driven harmonics

**LV2/P3.** [Protocol c69cb94](../predictions/clock-causal-transfer.md). Fix the [650](650-clock-peierls.md) time masks, homogeneous history, metric cone and reference fields. Allow arbitrary real smooth spatial masks. In background spatial coordinates the retarded bilinear response is translation invariant by the combined translations and reference shifts of the free background. Use normalized Haar volume and denote the spatial convolution kernel by K. A continuous bilinear response on smooth masks suffices, allowing distributional kernels. The metric reach between the earliest source and latest receiver is R=∫dt/a over those endpoints, using the flat spatial coordinate lengths.

Let C describe the compact prescription and L the local Einstein control prescribing exactly the unperturbed multiplier as a function of the dark clock. At linear order the multiplier perturbation is spatially constant and driven by spatial averages. Every nonzero source harmonic excites only its own harmonic in the local equations. Its homogeneous perturbation and multiplier variation vanish by uniqueness, including contributions from the reference-field gradients. Thus C and L agree on all nonzero harmonics. This argument uses fixed retarded data and the scalar reduction in [175](175-compact-scalar-lift.md). It does not equate their nonlinear dynamics.

Consequently C−L is a constant kernel. For sufficiently short windows with a strict exterior its value Δ is nonzero by 650 applied to a separated pair of positive masks, since L vanishes there. Equivalently Δ is the difference on unit spatial masks. A causal alternative D sharing that driven zero-mode response would have

    T=(D−L)/Δ,     T̂(0)=1,     supp T ⊂ {|x|≤R}.

If D also retained all nonzero responses, T would equal the normalized constant distribution by Fourier uniqueness, impossible when there is an open exterior. In fact even retaining all but finitely many would make T a trigonometric polynomial vanishing on an open set, hence identically zero.

## Finite calibration is different

For any finite symmetric set of indices including zero, one can match the prescribed coefficients with a real smooth kernel supported in the interior of a positive-radius ball. Take a basis of the corresponding real trigonometric functions, multiply by a nonnegative smooth bump positive on an interior open set, and solve the weighted Gram system for the coefficients. The Gram matrix is positive definite by the same analytic uniqueness. This is a kernel interpolation, not an action or a family consistent for every choice of time masks. For related finite interpolation costs see [Ferreira and Kempf](https://sweet.ua.pt/pjf/PDF/Ferreira2002a.pdf).

**Judgments.** Conditional proved-math supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-causal-transfer.md). A strictly causal theory must give up some of these driven responses. The local replacement gives up the driven homogeneous one even when its unforced background matches. Preserving the unforced history, the angular power spectra or a finite list of growing modes is a weaker requirement. There is no measured contradiction or comparative predictive or explanatory gain.

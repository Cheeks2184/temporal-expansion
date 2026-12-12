# 670 · The exterior metric changes receiver noise as well as its mean

**LV2/P4.** [Registration d0aec58](../predictions/clock-receiver-covariance.md). Drop the assumption in [665](665-clock-receiver-quantum.md) of one common free channel. Keep the classical sender geometries of [664](664-clock-receiver-duration.md), before metric contact. Quantize only a test canonical, minimally coupled massless Y with an exactly linear forcing potential λF_B(T)Y/Y₀ on its plateau. Omit all response of the geometry and references to Y. This is a different approximation from the finite backreacting classical [661](661-clock-receiver-charge.md). For the general metric dependence of field propagation compare [relative Cauchy evolution](https://arxiv.org/abs/math-ph/0112041).

## Canonical identification

Use the same affine spatial labels x supplied by X on the two exterior patches, normalized at launch. In each patch J=a_e³ dT/dτ is the same positive constant from the common free reference data. In time T the kinetic term of the action is J(∂_T Y)²/2 per coordinate volume. The exact test equations are

    ∂_T Y=Π/J,       ∂_T Π=(a_e⁴/J) Δ_x Y − (a_e⁶/J) λF_B/Y₀.

In particular Π=J dY/dT for a homogeneous solution, so the comparison is a canonical momentum density in the material coordinates. Its mean for centered initial data has the six-power source Jacobian of 661. For a wave solution let u_T=δ ln a_e at fixed T, with δ the source-strength derivative. The tangent equation adds to the right side of the momentum equation

    4u_T a⁴ Δ_x Y/J − 6u_T a⁶ λF_B/(JY₀)

and has zero incoming tangent. A linear forcing displaces the mean. The first term acts on fluctuations even as λ tends to zero.

For a smooth momentum test w supported at readout strictly inside the plateau, pull it back to initial Cauchy data by the homogeneous wave evolution. Denote that test pair by l and its derivative by l'. The initial centered symmetrized covariance C gives variance C(l,l) and derivative 2C(l,l'). These tests have support in a common buffered causal past, by the ordinary metric cone in each prescribed geometry. Smooth differentiation follows by solving the adjoint wave equation on this buffer, differentiating its coefficients and using the linear energy estimate at successively lower Sobolev orders. Smooth terminal data allow every finite order. Thus a distributional initial covariance on smooth tests suffices. There is no identification of vacuum states on different final metrics.

## Exact local challenge

Take ∫w d³x=1. Prepare a common centered reference state with finite smeared correlations on the incoming patch. Also consider its mixture of coherent translations by a real centered Gaussian amplitude of variance σ² multiplying the smooth classical initial profiles

    Y_i(x)=c |x−x₀|²/6,     Π_i(x)=p₀,       c,p₀>0.

Taper the profiles smoothly to zero outside a neighborhood of the whole backward domain. These are fixed common data independent of the sender. They can be extended smoothly on the torus. The mixture changes the two-point function by a smooth rank-one term, preserving a Hadamard singularity if initially supplied. For the classical displacement per unit amplitude the Laplacian stays c, since the evolution adds only a spatial constant to the displayed field inside the domain. Uniqueness with the tapered data proves this without a global quadratic solution. Thus the smeared final momentum increment and its variation are

    P=p₀+(c/J)∫ a⁴ dT,    δP=(4c/J)∫ a⁴ u_T dT < 0,

with integrals from launch to readout. Strict negativity uses the [664 bound](664-clock-receiver-duration.md) after a nonzero positive source. The difference of the two states' variance derivatives is exactly 2σ²P δP<0. At most one mixture variance can give zero total derivative. In particular two distinct arbitrarily small positive choices suffice to prove existence without assigning a sign to the reference vacuum contribution. The same shift need not occur in a detector measuring a different canonical variable.

**Judgments.** Conditional proved-math supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-receiver-covariance.md). This rules out a state-independent pure displacement reduction even at first order on the supplied geometries. It does not invalidate the bounds for that particular assumed channel. The prescribed local scalar comparator gives no such effect before contact with common receiver data. The test-field limit, classical metric, material coordinates, probe state and ideal resolution are assumed. Finite probe gravity, ultraviolet matching and a measured detector are missing. No empirical exclusion, predictive gain or explanatory saving follows.

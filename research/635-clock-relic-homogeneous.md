# 635 · Exact stress matching on a homogeneous canonical orbit

**LV2/P3.** [Protocol 71aee95](../predictions/clock-relic-homogeneous.md). Replace the isolated packets ruled out in [634](634-clock-relic-topology.md) by displaced concentric momentum shells. The comparison is a canonical orbit test motivated by [Hadžić and Rein](https://arxiv.org/abs/1205.6198). It does not change the Hamiltonian governing the subsequent Einstein–Vlasov development.

## Response of one shell

Use particle mass units throughout, E=√(1+|q|²). Normalize a narrow smooth positive radial shell to unit integral. Translate it rigidly by t along a unit vector e. Its energy, stress trace and fourth-weight moment are averages of E, E−1/E and E−2/E+1/E³ respectively at q+te. Denote the three functions by R(t), P(t), U(t). Write A,B,F for their quadratic coefficients. Number is constant, momentum along e equals t and particle current along e equals R′(t). The transverse vector components vanish by axial symmetry.

For anisotropy let Z be the longitudinal pressure minus one transverse pressure. Let V(t) be the average of E³/3 at shifted momenta. The Hessian in the translation vector of E³/3 is E I+q⊗q/E at the translated argument. Thus Z=V″−V′/t while P+3R=V″+2V′/t. At degree 2j the ratio of coefficients is 2j/(2j+3). In particular

    D(t)=Z(t)−(2/5)[P(t)−P(0)+3(R(t)−R(0))]

starts at order four, with coefficient C equal to 6/35 times the quartic coefficient of P+3R. This removes an otherwise singular leading constraint.

For a shell approaching one radius, write E for its central energy. Angular averaging gives quadratic and quartic coefficients Δ/6 and Δ²/120 on radial functions of momentum, by the second and fourth unit-direction moments. Since Δ=(1−E⁻²)∂²_E+(2/E+E⁻³)∂_E,

    A=(2E⁻¹+E⁻³)/6,      B=A+E⁻⁵/2,
    C=−(6/35)(7/8)E⁻⁹,   F=A+2E⁻⁵−(5/2)E⁻⁷.

These four functions are independent on any open energy interval above one. The smooth-shell coefficients are their averages.

## Five exact equations

Choose four distinct central energies giving an invertible four-row evaluation matrix of A,B,C,F. Such points exist by independence. Choose nonzero signed weights w_i with Σw_i(A_i,B_i,C_i)=0 and Σw_i F_i>0. All weights can be taken nonzero. Indeed on setting z=E⁻², after positive column scalings the first three rows span 2+z, z², z⁴. Dividing by z² reduces the determinant test to strict convexity of 2/u+1/√u as a function of u=z², with the remaining rows constant and u.

Make two copies of each shell, each with its signed weight. Write their translations t_j=λ a_j. At first the copies coincide in the point-shell limit and a_j=+1,−1 within each pair. Sum the following rows with weights w over all eight shells, setting each sum to zero:

    t_j/λ,    R_j′(t_j)/λ,    [R_j(t_j)−R_j(0)]/λ²,
    [P_j(t_j)−P_j(0)]/λ²,     D_j(t_j)/λ⁴.

The rows extend smoothly to λ=0 by parity and the exact Hessian identity. They vanish in the weighted sum there. Differentiation with respect to the a_j gives columns w_j times

    (1, 2A_j, ±2A_j, ±2B_j, ±4C_j).

Pair sums span the first two coordinates since A varies strictly. Pair differences span the last three. Fix three translation factors and use an invertible minor to solve for five factors smoothly for small λ, small unequal shifts of the eight centers, and small shell widths. To see smooth parameter dependence use a smooth unit probability bump in radius centered at each selected radius, integrate over its fixed rescaled coordinate and divide by the radial area in the actual density. The common point limit is only used to prove rank. Choose disjoint centers first within this neighborhood, then positive widths keeping supports disjoint. The weighted fourth-moment change divided by λ² remains strictly positive by continuity from 2Σw_i F_i.

## Realization on one initial slice

Take a smooth compact radial background with a positive constant plateau containing the eight shells and add the signed shell profiles times a common sufficiently small positive constant. This is a homogeneous, nonnegative, nonmonotone gas. Choose λ as a nonzero smooth small radial bump of spatial radius inside a chart, vanishing near the center and outside an interior ball. Use the spatial radial unit vector for e. All translations are then gradients of smooth radial functions, obtained by integrating t_j in radius with zero exterior value. The functions can be constant inside the inner hole. Reduce the bump amplitude so even the swept momentum supports remain in separate plateau tubes.

Generate these translations by minus the radial primitives multiplied by momentum cutoffs equal to one throughout the corresponding swept shells and zero outside those tubes. The Hamiltonian flow leaves x fixed on each transported shell, changes q by its prescribed gradient and preserves the underlying constant plateau elsewhere. In particular this is one compact canonical isotopy of the full distribution. The final current and full stress agree exactly with the homogeneous gas by the five rows and number conservation. Both preparations have the same flat gravitational and clock data of [629](629-clock-relic-support.md).

The displaced distribution need not be even. Streaming adds a spatial divergence to the derivative of the stress trace, namely −∂ᵢ∫ E v² vⁱ Δf d³q at launch. Its spatial integral is zero on the torus. The derivative of energy agrees by equality of the momentum and stress. Thus the averaged expansion and lapse calculation of 629 is unchanged. U now denotes the weighted moment difference including the positive common amplitude. Its spatial average is strictly positive of order λ_amplitude², consistent with the vanishing tangent in 634. The same positive exterior cubic coefficient follows for sufficiently short elapsed proper time at each fixed small nonzero amplitude.

**Judgments.** Conditional proved-math supporting corollary. Full distributional isotropy is relaxed only for the deformed state. The canonical generator supplies an initial-state comparison, not a causal laboratory intervention or a solution evolving from exactly homogeneous Einstein data. A monotone thermal gas remains obstructed by the energy rearrangement inequality in 630. The support difference survives for a structured homogeneous orbit under equal endpoint currents and stress. No observation, explanatory economy or measured preference over ΛCDM follows.

**Regression.** Run python -m experiments.clock_relic_moments with SymPy 1.14.0 for the exact angular derivatives, moment determinant witness at energies 2,3,4,5 and five-row rank. This checks rational identities in the point-shell limit. The [independent argument](../reviews/2026-12-12-transfer/clock-relic-homogeneous.md) also treats the finite widths.

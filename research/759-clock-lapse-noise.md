# 759 · Smooth subluminal lapse changes miss the early alignment tolerances

**LV2/P1 and P4.** [Protocol 63e11c0](../predictions/clock-lapse-noise.md). Consider a change of the lapse function alone before a_m=10⁻⁸, matching the restricted density and equation of state there. Require a connected regular branch with positive kinetic and gradient coefficients, −1<w<0 and 0<c_s²≤1 in matter units. Use [755's reduced canonical prescription](755-clock-vacuum-quadratures.md) with the same independent barotropic thermometer, including invertibility of the local scalar kinetic map. Compare the same two readings R and I for every lapse. Neither is identified with [714's rate](714-clock-quartet-survey-band.md).

## A cap on the whole earlier enthalpy history

Put y=−w, z=a/a_m≤1, x_m=r a_m⁶ and r=.178. At the match y_m=1/(1+x_m), ρ_m=ρ⋆√y_m with ρ⋆=2.72·10⁻¹¹ eV⁴. By [101](101-lapse-fluid.md), using the [generalized unimodular scalar stability equations](https://arxiv.org/abs/1903.09897), the derivative with respect to ln a satisfies −y′≥3y(1−y²). Hence

    y≥Y=[1+(2x_m+x_m²)z⁶]^(−1/2),
    ρ≤ρ_m (1+y_m)Y/[y_m(1+Y)] ≤ρ⋆(1+x_m).

The density bound follows by integrating separate stress conservation with the lower bound on y. Since 1−Y≤(x_m+x_m²/2)z⁶, the enthalpy satisfies

    F=ρ(1−y) ≤ρ⋆ r a⁶ (1+2x_m).

This cap barely exceeds the original F=ρ⋆ r a⁶/(1+r a⁶)^(3/2). Changing a sound speed cannot evade the cap by increasing the time kinetic coefficient. In the Legendre identity of 755 the measured density uses the momentum, and the kinetic coefficient cancels from the bracket.

## An absolute alignment test

Use the 132940 signed modes and box of 714. At one point their two real filtered readings have commutator iC with C=nH/(VF). With H a²≥.90·1.38·10⁻³⁵ eV, V=[1000 a/(.6716280741·6.394932·10⁻³⁰ eV)]³, downward rounding gives

    C ≥ (.90/5)·1.5010·10⁻⁵ (10⁻¹⁰/a)¹¹.

At 3·10⁻¹¹ this exceeds 1.525. For separate intervals |R|≤1/5 and |I|≤1, the smaller probability in any one normal state is at most

    (1+√[.8/(2πC)])/2 < .645.

This uses the interval projection bound in [709](709-clock-quartet-band.md), bounding the operator norm by the Hilbert–Schmidt norm in one canonical pair with any spectator multiplicity factored out. The .99 criterion fails. For both separate rms errors below 10⁻¹¹ one needs C<2·10⁻²² by Robertson, hence a>2.926·10⁻⁹. The unchanged calibrated shell at 10⁻⁸ admits [755's finite-precision state](755-clock-vacuum-quadratures.md) if its upper expansion envelope holds. None of these statements derives a state from the preceding history.

**Judgments.** Conditional proved-math supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-lapse-noise.md). This rules out one proposed repair for the early precision test. Arbitrary scalar actions, kinetic rank changes, a different observable or omission of an early clock requirement are outside the comparison. The bound assumes the quadratic algebra even where a microscopic derivation remains in doubt. It is neither evidence of a measured early failure nor a cutoff determination. GR with the same constrained fluid and calibration inherits the bound. Flat ΛCDM has no such pair. No predictive or explanatory advantage follows.

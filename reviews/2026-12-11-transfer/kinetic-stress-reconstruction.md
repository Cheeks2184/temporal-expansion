# Independent review of the kinetic stress reconstruction

**LV2/P3 · Accept [506](../../research/506-kinetic-stress-reconstruction.md) as conditional proved-math, supporting corollary.** Under the stated preparation the cubic stress resolves exactly the missing aggregate moment of [504](../../research/504-massive-annular-moments.md). I found no counterexample within that class. I give one below if only the initial stress is required to be isotropic. Keep P3 open.

GPT-6.3 Astra, high effort. I reviewed the working files on base `c005d6b82973f88c76bf5f03639d29072c0e3a3a`. The SHA-256 digests at intake were

    504  997ce55a46f3ddee44fd345ebe5122c2714cf125baecc2b93782add3ef78f972
    506  6e969c7b0e6ce339d31275f1d42c81c70bf1d2c1e09ce469864106695ad4b400

## Independent characteristic calculation

Use local synchronous dust time before crossing, with an orthonormal triad parallel along each dust line. For a particle with spatial momentum p l, energy ε and speed v=p/ε, divide the affine geodesic equation by ε. With the spatial connection included in the derivative along the path, the equations are

    dx/dτ = v l                       (spatial frame components)
    d ln p/dτ = −θ/3 − σ(l,l)
    D_path l/dτ = −σ·l + l σ(l,l).

The last equation removes the longitudinal part of the momentum derivative. Compare directions along the spatial path by parallel transport. Shear changes l by O(τ²), so inserting its deflection back into the redshift integral costs O(τ⁴). A rotating observer triad would require a separate rotation of the reported coefficients.

Trace the characteristic backwards from fixed final (p,l). Put L=ln(p_launch/p). The leading isotropic part is Hτ. At intermediate time s the spatial displacement from the observer line is −v(τ−s)l+O(τ²). Sampling −sE at this displacement contributes +vτ³(∇_l E)(l,l)/6 to L. That term is odd in direction, with no quadrupole. Spatial derivatives here are covariant, including the rotation of spatial axes. The expansion coefficients through second order are spatially uniform on the patch. Thus the even quadrupole of L is

    −E(l,l)τ²/2 + S₂(l,l)τ³/3 + O(τ⁴).

Free transport gives f=f₀(p exp L). In the quadratic Taylor term in L the product of Hτ with the quadratic tide contributes −H E(l,l)D²f₀ τ³/2. Together with Df₀ times the displayed terms this reproduces both distribution coefficients in 506 without assuming a homogeneous anisotropic spacetime.

For any trace-free A the normalized angular mean of (lᵢlⱼ−δᵢⱼ/3)A(l,l) is 2Aᵢⱼ/15. With the radial measure of 504 the adjoint of D is −3−D. For z=v², DP=P(2−z) and Dz=2z(1−z), so

    (3+D)P = P(5−z),
    (3+D)²P = P(25−12z+3z²).

These give 15Qρ and 45(Qρ+Qp) upon averaging against f₀. Decay and regularity exclude boundary terms. Hence in ordinary Taylor powers

    Π₂ = Qρ E,
    Π₃ = −3H(Qρ+Qp)E − 2Qρ S₂/3.

The signs agree with preferential radial cooling on the [499](../../research/499-expanding-compensated-annulus.md) plateau. The expansion term tends to −5HΠ₂ for slow particles and equals −4HΠ₂ for massless particles. The equations add across species. Equal Π₂ at fixed nonzero E fixes Qρ, and then equal Π₃ at fixed H≠0 and S₂ fixes Qp. In particular the two distributions of 504 split by −3H δQp E in Π₃. Higher moments and individual masses remain undetermined.

## Geometry and pressure subtraction

There is an extra check specific to these launch data. In dust synchronous coordinates the mixed spatial trace-free Einstein equation is

    σ̇ + θσ = −(³Ric)ᵀᶠ + Π/M².

The mixed expansion tensor commutes with σ, so the derivative gives the same components in the transported frame. Initially ḣ=2Hh with H spatially constant, so the covariant spatial Ricci tensor has zero first variation and its mixed trace-free part has derivative −2HE. Since Π̇(0)=0 and σ̇(0)=−E, this gives 2S₂=5HE. Thus on this preparation Π₃=−H(14Qρ/3+3Qp)E. Measuring S₂ independently tests the preparation. The inversion in 506 does not need this simplification.

For the scalar moments the odd cubic term above has dipole proportional to 2 div E + grad tr E, zero throughout the open plateau by the spatial contracted Bianchi identity. This cancellation also holds after any radial weighting. Consequently no weighted flux divergence enters at quartic order. Integrating the expansion difference −Δ(E:E)τ³/3 and shear work +Q_w Δ(E:E)τ³ gives (A_w+3Q_w)Z, as in 504. The perfect components have no comparable trace-free stress since their tilt is O(τ⁵). The clock mismatch at equal elapsed time first enters at order five.

With F including the kinetic enthalpy, the second event shifts by −(1+3Qρ/F)Z/θ+O(τ⁵). Using the total launch slope C subtracts the extra 3C Qρ Z from the equal-time pressure. Removing 3(Qp−C Qρ)Z then leaves 4y Fd Z through fourth order. Removing 3Qρ Z from the **equal-time** density difference leaves FZ. Besides H≠0 and E:E>0 for local inversion, the contrast needs F>0 and **unequal** tidal norms at the two markers. Small differences amplify errors. The trace-free spatial Ricci reading requires directional data beyond the average in [501](../../research/501-annular-ricci.md), plus the same frame and gravitational normalization for all coefficients.

## Counterexample to weakening launch isotropy

Even zero initial flux and isotropic stress everywhere, plus exact distribution isotropy at the marker, are insufficient. Choose a local normal coordinate x along the radial axis through that marker, μ the corresponding direction cosine, and add to the launch distribution

    δf = α b(p) χ(x⃗) x³ P₅(μ),

where P₅ is the Legendre polynomial, χ a smooth spatial cutoff equal to one nearby, and b a nonnegative bump inside a region of strictly positive f₀ away from p=0. Extend the axis smoothly and take |α| small enough for positivity. The angular perturbation contributes no initial stress-energy anywhere. Its first two spatial derivatives vanish at the marker. Backtracking there gives −α b v³ μ³ P₅(μ)τ³ at leading order. The launch geometry and S₂ are unchanged since neither the initial stress nor its first time derivative changes there. The radial component of the cubic trace-free stress shifts by

    −(8α/693) ∫ p² dp P b v³

in the same normalization, since the mean of (μ²−1/3)μ³P₅ is 8/693. The tensor is axisymmetric and trace-free, hence parallel to E. It evades the perpendicular residual test and biases Qp while leaving Π₂ unchanged. One can repeat the construction with disjoint supports at both markers. This violates the required full distribution preparation on an open set. It illustrates why local consistency checks cannot certify that preparation. The separate relaxation example in 506 also has the correct positive bias ΓQρ/(9H) for an imposed damping term in dust time.

## Prior art, relevance and judgments

[Lewis and Challinor, equations (5)–(12)](https://arxiv.org/pdf/astro-ph/0203507#page=2) give the exact geodesic, angular and velocity-weighted moment hierarchies before their near-FRW approximation. [Lee, Nungesser and Tod](https://arxiv.org/abs/1911.04937) study related shear and higher moments in homogeneous massless Einstein–Vlasov evolution. The hierarchy and shear sourcing are established. I found no direct prior instance of this local subtraction in the sources checked. Retain the inversion as a corollary for a prepared inhomogeneous patch. Its value is identifying which additional readings resolve a particular nuisance moment and where that inference fails.

**Empirical viability remains open.** Neither the rolling model nor dust plus Λ with these ordinary species has been tested by calibrated local stress histories. The required distribution uniformity, directional curvature precision and finite-duration errors lack bounds.

**Predictive superiority is unestablished.** The ideal corrected derivative gives zero for the specified vacuum comparator and 4y Fd/F for the rolling preparation. No measurement was withheld or scored. Other pressure laws can imitate the latter as in [502](../../research/502-equal-density-pressure.md).

**Explanatory superiority is unsupported here.** Both descriptions use Einstein gravity, dust markers, the compensated geometry, common matter laws, launch conditions and calibrated measurements. Λ supplies a constant density. The rolling description supplies the constrained clock, charge, winding and reference scale. The baseline recovers the same kinetic correction with the same inputs. Inferring a moment from extra readings derives neither a distribution nor the rolling premise.

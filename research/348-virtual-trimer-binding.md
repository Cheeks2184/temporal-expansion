# Does virtual three-atom conversion give the rolling energy and a clock?

**LV1/D47–D48.** The [test at e8e9d34](../ROADMAP.md) starts from coherent conversion in a cold Bose material. The [finite-cell scattering test](244-finite-cell-charge-gap.md) had supplied an arbitrary three-body interaction at the required order. A channel with positive detuning offers an independent reason for the *sign* of the binding and relates its coefficient to a second spectroscopic measurement. Compare slopes, pressure and stability as well as the energy density. Atom–trimer conversion has been proposed in driven systems with intermediate states. The time-independent direct conversion below is a specified effective Hamiltonian, and identifying it with cosmological matter is a further assumption. [Jing, Cheng and Meystre](https://doi.org/10.1103/PhysRevLett.99.133002) · [Tan](https://doi.org/10.1103/PhysRevA.78.013636)

## Which sectors acquire an interaction?

Introduce bosonic atom and trimer fields ψ and τ of conserved charges 1 and 3. In natural units take the nonrelativistic Hamiltonian density in a proper volume to be

    H = m n + |∇ψ|²/(2m) + |∇τ|²/(6m) + ν τ†τ
        − g(τ†ψ³ + ψ†³τ),        n = ψ†ψ + 3τ†τ.

Here m>0 is the dilute rest energy, ν>0 the trimer detuning from three atoms and g>0 a real conversion amplitude after a phase convention. In three spatial dimensions g has units energy times volume. The Galilean kinetic masses are m and 3m, as required for number-changing conversion at fixed total inertial mass. Work with normal ordering, a finite short-distance regulator, no independent pair interaction and zero energy in the empty sector. The atomic one- and two-particle sectors are exactly free under this Hamiltonian. Neither term of the conversion operator can act on them. Consequently virtual trimer exchange cannot itself generate a vacuum two-atom scattering amplitude. A bare pair operator is allowed by U(1) and its absence remains a physical input. Few-body matching at finite g, loss channels and the regulator dependence of a local conversion are separate from the tree-level coherent calculation below.

## The homogeneous atom-rich branch

Use classical coherent amplitudes, neglect gradients and choose the relative phase minimizing H. Fix a positive total charge density n and set |τ|=√n u, |ψ|=√n√(1−3u²), 0≤u≤1/√3. Relative to mn, the homogeneous energy in units of νn and its dimensionless conversion strength are

    e(u,x) = u² − 2x u(1−3u²)³ᐟ²,        x=gn/ν.

The stationary equation on the branch through u=x=0 is u=x√(1−3u²)(1−12u²). The implicit function theorem gives a unique nearby solution with positive composition curvature. Iteration gives u=x−27x³/2+3051x⁵/8+O(x⁷). The envelope derivative e_min′(x)=−2u(1−3u²)³ᐟ² then yields

    ρ = mn + νn[−x²+9x⁴−189x⁶+O(x⁸)].

This branch has negative leading binding −(g²/ν)n³, even though all interactions in the two-body sector vanish. The coefficient is a prediction of the specified mean-field branch given g and ν. It does not predict those couplings relative to ordinary masses. Comparing with the independently defined target ρ_R=mn/√(1+β²n²) first gives β²=2g²/(mν). Matching the next (n⁵) coefficient would furthermore require ν=6m. Even granting that formal tuning without demanding a small detuning, the target coefficient at n⁷ in units of νn x⁶ is −90, while the calculated coefficient is −189. No choice of constant positive g and ν matches the analytic dilute history on an open interval reaching zero. A local Hamiltonian supplied by a specific microscopic reduction may have additional contact operators; their coefficients and the quantitative accuracy of this reduction would change the test.

The clock associated with the atomic U(1) phase on the stationary coherent branch has frequency ∂ρ/∂n=m−3(g²/ν)n²+O(n⁴), relative to a charge reference in proper time. The trimer phase accumulates three times that frequency. The normalized rolling clock rate required by the geometric law is (1+β²n²)⁻¹ᐟ², whose first correction under the energy match is −g²n²/(mν). The chemical-potential clock misses that coefficient by a factor of three. The common rest-phase convention must be calibrated by a reference for this to be a spectroscopic claim.

The homogeneous pressure n∂ρ/∂n−ρ starts at −2(g²/ν)n³. Static composition minimization does not establish spatial stability. Transferring a small amount of conserved density between equal large regions at fixed total lowers the local energy because ρ″=−6(g²/ν)n+O(n³)<0. Smooth boundaries can make their gradient cost subextensive in a large box; equivalently the positive-gradient terms have higher order in wave number than this negative bulk curvature. This is an energetic instability of the homogeneous equilibrium, even in the dilute regime. A transient constrained preparation would have to specify a lifetime and readout independent of the equilibrium argument. Nonrelativistic validity and the lack of high-density stabilization also preclude extrapolating this toy Hamiltonian back to the early universe.

**Assessment.** This supplies a microscopic partial explanation for an attractive three-body correction on the tree-level dilute branch once the conversion channel and vanishing pair interaction are supplied. The analytic density law and the proper clock already fail before any cosmological fit. The common inputs include a metric and time convention, two bosonic fields, conserved charge and abundance, positive detuning, conversion amplitude, kinetic masses, regulator, omitted pair and other contact terms, phase reference, coherent preparation and chosen energy zero. Equal-input Einstein gravity gives the identical binding, clock and instability. No independent cosmological constant is removed and no predictive or explanatory superiority over ΛCDM is established. An independent derivation of stabilizing stresses and a different observable clock would be needed to reopen this realization.

The [referee](../reviews/2026-12-09-transfer/calibration-trimer-and-publication.md) reproduced the series using the trimer-to-atom amplitude ratio. At fixed nonzero minimizing composition, transferring density ±δ between equal large regions lowers the mean bulk energy by exactly 2gu(1−3u²)³ᐟ²δ². This trial state gives an instability even before local composition relaxation.

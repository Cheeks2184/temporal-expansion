# Independent review of the three-boson cell

**Disposition.** Accept the positive intermediate coefficient in note 245 as a conditional proved-math result for LV1/D47–D48. Amend the claim about predicting a work curve from two measurements. The rest mass and threshold amplitude fix the first two nonconstant terms. The range already enters at the following order. The result rules out this Hamiltonian as an exact microscopic realization of the restricted clock. Its relevance is supporting and its novelty is a corollary of established finite-volume scattering methods.

**Assignment.** GPT-6.2 Astra, high effort, independent analytic review of revision `8dc49aaff87ad665dec02bc32fcc407b370c1443`. The proposed falsifier was a cancellation or change of power after exact Bose projection and threshold matching. The baseline has three equal masses, zero total momentum, free pair sectors, one attractive Gaussian separable three-body potential of fixed range, and a physical periodic cube. The initial enclosing T3 slice recorded 1,233 of 2,769 PIDs, a historical PID-denial count of 30,487,153 and zero OOM events. Host available memory was 5,836,716 kB. Work was serial.

## Spectrum and threshold subtraction

Use the orthonormal labelled basis of triples with total momentum zero. For a permutation orbit of size s, its unit symmetric state has overlap √s f with the vector in the separable kernel. Summing the squared overlaps over orbits reproduces the labelled sum exactly, including s=1 for the zero orbital. A uniform division by 3! would give a wrong residue. The expectation value in the zero orbital is g/L⁶<0. Any two-dimensional subspace contains a vector perpendicular to the interaction vector, where the kinetic form is nonnegative. Thus there is exactly one negative eigenvalue and it is symmetric.

Write K=bQ and let S denote L⁻⁶ times the nonzero-mode sum. Eliminating the amplitude of the eigenvector along f gives

    1/g = 1/(L⁶ E) − S[f²/(K−E)].

At threshold in infinite volume the free resolvent is −1/K, so 1/A=1/g+J∞. A determinant-one coordinate change takes Q to the Euclidean squared radius. Integration with the five-sphere area π³ gives J∞=1/(128π³ b σ⁴). The subcritical inequality gives 1/A<0. The nonzero-mode term for E<0 is bounded above by its value at zero, which converges to J∞. Thus the inverse denominator is bounded for sufficiently large L at fixed coupling, E=O(L⁻⁶), and no negative infinite-volume pole can intervene. The estimate need not be uniform on approach to resonance.

## Shape, sign and remainder

The free kinetic energy is [p²+r²+(p+r)²]/(2μ). Substitution of p,r=2πn/L accounts for the factor 4π²b/L² multiplying Q(n). Writing the Gaussian divided by Q as a heat integral gives the measure L⁻⁴ dt/(4πb), lower endpoint u=4πσ²/L² and integrand Θ(t)−1−t⁻³. Each block of Q has determinant one and is integrally isometric to its inverse by a sign flip. Poisson summation therefore gives Θ(t)=t⁻³Θ(1/t). Extending to zero contributes a signed correction: the integral **from u** equals the full integral **plus u**, up to an exponentially small error in 1/u. Thus

    J_L(0) = J∞ + C/L⁴ + σ²/(b L⁶) + exponentially small terms,
    4πb C = −3/2 + ∫₁^∞ (1+t)[Θ(t)−1] dt.

I checked the sign independently by grouping one block into square shells of radius j=max(|n₁|,|n₂|). Put a=2π/√3. At j=1 there are six contributions exp(−a) and two exp(−3a). Each of the 8j outer sites has n₁²+n₁n₂+n₂²≥3j²/4 by completing the square. For q=exp(−3a/4), the sum at j≥2 is at most 16q⁴/(1−1.5q⁵), by the ratio of successive bounds. This gives a one-block theta value below 1.160. Since the nonzero six-dimensional minimum exponent is a, the positive integral is bounded by (1.160³−1)(2/a+1/a²)<0.353. This excludes zero with ample margin. A scalar sum of the folded exponential series, keeping each block coordinate from −5 to 5, gave bC≈−0.0936245 as a numerical check. The shell inequality supplies the proof.

For the energy-dependent denominator use the exact identity

    [J_L(E)−J_L(0)]/E = S[f²/(K(K−E))] → K₂,
    K₂ = ∫ d⁶k/(2π)⁶ f²/K² = 1/(128π³ b² σ²).

Indeed the contribution below physical momentum ε to the sum is O(ε²) uniformly at large L, from the O(j⁵) shell count and the bound K⁻². Outside that ball convergence follows from ordinary Riemann sums and the Gaussian tail. This justifies the note's O(L⁻¹²) error in E without differentiating an asymptotic remainder. It also identifies the first term hidden inside that error:

    E = A/L⁶ − A² C/L¹⁰ − A²(σ²/b + A K₂)/L¹² + o(L⁻¹²).

The positive coefficient −A²C cannot be cancelled by changing the range at fixed finite negative A. A counterexample to the stronger inference about the whole curve is immediate. Hold μ,A fixed, choose two different positive σ, and set g=(1/A−J∞)⁻¹ for each. Both attractions are subcritical. The quantity σ²/b+A/(128π³ b² σ²) strictly increases with σ for A<0. The spectra and endpoint work therefore differ at order L⁻¹². An independently specified range suffices to resolve this ambiguity. Neither example recovers the target's missing L⁻¹⁰ term. The free limit A=0 is the trivial constant clock.

## Observable and verdicts

With m=3μ and Vₜ²=−2A/m the target fixes the L⁻¹² coefficient at 3A²/(2m) and has no L⁻¹⁰ term. In a reversible change from L to 2L at fixed occupation the difference between model and target excess work is (2⁻¹⁰−1)(−A²C)L⁻¹⁰+O(L⁻¹²), negative for sufficiently large L. A physical phase reference is needed for spectroscopy between number sectors. Adding λL³ to the energy of *every* sector changes neither the gap nor the subtracted work, while adding energy density λ and pressure −λ in a minimally coupled covariant realization. This explicit ambiguity prevents extraction of the absolute cosmological stress from the work measurement.

* **Empirical viability.** No box observation or cosmological likelihood was evaluated. The mismatch is analytic and conditional on the large-cell preparation. It does not classify the cosmology against data.
* **Predictive superiority.** There is a prospective, calibrated sign and coefficient discriminating two proposed box spectra. GR with the same flat physical box, microscopic Hamiltonian and state gives the same spectrum. Predictive superiority over that baseline is a tie on this domain.
* **Explanatory superiority.** Unsupported for this mechanism. Free kinetics, Bose statistics, coupling, range, fixed occupation, boundary and reference are supplied on both sides. Threshold scattering can supply the leading scale. It neither derives the exact clock law nor identifies a physical cosmological cell or vacuum prescription.

**Prior art and publication.** Tan derives the three-boson finite-box expansion through L⁻⁷. Wang and Tan connect the hypervolume to the leading shift at negligible pair scattering. Zhu and Tan explicitly map a pure short-range three-body interaction to a six-dimensional relative problem and derive higher-dimensional finite-volume quantization, including a regularized lattice constant in Eq. (15). Their hypercubic constant cannot simply be substituted for the oblique relative-momentum lattice here. I found no explicit evaluation for this Gaussian, lattice and off-resonant L⁻¹⁰ clock comparison in those papers. Retain the signed calculation as a scoped obstruction. There is no basis here for priority on the scattering method or a separate cosmological publication claim. [Tan](https://arxiv.org/abs/0709.2530) · [Wang and Tan](https://arxiv.org/abs/2103.13869v2) · [Zhu and Tan](https://arxiv.org/pdf/1905.05117)

**Distinct foundation to test.** For the outstanding absolute-stress and acceleration question, induced gravity on a codimension-one brane in an infinite bulk changes the gravitational response itself. Its crossover scale has an independent short-distance gravity interpretation. A bounded test would hold the induced and bulk Planck scales, embedding branch and bulk preparation fixed, vary spectator radiation on the same material-volume slice, and ask whether the crossover can produce the restricted dark contribution independent of radiation. Deffayet's flat-brane junction equation has a branch term proportional to H/r_c, providing a direct discriminator before any fit. Even success on the background would leave the clock normalization open. [Dvali, Gabadadze and Porrati](https://arxiv.org/abs/hep-th/0005016v2) · [Deffayet](https://arxiv.org/abs/hep-th/0010186v2)

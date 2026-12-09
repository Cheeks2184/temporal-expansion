# Can a massive transition supply the restricted proper clock?

**LV1/D47.** Test the massive-seed possibility left by the [conformal ring](291-deformed-ring-spectrum.md). Compare a physical zero-momentum transition and the gravitating energy under adiabatic isotropic expansion in fixed ordinary units. A nonzero limiting gap and an increasing proper rate are necessary. The target also fixes the first correction at large volume. Grant GR the identical ring, degrees of freedom, state, bulk subtraction and embedding.

## A mass calibration with either slope

Use one periodic free real scalar of mass m>0 on a ring, optionally accompanied by N_f periodic free Majorana spectators of the same mass, with the same spin structure in both states. These are fermion fields on a spin circle, with no projection onto the Hilbert space of a bosonic Ising model. The clock couples to the scalar zero mode, joining the vacuum and a one-boson state at rest while preserving fermion parity. Assume access to this transition continues on the branch studied. A transition matrix element at strong deformation would require a separate readout model. Put ℏ=c=1, subtract the infinite-line vacuum density once for all levels and let L denote seed circumference. Each matched Majorana oscillator has the opposite vacuum energy from the corresponding real scalar oscillator. The two seed levels are

    C(L) + j m,     j=0,1,
    C(L) = (N_f−1) A(L),     A(L) = (m/π) Σ_{n≥1} K₁(nmL)/n.

The scalar term follows by subtracting the momentum integral from half the periodic frequency sum and Poisson summing; the fermionic sign follows from the anticommutator in the oscillator Hamiltonian. For L>0 the Bessel integral K₁(z)=∫₀^∞ exp(−z cosh u) cosh u du shows that A is positive, decreasing and strictly convex. [Pawellek, continuum limit](https://arxiv.org/abs/1303.4708) · [Klassen and Melzer, finite-circle fermion sectors](https://arxiv.org/abs/hep-th/9206114v2)

For a positive stress-determinant deformation t of dimension length squared, the regular zero-momentum level satisfies E_j=C(L_j)+jm, L_j=R+tE_j, with R the actual proper circumference. The coupling deforms the *whole* seed. Its characteristic equation is exact for the stated two-dimensional energy levels. On the common branch connected to large R, L>0 and 1−tC′(L)>0. The function L−tC(L) is strictly increasing there, so L₁>L₀. Consequently

    ω = E₁−E₀ = m+C(L₁)−C(L₀),
    dE_j/dR = C′(L_j)/(1−tC′(L_j)).

The last fraction is an increasing function of C′ on this branch. A scalar alone has increasing concave C, hence ω>m and ω′<0. A matched pair has C=0, ω=m and ω′=0. With two periodic Majoranas, C is decreasing and convex. Then 0<ω<m and ω′>0. This last sector is a counterexample to extending the conformal-ring sign obstruction to all massive rings. Positivity of ω also follows from L₁−L₀=tω. Adding the spectators changes the seed theory; its full spectrum participates in the deformation. [Smirnov and Zamolodchikov, zero-momentum flow](https://arxiv.org/abs/1608.05499v2)

## Compare the approach to the gap and the complete stress

On each large-R branch, L_j=R+tjm+O(exp(−mR)/√R). The leading Bessel asymptote gives, for N_f≠1,

    ω−m ∼ (N_f−1) sqrt(m/(2πR)) exp(−mR) [exp(−tm²)−1].

For one comoving ring of fixed winding in a cubic cell, V∝R³. The restricted proper rate is z=1/sqrt(ℓ²+b²W₀²/V²). Even if an independent calibration gives ℓ⁻¹=m, its first correction is −m b²W₀²/(2ℓ²V²), algebraic in R for bW₀≠0. Neither the flat nor the increasing massive gap matches the target on an open interval of their real analytic large-R branch. A comparison over a finite noisy range would need a stated precision and is a different test.

For a stationary state in a single wound direction, variation of −∫dτ E_j(R) gives ρ=E_j/V and p_parallel=−R E_j′/V. Equal populations in three orthogonal directions give the mean pressure p=−R E_j′/(3V) per ring, with the energies and stresses added. In the N_f=2 example that passes the rate-sign test, both energies are positive and both derivatives are negative. Hence ρ+3p>0. A common positive string tension σ added after the deformation contributes σR to the energy, and cancels from E−R E′. It cannot repair this active-mass sign. The N_f=1 excited state gives dust under this embedding. Counting the transition difference alone as the gravitating energy would omit the vacuum response.

An extensive seed counterterm λL instead changes the characteristic before deformation. For 1−tλ>0 its large-R effective length is (R+tjm)/(1−tλ) up to exponentially small terms. The gap tends to m/(1−tλ) with exponential corrections or is constant at exact cancellation. Its absolute calibration now spends λ as well. A four-dimensional vacuum density contributes separately and is allowed.

**Assessment.** This is a conditional spectral and stress obstruction for the stated free seeds, regular branch, fixed occupations and embedding. It establishes no instability or exclusion for the original scalar cosmology. The mass, matched field content, boundary and spin conditions, deformation scale, vacuum term, embedding, occupation and readout are common inputs. GR reproduces both signs and the same obstruction. There is no empirical comparison or predictive superiority here. Matching a spectroscopic limit supplies a physical mass only if an independent theory identifies the transition with the clock. Explanatory superiority from this identification is unsupported. Massless interacting modes can change finite-size corrections and require a separate stress calculation.

The [independent referee](../reviews/2026-12-09-transfer/massive-ring-clock.md) tested an antiperiodic spin sector as a control and independently evaluated the levels. With a linear seed shift λL one has E−RE′=(C+jm−LC′)/(1−t(λ+C′)). For C=A the numerator stays positive, so the active-mass obstruction persists on the regular branch even with this shift. Ring populations require homogeneity or spatial averaging to source an FLRW background.

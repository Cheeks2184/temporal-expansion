# Does a calibrated three-particle threshold predict the next clock term?

**LV1/D47–D48.** A periodic cell containing three particles with no pair forces can have a rest-energy shift proportional to L⁻⁶. Its coefficient can be fixed by scattering in infinite volume. Test the [next coefficient criterion](244-finite-cell-charge-gap.md) with one independently specified class of translation-invariant Hamiltonians. Give the candidate a physical cubic cell of side L, a vacuum-to-three phase reference and exactly three equal-mass bosons. A nonzero intervening power rules out its exact clock law on the large-cell tail even if the mass and leading coefficient agree. No cosmological fit or parameter scan enters the test.

### A threshold amplitude and its finite-volume level

Use ℏ=c=1, particle mass μ>0 and total momentum zero. The three individual momenta are p, r and −p−r. Set Q(p,r)=2(p²+r²+p·r)/√3, b=√3/(2μ), so bQ is their total nonrelativistic kinetic energy. A pure three-body separable interaction has matrix elements g f(k)f(k′)/L⁶ between ordered plane waves, where k=(p,r), f=exp(−σ²Q/2), σ>0. It acts only when all three particles are close in its incoming and outgoing relative coordinates. This Gaussian nonlocal potential is symmetric under permutations and leaves all one- and two-body sectors free. The symmetric vector f couples to the constant orbital, so the eigenvalue from this vector is present on the bosonic subspace with the same unrestricted momentum sum. The rank-one interaction is an exactly soluble model of scattering. It supplies its coupling and range independently of the cosmological target. Periodic boundaries, particle-number conservation and a choice of transition readout are separate inputs. Separable kernels and the leading three-body threshold shift are established. [Yamaguchi](https://doi.org/10.1103/PhysRev.95.1628) · [Wang and Tan](https://arxiv.org/abs/2103.13869v2) · [Finite-volume levels through order L⁻⁶](https://arxiv.org/abs/1902.01111)

Let J∞ be the integral of f²/(bQ) in d⁶k/(2π)⁶. Fix an attraction g<0 with 1+gJ∞>0, away from the zero-energy resonance. The infinite-volume secular equation then has no negative-energy pole. The zero-momentum threshold T-matrix in this normalization is A=g/(1+gJ∞)<0. In the finite box separate the free zero orbital in the secular equation. For the level E below the free threshold it gives

    E = L⁻⁶ / [1/g + J_L(E)],
    J_L(E) = L⁻⁶ Σ_{n∈ℤ⁶, n≠0} f(2πn/L)² / [bQ(2πn/L)−E].

The negative rank-one perturbation of a positive operator has at most one negative level, and the expectation in the zero orbital is negative. For E<0, J_L(E) ≤ J_L(0) → J∞. Hence the denominator stays negative and bounded away from zero for all large L, and E=O(L⁻⁶). Replacing J_L(E) by J_L(0) costs O(L⁻⁶): the difference is bounded by |E| times the sum with squared free denominator, which stays bounded. Indeed Q is comparable to |k|², and shells with integer radius j contain O(j⁵) sites. Their weighted sum is bounded by a constant times L⁻² Σ j exp(−c j²/L²).

### The signed correction

The form Q on ℝ⁶ has determinant one as a matrix. Its three two-dimensional blocks have diagonals 2/√3 and off-diagonal 1/√3. Reversing one coordinate in each block gives the inverse matrix. Thus Θ(t)=Σ exp(−πtQ(n)) obeys Θ(t)=t⁻³Θ(1/t) by Poisson summation. Integrating the Gaussian in the free denominator gives exactly

    J_L(0)−J∞ = L⁻⁴/(4πb) ∫_{4πσ²/L²}^∞ [Θ(t)−1−t⁻³] dt.

Near zero the integrand is −1 up to an exponentially small term times t⁻³. Replacing the lower limit by zero therefore costs O(L⁻⁶) in J. Denote the full integral divided by 4πb by C. Folding the integral at one gives

    4πb C = −3/2 + ∫₁^∞ (1+t)[Θ(t)−1] dt < 0.

For a direct sign check the minimum nonzero Q is h=2/√3. Each two-dimensional theta block at t=1 has the central nine-site contribution 1+6 exp(−πh)+2 exp(−3πh). Outside this square, Q(i,j)≥(i²+j²)/√3. Bounding either coordinate tail by a geometric series gives a remainder at most 4 exp(−4d)/(1−exp(−5d)) times [1+2 exp(−d)/(1−exp(−3d))], with d=π/√3. The block is less than 1.17, so Θ(1)−1<1.17³−1. For t≥1, multiply this bound by exp(−πh(t−1)); the integral is at most (1.17³−1)[2/(πh)+1/(πh)²]<0.39. This sign proof needs neither a fitted coefficient nor a finite lattice truncation.

Expanding the secular denominator now gives E=A L⁻⁶−A² C L⁻¹⁰+O(L⁻¹²). The positive intermediate coefficient survives at every fixed subcritical g<0 and σ>0. It arises from the discreteness of six relative momentum components after the infinite-volume scattering amplitude has been fixed. Taking only the derivative at g=0 would miss it.

### Physical comparison

The vacuum-to-three transition is Δ=3μ+E in this number-conserving Hamiltonian with an external phase reference. With m=3μ, matching its leading term fixes Vₜ²=−2A/m from threshold scattering. The restricted rate m/(1+Vₜ²/L⁶)¹ᐟ² has zero L⁻¹⁰ coefficient and requires 3A²/(2m) at L⁻¹². At fixed occupation the excess work done on the sector from L to 2L consequently differs from the matched target by (2⁻¹⁰−1)(−A²C)L⁻¹⁰+O(L⁻¹²). The work comparison uses endpoints and needs no differentiated error estimate. At g=0 both curves are constant when Vₜ=0. A resonance, pair forces, another cell shape or additional coupled channels change the calculation.

**Judgments.** The model gives a finite microscopic mass and a threshold amplitude that fixes the putative transition volume at leading order. Mass and threshold amplitude determine excess work through L⁻¹⁰. Two interactions with those same values and different ranges give different L⁻¹² terms, as the [independent referee derives](../reviews/2026-12-09-transfer/three-particle-cell.md). Its next term fails the restricted law. GR supplied with the same particles, interaction, state and periodic boundary predicts the same level. This is a test of a proposed origin, with no measured cosmological likelihood and no predictive advantage over the equal-input baseline. A coordinate cell does not prepare a physical periodic spectrum. The construction supplies no relativistic gravitating stress for an array of such cells, no selection of occupation, and no cancellation of a common vacuum energy. Conditional proved-math, supporting corollary.

The [direct spectral replay](../experiments/three_particle_cell.py) sums the discrete secular equation at b=σ=1 and A=−1. The scaled residual L¹⁰(E−A/L⁶) is 0.078000480 at L=8 and 0.093190577 at L=48, approaching the analytic coefficient 0.093624500. Increasing the dimensionless Gaussian energy cutoff from 36 to 46 left the displayed residuals equal in double precision. This computation checks normalization on the oblique lattice.

# Independent review of 667 · Timing cost of a local momentum reading

**LV2/P4 · GPT-6.3 Astra, high effort** · [Note 667](../../research/667-clock-receiver-timing.md) at `ab4d04fde56b9213e0b19e3564a8d47fb02ce460` · [Protocol](../../predictions/clock-receiver-timing.md) at `7a22f45`.

**Accept as conditional proved-math, supporting corollary.** Both registered decisions follow. The challenge is whether one preparation can support either of two alternative single readings with at least 99% success at each time. The time may select the threshold. It cannot select the preparation or a different quadrature. A failure here limits [666](../../research/666-clock-receiver-squeezing.md)'s use as a receiver for the proposed remote effect. Neither timing example gives a calibrated resolution or an optimal tolerance.

## Sign, normalization and domain

In the real orthonormal basis of [665](../../research/665-clock-receiver-quantum.md), set k = L times the physical frequency, q = Q/√L and π̂ = √L Π for each canonical mode. Then [q,π̂] = i and π̂(τ) = π̂(0) cos(kτ) − kq(0) sin(kτ). Thus [π̂(0),π̂(τ)]/i = **+**k sin(kτ). The homogeneous momentum is constant, contributes to both widths and drops out of the commutator and difference. A classical displacement changes only the means. A momentum plateau with a buffer wider than the largest elapsed light travel distance and zero initial field difference gives the claimed shift by the wave equation's domain of dependence.

Write C for the commutator divided by i. The zero extension has weak gradient in L² because the trace vanishes. Parseval gives Σwⱼ² = 1 and Σk²wⱼ² = 3π², hence Σkwⱼ² ≤ √3 π. Both quadratures have square-summable oscillator coefficients. One can take the commutator as the symplectic form in the Weyl relations, or first compute on a finite-particle core with a Schwartz zero mode. For regular Gaussian marginals with finite widths the two-variable covariance obeys σ₀στ ≥ |C|/2 by positivity of the centered two-observable Gram form. This only needs the vectors obtained by applying each observable separately. It avoids assuming the state is in the domain of both operator products or that arbitrary Gaussian inputs have finite total energy. Correlations, including those with the homogeneous momentum, cannot lower this product bound.

In complex Fourier notation the translated gradient pairing has multiplier k² exp(i **k**·τ**n**). Averaging gives k² sinc(kτ), including the vanishing zero contribution. The summable majorant is k²|wⱼ|². This also explains why termwise higher Taylor coefficients would be unsafe. Across a face the normal derivative jumps, so the extended w fails to be H² and its fourth spectral moment diverges.

## Independent enclosure and decision

For h = τ**n**, the cube's symmetric difference with its translate has volume 2[1−∏(1−|hᵢ|)] ≤ 2√3 τ. Periodic copies do not interfere on this interval. On the overlap the line segment stays inside the cube and the Hessian's Frobenius norm is at most 3√8 π². Outside the overlap only one gradient contributes, with square at most 24π². Subtracting half the squared translation difference from 3π² gives

    C/τ ≥ 3π² − 36π⁴τ² − 24√3 π²τ > 29.19     (0 < τ ≤ 0.001).

The earlier 6τ volume bound gives about 28.895 at the endpoint and indeed fails to certify 29. The correction works. No cancellation of large oscillatory sums is needed.

Using [534](../../research/534-acoustic-phase-band.md)'s rounded inputs, M/H ≈ 1.691 × 10⁶⁰. At x = 10⁻¹² the full ceiling EL = 3(M/H)²x⁴ ≈ 8.58 × 10⁷². The stipulated shift has |Δ|L² ≈ 1.284 × 10⁻³¹, giving s ≈ 9.37 × 10⁻³² after the cube integral. These are dimensionless. For equal prior probabilities and identical Gaussian noise under both displacements, the midpoint maximizes success separately at each time. Since Φ(2) < 0.99, success at both requires

    29τ/2 ≤ σ₀στ < s²/16 < 6.25 × 10⁻⁶⁴.

At τ = 10⁻⁴⁰ the left side is 1.45 × 10⁻³⁹. Even the weaker necessary condition τ < s²/232 only applies in the short interval established above. It says nothing about later recurrences. A state focused at one instant can have a broad distribution at the other. There is no sequential measurement or backaction argument here.

## Finite-energy witness

For the annihilation coefficient dⱼ of the difference, weighted Cauchy–Schwarz bounds its squared action by EL Σ|dⱼ|²/k ≤ (EL/2)τ² Σk²wⱼ². The creation term adds Σ|dⱼ|² ≤ τ Σk²wⱼ² because |exp(iu)−1|² ≤ min(u²,4) ≤ 2|u|. Both inequalities apply to every spectral tail with the corresponding tail sum, proving norm convergence on the witness. Centering can only decrease the norm of each term on the state. This controls the standard deviation of the difference and hence the change in width, without assigning a single frequency to the squeezed combination.

At τ ≤ 10⁻⁸⁰ the two squared-norm contributions are D < 1.49 × 10⁻⁸⁶ and Σ|dⱼ|² < 2.97 × 10⁻⁷⁹. The sum of square roots √D + √(D + Σ|dⱼ|²) is below 5.46 × 10⁻⁴⁰. The initial width from 666 is at most √[(1 + 3π²/2)/(EL)] < 1.41 × 10⁻³⁶. Even after drift the midpoint argument exceeds 28,000. Using the full ceiling in the drift estimate is conservative for the half-budget input. These are analytic checks with rounded arithmetic. I ran no numerical jobs and inspected no sky data.

## Prior art, scope and relevance

[Robertson](https://doi.org/10.1103/PhysRev.34.163) supplies the variance inequality. [Roy](https://arxiv.org/abs/1711.10261v5) treats correlations and contractive states in oscillator and free-mass monitoring. [Dwyer et al.](https://doi.org/10.1364/OE.21.019047) investigate squeeze-angle fluctuations in optical readout. These precedents cover the underlying uncertainty and phase sensitivity. I found no matching cube-specific infinite-mode enclosure in those sources. Retain the result for its test of the proposed instrument, with no general novelty claim for the uncertainty mechanism.

A non-Gaussian distribution can have large variance from rare tails. The variance argument alone cannot settle its reliability. A possible follow-up for **single thresholds** would test interval concentration using [Donoho and Stark](https://doi.org/10.1137/0149053). For two translated laws the excess of threshold success above one half equals half the common probability in an interval of length s. This suggests testing simultaneous 98% concentration for the canonical pair at the two times. Arbitrary decision sets require separate analysis. This suggestion lies outside the registered Gaussian decision.

- **Empirical viability remains open** against flat ΛCDM. The free static control supplies no measured source, noise model, clock calibration, bandwidth or dynamical gravitational transfer.
- **Predictive superiority is unsupported.** Any account given the same free field and imposed shifts ties both decisions. No withheld observation was tested.
- **Explanatory superiority is unsupported.** Both sides receive the torus, free massless scalar and canonical commutators, smearing, common Gaussian preparation, displacement, time information, decision rule and benchmark scales. GR with these same test-field inputs recovers the bound and witness without the compact law. The compact model still owes a source and physical preparation, and the calculation derives no cosmological scale or vacuum prescription.

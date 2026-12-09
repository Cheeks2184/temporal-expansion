# Does flatness of the paired vacua fix the energy of a wall between them?

**LV1/D49.** In [the exchanged vacuum sectors](302-exchanged-gauge-vacua.md) a sign reversal cancels the total superpotential and its first derivatives on a shared stationary branch. The [registered comparison](../ROADMAP.md) at b574d9d asks whether the same cancellation, measured particle gaps and elementary wall tensions calibrate another physical energy scale. Use a weakly coupled two-field model to allow arbitrary complex trajectories in the wall interior. This is a counterexample test of an inference from endpoint data.

## Fixed inputs and two admissible metrics

In four-dimensional N=1 theory let A,B be chiral fields of mass dimension one, with superpotential W=f(A)−f(B), f(z)=λ(v²z−z³/3), λ,v>0. Imposing the exchange with an R transformation that flips W permits the following two Kähler potentials. Write F=f/(λv²), h=F′, ε>0 dimensionless, s=+1 or −1, and take

    K_s=|A|²+|B|²+2ε [Im(F(A)+sF(B))]².

The last term is ε|F(A)+sF(B)|² plus a holomorphic term and its conjugate. Its metric is the identity plus the positive rank-one form ε|h(A)dA+s h(B)dB|². It is nonsingular on the entire complex field space. The addition and its first derivatives vanish on the real plane. No claim about the quantum consistency of gauging the exchange is needed for this classical comparison.

At (−v,−v) and (+v,+v), W and dW vanish, h=0, and both metrics are the identity. The paired states are supersymmetric Minkowski vacua of the classical two-derivative supergravity action with either K_s, zero superpotential contact and no other sources. Both have K_s=2v² there. Their rigid particle masses are 2λv; in the stated supergravity embedding the common multiplicative mass factor is exp(v²/M²) for reduced Planck mass M. The equality of endpoints survives that embedding. Below we measure planar tensions in the rigid limit M→∞. The self-gravitating wall would require different boundary and metric equations. [Rigid wall charge](https://arxiv.org/abs/hep-th/9706141) · [Gravitating wall conditions](https://arxiv.org/abs/hep-th/9201007)

Let Δf=f(v)−f(−v)=4λv³/3. An elementary wall changes just one field while the other stays at a critical point. The gradient flow leaves this line invariant since the stationary field has both h and f′ zero. The real changing field obeys dz/dl=f′(z)/(1+εh(z)²) with the appropriate supersymmetry projection for that constituent; l is proper transverse distance. Each tension is exactly 2Δf by the rigid Bogomolny bound, in either metric. The endpoints and the sum 4Δf of the two constituent tensions therefore coincide across the comparison. The combined wall has ΔW=0.

## The infimum over complex profiles

Use the static rigid energy per area ∫dl [‖Φ′‖²_g+‖dW‖²_(g⁻¹)] for Φ=(A,B), with the two paired endpoint values at l=±∞. For s=+1 introduce the comparison function Z=f(A)+f(B). Its role is only to bound the energy. For a covector t=(t₁,t₂), the inverse-metric norm is its Euclidean norm squared minus ε|t₁ conjugate(h(A))+s t₂ conjugate(h(B))|²/D, where D=1+ε(|h(A)|²+|h(B)|²). Subtract the inverse norms for dW and dZ, writing f′=λv²h. This yields everywhere on complex field space

    ‖dW‖²_(g⁻¹)−‖dZ‖²_(g⁻¹)
       = 4εs (λv²)² |h(A)|² |h(B)|²/D.

For the plus metric the difference is nonnegative. Completing the square for Z bounds the true energy below by 2|ΔZ|=4Δf for every profile. Placing the two exact elementary walls an increasing distance apart gives a sequence approaching this bound. Equivalently one can truncate their exponentially small tails near the intermediate critical point, connect to that constant over fixed buffers and take the truncation length to infinity. Thus the infimum is 4Δf; its attainment by a localized composite is unnecessary.

For the minus metric take the real trial path A=B=z. Its kinetic norm is 2(z′)², and its potential is 2f′(z)²/[1+2εh(z)²], since the superpotential gradient is in the antisymmetric direction. The monotone profile z′=f′(z)/√(1+2εh(z)²) has the required asymptotic limits and gives

    tension = 4 ∫₋ᵥᵛ f′(z)/√(1+2εh(z)²) dz < 4Δf.

This strict upper bound on the infimum suffices. No global minimizer or fluctuation stability is asserted for the trial wall. Both theories use the same dimensionless ε and physical gap and constituent calibrations. Their dimensionless ratios of the infimum to the sum of the measured constituent tensions differ. The off-diagonal kinetic interaction is an independent physical input. Coupled and marginally bound walls have earlier examples; the comparison here keeps the same holomorphic function, elementary charges and endpoint metric while bounding the full complex-profile infimum. [Shifman and Voloshin](https://arxiv.org/abs/hep-th/9709137)

**Judgments.** Vacuum cancellation plus these spectroscopy data do not fix the composite wall scale. The rigid material measurement and the flatness of the matched static endpoints have different domains of validity. Conventional supersymmetric matter and its matched Einstein supergravity embedding give exactly the same outputs when supplied the same two fields, λ, v, Kähler metric, contact, exchange, and boundary sector. Neither metric has been derived from independent ultraviolet physics. A connection to a rolling cell would additionally require a cosmological material state and a stress coupling. No empirical or predictive superiority over ΛCDM follows. An independently fixed metric and a demonstrated transfer of the wall scale to the lapse law could reopen the explanatory question.

The [independent referee](../reviews/2026-12-09-transfer/crossing-wall-and-publication.md) checked the unrestricted bound in the plus metric and the concatenated-wall limit. At ε=1 the minus-metric trial wall has energy 0.66846114 times the sum of its two elementary tensions. This value is an upper bound on the physical infimum.

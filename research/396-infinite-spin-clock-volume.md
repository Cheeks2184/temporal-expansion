# Can an infinite set of free volume modes supply the rolling history?

**LV1/D47.** The test specified at ead5e1d allows a countable collection of independently populated isotropic group-field condensate modes. The question is exact agreement on an open relational-clock interval. A finite sum of growing exponentials cannot diverge at finite relational time. An infinite sum can. A conclusion drawn just from a finite-spin future limit would miss this possibility. [Gielen's spin-dependent solutions](https://arxiv.org/abs/1604.06023v2) · [Condensate bounce and scalar momentum](https://arxiv.org/abs/1602.05881)

Let σⱼ=Aⱼ exp(mⱼφ)+Bⱼ exp(−mⱼφ), with positive real mⱼ≥m₀>0. Exponents may have no upper bound. Take positive volume eigenvalues vⱼ and W=Σvⱼ|σⱼ|² finite on an open interval. The ordinary free scalar φ is canonically normalized. Its proper momentum Π=ΣQⱼ is finite, defined by the same state and positive after choosing orientation and units ℏ=1. Here Qⱼ=Im(σⱼ*σⱼ′) is constant. Any nonzero Qⱼ requires both Aⱼ and Bⱼ to be nonzero. Zero-volume modes carrying the entire clock, a separately imposed external clock, interactions and imaginary growth exponents are outside this model.

With the same physical cell and ordinary scalar kinetic energy, the target volume V solves

    (V′/V)² = 12πG + (24πG/Π²) V² K/√(V²+U²).

Use the positive expanding branch, K,U>0. Its analytic solution extends to every earlier finite φ, and tends to zero as φ→−∞. This follows by separation, since at small V the right-hand side tends to the positive constant 12πG and the scalar-time integral diverges logarithmically. At large V the integral to infinity converges. These statements concern continuation of the analytic target, without assigning empirical validity near a cosmological singularity.

## Does a convergence boundary hide the charged bounce?

Choose φ₀ with φ₀±η inside the common finite interval. Adding W at the two endpoints and subtracting twice W(φ₀) eliminates the constant interference terms mode by mode. The remaining sum is

    2 Σ vⱼ (|Aⱼ|² exp(2mⱼφ₀)+|Bⱼ|² exp(−2mⱼφ₀)) [cosh(2mⱼη)−1].

It is finite. Since mⱼ≥m₀ the bracket is bounded below by a positive number. Thus the two nonnegative exponential series at φ₀ converge separately; the constant series 2Σvⱼ Re(Aⱼ*Bⱼ) converges absolutely by twice the product inequality. The same decomposition holds throughout the interior of convergence. The positive-exponent series is analytic for all φ<φ₀ by exponential domination on compact subintervals.

Suppose W=V on an open interval and the negative-exponent series has a finite left endpoint L. Subtract the positive-exponent series and the constant from V to obtain a function analytic through L. By uniqueness it equals the negative-exponent series on (L,φ₀). Write that series as Σbⱼ exp(−λⱼφ), with λⱼ=2mⱼ and bⱼ≥0. All sign-corrected nth derivatives increase as φ decreases. Monotone convergence from the right to L gives

    Σ bⱼ λⱼⁿ exp(−λⱼ L) = (−1)ⁿ f⁽ⁿ⁾(L) ≤ C n! R^(−n)

for some C,R>0 by analyticity of the subtracted target f at L. Summing the nonnegative exponential expansion at any 0<ε<R gives convergence even at L−ε, a contradiction. This is the positive-coefficient Laplace transform boundary argument applied to the spin distribution. It does not exchange a signed divergent interference sum with a derivative.

Consequently exact agreement extends throughout the target's past continuation. A spin with Qⱼ≠0 has Bⱼ≠0 and vⱼ|σⱼ|² diverges as φ→−∞. The full volume dominates this single nonnegative term. It cannot tend to zero. An arbitrary finite or countable spectrum in this class therefore fails exact agreement even on an open interval. The usual charged bounce is prior art. Here the positivity argument supplies the missing step from local agreement when the mode sum can have finite singular endpoints.

## A control with finite future scalar time

Take 2mₙ=nλ with λ>0 and assign positive squared amplitudes so vₙ|Aₙ|²=C n exp(−nλφ*) and Bₙ=0. For φ<φ*, W=C z/(1−z)² with z=exp[λ(φ−φ*)]. It has a second-order future pole, which is the power required for a late dust-like expanding volume read by a free scalar. The tower alone has Π=0 and cannot time its own evolution. One additional finite charged mode gives Π≠0 while preserving the pole. It also restores the divergent charged contribution in the past. This example uses a prescribed spin spectrum, its weight distribution and a singular endpoint. It gives no independent derivation of a transition volume, rolling charge, or complete expansion history.

**Reviewed assessment.** The comparison assumes the free mean-field equation, additive positive mode volumes, phases and spin initial data, a clock momentum from the condensate, canonical matter coupling and its proper-time calibration. An equal-input Einstein description supplied the same effective history makes the same homogeneous prediction. Explanatory superiority for this free tower is unsupported, and there is no new empirical or prospective score. A multi-mode interaction that transfers phase charge between spins would invalidate the charged single-mode argument. It requires an independently fixed interaction and an observable identifying the conserved total clock momentum.

The [independent review](../reviews/2026-12-09-transfer/signed-envelope-and-condensate-clocks.md) checks the derivation and the scope of its physical readout.

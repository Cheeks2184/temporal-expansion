# 554 · A sufficient condition for failure of a smooth dust map

**LV2/P2.** [Registration 3d57fc0](../predictions/cold-crossing-risk.md). The slowest-collapse theorem is due to [Bertschinger and Jain](https://arxiv.org/abs/astro-ph/9307033). We need a comparison across expansion histories in growth time. Assume the same periodic irrotational pressureless system as [549](549-all-order-cold-growth.md), a smooth growing branch in the past, and λ≥3/2 until evaluation. This lower bound follows for the smooth examples from [543](543-smooth-second-order.md). No upper bound on λ enters the comparison.

Take any label and define R=J^(1/3) and b=1−R. The Eulerian velocity gradient M along its trajectory has trace θ and traceless part Σ. Taking the gradient of the material acceleration gives

    θ′+(λ−1)θ+θ²/3+tr(Σ²)=−λ(J⁻¹−1),     R′=R θ/3.
    b″+(λ−1)b′=λ F(b)+R tr(Σ²)/3,     F(b)=[(1−b)⁻²−(1−b)]/3.

Irrotationality makes the last term nonnegative. Primes denote d/d ln D. Suppose the positive linear density extrapolated to evaluation at this label is d. With y=D/D_eval the growing boundary gives b,b′=dy/3+O(y²). Compare with a shear-free EdS solution B normalized by any 0<d₀<d. One parametrization, verified by differentiation, is

    d₀ y=(3/20)[6(η−sin η)]^(2/3),
    1−B=(2/9)^(1/3)(1−cos η)/(η−sin η)^(2/3).

From η=0 to 2π, B increases from zero to one (equivalently the positive initial derivative cannot cross zero while F>0). EdS gives (F(B)−B′)′+(3/2)(F(B)−B′)=(F′(B)−1)B′≥0. Thus B′≤F(B) and

    B″+(λ−1)B′−λ F(B)=(λ−3/2)(B′−F(B))≤0.

For sufficiently early finite time b>B and b′>B′. The system in position and derivative is cooperative since F increases. The ordering persists as long as both maps remain smooth with positive R. If d exceeds δc=(3/20)(12π)^(2/3)≈1.68647 choose d₀ strictly between them. B reaches one before evaluation, contradicting a globally regular map with J>0. A different label or another loss of regularity could intervene first. This is a one-sided test. Smaller d gives no protection from shear.

**Judgments.** Conditional proved-math supporting corollary after [independent review](../reviews/2026-12-12-transfer/cold-crossing-risk.md). The obstruction concerns the common growing Newtonian dust approximation, with no independently chosen decaying mode, thermal stress, rotation or force modification. It neither excludes a collisionless continuation nor implies a large error on long wavelengths. The comparison uses the same gravitational law and calibrated growth on both sides and gives no explanatory or predictive ranking.

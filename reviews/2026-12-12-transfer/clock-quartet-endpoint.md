# Independent review of the endpoint kinetic bound

**LV2/P1 and P4 · GPT-6.3 Astra, high effort · 2026-12-12.** Reviewed [712](../../research/712-clock-quartet-endpoint.md) and its [driver](../../experiments/clock_quartet_endpoint.py) at `ad33f63bb0d3a7668b6326eeae116038302b04f4` against [the protocol](../../predictions/clock-quartet-endpoint.md) at its parent `e07058c`. One numerical thread, no sky data. I looked for a normal state evading either raw obstruction at the registered epoch and for a way to decide the filtered control.

**Disposition.** Accept both raw exclusions as conditional proved-math supporting corollaries, with computed conversions. The filtered lower bounds are also correct. I find an explicit filtered state meeting even zero overshoot below the unit budget. This additional construction is a reviewer proposal for independent checking before promotion. It does not constrain the raw field.

## Attempts to defeat the two lower bounds

Use real modes orthonormal in spatial average. A sine and cosine pair contributes twice its squared gain to the pointwise squared coefficient norm, exactly the signed count. No homogeneous oscillator remains. In units of D and μ each mode pair of coordinate and rate has bracket iβ with β=5H/(μ²L³). At a given point a common orthogonal rotation of coordinates and rates aligns both with one axis. Thus γ=βΣW². This uses the prescribed regular full-line representation with Z=1. In [165](../../research/165-restricted-early-interactions.md) integration of the increasing radiation history gives the leading D, without mandating any restriction on the quantum state.

* Concentrating the violation in rare configurations or a small part of the box cannot evade the integrated forms. For each configuration the signed spatial mean of X is one, so the mean absolute moment is one plus twice the negative moment. Tonelli therefore supplies the integrability needed even for mixtures. Finite averaged kinetic form gives a finite directional Sobolev norm almost everywhere. At zero overshoot, extension by zero through X=0 forces zero trace fiberwise. This uses no half-line momentum observable.
* For the relaxed test the auxiliary potential is X+9X₋. The left decaying solution has derivative factor −2 and energy argument −e/4. The right derivative minus left derivative is negative, so the delta term in minus the second derivative is positive. Independently evaluating the matching determinant at 38 decimal digits with mpmath gives a normalized jump −0.356901534021199 and a nodeless matched eigenvalue about 1.63927565285. The weaker 1.5 suffices. For the hard wall I get 2.338107410459767. Optimizing a **common** slope gives s=(2e/(3M))³γ² and the reported 4e³γ²/(27M²). This neither assumes translation invariance nor requires saturation at different sites.

I replayed `python -m experiments.clock_quartet_endpoint` and separately summed triples 0≤a≤b≤c≤63 excluding the origin, multiplying by distinct permutations and two signs per nonzero coordinate. I used integer squared weights with denominator 64⁶ for Fejér and summed radial lengths with math.fsum. At h=11.80 the results are

| Gains | ΣW² | γ | Massless ⟨Y²⟩ | Lower bound, zero | Lower bound, .01 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Raw | 2048382 | 6.055684812 | 3.994347601 | 69.44102583 | 15.43275757 |
| Fejér | 77699.744213 | .229705768 | .080133431 | .09991562 | .02220551 |

The raw equality edges are 5.82030825 and 7.47838957, so the rounded-up sufficient exclusions are safe at fixed n and epoch. Each real oscillator supplies |k|/4 of kinetic energy. The relaxed free excitation bound in units μ² is 15.43275757/2−3.99434760=3.72203118, subtracting the full zero-point energy and using nonnegative gradients. The kinetic lower bound divided by the plateau is 4.23629×10⁻⁵⁵. This small *lower* bound supplies no upper control on gravitation. The driver checks the benchmark regime only. Its assertions should not be used as a general scan in h.

## A filtered countercheck at the same epoch

The inequalities alone leave feasibility open. The following trial wavefunction resolves the filtered control within the stated finite model. Let ξ be the real mode coordinates in units of D, let φⱼ be the real basis above, and set S=ΣWⱼ²>77000, γ=βS<.23. Write

    F(x) = X(x)−1 = Σ Wⱼ φⱼ(x) ξⱼ,
    Y(x) = −iβ Σ Wⱼ φⱼ(x) ∂ⱼ.

Start with the real positive square root G of a product Gaussian density with each coordinate variance σ²/S, σ=.125. At any point F has variance σ². The spatially averaged kinetic form of G is γ²/(4σ²), by Parseval. To enforce exact support, take m=max |F| over a uniform 1024³ grid on the angular torus. Multiply G by χ(m), equal to one up to .90, linear down to zero at .94 and zero thereafter, then normalize.

1. Each coordinate degree is at most 63. By [Bernstein's trigonometric inequality](https://arxiv.org/abs/1903.10801) applied twice, the second derivative on a line has sup norm at most 63² times the line sup norm. Taylor expansion at an absolute maximum to the nearest grid point and iteration over three axes give m≥[1−(63π/1024)²/2]³‖F‖∞>.945‖F‖∞ for nonzero F. Thus X stays positive everywhere on the support.
2. The uncut probability of m>.90 is bounded by 2·1024³ exp(−7.2²/2)/(7.2√(2π)) < .00066 by the Gaussian tail and a union bound. Hence ‖χG‖²>.999. No grid independence is needed.
3. Each grid functional has Euclidean coefficient norm √S, so the Lipschitz cutoff has weak gradient norm at most 25√S. Spatial averaging gives the kinetic norm β(ΣWⱼ²‖∂ⱼψ‖²)¹ᐟ². Since |Wⱼ|≤1, the product rule and triangle inequality bound the **normalized** average Y² by

       [γ/(2σ) + 25γ/√S]²/.999 < .886.

The cutoff is in configuration space and has finite kinetic form. This single non-Gaussian state passes both filtered overshoot budgets. It need not be produced by the cosmology or retain support under time evolution. Using the same procedure with unit gains loses the small γ that made the estimate possible.

## Prior art, relevance and judgments

[Kiukas et al., Eq. (6) and Appendix](https://arxiv.org/pdf/1109.5087) already obtain the same half-line Airy constant 2(e/3)³ᐟ² in an arrival-time problem. [Robinett](https://arxiv.org/abs/0909.2209) treats the bouncer and tilted linear well. [Busch, Lahti and Werner](https://arxiv.org/abs/1312.4392) develop the general ground-energy approach to moment uncertainty. The relevant application here is the fixed-mean spatial test with limited negative part and the raw versus filtered cost. It addresses a preparation premise for the early expansion and merits recording as supporting evidence. No physical cutoff follows.

* **Empirical viability remains open.** The specified raw preparation fails a theoretical budget at one epoch. Neither κ=2 nor flat ΛCDM is tested against a measurement here.
* **Predictive superiority is unsupported.** There is no withheld observable. The matched scalar ties on this canonical test.
* **Explanatory superiority is unsupported.** Prescribe the same radiation metric, volume, homogeneous rate, fixed zero sector, mode algebra, resolution, endpoint distance and overshoot rule to a minimally coupled GR scalar with the same quadratic kinetic term. The entire calculation then goes through without the induced-volume premise. ΛCDM with a vacuum density has no rolling pair to prepare. An independent derivation of the state domain and its controlled stress in the constrained theory would change the relevance of the test.

# Independent review of finite gravitational feedback

**LV2/P1 · Standing radiation trace · GPT-6.3 Astra, high.** I reviewed [702](../../research/702-clock-quartet-gravity.md) at `2587aab7e8a3e0addcb38ae8f6f8b5f3c6aeb85a` against the [benchmark](../../predictions/clock-quartet-benchmark.md) at `7f29a44`. A missing tilt term linear in the metric, an uncontrolled zero mode or an unsuppressed longitudinal component would defeat this step. **Accept the conditional estimate**, supporting proved-math corollary. I assume the dark bound on the entire interval under consideration. It is a bound on the seven selected derivatives of each stress variable of an actual solution. Establishing it and bounding the sampled trace remain separate tasks.

## Normal projections and signs

Use dimensionless proper time and spatial coordinates as in [700](../../research/700-clock-quartet-trace.md), with stress in physical units. Write A = ℋI + L = −K in mixed indices, C = M²E², D for the spatial connection and S for mixed spatial stress. For unit lapse and zero shift I get

    (tr A)′ = −tr(A²) − (energy + tr S)/(2C),
    D_i Aⁱⱼ − ∂ⱼ tr A = −Jⱼ/C,
    A′ + (tr A) A = −Ric⁽³⁾ + S/C + isotropic terms.

Here Jᵢ = −T(n,∂ᵢ) in the unscaled physical coordinate convention of the note. Equivalently use orthonormal components and convert the spatial covector by a G¹ᐟ². The momentum sign also follows from R₀ⱼ = D_i Aⁱⱼ − ∂ⱼ tr A. Differentiating the inverse metric cancels the quadratic matrix term in the mixed evolution. The remaining nonlinear product after TT projection is −(TL)ₜₜ. The linear Ricci projection is +k²Bₜₜ/(2a²) before its minus sign in A′. The trace equation uses the **normal energy**, since radiation has tr S = E_r even with tilt.

For the dark hypothesis use mixed stress or orthonormal stress in the smooth frame given by the symmetric square root of G. Frame conversion conjugates the latter, leaving its homogeneous isotropic part unchanged. There is no source of order background dark pressure times B. Bounding the variation of the raw two-lower-index coordinate stress as though it were the variation of mixed stress would require a separate argument.

Put u = 1+δ and w = p_rest/ρ_r. Perfect radiation gives

    S_r/ρ_r = w I + (G⁻¹j)⊗j/(u+w),
    3w + jᵀG⁻¹j/(u+w) = u.

Thus Π is the trace-free part of the dyad term and its denominator contributes only (3/4)(1−δ) through the required product order. Direct conservation gives

    δ′ = −4uT/3 − tr(LΠ) − D_i(G⁻¹j)ⁱ/a,
    j′ⱼ = −Tjⱼ − (∂ⱼδ/3 + D_iΠⁱⱼ)/a.

In the covector equation (aρ_r)′/(aρ_r) = −3ℋ cancels the background expansion. Metric compatibility removes all connection terms from the divergence of a constant multiple of I. In particular no linear B or L times a background pressure survives there.

## Algebra and error margins

I enumerated the 27 signed subsets including the empty one using [401](../../research/401-early-tensor-exchange.md)'s integer vectors. All momenta differ. Only (+,+,−) gives the receiver momentum. In [699](../../research/699-clock-quartet-launch.md)'s spatial units the seven selected squared lengths are 1,1,1 for singles, 2,1,1 for pairs and 1 for the triple. Each Leibniz term partitions a subset into disjoint factors, with no factorial. No discarded sign can return at higher distinct order. This explains both the product bound in the coefficient sum and the derivative bound on **products**. A trace on a single matrix can cost √3 in Frobenius norm. I retained that factor separately.

For b = 10⁻⁵⁶ and d = 10⁻⁵¹, the inverse perturbation costs at most 2b. The connection costs ≤4b with nonlinear part ≤6b² by the three derivatives in its formula and the spatial multiplier bound 2. In mixed Ricci the two differentiated nonlinear connections, two connection products and raising the linear curvature together cost <10⁴b² even allowing √3 for each internal trace. The stress formula gives ‖Π‖ < 2d². The fluid remainders together cost <100(bd+d²), including differentiating the raised flux. The non-dark geometric errors are bounded by 10⁵b² + 10⁻¹⁰d², including the connection correction to the constraint. A factor ten on 10⁶F/C covers trace, projection and frame factors in each dark source. These estimates leave all five errors below 10⁻⁸⁸.

I checked the following arithmetic with one thread using Python Decimal at 95-digit precision. Positive total enthalpy gives ℋ ≤ 10⁻⁶ and a ≤ exp(0.00005). From [700](../../research/700-clock-quartet-trace.md) I get F ≈ 1.49328 × 10⁻⁶⁶ eV⁴, launch ρ_r ≈ 7.402518828 × 10²¹ eV⁴, F/C ≈ 6.051778 × 10⁻¹⁰⁰ and F/ρ_r < 2.018 × 10⁻⁸⁸ throughout. Compensation therefore gives launch ‖δ‖ < 2.018 × 10⁻⁸² under the hypothesis.

With ε = 10⁻⁸⁸ the following majorants use the looser launch allowance in 702. The pair norms are sums over modes of joint Euclidean norms.

    t = 50(3 × 10⁻¹² d + ε)                         < 1.501 × 10⁻⁶¹
    r = 10⁻⁷⁹ + 50(4t/3 + 2ε)                       < 1.001 × 10⁻⁵⁹
    g = 50(2b² + ε)                                  < 5.001 × 10⁻⁸⁷
    m = 1.001 × 3 × 10⁻¹² r + ε                      < 3.004 × 10⁻⁷¹

Here t bounds the trace, r bounds (δ,√3 j), g bounds (k Bₜₜ/(2a),Lₜₜ) and m bounds the first-row error after rotating each k to axis one. Both propagation blocks have skew-Hermitian off-diagonal couplings. The tensor diagonal is (−ℋ,−3ℋ) and its first forcing is k(BL)ₜₜ/a. Since GL is symmetric, ‖L−Lᵀ‖ ≤ 2b², also controlling the antisymmetric transverse part. The transverse trace costs ≤m. Consequently ‖L‖ ≤ t+3m+g+10b² < 1.501 × 10⁻⁶¹ and ‖B‖ ≤ 100(‖L‖_sup+b²) < 1.502 × 10⁻⁵⁹.

**Continuation.** Start at zero geometric and velocity derivatives and compensated density. On any initial subinterval with the dark hypothesis, a first exit of the four continuous norms contradicts these strict improvements. A later isolated return of dark stress below the cap would not restart the argument. Smooth solutions and their derivatives come from [699](../../research/699-clock-quartet-launch.md)'s fixed positive parameter argument on a buffered slab. The normal geodesic map stays C¹ close to the homogeneous chart on this compact slab for sufficiently small amplitudes, preserving invertibility. This uses neither a synchronous hyperbolicity claim nor a uniform amplitude radius as x tends to zero. The constraint is imposed on solutions, so arbitrary incompatible external stress histories are outside the proof.

## Prior art, relevance and judgments

A search for nonlinear cosmological ADM perturbations with radiation, normal momentum and tensor coupling found [Gourgoulhon, chapters 4–5](https://arxiv.org/pdf/gr-qc/0703035), [Gong et al., equations 16–21](https://arxiv.org/pdf/1706.07753) and the linear synchronous comparison of [Ma and Bertschinger](https://arxiv.org/pdf/astro-ph/9506072). The equations and projections are standard. I found no matching finite estimate for these seven constrained derivatives. It is worth recording because it controls scalar, vector and tensor feedback together in a fixed preparation beyond the ordered limit. The arithmetic is a check of the inequalities, without a formal proof or numerical evolution.

- **Empirical viability.** Open against flat ΛCDM in the early universe. The ideal compensated launch supplies no measured spectrum, thermal matching or independent radiation modes.
- **Predictive superiority.** The same upper bounds apply to a canonical source satisfying the same hypotheses. Equality of bounds does not imply equality of finite readings. The benchmark's absolute 0.001 test still needs the scalar evolution, receiver map and normalized trace. Flat ΛCDM has no matched incident dark polarization.
- **Explanatory superiority.** Unsupported here. Einstein gravity, M, metric coupling, ideal radiation, background bounds, torus, compensation and incident stress budget suffice for the estimate. The restricted theory supplies clock dynamics, winding and charge. A canonical comparator supplies a potential and prepared scalar data. Neither the dark budget, its production mechanism nor either calibrated scale is derived by this estimate.

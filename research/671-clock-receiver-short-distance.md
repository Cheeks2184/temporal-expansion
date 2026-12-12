# 671 · What an unbounded-bandwidth receiver would measure

**LV2/P4.** [Protocol be04e26](../predictions/clock-receiver-short-distance.md). Use the canonical test field of [670](670-clock-receiver-covariance.md). Compare two smooth classical exterior patches at the same T and affine winding coordinates x. Assume the scale factors a₁,a₂ differ there. With the [664 sign](664-clock-receiver-duration.md), such pairs follow for sufficiently small nonzero forcing wherever the smooth dependence and strict causal buffers apply. The field may be evolved from a common Hadamard state in the common past. The comparison is of commuting measurement laws, without assuming unitary equivalence of the two full evolutions on a preferred Fock space.

## Which short-distance normalization?

In either patch use y=ax locally at the chosen instant. The proper normal derivative is V and the canonical momentum per coordinate volume is Π=a³V. For a real smooth nonzero compactly supported function w define

    Z_ε = ε² ∫ ε⁻³ w((x−x₀)/ε) Π(x) d³x,
    C_w = ∫ |p| |ŵ(p)|² d³p / [2(2π)³],

with unnormalized Fourier transform. Then for any state with smooth mean and Hadamard two-point function the mean tends to zero and the variance tends to a²C_w.

Here we use the established Cauchy-data form of the Hadamard singularity, see [Gérard and Wrochna](https://arxiv.org/abs/1209.2604) and [surface expansion](https://arxiv.org/abs/2406.01498). In orthonormal spatial coordinates the leading normal-normal covariance symbol is |p|/2. One way to recover it is to freeze the principal wave equation in normal time. The positive-frequency mode has time derivative −i|p| and squared amplitude 1/(2|p|) by the canonical commutator. Differentiating at both ends gives the stated symbol. The positive-frequency Hadamard factorization fixes this principal symbol, with lower order terms and a smooth remainder. Localization by a cutoff identically one on a smaller patch suffices. A smooth classical force changes only the mean. No pointwise extension of an inverse fourth power is used.

Indeed, the proper-coordinate smearing has width aε and the same unit of integrated weight as w. The leading variance of the smeared V is (aε)⁻⁴C_w by Fourier scaling. The factor ε⁴a⁶ gives the limit above. A localized order-zero remainder contributes O(ε) after rescaling by its L² operator bound, and a smooth remainder gives O(ε⁴). With **fixed proper width** ε and proper derivative V smeared against physical volume instead, the result is C_w in both patches. The material measurement compares the metric to the winding rods. A diffeomorphism changing the coordinate normalization must transform the rods too.

## One sample of the entire local field

Assume Gaussianity for this step. Choose countably many disjoint small balls inside the buffered patch, with distinct centers accumulating inside it. In ball j choose ε_j so the mean magnitude is below 2⁻ʲ and the variance differs from its limit by less than 2⁻ʲ under both hypotheses. Shrink further until the absolute covariance with each earlier variable is below 2⁻ʲ under both. This is possible because each previous support is separated and the equal-time kernel there is smooth, leaving the ε_j² prefactor. Only finitely many inequalities arise at each step. This defines one common countable set of measurements.

All momenta commute. For each Gaussian law the expectation of the average of the first N squared readings tends to a²C_w. Its variance is O(1/N) since the diagonal fourth moments are bounded and the off-diagonal covariances of squares are 2C_ij²+4m_i m_j C_ij for centered covariance C_ij and means m_i. Chebyshev and summability on N=2ⁿ imply almost sure convergence along that subsequence. The limiting values differ, hence these two local probability laws are mutually singular. Already a sufficiently long finite list discriminates any fixed nonzero separation to arbitrarily small error within this continuum model. The argument gives no usable upper frequency or sample count.

**Judgments.** Conditional proved-math supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-receiver-covariance.md). Short-scale noise itself is a ruler in this idealization. This evades [665](665-clock-receiver-quantum.md)'s common-noise hypothesis, without contradicting its displacement result. It costs arbitrarily fine material support, a prescribed classical metric and the free-field ultraviolet singularity. A physical effective theory cannot claim this information from modes beyond its cutoff. The local scalar comparator with a common exterior has no scale difference before contact. Nothing here demonstrates physical detectability, a survey discrepancy or superior explanation.

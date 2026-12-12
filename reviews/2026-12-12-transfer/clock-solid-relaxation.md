# Independent review of 657 · Fast growth in the matched solid

**LV2/P2 · GPT-6.3 Astra, high effort · examined `2a78fa8026dffdeb4a0d70f820f8c94e7c9edbeb`.** I checked [657](../../research/657-clock-solid-relaxation.md) against its [registration](../../predictions/clock-solid-relaxation.md) and the [656 construction](../../research/656-clock-driven-solid.md). **Accept as conditional proved-math, supporting corollary.** A missing scale factor, an unstable spectator unrelated to compression, or loss of the gain on restoring time dependence would have undermined this conclusion. All three checks pass. The result is worth keeping because it limits what the sharp principal example establishes.

## Normalization and history

For one longitudinal label perturbation the exact local density ratio is
√[(1+∂₁ξ)²−a²ξ̇²]. Its expansion cancels the pure squared compression. The trace-free strain has squared norm 2(∂₁ξ)²/3. Sine displacement and cosine scalar amplitudes have equal integrated squared weights. With L=K+4μ/3 the two mode equations are therefore

    ξ̈ + (5H+Ṁ/M)ξ̇ + (L k²ξ + k b·Q)/(a²M) = 0,
    Q̈ + 3H Q̇ + (C+k²/a²)Q + k b ξ = 0.

In x=a_*√M_* ξ the two cross coefficients before the time rescaling are k b/(a_*√M_*) times a_*²M_*/(a²M) and 1 respectively. The change of variables is constant in time. Since M_*/W_*=1−δ², both tend after rescaling to rB. Rounding one axial torus harmonic gives an O(δ) error in δk/(a_*H_*). The friction terms are O(δ) since Ṁ=Ẇ−2v·v̇. The other coefficient changes on each fixed scaled interval are O(δ) by the assumed bounds. The compactness argument takes a fixed finite number of fields and a common smooth target with H_*,W_*>0.

Direct differentiation gives Ṁ=−3H(M+K)+b·v and −dU_q/dt=3Hb−Cv. These recover both identities including the signs of the acceleration terms. Set h=3g_*−4m/3≥d. The limits give B·e=3(l+h), De=3B. In 656, n_*'(q)=−3Hn/v, so the added square contributes +3Hn²A/v to b and +9H²n²A/v² to C. The bare curvature is −3Ḣ. As ε,δ→0, l→0, m→1 and D→9d. The selected wavenumber divided by the bare fixed-density scalar mass √C tends to 1/√2. This mass is a diagonal entry scale, distinct from the frequencies of the coupled modes.

## Trial direction and a spectator challenge

Write u=(1,0), z=(1,−r e/3). Multiplication gives

    S z = r²[z−(1+h)u],
    zᵀS z = −r²(h−r²/9),      |z|² = 1+r²/9.

Thus at r²=9d/2 the lowest eigenvalue is at most −9d²/[4(1+d/2)], verifying the stated exponent. The interval is sufficient. In fact for the sharp one-clock limit det S=−9d²r² at every fixed r>0. This does not locate the upper edge at nonzero ε.

Could a decoupled tachyon account for all the growth in a multiplet? There is a stronger check using **pure initial compression at rest**, Y(0)=u, Y′(0)=0. For orthonormal eigenvectors wᵢ with eigenvalues λᵢ<0 the first identity implies

    |wᵢ·u| = (1−λᵢ/r²)|wᵢ·z|/(1+h).

Consequently Σᵢ (−λᵢ)₊ |wᵢ·u|² ≥ r²(d−r²/9)/(1+3g_*)² = c²>0 in the open band, using 0≤m≤1. In the compression component x(T), negative modes contribute cosh and nonnegative modes contribute cosine with weights |wᵢ·u|² summing to one. Replacing each cosine by 1 costs at most 2 in total. Convexity of s↦cosh(T√s) for s≥0 by its power series gives

    x(T) ≥ cosh(Tc) − 2.

This independent argument excludes a purely spectator explanation. It even avoids selecting initial velocities from the limiting eigenbasis. The ratio of linear density contrasts kξ(T)/[kξ(0)] equals x(T) in this normalization. This strengthening is a reviewer cross-check, separate from the claim submitted for review.

## Finite time and scope

For any fixed gain choose T with strict slack in either bound. The first-order matrices on [0,T] converge uniformly along each convergent subsequence, so the propagators converge by the integral equation and Grönwall's inequality. A sequence failing the gain would have such a subsequence with the same lower bound, a contradiction. The elapsed Hubble fraction is δT. A common amplitude proportional to δ bounds initial gradients and velocities, and a further gain-dependent factor can make the linear amplitudes small. This gives no uniform nonlinear error estimate. No exchange of T→∞ with δ→0 is needed.

The test concerns one family of prescribed-metric matter equations at k/a of order H_*/δ. A fixed cutoff can remove the entire tested range. No uniform conclusion follows at g_*=4/9, for fixed physical k, or for general entrainment, unbounded scaled coefficients, rapid turns or the Einstein constraint system. The principal result of 656 survives. Neither the compact theory nor the scalar of 576 is excluded.

## Prior art and judgments

[Battye and Moss](https://arxiv.org/abs/astro-ph/0703744) derive the role of shear in stabilizing elastic waves. [Afshordi, Zaldarriaga and Kohri](https://arxiv.org/abs/astro-ph/0506663) and [Bean, Flanagan and Trodden](https://arxiv.org/abs/0709.1128) give earlier coupled-matter instabilities. The latter analyze tracking of an effective potential minimum and limits on the unstable range. The useful specialization here is a bound forced by the matched history and shear cap while retaining scalar inertia at a finite ratio to the mass scale in 656. I found no basis for claiming priority for the general mechanism.

- **Empirical viability remains open.** Against flat ΛCDM there is no observed amplitude, measured band or calibrated initial spectrum here. Relative to 656 the principal test alone cannot certify finite-wavelength control.
- **Predictive superiority is untested.** The registered mathematical challenge succeeds. It gives no withheld observational comparison with ΛCDM and no claim that generic cosmological initial data excite this gain below a physical cutoff.
- **Explanatory superiority is unsupported for this replacement.** Grant both descriptions the same expansion and matter history. GR supplied with the same conserved labels, canonical fields, reconstructed energy and shear functions, winding and prepared trajectory reproduces the argument. The replacement derives neither the target history nor its scales. A physical stability claim would require an admissible band, constraint-compatible data and control of the coupled evolution there.

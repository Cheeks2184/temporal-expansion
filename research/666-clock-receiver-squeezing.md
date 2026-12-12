# 666 · A local squeezed reading attains the energy scaling

**LV2/P4.** [Registration 8f877f5](../predictions/clock-receiver-squeezing.md). In the ideal displacement channel of [665](665-clock-receiver-quantum.md), does a loose upper bound merely reflect the use of a global purification? Use standard [single-mode squeezing](https://doi.org/10.1103/RevModPhys.84.621) with a mode chosen for a local momentum reading. Write E for the full registered energy ceiling.

## Local smearing and a nonlocal preparation

Take w equal to the product of √(2/L) sin(πx_i/L) on the three coordinates of the cube, zero outside. It has unit L² norm, integral c L^(3/2) with c=(2√2/π)³, and squared gradient norm 3π²/L². It belongs to H¹ by its zero trace. Thus the observable P=∫wΠ is defined by a limit of smooth compact smearings. With real modes as in 665 let S=Σ k_j w_j² over nonzero frequencies. Then S is finite and positive. The nonzero-mode part of P is √S times the momentum quadrature of

    b = Σ √k_j w_j a_j / √S,    [b,b†]=1.

Squeeze only this mode at the measurement instant, with phase chosen to reduce P variance and all orthogonal oscillator modes in vacuum. The number in b is sinh²r, and the expected free excitation is sinh²r times the mean frequency ω_b=Σ k_j² w_j²/S=3π²/(L²S). This follows by taking each diagonal occupation in the original basis. No assumption that b evolves as an isolated oscillator is made. Set sinh²r=E/(4ω_b). Then the nonzero-mode variance satisfies

    S exp(−2r)/2 ≤ S/(8 sinh²r) = 3π²/(2EL²).

The homogeneous normalized Fourier momentum has Hamiltonian p₀²/2. Choose an independent zero-mean Gaussian wave packet of momentum variance 1/(EL²). Since the homogeneous weight obeys w₀²≤1, the total variance is at most (1+3π²/2)/(EL²). This packet is normalizable and costs at most E/4 for EL≥√2. No restriction on its field variance is needed. The finite gradient norm makes the oscillator preparation energy finite even without a spectral cutoff. This does not guarantee that a physical cutoff or local preparation protocol preserves it.

## Decision

The means are separated by c L^(3/2)|Δ|. Thresholding midway at equal priors gives Gaussian success at least

    Φ(c |Δ| L² √(EL) / [2√(1+3π²/2)]).

At x=HL=10⁻¹² with [534's units](534-acoustic-phase-band.md), EL=3(M/H)²x⁴>8×10⁷². At the stipulated displacement, |Δ|L²=10⁻²⁰ × 3.1√6 (M/H)x⁶>1.2×10⁻³¹. Thus the argument exceeds 30,000, more than sufficient for .99. The budget applies to the common input. Even a classical ±Δ/2 shift on the cube alone costs only Δ²L³/8 per side, negligible relative to the remaining budget. A smooth larger plateau would also fit. The upper and constructive tests therefore locate the large-energy displacement scale for fixed high reliability within constant factors of 1/(L²√(EL)).

**Judgments.** Conditional proved-math supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-receiver-quantum.md). The application assumes a displacement, an arbitrarily prepared squeezed state with known phase and a common instantaneous geometry. It establishes neither that the compact source produces this channel nor that two spacelike patches can use an undiluted mean. A local measurement does not imply local state preparation. No empirical, predictive or explanatory gain follows.

The [independent review](../reviews/2026-12-12-transfer/clock-receiver-quantum.md) points out a preparation cost beyond the registered mean budget. This exact derivative kink at the cube faces produces a divergent third spectral moment of w and infinite energy variance in the squeezed state. A smooth approximation avoids the kink. Compare [distributed squeezed displacement estimation](https://arxiv.org/abs/1711.10459).

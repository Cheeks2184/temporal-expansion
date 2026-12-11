# 492 · What survives a forced density match at a finite launch?

**LV2/P1.** In the [491](491-growing-entropy.md) radiation test limit, replace only d at t=u, 0<u≤1/2, by 3δᵣ/4. Hold all radiation, the metric and the dark velocity fixed at that instant. This is an auxiliary reset at negligible dark gravity. At finite abundance it would require a constraint solve. Decide whether the induced clock error at t=1 vanishes faster than the initial O(u²) mismatch and whether a cancellation makes it identically zero. [406](406-radiation-era-matching.md) treats finite-start perturbations with different normalizations. The normalization here is the actual discrepancy of the regular growing mode per unit initial Ψ.

From 491, −0.1746u² ≥ E(u) ≥ −0.6414u², since |I|≤0.0829t² and |v−vᵣ|≤0.288t² in the exact energy difference equation. The changes at launch are Δv=0 and Δy=Δd=E(u). Set (V,Y)=(t/u)³(Δv,Δy)/E(u), using a prime for d/d ln t. Subtract the common metric forcing in 450:

    V′=Y,       Y′=−5Y−t²V,       (V,Y)(u)=(0,1).

Variation of constants yields

    Y(t)=(u/t)⁵ − ∫ᵤᵗ (s/t)⁵ s²V(s) d ln s,
    V(t)=B(t) − (1/5)∫ᵤᵗ [1−(s/t)⁵] s²V(s) d ln s,
    B(t)=[1−(u/t)⁵]/5.

V starts increasing. Up to a hypothetical first subsequent zero, 0≤V≤B. Since B increases, substitution in the integral gives V≥B(t)[1−(t²−u²)/10]≥0.9B(t), excluding that zero. At t=1, Y lies between u⁵−1/35 and u⁵ because V≤1/5. Therefore 0.143 < V(1)−Y(1) < 0.229. Restoring the signed perturbation,

    0.0249 u⁵ < ΔI(1) = u³ E(u) [Y(1)−V(1)] < 0.147 u⁵.

Both bounds are uniform over the full massless free-streaming fraction. The sign is per positive initial temporal potential. The density-only reset necessarily excites a transient, yet only a fifth-power remnant survives at horizon entry. A correlated velocity reset can change this conclusion. The zero-gradient solution itself was not used as a clock for an exactly vacuum fluid.

**Judgments.** Conditional proved-math supporting corollary with [independent verification](../reviews/2026-12-11-transfer/gradient-reset.md). In the declared linear system a finite launch can approximate the growing solution without exactly preserving its relative gradient. The conclusion does not determine a permitted start time in the rolling EFT, metric error at finite abundance or a likelihood. Einstein gravity with identical material and initial data shares it. No predictive or explanatory superiority follows. Next bound the response including the compensating radiation required by nonzero dark enthalpy.

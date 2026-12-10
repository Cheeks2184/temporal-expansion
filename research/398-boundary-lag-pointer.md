# 398. Can a cyclic pointer of finite momentum prepare the vacuum regulator?

**LV1/D49.** Give the relative-clock ensemble of construction A a physical interface variable. Take a freely translating pointer whose displacement records the lifted clock lag, and compose adjoining slabs by stationarity over the intermediate pointer position. The test is whether the boundary action of this system can support arbitrarily large final volume at fixed positive charges. The earlier elapsed-time obstruction allows a linear lag term to satisfy a single-slab sign test. It did not bound how much lag can accumulate. [Boundary review](../reviews/2026-12-09-transfer/synthesis-boundary-and-phase-audit.md) · [Normalized variational principle](https://arxiv.org/abs/1401.8113)

## The boundary state and its budget

Use the spatially flat expanding dust and rolling solution of A with the same initial volume Vᵢ>0, gravitational mass scale M, dust energy D>0, clock gap m>0, shift charge J>0 and material volume U>0 on every slab. The integration constant R may change between slabs. The proper duration is T and the lifted terminal lag is δ=m∫(1−V/√(V²+U²))dτ. In each variation fix both endpoint volumes and the lag and leave the common elapsed reading free.

Let x be a dimensionless, shift-invariant real pointer coordinate with x_f−x_i=δ. Its autonomous Hamiltonian E(p) generates translations in dust time; on a smooth classical branch p is constant and δ=T E′(p). Its principal action is S=pδ−E(p)T. Stationarity over an intermediate x equates the two segment momenta. Thus the proposed numerator term permits an actual interface state. Use the common normalized action for the joined slab. We test the family of boundary subtractions

    F(T,δ)=aT+bδ+σ S(T,δ)+c,      σ=+1 or −1.

The constants are the same on all slabs; c may be set to zero for strict composition. The sign permits either convention for the pointer action. Assume the pointer momenta at the selected energy are bounded, as for a positive-inertia free pointer E=p²/(2I) with fixed I>0. No convexity or uniqueness of the momentum root is needed. Units are ℏ=c_light=1, with E and a energies, J,p,b angular actions and F an action. The pointer acts only through endpoint preparation. Coupling a gravitating pointer throughout the bulk would require its stress in the Friedmann equation. [Hamilton–Jacobi endpoint variation](https://arxiv.org/abs/gr-qc/9504026v3)

At fixed lag, S_T=−E, so stationarity imposes a−σE=D+mJ. If this energy level exists, it gives a common bound |p|≤P. Using the normalized lapse and quotient equations gives the necessary identity

    6M² ∫ H²V dτ = T F_T−F−Jδ = −(J+b+σp)δ−c.

A fixed tilt b can change the sign. The size of the right side therefore matters.

## A uniform bound on the lifted lag

Write ρ(V)=D/V+mJ/√(V²+U²), and 3M²H²=ρ+R. Reality at the endpoint gives R≥−ρ(V_f). Monotonicity of the rolling density gives ρ(V)+R≥D(1/V−1/V_f) for V≤V_f. Since V̇=3HV and 1−(1+U²/V²)⁻¹ᐟ²≤U²/(2V²),

    δ ≤ m M U²/(2√(3D)) ∫[Vᵢ,V_f] V⁻⁵ᐟ² (1−V/V_f)⁻¹ᐟ² dV.

With t=√(1/V−1/V_f) the integral equals 2(tᵢ³/3+tᵢ/V_f), and is at most 8/(3 Vᵢ³ᐟ²). The estimate holds up to a turning endpoint by continuity. It allows the lag to differ between preparations and gives a common finite bound δ_max without assuming a particular asymptotic R.

In contrast, the same lapse equation and dτ=dV/(3HV) give

    6M² ∫ H²V dτ ≥ (2M/√3)√(D V_f) ∫[Vᵢ/V_f,1] √((1−x)/x) dx.

The last integral tends to π/2. The boundary contribution has magnitude at most (J+|b|+P)δ_max+|c|. The two sides cannot agree on even a discrete sequence V_f→∞. This closes the fixed-coefficient linear tilt as well as the autonomous cyclic pointer with bounded selected momentum. An intercept chosen afresh for each slab changes the preparation. Additional unobserved turns cannot be added to x while retaining the imposed endpoint identification.

## Scope and next test

**Empirical viability and predictive superiority.** This is a necessary classical endpoint condition for the chosen regulator. Finite slabs, other endpoint preparations and the tested classical distance history retain their previous assessments. There is no new observational score.

**Explanatory economy.** Common inputs include normalized Einstein dynamics, ordinary rods, dust time, clock action, charges, winding, endpoint volumes and the relative-phase condition. The proposed preparation adds a pointer phase space, Hamiltonian, reading identification, choice of branch and fixed boundary constants. An equal-input Einstein baseline obtains the same obstruction. No absolute vacuum, gap or charge calibration follows. The quantum charge of the normalized action also requires the normalization by four-volume already identified in the boundary review.

A noncyclic pointer that executes internal orbits can accumulate ∫p dx on a closed excursion even at bounded end-to-end lag. Its action then requires a state or cycle-selection rule and a check of composition. The present bound does not constrain that internal action. For a concrete preparation the next test is whether the cycles and their orientation are selected at fixed energy without fitting the endpoint volume.

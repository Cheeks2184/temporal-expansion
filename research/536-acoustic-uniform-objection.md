# 536 · No common harmonic for the wider phase budget

**LV2/P4.** [Retrospective protocol 48ba237](../predictions/acoustic-uniform-objection.md). Independently check the proposal by the [534 reviewer](../reviews/2026-12-11-transfer/acoustic-phase-band.md) using two orthogonal input phases instead of one. Use exactly the coordinates, endpoint and free rotation in [534](534-acoustic-phase-band.md). This is a statement about accuracy of a free reference on the prescribed background.

Let K=k/H₀. The test H/ω≤0.01 at a=2 gives K>340 since H/H₀>0.5 and c<0.29 there. For each such K choose the interval from β=0 to

    β*/M²=0.003 × 0.3105/(0.85 K²) < 10⁻⁸.

Here F(1)/(M²H₀²)=0.3105. At β* the kinetic correction is r=0.003(c₀/c)a⁻⁸, decreasing because d ln c/d ln a=−3(1−x). In particular 0≤r≤0.003 at all times and all chosen coefficients. On [1,1.1], c>0.87, so with s=k(σ−σ_initial) one has Δs≥0.87K/11>26 and g=r/(1+r)>0.00139 at β*. These strict inequalities follow by squaring the c formula and inserting a=1.1 into 0.003 a⁻⁸/(1+0.003).

## Two columns exclude a wrapped solution

Write each normalized input as (cos α,−sin α), with α=0 or π/2, and unwrap its output angle θ in this same orientation. The fundamental matrix is invertible. Define δ=s+α−θ. The quadratic Hamiltonian in 534 gives

    dδ/ds = h cos²θ + g (sin θ + d cos θ)²,   h=P/k², d=l/k.

Indeed the angular speed is the Hamiltonian matrix quadratic form on the unit direction. Here |d|≤0.04 and h≥0 since 5−3x+18x²−1.5(1+6x)=1.5+18(x−1/3)². Hence both delays increase weakly in s. At β=0 each final delay is ≤20×0.01 ln 2<0.14.

Suppose every strictly positive coefficient through β* passed the 1% final operator-norm test. Continuity includes zero. At the final time each column must then be inside the radius 0.01 disk about its free unit vector. Its angle differs by at most arcsin(0.01)<0.011 modulo 2π. The bound at zero and continuity in β confine both unwrapped final delays to [0,0.011]. By monotonicity they lie there throughout the evolution.

At β* the two actual angles differ by π/2 up to 0.011. For any vector w the sum of its squared projections on the two unit directions is at least (1−sin(0.011))|w|², by the two eigenvalues of the Gram matrix. Apply this to w=(d,−1). The two delays after the first 26 units of s therefore sum to at least 26×0.00139×0.989>0.035, contradicting the ceiling 0.022. No high-frequency averaging or bound on the output radii was needed.

**Judgments.** Conditional proved-math supporting corollary. The independent single-column argument and the paired argument agree. For every candidate k there exists a positive β within the larger budget defeating the stated accuracy, even with a small instantaneous correction. The adverse coefficient can vary with k. This rejects uniform free-rotation accuracy, leaving propagation with the actual coefficient and a calibrated observable open. A matched scalar has the same issue. There is no physical instability, observational preference or new mechanism established by this test.

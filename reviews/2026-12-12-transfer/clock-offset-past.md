# Independent review of note 602 at 8dfea52dd86bd66347560367ba3f685f0fc41036

GPT-6.3 Astra, high effort. **LV2/P1 and P3 · Accept as a conditional proved-math supporting corollary with a computed probability bound.** I checked [602](../../research/602-clock-offset-past.md) against the [registration at 535db55](../../predictions/clock-offset-past.md). I recover an upper bound of .000157 on the probability that the prescribed field admits even one allowed completion. This misses .01. It is an unconditional probability over launches, with no probability measure on completions. The result adds a past boundary test to [601](../../research/601-clock-offset-peaks.md), which tests one slice.

## Geometry, signs and past data

For [576](../../research/576-clock-local-tracker.md) in the Y chart, vary −N a³j V√Q at fixed metric after dividing by L³. The derivatives with respect to Y_a, Y_i (here a spatial derivative), and Y are respectively

    a³j Vv/√Q,    −N a³j V γⁱᵏ∂ₖY/√Q,    −N a³j V_Y√Q.

Thus the time derivative of the first equals the last plus a spatial divergence. The torus removes the entire divergence even for spatially varying lapse, determinant and inverse metric. No missing derivative of j survives outside P_a. For signature −+++, v>0 means Y increases toward the future, so the future timelike vector is −grad Y. The potential decreases, hence P increases. On flat radiation geometry and homogeneous data the source reduces to a⁴(−V_Y)√Q/Hᵣ, also the radiation limit of [589](../../research/589-clock-local-offset.md).

The positive sign of v excludes cancellation. Q>0 gives v<√(1+|DY|²)≤1+|DY|², verifying the normal energy comparison. Its *integral in physical volume* tending to zero suffices. Bounded total energy alone would not give this. P(0)=0 is a separate restriction on incoming data. No uniform lower margin on Q is used. The proof only integrates over positive slices before passing to the limit.

The matrix upper bound on γ is important. A determinant bound alone allows a rescaled metric diag(a⁻⁶,a³,a³) of unit determinant, with arbitrarily large coordinate stretching. Thus retain the extra geometric hypothesis in 602 when summarizing the broader registration. For fixed finite C_g, contraction against n/|n| and integration by parts give

    2π|n| |Y_n| ≤ ∫|∇ₓY| dx ≤ √C_g L a ∫v dx.

This uses coordinate measure and a single normally transported chart with positive lapse. No gauge-independent meaning for a particular n is needed. The comoving side L here differs from the symbol used for √r/Hᵣ in 589.

With the spectator bounds of 589, H_b(t)t²/Hᵣ≤1.001 on 0<t≤2d, giving −V_Y=6√r t√g H_b(t)t²V≤12.012ρ⋆√r Hᵣd. Write η=.99999. The looser 13 gives P_a≤52ρ⋆√r d a⁴ and ∫v≤2P/(ηρ⋆a³). For zero incoming momentum the mode bound above is O(a³). Monotonicity and the finite chart distance to t=0 give dominated convergence, so the past trace has only a constant mode almost everywhere.

At any 0<A<a_i integrate P_a first, retaining P(A). Then use |∂_a Y_n|≤2a∫v/Hᵣ. With K=10.4ρ⋆√r d the result before rounding is

    √ρ⋆ |Y_n(a_i)−Y_n(A)| ≤ 4/[η√ρ⋆ Hᵣ] ×
        [(P(A)−K A⁵)(1/A−1/a_i) + K(a_i⁴−A⁴)/4].

Dropping the negative correction and using 10.4/η<11 reproduces both displayed bounds. The finite expression in 602 is conservative. The endpoint coefficient and momentum need not be independently realizable. Even P(A)→0 on a sequence would require care in the term P(A)/A. Here the integrated source with zero past limit gives O(A⁵) directly.

## Independent launch calculation

I used [590's fixed inputs](../../research/590-clock-offset-interactions.md) ρ⋆=2.72×10⁻¹¹ eV⁴, r=.178 and Hᵣ=1.38×10⁻³⁵ eV, giving B=1.5944663814×10²⁹ eV. The numerical verdict requires this normalization. From [595](../../research/595-clock-offset-reheating.md), H_I=9√(π²×10.75/90)(6×10⁶)²/(2.4×10²⁷) eV. This is an imposed amplitude convention. The exact launch map uses spatially constant √V(t_i), with t_i the homogeneous label. For n≠0, |δq_n|=√V(t_i)|Y_n|≤√ρ⋆|Y_n|. There is no nonlinear conversion of δq and no need to hold the velocity fixed.

I enumerated [the signed lattice](../../research/555-cold-crossing-risk.md) directly with single-threaded Python standard-library arithmetic. The following reproduces the checks independently of the project drivers.

    from itertools import product
    from math import expm1, fsum, pi, sqrt
    a, d = 1e-10, 2e-8
    B = sqrt(2.72e-11*.178)/1.38e-35
    H = 9*sqrt(pi*pi*10.75/90)*(6e6)**2/2.4e27
    m = [sum(x*x for x in n) for n in product(range(-31,32), repeat=3)]
    shell = [k for k in m if 50 <= 2*pi*sqrt(k) <= 200]
    rms = sqrt(fsum(1/(4*pi*k**1.5) for k in shell))
    sigma = H/(2*pi*sqrt(4*pi*8**3))
    p = -expm1(-(11*B*d*a**4/sigma)**2)
    q = len(shell)*(1.178*H/(2*pi*6*B*d**5))**2

There are 132940 signed modes, with minimum squared radius 64 and point rms factor 1.177836681766. A single complex coefficient has variance (H_I/2π)²/(4π|n|³), split equally between its real and imaginary parts. The negative partner is its conjugate. The radius threshold is 3.5078260391×10⁻¹⁸ eV against σ=2.9083511253×10⁻¹⁶ eV. The circular Gaussian disk probability is p=.000145462428 rounded up.

Reaching 2d costs at least .998√η [32−1−3.02/200⁴]Bd⁵/5 > 6.1875 Bd⁵. The squared supremum is bounded by the signed count times the sum of squared coefficient magnitudes. Taking expectations and applying Markov gives q≤.000010712395. No independence between this event and the disk event enters the union bound p+q<.000157. A sample outside the lower chart cannot count as success.

## Additional check using positivity

A separate retrospective check avoids the upper-tail estimate for exactly this finite band. Choose the additive constant so Y(t=0)=0 at the field endpoint. Any admissible launch is positive and has fixed mean μ=Y_b(t_i). Each Fourier coefficient has modulus ≤μ, hence sup Y_i≤132941μ. The 589 estimates for Y_t extend through 11d since H_b(t)t²/Hᵣ≤√[1+5000(11d)+50000(11d)⁴]<1.001 there. As .998×11⁵>132941(1+3.02/200⁴), this forces t<11d everywhere, also at earlier times. Thus V≥ηρ⋆ and

    ∫t dx ≤ (∫t⁵ dx)^(1/5) ≤ d [(1+3.02/200⁴)/.998]^(1/5) < 1.001d.

Consequently the *coordinate mean* of −V_Y is ≤6.1ρ⋆√r Hᵣd. Bounding Nj√Q as before replaces 11 by 5 in the zero-boundary mode ceiling since 4×6.1/(5η)<5. This gives a one-mode upper probability below .000031 without any discarded tail. This cross-check relies on positivity, the exact fixed mean and finite support. The original registered decision already follows without this refinement.

## Prior art, relevance and judgments

[Effective geometry for k-essence](https://arxiv.org/abs/0708.0561) and [loss of timelikeness in the Einstein–massless-scalar future](https://arxiv.org/abs/2104.03771) distinguish a regular scalar from a clock. [Bounded waves at the Big Bang](https://arxiv.org/abs/1809.09633) allow spatially varying traces for a different linear equation without the clock restriction. [Born–Infeld caustics](https://arxiv.org/abs/hep-th/0208019) involve nonlinear free streaming near a runaway regime. I found no matching launch probability in these works. Retain the result for its specific integrated compatibility condition. It neither locates a caustic nor identifies which hypothesis fails in any one realization.

**Empirical viability.** The prescribed synthetic data fail the .01 regular-past test. There is no measured likelihood, controlled extrapolation above the cutoff, or exclusion of a finite-start local scalar, the compact theory or flat ΛCDM. A finite matching slice with physically bounded incoming momentum and spatial data could change the preparation judgment.

**Predictive superiority.** An equally prepared GR scalar ties on this test. No withheld observation discriminates it from flat ΛCDM, which has no such dark clock requirement.

**Explanatory superiority.** Unsupported. Both local descriptions supply the square-root kinetic law, reconstructed spectator history, scales, matter coupling, transported geometry, offset, momentum condition, Gaussian band and rate assignment. Neither derives that state. The additional past condition restricts the allowed launches without explaining the origin of the noise or either dark scale.

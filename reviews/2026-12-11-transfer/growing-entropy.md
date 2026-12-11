# Independent review of gradient matching on the regular mode

**LV2/P1 · Accept on the stated domain.** I reviewed the working [note 491](../../research/491-growing-entropy.md), SHA-256 `961bb4d76216debb5605b86c8ca3f700be523d9f56d3bab74b2eb5b725af9ff3`, against [450](../../research/450-collisionless-clock-margin.md) and [409](../../research/409-finite-abundance-matching.md) at `2292e2e363c4598ec62cc9e896eec8b57c2847fc`. My assignment as independent reviewer (GPT-6.3 Astra, high effort) was to try to reverse the sign using shear, relative flux, slicing or an uncontrolled series tail. The proposed bound survives. In fact the flux opposes the mismatch throughout this interval, but is too small to cancel it. Conditional proved-math, supporting corollary, with a separate computed regression.

## Constraints, gauge and the sign of the source

Let a prime mean d/d ln a = t ∂ₜ, t = kη, W = v − vᵣ. Use Ψᵢ = 1, k > 0, 0 < t ≤ 1, radiation domination and the regular isotropic initial hierarchy of 450 with constant 0 ≤ f ≤ 1. Normalize the dark perturbation on the rolling branch before taking the leading limit. The denominator of d vanishes for a literal vacuum. With a time shift T in the convention δρ → δρ − ρ̇ T (dot here denotes conformal time), each separately conserved normalized density acquires 3ℋT. Hence E = 3(ζᵣ − ζd) is invariant, with ζⱼ = −Φ − ℋδρⱼ/ρ̇ⱼ. Moving both densities to the clock slice leaves the difference unchanged. About an isotropic background a relative boost first changes the energy density at second order. At f = 0 the covector in [490](../../research/490-entropy-tangency.md) therefore has Fourier coefficient i kᵢ E. For f > 0 this tests the energy-density extension only.

The energy, momentum and shear constraints give

    δᵣ = −4vᵣ − 2t²Φ/3,     2vᵣ = Φ′ + Ψ,     σᵣ = f F₂/2 = t²S/6,
    E = 3W − I − t²Φ/2.

Here σᵣ is the total dimensionless shear. In 409 take s → 1, e → 0 and K → t in the **unscaled** conservation laws, restoring Ψ in the acceleration and Φ′ in the energy equation. The compensated metric initial conditions and scaled P,J estimates of 409 do not apply to this incoming mode. One obtains

    d′ = −12I − t²v + 3Φ′,         v′ = I − 2v + Ψ,
    3δᵣ′/4 = −t²vᵣ + 3Φ′,         vᵣ′ = −vᵣ + δᵣ/4 − σᵣ + Ψ.

In particular E′ = 12I + t²W. The factor 12 reflects the difference of rest and adiabatic pressure derivatives, 1 − (−3), multiplied by 3. The shear enters the Euler equation with a minus sign. Eliminating both radiation variables gives an independent pair of equations

    I′ + 9I = −t²v − 6W,          W′ + 2W = I + t²(Φ + S)/6.

With v₀ = 1/2 and Φ₀ + S₀ = 1 + 4f/5 these yield I₂ = −3/50 − 2f/125 and W₂ = 2/75 + 11f/375. Substitution in the algebraic constraint for E gives E₂ = −9/25 − 12f/125, agreeing with the energy equation.

## Two checks on the continuum tail

I rechecked 450's induction. The absolute streaming row sum is one, the driven odd step costs at most 5M/(n−1), and the even step has no metric source. At n = 2 the slip bound is (4/7 + 16·0.3/15)/20 < 0.045. At n ≥ 4 the slip denominator is at least one and the bound relative to M = Mₙ₋₂ is at most 0.02(25/12 + 16/126) < 0.045. The trace then gives |Φₙ|/M ≤ (0.045 + 1/6)/(n+3), the y row gives (1 + 4·0.045 + 3(0.045 + 1/6))/12 < 0.152 and the v row gives (0.152 + 0.031 + 0.045)/7 < 0.033. Thus M₂ = 1/3 and Mₙ ≤ Mₙ₋₂/2 suffice. The finite angular support at each Taylor order follows from the isotropic launch. Differentiating or summing the active moments costs only polynomial factors against geometric decay. No angular closure, lower bound on f or assumed sign of a tail coefficient is required.

In 491 the n = 4 term costs 0.427/84. For n ≥ 6 the decreasing prefactor starts at 0.340/126 < 0.0027. The sum over Mₙ₋₄ starts at M₂, so the total is below 0.0069. The momentum constraint gives vᵣ,ₙ = ((n+1)Φₙ − Sₙ)/2. Retaining the trace denominator is essential here. The resulting W bound costs at most 0.1795 + 0.162·2/3 < 0.288 after extracting t². This verifies both stated inequalities including t = 1.

For a different check, use only the v and metric estimates from 450. They give |v − 1/2| ≤ 0.074t² and |Φ + S − 1 − 4f/5| ≤ 0.166t², using 0.115 + 0.076·2/3 < 0.166. Let A and B be the suprema of |I − I₂t²|/t⁴ and |W − W₂t²|/t⁴. They are finite by analyticity. Integrating the two first-order equations from the regular endpoint gives

    13A ≤ 0.074 + 6B,          6B ≤ A + 0.166/6.

The denominators are 9 + 4 and 2 + 4. Consequently A < 0.0085 and B < 0.0061. This proves 0.0205t² < W < 0.0621t² and

    E′ ≤ −0.72t² + 0.1641t⁴,       E ≤ −0.36t² + 0.041025t⁴.

The last integration uses E(0) = 0. Thus even the adverse sign of the flux cannot restore equality. These are transfer signs for a unit positive temporal potential. Spatial gradients may vanish locally and the zero harmonic is outside the test.

## Exact rational regression

I used one thread and Python fractions, with no survey inputs. I evolved unshifted photon and collisionless brightness coefficients to even order 40, using no pressure-trace recurrence to solve the metric. For reproducibility, start both monopoles at −2, Ψ₀ = 1 and Φ₀ = 1 + 2f/5. At even n ≥ 2 the known monopole contribution is qⱼ = −Fⱼ₁,ₙ₋₁/n. For a trial Sₙ solve

    (n+3)Φₙ = Sₙ − [(1−f)qγ + f qν]/2 − Φₙ₋₂/3,
    Fⱼ₀,ₙ = qⱼ + 4Φₙ,      Ψₙ = Φₙ − Sₙ.

Advance the ordinary streaming rows twice, adding 4Ψₙ/3 to the dipole derivative and setting only the ideal photon quadrupole to zero. Solve the affine residual Sₙ − 3f Fν₂,ₙ₊₂ by evaluating at 0 and 1. Retain all reachable collisionless moments through n+2. Use vᵣ,ₙ = 3[(1−f)Fγ₁,ₙ₊₁ + f Fν₁,ₙ₊₁]/4 and

    vₙ = [(n+12)Ψₙ + 3nΦₙ − vₙ₋₂]/[(n+3)(n+8)],     dₙ = (n−1)vₙ − Ψₙ.

The momentum and energy constraints, pressure trace, dark energy equation, algebraic E, both reduced equations and E′ identity all had zero rational residual through order 40 at f = 0, 1/17, 41/100, 1/2, 9/10 and 1. Selected partial sums at t = 1 are rounded below. The inequalities above carry the continuum claim.

| f | E | E′ | W | I |
| --- | ---: | ---: | ---: | ---: |
| 0 | −0.347297295917 | −0.669496203697 | 0.026089258269 | −0.057965455164 |
| 41/100 | −0.382470673885 | −0.731760338633 | 0.037368846288 | −0.064094098743 |
| 1 | −0.433098903339 | −0.821436518202 | 0.053530611357 | −0.072913927463 |

## Prior art, relevance and judgments

[Ma and Bertschinger](https://arxiv.org/abs/astro-ph/9506072) give the constraints, hierarchy and shared leading velocity. [Malik and Wands](https://arxiv.org/abs/astro-ph/0411703) give the gauge-invariant relative entropy and velocity equations on all scales. [Weinberg](https://arxiv.org/abs/astro-ph/0302326) establishes adiabatic modes in the long-wavelength limit. [Ballesteros and Lesgourgues](https://arxiv.org/abs/1004.5509) already treat sound-speed-dependent dark initial conditions in radiation domination. The useful addition here is the uniform sign through t = 1 for this material and the full interval of shear fractions. Retain it as a scoped obstruction to promoting exact gradient matching to a selection law for the growing solution.

**Empirical viability** remains open against flat ΛCDM. This assesses a classical linear prescription without measured spectra. **Predictive superiority** is untested against flat ΛCDM, which has no rolling density of this type. Equal-input GR ties this transfer. **Explanatory superiority** is unsupported for the proposed selection law. Einstein gravity, minimal coupling, the same rolling action and calibrations, radiation mixture, regular initial hierarchy and potential normalization reproduce every step. No new law fixes the initial amplitude or probability measure. Independent dark, angular or composition modes, a finite launch, finite background corrections and nonlinear production remain distinct questions. In particular an absolute error bound on I alone cannot certify a sign for E uniformly as t tends to zero.

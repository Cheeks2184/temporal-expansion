# 665 · Can one local momentum measurement distinguish the records?

**LV2/P4.** [Protocol fb5c986](../predictions/clock-receiver-quantum.md). Use an idealized displacement experiment inspired by [664](664-clock-receiver-duration.md). A signal in the classical field equations need not give a readable bit. Compare [energy-constrained channel distances](https://arxiv.org/abs/2003.08153) and the mode convention of [638](638-clock-resolution.md). Here the common state may be non-Gaussian.

## A local bound insensitive to the homogeneous field coordinate

At one instant in physical coordinates on a flat cubic torus of side ≥4L, use the free canonical scalar pair Y,Π with ℏ=c=1. Consider the algebra of momentum smearings supported in a cube of side L and an arbitrary untouched ancilla. Under the two alternatives the joint laws are those of one common state, with a difference Δ of uniform momentum density on that cube. No further signal in the ancilla or covariance is allowed. The excitation expectation of the nonzero modes above their instantaneous vacuum is at most E. The zero-mode coordinate variance is unrestricted.

Let w be the indicator of the cube and F=w−w(·−L e₁). The second cube is disjoint up to its boundary. Displacement by ΔF implements precisely the required local difference. It is an auxiliary extension for a distinguishability upper bound, with no claim that a sender prepared the compensating lobe. Its generator G=∫FY has no zero mode. In a real Fourier basis orthonormal for physical volume, write k_j for nonzero physical wavenumber magnitudes. By translation, Parseval and Cauchy–Schwarz,

    Σ F_j²/k_j² ≤ L²∫w²=L⁵,     Σ F_j²=2L³,     Σ F_j²/k_j ≤ √2 L⁴.

Indeed the complex multiplier of the difference has modulus ≤L|k₁| and the sums agree in the real basis. Thus the sharp spatial edge is allowed for this generator. For a purification ψ decompose G=A+A† with A=Σ F_j a_j/√(2k_j). Weighted Cauchy–Schwarz and the free excitation bound give

    ‖Aψ‖² ≤ EL⁵/2,     ‖A†ψ‖² ≤ EL⁵/2 + L⁴/√2.

Finite spectral sums converge on this state by the same tail estimates. The spectral theorem gives ‖(exp(iΔG)−1)ψ‖≤|Δ| ‖Gψ‖. This bounds pure-state trace distance and hence the distinguishability of every allowed local measurement by restriction. For equal prior odds,

    P_success−1/2 ≤ min(1/2, |Δ| L² [√N+√(N+1/√2)]/2),   N=EL/2.

This includes arbitrary processing of the full local momentum distribution. Using a bound on one variance alone would not exclude a finely structured distribution.

## Conditional scales

Set x=HL with H the launch rate, M the reduced Planck mass and use [534's rounded units](534-acoustic-phase-band.md). Take E≤3M²H²L³ as a supplied total excitation allowance. Impose |Δ|≤3.1√6 MH x⁴ f. This last input models opposite shifts using twice the 664 susceptibility, a weak unforced rate at most √6 MH, and normalized spatial mean drive ≤f over duration L. It is a ceiling imposed on a translated canonical readout. The ratio of two dynamical clock rates is not automatically a canonical momentum density on one common geometry.

Run python -B -m experiments.clock_receiver_quantum. The [decimal calculation](../experiments/clock_receiver_quantum.py) gives these upward-rounded excess bounds before capping at 1/2.

| x | f=1 | f=x³ |
| --- | ---: | ---: |
| 10⁻¹⁶ | 2.660×10⁻⁷ | 2.660×10⁻⁵⁵ |
| 10⁻¹² | 2.660×10²⁵ | 2.660×10⁻¹¹ |

Three settings exclude .99 success in this channel. The larger region without dilution is inconclusive. Unit filling is a generous amplitude control, not a geometry giving spacelike separation with a uniform source. A source region of size L in a Hubble-sized box motivates the diluted control. Actual box size and energy resources are independent inputs.

**Judgments.** Conditional proved-math supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-receiver-quantum.md). This bounds a single idealized channel given common geometry and noise assumptions. A change of detector state, covariance, geometry, additional fields, multiple trials or a different excitation budget can change the result. No fully quantized gravitational dynamics, empirical exclusion or predictive or explanatory superiority follows.

The spatial support argument uses the full local field algebra. A hard Fourier truncation can destroy it by projecting the compensating lobe back into the receiver. See [Pye et al.](https://arxiv.org/abs/1508.05953) and [Becker et al. on unitary discrimination](https://arxiv.org/abs/2006.06659).

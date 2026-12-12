# Independent review of the finite-mass relic launch

**LV2/P1–P2 · 2026-12-11 · GPT-6.3 Astra, high effort.** Accept [521](../../research/521-relic-mass-rounding.md) as a supporting conditional proved-math corollary with computed coefficients. Both preparations clear the [registered](../../predictions/relic-mass-rounding.md) 10⁻⁷ budget. No blocking error found. The result is worth recording because a negligible change of positive moments can remove the specific loss of differentiability in [519](../../research/519-kinetic-fold-stress.md). LV2 remains open.

The registration was committed at `e7e4a3cdf06a5d5d00a5601d95a29c0e28da5cf0`. I reviewed the working files on this base, SHA-256 `49ba73e2e6729516796bd3bdb4421ff8f0e0e3ececf02a664ee04fc8a4cf2da9` for the note and `b468ac32ca63dd254f18781eb3617f1ce52bd49907d42ee9be4e8468bfd11b7c` for the [script](../../experiments/relic_mass_rounding.py).

## Equilibrium, prior art and regularity

[Massó and Toldrà, Appendix A, A1–A5](https://lss.fnal.gov/archive/1999/pub/Pub-99-066-A.pdf#page=12) give both spectra explicitly. [The free-streaming distribution in Eq. (1) of Birrell and Rafelski](https://doi.org/10.1140/epjc/s10052-015-3310-3) also includes a fugacity. The finite-mass exponent itself has clear precedent. With free on-shell dispersion, zero chemical potential and instantaneous release in the local rest frame, the equilibrium exponent is E at launch divided by launch temperature T. After release it retains μ=m/T at launch and x=|p(a)|a/(T a_launch). Replacing μ by the increasing mass over redshifted temperature would spuriously rethermalize the gas. Multiplying an occupation by a constant to match number generally cannot be implemented by a constant fugacity inside the Fermi denominator. The comparison does not establish the low-momentum shape after actual weak decoupling or flavor evolution.

For vector momentum in launch temperature units, the smooth occupation is f(μ)+f′(μ)|x|²/(2μ)+O_μ(|x|⁴). Its Hessian at zero is f′(μ)I/μ, diverging like −I/(4μ) as μ decreases. For each positive μ it is analytic in |x|² locally, with exponentially controlled tails. This eliminates the odd radial term responsible for the fold singularity and meets the momentum requirement of [516](../../research/516-compact-vlasov.md) with suitably regular spatial data. No useful lower bound on a common evolution time follows as μ tends to zero. Smoothness of the full moment additionally requires control of the rest of the fiber and its tail.

## Adversarial checks on the uniform bound

Write e=√(x²+μ²), r=f(e)/f(x), σ=1−f. Since xf(x)≤x exp(−x)≤1/exp(1), σ(x)/x strictly decreases for x>0. Thus (log r)′=x[σ(x)/x−σ(e)/e]>0. The endpoints are L=2/(1+exp μ) and 1. Concentrating a positive kernel near zero approaches the lower endpoint, so the quadratic integrated launch error cannot replace the linear uniform bound in general.

On a common collisionless flow the ratio pulls back by the same inverse characteristic, even at a spatial fold. Every finite positive moment ratio is a weighted average of r. If R is the original number-weighted mean of r, the rescaled pointwise ratio lies in [L/R,1/R] within [L,1/L]. The rescaled occupation is bounded by f(μ)/L=1/2. With δ=1/L−1 the maximum absolute fractional error is bounded by δ for either preparation. The argument requires a common **nonnegative kernel**, stronger than positivity of the final integral of a signed kernel. The positive massive trace uses m²/E, so cancellation in a numerical reconstruction from density and pressure is avoidable. No derivative or signed shear estimate follows.

## Homogeneous response

Fix b=a/a_launch≥1. Compare each preparation to the momentum launch within the same cosmology. The physical energy is E_b=T√(μ²+x²/b²). With probability measure proportional to x²f(x)dx, let A(b)=⟨r E_b⟩/⟨E_b⟩. The two density ratios are A(b) and A(b)/R. Strict positive covariance of r and E_b gives R<A(b)<1 at finite b. Dominated convergence gives A(∞)=R. A stronger check follows by differentiating with respect to log b. The derivative of A is the covariance, under the E_b-weighted measure, of r with −x²/(x²+b²μ²). It is negative. Thus the number-matched fractional energy excess peaks at launch, while the raw deficit increases toward the number deficit. This check assumes the specified homogeneous spectrum.

In each flat expanding pair Friedmann gives (H_new/H_old)²=1+Ω_old,ν(b)(D−1), where D is the applicable density ratio and 0≤Ω_old,ν≤1 for common nonnegative remaining densities. This proves the square-root interval and fixes the signs. The [calibrated rolling density](../../research/131-induced-volume.md) is a common function of a at fixed charge and volume parameters, as is a fixed Λ in the control. The comparison allows the initial extrinsic curvature to change consistently. It does not fix equal elapsed proper times or H₀, hold an interacting bath in energy balance during a changed freeze-out, or propagate errors between different inhomogeneous geometries.

## Coefficients and numerical challenge

The exact difference quotient is the average of f′ between x and e divided by e+x. Its magnitude is at most exp(−x)/(2x) for x>0. Multiplication by x² or x²e with μ≤1 gives an integrable envelope. The limiting numerator coefficients are ∫x f′/2=−ln(2)/2 and ∫x² f′/2=−π²/12. Dividing by 3ζ(3)/2 and 7π⁴/120 gives the stated coefficients. The common massive energy factor cancels from the occupation difference before taking the limit. Number matching gives exactly (Δρ/ρ−Δn/n)/(1+Δn/n).

I ran the script with one numerical thread and mpmath 1.3.0. The maximum relative discrepancy between 40 and 60 digits was below 5.1×10⁻²⁹. Independently I used 75 digits, x=μ sinh u, dx=e du, 54 equal u panels through x=220 and Gauss–Legendre orders 24 and 36 per panel. I evaluated the difference as f(x)[1−f(e)] expm1(−μ exp(−u)), avoiding cancellation, and used the analytic number denominator. Both orders agreed with the script to better than 10⁻⁴⁵ relatively for all four outputs. These are numerical checks, without interval certification.

| Quantity at μ=2×10⁻⁸ | Value |
| --- | ---: |
| Raw fractional number shift | −7.68845666388465236×10⁻¹⁷ |
| Raw fractional energy shift | −5.78978192241930106×10⁻¹⁷ |
| Number-matched fractional energy shift | +1.89867474146535144×10⁻¹⁷ |
| Uniform δ | 1.00000001000000007×10⁻⁸ |

## Judgments

- **Empirical viability remains open.** The budget isolates one approximation at supplied mass and temperature. Neither cosmology has been tested here against a measured relic distribution, weak history or growth observable.
- **Predictive superiority is absent on the shared transport domain.** Identical geometry and launch inputs give identical moments. The homogeneous estimate bounds changes within each model. It gives no ordering of their distinct expansion histories against data.
- **Explanatory superiority is unsupported.** Minimally coupled GR with Λ and the same mass, local equilibrium assumption, release surface, temperature, normalization choice and collisionless evolution recovers the result. The rolling field, volume calibration and charge supply no selection of these inputs. A physical low-momentum prediction would require the collision history and state preparation in both accounts.

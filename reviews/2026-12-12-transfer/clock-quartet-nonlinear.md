# Independent review of the nonlinear growth-band launch

**LV2/P1 and P2 · GPT-6.3 Astra, high.** I checked [715](../../research/715-clock-quartet-nonlinear.md) at `abd0eac39f083ec24a3472514ee6701216d76ba8` against the [protocol](../../predictions/clock-quartet-nonlinear.md) committed immediately before it at `d585be1`. **Accept as a conditional proved-math supporting corollary** for the classical local equation, with a minor sign convention to make explicit. The simultaneous .99 test passes. I independently counted the modes and evaluated the margins with single-threaded Python standard-library arithmetic. No CLASS, sky data or simulated trajectories enter this review.

## What measure gets the probability?

Using [714](../../research/714-clock-quartet-survey-band.md)'s rounded inputs with f=1, I counted integer triples satisfying 50² ≤ 4π²|n|² ≤ 200² in [−32,32]³. The signed count N=132940 is the **real** dimension for each of the two fields. Use one representative of each ± pair and basis functions √2 cos and √2 sin, orthonormal in the volume average. With physical launch side ℓ=2.3282801×10²² eV⁻¹, the conjugate of a field coefficient is ℓ³ times its proper rate. Thus the magnitude of the normalized commutator per pair of canonical coordinates is

    c = 5Hᵢ/(μᵢ²ℓ³) = 1.12915744×10⁻¹⁰.

The stipulated centered Gaussian Wigner density gives variance c/2 to each real normalized coordinate. The squared basis functions sum to N everywhere, giving point rms √(Nc/2)=.002739619 rounded up. Counting independent complex amplitudes at both signs would spoil this margin. The simultaneous event belongs to a classical probability measure on launch data. It gives no joint measurement law for conjugate observables. Initial modes outside the shell are set to zero classically. No claim about their quantum vacuum follows.

Even with rms .002754 the two tails of two fields on 1024³ sites cost at most 3.073×10⁻⁶ by the exponential bound. The extremum on each angular line has zero derivative. Applying the second-derivative bound and then taking suprema in the remaining coordinates gives a grid retention factor [1−(32π/1024)²/2]³=.98561213, hence a continuum cap .023336 rounded up. Mixed second derivatives cost the product of the two coordinate bandwidths by successive Bernstein inequalities. With B=2π·32/(Hᵢℓ)=6.258×10⁻⁶ rounded up, √3 B and 3B² suffice for the gradient and Hessian operator factors. Both fit G and G². No further probability union over time is needed. Even assigning failure to every draw outside this event preserves the claimed lower bound, without continuing the fractional law across its endpoint.

## Normalization and nonlinear comparison

Write τ for proper time and X=aᵢHᵢx for dimensionless comoving position. Then ∂τ=(Hᵢ/t)∂t, the physical spatial derivative is (Hᵢ/t)∇_X and μ=μᵢt³. From [165](../../research/165-restricted-early-interactions.md)'s leading V=ρ⋆−μᵢ²[(q−q⋆)/Dᵢ]^(6/5) the background force is 6Hμ, matching μ̇+3Hμ. Subtracting it gives

    Q″ + 2Q′/t − Δ_X Q = 30Dᵢ t³ [(1+Q/(Dᵢt⁵))^(1/5)−1].

This verifies the positive sign, power t⁴ after rescaling, and v′(1)=d+5u. The positive linear source admits a growing homogeneous v proportional to t³. This does not defeat the t⁶ comparison. On the .1 strip the Lipschitz coefficient times t² is at most 6·.9^(−4/5)<6.528.

Only the retarded velocity kernel rM_r needs positivity. The displaced initial position term has a radial derivative and need not preserve sign. Its gradient costs the Hessian bound above. For either ‖v‖∞ or ‖∇v‖∞/G the positive integral operator has kernel 7(t−s)/s² after taking norms. Iterating its n-th power on bounded functions costs at most 7ⁿ(t−1)²ⁿ/(2n)!, which tends to zero on this finite interval. Thus the affine-data supersolution comparison is justified even when the first iterate is large. The slope check is 6A=.15 > δ(6+G). A smooth cutoff outside the strip permits local continuation by the same integral equation and differentiated estimates. The strict bound A=.025 precludes a first exit.

Differentiating the source integral at fixed s produces M_r F+r∂_r M_r F and a vanishing upper endpoint. Only a spatial derivative of F occurs. The free derivative costs at most 6.780δ. Extending the positive integral bound down to zero gives 7At⁵(1/5+Gt/30) ≤ 1.431At⁵. Even using 715's looser constants I find

    |Q̇|/μ = |v′−v/t|/(5t⁵) ≤ .04655,
    |∇_physical Q|/μ = |∇_X v|/(5t⁵) ≤ .00065.

The total proper rate is positive and exceeds the spatial norm. **Orientation clarification.** With [700](../../research/700-clock-quartet-trace.md)'s −+++ signature and increasing q, the future-directed clock vector is −∇ᵃq up to positive normalization. The metric dual +∇ᵃq is past-directed. Read “future timelike” as the positive-rate clock convention of 714 and specify the minus sign if referring to a vector.

The quadratic remainder coefficient is at most (12/5)·.9^(−9/5)<2.902 in units of t⁴ times (v/t⁶)². For the zero-data difference the operator ∂t²−6/t² on A²t⁶/8 gives exactly 3A²t⁴. Positive comparison yields .000078125 in units of D, comfortably inside .001. This controls absolute field error, without certifying errors in derivatives, stress or individual Fourier amplitudes.

## Strongest limitation and relevance

A direct challenge to extending the result is the spatial mean. Both launch means vanish, yet for every nonconstant launch d inside the event,

    ⟨v″(1)⟩ = 30[⟨(1+d)^(1/5)⟩−1] < 0

by strict concavity and periodicity. The error estimate includes this mean since the linear mean stays zero. Opposite wavevectors are present, so [699](../../research/699-clock-quartet-launch.md)'s distinct-index cancellation cannot eliminate a compact multiplier response. A useful next test would derive its source on constant-clock leaves with winding and charge fixed, then bound the additional retarded response for constraint-compatible data. Subtracting the coordinate mean by hand has no such justification.

[Queffélec and Zarouf](https://arxiv.org/abs/1903.10801v1) cover the trigonometric inequality. [Ivrii's three-dimensional wave formula](https://www.math.toronto.edu/courses/apm346h1/20129/L28.html) gives both free and forced kernels. [Polkovnikov](https://arxiv.org/abs/0905.3384v3) separates classical trajectories sampled from a Wigner function from higher quantum corrections. These are established methods. Retain the application because it upgrades 714's pointwise linear checks to one event throughout space and time, including all harmonics generated by the local force. The large contact in 165 alone therefore cannot establish a large classical excursion for this preparation.

* **Empirical viability remains open against flat ΛCDM.** The classical consistency test passes for a=10⁻¹⁰ to 10⁻⁶ on prescribed radiation. No observed fluctuation law, metric response, thermal history or survey transfer is tested.
* **Predictive superiority is absent here.** The identical-data linear comparator meets the registered absolute field tolerance. GR with the same reconstructed canonical potential ties the nonlinear result. No withheld observation distinguishes either from ΛCDM.
* **Explanatory superiority is unsupported here.** Common inputs include the ideal geometry, rolling scales, canonical kinetic term, endpoint, torus, finite launch shell, Gaussian covariance and classical evolution prescription. The restricted construction supplies a calibrated volume and charge. The GR scalar can take the same reconstructed potential and reproduce the full comparison without the compact feedback omitted here. Neither account derives the preparation or the scales. Flat ΛCDM supplies a vacuum density and requires no rolling scalar state.

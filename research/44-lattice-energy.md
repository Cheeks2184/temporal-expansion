# Does a local detector receive energy outside the acoustic radius?

Retain the infinite equal-mass lattice and relaxed internal pair displaced by A at cell zero from the [fixed-time spring measurement](40-reciprocal-detector.md). Fix x=tΩ, Ω=√(κ/m), observation horizon x=1, normalized threshold 10⁻¹² and absolute readout error at most 10⁻¹³ in each source-on and source-off run. Compare two readouts with different units. The first integrates the energy stored in a conservative internal spring. The second loads each pair with an actual viscous element and counts the work it absorbs. For the latter fix the drag coefficient b=√(κm) before evaluating the response. The discriminating outcome is a positive source-minus-control reading above threshold at a site beyond the loaded acoustic radius. Nothing in the model calibrates the stated tolerance against an experimental noise floor. Damped resonant metamaterial dispersion has been studied independently. [Frazier and Hussein](https://arxiv.org/abs/1601.00683v1)

## Dynamics, units and signal

Use u,y in units of A, write r=y−u, v=u′, w=y′, and let primes denote x derivatives. Set g=b/√(κm) equal to zero or one. The outer and inner accelerations are

    v′ = Δu+r+g(w−v),     w′ = −r−g(w−v).

The equal and opposite internal forces preserve total momentum. Summing kinetic and spring energies and dividing by κA² gives mechanical energy E=Σ[v²+w²+(uₙ₊₁−uₙ)²+r²]/2, initially one. Its derivative is −gΣ(w−v)². A local work accumulator with Q′ₙ=g(wₙ−vₙ)² and Qₙ(0)=0 gives E+ΣQₙ=1. The identity follows first by summation by parts for finite-energy data and extends along the bounded linear evolution on the square-summable state space. The initial energy occupies the two bonds adjoining the displaced cell. A quiescent, unstrained control stays at zero in both readouts.

- For g=0 the ideal observer records Iₙ=∫₀¹rₙ² dx. Multiplying by κA²/(2Ω) restores energy times time. The model assumes the integral can be monitored without appreciably disturbing the pair.
- For g=1 the observer records Qₙ=∫₀¹(wₙ−vₙ)² dx. Multiplying by κA² gives the actual work absorbed by the local dashpot. A heat interpretation assumes this work is retained in that cell with calibrated gain and negligible exchange until readout. Reversing the release changes neither score. A stored-energy integral alone cannot make this energy-balance prediction.

A spatial Fourier mode e^(px+iknℓ) obeys p⁴+2gp³+(2+z)p²+gzp+z=0, z=4sin²(kℓ/2). The two acoustic roots have p=±i√(z/2)+O(z), so both systems have long-wave speed ℓΩ/√2. Energy monotonicity rules out growing mechanical-energy modes. This dispersive Newtonian model specifies instantaneous link forces. Each threshold uses a clock horizon and a synchronized release. The energy accumulator can be read later if its start, stop and retention are calibrated.

## Certified finite readings

For g=0 use the degree-24 even-time displacement series and the uniform tail bound from the fixed-time experiment throughout 0≤x≤1. For g=1 the first-order evolution generator has maximum absolute row sum eight. For either component of the state its degree-48 Taylor remainder is at most 8⁴⁹/49! divided by 1−8/50. Twice that bounds the relative-velocity remainder ε. Squaring a polynomial with pointwise error ε and integrating costs at most ε(2L+ε) when the true magnitude is bounded by L. Mechanical energy gives |r|≤√2 and |w−v|≤2. Both infinite chains have compactly supported Taylor polynomials at each finite order. Outside this support the integral is bounded by ε².

The [rational replay](../experiments/lattice_energy.py) generates the integer derivatives of the true infinite chain and integrates their polynomial squares term by term. The uniform truncation errors are below 1.96×10⁻¹⁶ for I and 2.80×10⁻¹⁸ for Q.

| Distance in cells | Integrated stored energy I | Dissipated work Q |
| --- | ---: | ---: |
| 3 | 1.01917×10⁻⁷ | 1.33805×10⁻⁶ |
| 4 | 2.67917×10⁻¹¹ | 6.39200×10⁻¹⁰ |
| 5 | 2.81531×10⁻¹⁵ | 1.05803×10⁻¹³ |
| 6 | 1.40674×10⁻¹⁹ | 7.63469×10⁻¹⁸ |

After allowing 2×10⁻¹³ for subtraction of the two bounded-error readings, exactly cells −4 through +4 register in either experiment. The replay checks every retained cell and the common exterior bound. Eight lie beyond ℓ/√2 measured from cell zero. Even distance four lies beyond the long-wave radius measured from either initially strained bond. The bounds require calibration in the presence of the source as well as at rest.

At zero threshold each dissipative cell absorbs strictly positive work by *every* positive horizon. At a fixed noncentral distance d the unique shortest route to the outer displacement uses d intercell elastic forces and d integrations of velocity. Local drag can act only after a velocity exists and adds a time order to such a route. Equivalently the first nonzero outer velocity derivative has order 2d−1 and coefficient one before division by its factorial. No inner velocity reaches that distance at that order. At zero, r′ starts at 2x. The squared analytic relative velocity therefore has a strictly positive integral on every initial interval, site by site. A common sign interval is unnecessary for a nonnegative accumulated work. The positive-threshold count remains a finite-horizon, finite-precision result. Real detector heat transport, detection electronics, and a dynamical time standard would change the measurement.

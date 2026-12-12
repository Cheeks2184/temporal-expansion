# Independent review of the late force and velocity bound

**LV2/P2 and LV3/O1 · 12 December 2026 · GPT-6.3 Astra, high effort.** I reviewed [599](../../research/599-late-force-memory.md) at `928b571a7d0b87380e6261e4c3e71cc4be7d0fb0` against the [registration](../../predictions/late-force-memory.md) at `5a13512`. **Accept as a conditional, proved-math, supporting corollary.** A counterexample would be a permitted force history producing a 7.904% velocity increase by z = 1.48. The largest possible increase under the uniform bound is at most 4.036%. No blocking finding. I used algebra and scalar arithmetic only.

## Independent derivation

Write x = ln a, M = Ω_m and e = −H′/H, with primes in x. The [rolling density](../../research/153-induced-primary.md) and separate conservation give w = −y₀/[y₀ + (1−y₀)a⁶]. Both this and vacuum have w ≤ 0, e = 3[1+w(1−M)]/2 and M′ = 3wM(1−M). Each idealized history has a matter limit in the past.

Check the comparison without dividing by D′. With the smooth subhorizon growth equation D″ + (2−e)D′ = 3MD/2, set B = D′−MD. Direct differentiation gives

    B′ + (2−e+M)B = M(1−M)(1−3w/2)D.

The growing branch begins with D proportional to a with positive coefficient. While D > 0, J = a²HD′ increases since J′ = 3a²HMD/2. Thus D and D′ stay positive. The damping of B tends to 3/2 and B tends to zero in the past, so the integrated source gives B ≥ 0. Dividing by D gives precisely the draft's equation for F, including its past damping of 5/2. Hence 0 < J′/J = 3M/(2f) ≤ 3/2 throughout the registered box. This is a growing-mode boundary condition for the ideal growth equation. It would need rechecking for incoming data matched through radiation or a decaying mode.

[Ma and Bertschinger, Eq. 43](https://arxiv.org/pdf/astro-ph/9506072#page=16) give (−aθ)′ = −k²Ψ/H and δ′ = −θ/ℋ + 3Φ′. With the seed factored out, the reference Poisson relation −k²Ψ = 3ℋ²MD/2 reproduces J′ and fixes the force sign. Equality of incoming velocities removes the boundary term. Even a time-dependent phase or sign of the perturbation gives

    |Δ(−aθ)_f| ≤ p ∫ J′ dx = p(J_f−J_i),
    J_i/J_f ≥ exp[−3(x_f−x_i)/2].

The ratio to the final reference velocity is unchanged on division by a_f²H_f. A constant aligned fractional change saturates the first bound. Matter-only growth J ∝ a^(3/2) saturates the second outside the registered box. This is a check with a prescribed external force. Self-consistent realization in the coupled field equations would require further evidence.

## Conversion and attempted loopholes

For z_i = 2.5 and z_f = 1.48, C = 1−(2.48/3.5)^(3/2) = .4035480611. Thus .10 C = .0403548061, .07904/C = .1958626682 and .10/C = .2478019588. With p = .10, inversion gives z_i ≥ 2.48(1−.07904/.10)^(−2/3)−1 = 6.02841659 to displayed precision. The draft rounds conservatively. These are necessary conditions. The [smooth window](../../predictions/act-late-weyl.md) cannot do better than an immediate full step. The .07904 target comes from the easiest [584](../../research/584-eboss-wigglez-amplitude.md) row, flat ΛCDM with cold matter and baryons. Both rolling targets are higher.

For v = −θ/ℋ, the pointwise bound implies ‖Δv‖ ≤ pC‖v_ref‖ for any common nonnegative spectral weight with finite, nonzero reference rms and support inside the assumed regime. Scale dependence within that support offers no escape. Even for a scale-dependent perturbed density, if δ′ = v exactly in the approximation, then

    (‖δ‖)′ = Re⟨δ,v⟩/‖δ‖ ≤ ‖v‖.

The scale-independent reference growing mode attains equality. Thus the same upper bound transfers to the instantaneous rms derivative in that approximation with a fixed window. In longitudinal gauge the additional 3Φ′ term has no derivative bound from a potential amplitude bound alone. A bounded, rapidly varying potential illustrates the gap. The actual [581 proxy](../../research/581-eboss-qso-transfer.md) uses a finite difference of total or cold-plus-baryon density rms. Neither that full transfer nor the quasar estimator follows from this inequality.

One wording precaution for publication is to call the 10% change a **Weyl source amplitude**. A projected lensing bandpower change alone cannot bound the force pointwise. Zero slip makes the Weyl potential (Φ+Ψ)/2 equal to Ψ. The identification also requires applying the amplitude envelope to the common modes and times. A bound on a bare gravitational coupling would leave matter feedback uncontrolled.

## Prior art, relevance and judgments

[Baker, Ferreira and Skordis, Eqs. 33–34](https://arxiv.org/pdf/1310.1086#page=6) already derive the history dependence of fσ₈ through a response kernel for small departures from GR plus ΛCDM. The Euler equation and growth memory are established. The useful contribution here is the uniform finite envelope on the **total** force in two specified histories and its conversion to the registered redshifts. It prevents interpreting the lensing template as a simultaneous growth repair. I found no basis for claiming novelty of the general mechanism.

**Empirical viability.** The bounded late force fails the velocity target on both smooth backgrounds. No new survey likelihood or exclusion follows. Shear, multiple species, nonlinear evolution and tracer response remain outside the calculation.

**Predictive superiority.** Neither history gains an advantage. The shared bound tests a target taken from already inspected summaries. It makes no prediction of the observed lensing bands or a difference in survey scores.

**Explanatory superiority.** Unsupported. Both sides use conserved geodesic dust, a fixed flat expansion for each comparison, smooth dark stress, the growing preparation, equal incoming velocities and the same assumed force envelope. Flat GR with a vacuum density recovers the bound without the rolling mode, volume prescription or transition scale. Neither supplies the deformation. Reopen with an independently specified source, slip or earlier transfer that predicts both metric potentials and the tracer observable under the same calibration.

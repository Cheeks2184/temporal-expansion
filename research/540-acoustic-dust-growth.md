# 540 · How accurately does smooth growth transport an incoming dust mode?

**LV2/P2.** [Registration 2c222f9](../predictions/acoustic-dust-growth.md). Reverse the launch of [539](539-acoustic-dust-feedback.md). Use its exact linear equations and units, now over 1/2≤a≤1, 150≤k/H₀≤600 and 0≤β/M²≤10⁻⁸. This corresponds approximately to 0.05–0.20 h/Mpc in matter units. Retain the rounded dust and rolling history of 534. The same fixed background supplies the smooth comparison. This is not the multi-species CLASS training fit.

## Incoming state and goal

Set the dark rest perturbation D and velocity potential u to zero initially. Let dust comoving density D_m and Newtonian divergence T=k²u_m have unit initial infinity norm. Use an arbitrarily small overall linear amplitude. The potential and its time derivative follow from the constraints. With the same incoming dust data let the smooth reference solve

    D_s′=−T_s,     T_s′=−ℋT_s−B D_s.

This is ordinary subhorizon growth with a smooth additional background component. It omits both the dark perturbation and a relativistic momentum correction. Bound the absolute error of the two dust components relative to the size of the initial data. The result does not divide by the final velocity.

The homogeneous smooth propagator has infinity norm at most 3 throughout. Indeed its logarithmic norm is at most 1 since B≤0.93. The conformal duration is at most 2(1−1/√2)/√0.31<1.06 by dust alone and exp(1.06)<3. Let X,Y denote the suprema of the phase and dust norms as in 539. With zero initial phase the same bounds give X≤qY, q=b₁/(1−α) whenever α<1. The direct dust error is at most C Y, where

    C=3[c₁q+∫3A/k² dη].

For any such comparison with C<1, Y≤3+CY and the error is at most 3C/(1−C).

## Removing a fast derivative

The first bound already passes. As an additional check replace T by T*=T+L u, where

    L=A/s²=A/x+β k²/2,     L′=ℋ A(5+3x)/x

in the units of 539. The exact Euler equation cancels the term −A D. Relative to the smooth generator on (D_m,T*) the residual forcing is

    ( (3A+L)u−3A T/k²,    L′u−LΦ ).

There is no initial shift. Put U=1/(kb) and P=√(1+d²)/(bs) in the notation of 539. Then |u|≤UX, |D|≤PX, |Φ|≤(APX+BY)/k². The improved admissible constant, including conversion back at every possible endpoint, is

    C*=3∫ [q max((3A+L)U, L′U+LAP/k²)+max(3A,LB)/k²] dη + q sup(LU).

The correction works because the gravity source contains the derivative of the velocity potential, even if that potential is oscillating rapidly.

## Certificate

Run python -m experiments.acoustic_dust_growth. The [rational replay](../experiments/acoustic_dust_growth.py) encloses a and k on rectangular grids using the entire β interval in each cell. The prior [phase](../experiments/acoustic_retimed_phase.py) and [feedback](../experiments/acoustic_dust_feedback.py) helpers now also accept an interval for k. Both earlier registrations replay unchanged. The 16×4 grid gives absolute errors bounded by 0.000802 directly and 0.0000754 after the velocity change. The 32×8 grid gives **0.000615 and 0.0000624** respectively. Both bounds are uniform in time for the stated preparation and control both components.

**Judgments.** Conditional proved-math supporting corollary with a computed enclosure. This addresses the transport of dust data in one linear matter model. It does not fix or justify the initial dark state, bound the Weyl potential by the same number, calibrate a survey estimator or control nonlinear dust. A matched scalar with the same stress and inputs ties the result. No observation, preference over ΛCDM or explanatory reduction follows. A nonzero initial dark column and a physically sourced initial envelope are the next inputs.

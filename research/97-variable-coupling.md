# Can all four local speeds coincide during material acceleration?

At 11c7b52 the baseline was the strictly positive gap for constant D in [note 93](93-finite-slope.md). In [note 49](49-two-cone-paths.md), test matter already permitted exact speed coincidence at one instant. The question here is whether it survives a **gravitating** fluid whose longitudinal sound is counted, and what bound replaces the constant-coupling result. A smooth rolling regular event with all four speeds equal and opposite proper-time acceleration signs suffices for the first test. Keep a canonical scalar, smooth V>0, e>0, 0≤p≤e and the universal material metric g+D(φ)dφ⊗dφ. Bounds on field derivatives below refer to this canonical normalization. Changing field variable by integrating √|D| transfers the coupling variation to the kinetic term and is singular at a simple zero.

## A derivative that changes clocks while leaving the principal speeds fixed

Use the units, homogeneous flat expanding data, Einstein proper time and conserved comoving particle number of [note 90](90-rolling-potential.md). With u=dφ/dt, M the reduced Planck mass, b²=1−Du² and N=log a, material clocks read dτ=b dt. Put H=dN/dt, K=1+De/b³ and G=1−Dp/b. As before, ρ=u²/2+V+e/b=3M²H², p_total=u²/2−V+bp and q_E=(ρ+3p_total)/(2ρ). The matter action contributes −a³be. Its field derivative at fixed u is +a³eD′u²/(2b). Differentiating the full momentum a³u(1+De/b) then gives

    K du/dt = −3HuG − V′ − D′ e u²/(2b³),
    q_E−q_m = [−3Du²G−DuV′/H + D′u³/(2H)]/(b²K).

In the second line, differentiate Du² in −d log b/dN. Terms from the scalar equation and the explicit metric derivative combine using 1−De/(b³K)=1/K. Differentiating ρ gives dρ/dN=−3(ρ+p_total) with de/dN=−3(e+p); the terms proportional to D′ cancel. Smooth initial data with b,K,G>0 define local solutions. No scalar momentum conservation is assumed. A common time-coordinate change leaves both proper decelerations invariant.

Terms with D′ carry fewer perturbation derivatives in the quadratic action. The frozen positive kinetic and gradient terms and the propagating speeds 1,b,√(G/K),b√(dp/de) are as in [note 21](21-fluid-cones.md). At D=0 the kinetic block is regular and the scalar and fluid principal terms decouple. This agrees with the distinction between D and its derivative in the primary disformal field equation. That paper uses dark-matter coupling in its cosmological example. [Koivisto, Mota and Zumalacárregui, Eqs. 7–9](https://arxiv.org/pdf/1205.3167v2)

At a simple zero D(φ*)=0 with u>0 and p=e all four local speeds equal one. Yet q_E−q_m=D′u³/(2H). For example in reduced Planck units choose V=1, D(φ)=2φ, φ*=0 and e=p=u²/2 at the event. The Einstein deceleration is 3u²/(u²+1)−1, which tends to two from below, while D′u³/(2H) grows without bound. The same theory admits a regular event for each prescribed 0<m<2 with q_E>m and q_m<0. At u=1 the two values are 0.5 and −0.72474. The signs persist locally by continuity; coincidence is instantaneous. Exactly at coincidence, positivity of V and the pressure cap forbid q_E≥2. Identically zero D returns to ordinary minimal coupling. Its simple zero keeps a physically nonzero derivative.

Duration gives a separate constraint for arbitrary signs: integrating the clock identity gives b_initial/b_final>exp(mΔN) during an interval with q_E≥m and q_m<0. The tensor and material light alone imply R_initial R_final≥b_initial/b_final. The product bound remains valid when the coupling crosses zero. Also d(Du²)/dN=2b²(q_E−q_m)>0 throughout, so it can cross zero only from negative to positive. These are kinematic statements, without a claim to optimal duration or an astronomical arrival test.

## What a relative coupling-slope prior costs

Impose |MV′|≤λV and |MD′|≤η|D| at the marked nonzero coupling. If the latter holds on a connected interval, a zero there forces D to vanish on that interval by the differential inequality. It precludes the simple-zero example. Fix λ finite. For either prescribed nonzero value of D and 0<m<2, denote the infimum of Δ=R²−1 by d(η), over regular data and smooth couplings/potentials satisfying these bounds, q_E≥m and q_m<0. Then

    lim_{η→∞} η d(η) = m√[2/(1+m)].

The same holds for m=2 at negative D. Including sound leaves this coefficient unchanged. For the proof use the three-mode ratios first, X=1+Δ, and t,z,y,c of [note 91](91-log-slope-gap.md). The new derivative magnitude is at most η t√(3t/c)/(2b²K). The identity c=3(t+y)/[2(1+q_E)] and 1/(b²K)≤X bound it by η Δ X√[(1+q_E)/2]. The remaining terms are bounded by Δ[3+λF_m(X)] from note 91. Divide by √[(1+q_E)/2] before taking a limit. Since q/√[(1+q)/2] is increasing for q>0, every admissible event satisfies

    m√[2/(1+m)] < Δ {η X + [3+λF_m(X)]√[2/(1+m)]}.

This excludes coincidence at fixed finite slopes and gives the lower limit even when q_E varies along near-minimizing sequences.

For sharpness choose t=h/η, z=t², p=e, u>0, and set c=3[t+z(1+b²)]/[2(1+m)] so q_E=m. A constant potential with |D|V=c−t/2−z is positive for small t when m<2. At m=2 it equals z(b²−1)/2>0 for negative D. Choose an exponential D with the prescribed value at the event and M D′=η|D| there. The lapse satisfies b²=1−sign(D)t. The scalar squared speed differs from unity by O(t²) and lies on the same side of unity as b², so Δ/t→1, including sound. Hubble damping contributes O(t); the new derivative tends to h√[(1+m)/2]. Any h>m√[2/(1+m)] therefore gives strict material acceleration for sufficiently large η. All finite members are regular. The limit compares theories under a canonical derivative budget and does not determine the real coupling law.

The [numerical replay](../experiments/varying_coupling.py) checks the simple zero directly by differentiating the material Hubble rate and tests the signed exponential witnesses, including the positive but small endpoint potential. This conditional counterexample closes a pointwise obstruction. A physical explanation still needs an independently specified coupling or measurement of its derivative.

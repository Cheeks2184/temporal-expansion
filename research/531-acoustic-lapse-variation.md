# 531 · Which stress follows from the projected scale dependence?

**LV2/P4.** [Protocol bb96fb1](../predictions/acoustic-lapse-variation.md). Take the bulk functional of [530](530-expanding-clock-hessian.md) on arbitrary prescribed homogeneous histories. Supply unit positive Lorentzian action coefficient to fix the stress convention. The logarithmic change carries a loop factor of magnitude 1/(16π²) per unit log scale. The compensating local part runs oppositely. Finite parts are independent. This tests the derivative order needed in the fixed-sector effective action, not a scale-dependent observable.

## Ward identity

Use matter proper derivative ∂=N⁻¹d/dt, H=∂ ln a, D=∂H, x=c² and ∂x=−6Hx(1−x) at fixed winding and charge. Write

    I=∫ dt N a³ f,     f=[(1+6x)D+(5−3x+18x²)H²]²/(2x^(3/2)).

The coordinate spatial volume is suppressed. For n=δ ln N at fixed a, δH=−nH, δD=−2nD−H∂n and δx=0. For y=δ ln a at fixed N, δH=∂y, δD=∂²y and δx=−6x(1−x)y. This uses the background solution for every prescribed metric, including the induced changes in its clock charges' conjugate velocities. For compact variations define A=∂+3H. With δI=∫dt Na³(−ρ_I n+3p_I y), integration by parts gives

    ρ_I=H f_H+2D f_D−f−A(H f_D)=3f−A(H f_D),
    3p_I=3f−6x(1−x)f_x−A(f_H)+A²(f_D).

The [symbolic check](../experiments/acoustic_lapse_variation.py) verifies ∂ρ_I+3H(ρ_I+p_I)=0 without any Friedmann equation. Run python -m experiments.acoustic_lapse_variation. The coefficient of ∂D in ρ_I is −H(1+6x)²/x^(3/2). For H≠0 one can vary this jet at fixed a,H,D. No constant changes of the Einstein, vacuum and two homogeneous density inputs can reproduce it on all these histories. This off-shell statement permits field redefinitions with induced changes to matter couplings and permits order reduction on particular solutions. Higher derivatives here do not prescribe extra nonperturbative initial data.

## Checks at both ends

For ∂H=−nH² with constant n, ∂D=2n²H³. At x tending to one or zero put L=5−3x+18x²−n(1+6x). In units H⁴/c³ the limiting density is

    3L²/2 − [9(1−x)+3−3n] (1+6x)L.

The 9(1−x) term comes from c⁻³. When the limiting density coefficient is nonzero, pressure divided by density tends to (4n−9(1−x))/3−1 by continuity. Direct variation gives density and pressure (180,300) for n=2, x→1 and (−63/8,63/4) for n=3/2, x→0. In the latter formal limit H⁴/c³ grows as a³ while the original rolling density falls as a⁻³. These are asymptotic coefficients of the local scale variation. Equal signs or sizes for a full renormalized stress would require information about matching, nonlocal terms and state. The short-wavelength approximation and the background EFT may cease to apply much earlier.

**Judgments.** Conditional proved-math supporting corollary. Relative to ΛCDM with a classical vacuum there is an additional scalar contribution in this prescription. The same reduced scalar operator gives the same running. There is no empirical or predictive verdict, no derivation of the vacuum scale and no evidence here for a new late accelerating solution.

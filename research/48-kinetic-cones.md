# Can a nonlinear kinetic action make the signal cones universal during acceleration?

**Decision rule.** Replace the canonical scalar in the [pressureful calculation](21-fluid-cones.md) by a smooth shift-symmetric P(X), keep the constant disformal D and Einstein gravity, and normalize P(0)=0, P_X(0)=1. A vacuum scalar action that matches material photons over a whole interval is physically different from matching one background state. Test whether such an action also matches the tensor cone during acceleration and whether positive material enthalpy preserves the match. Then ask for the weakest unavoidable speed split across the full class at a regular accelerating state with nonnegative total Einstein pressure. The disformal identification of the DBI kinetic function is established prior work. [Magueijo, Eqs. 43–45](https://arxiv.org/pdf/0807.1689v2)

## Action and characteristics

Use flat expanding FLRW, signature −+++, units c=ℏ=1 and zero cosmological constant. X=−g⁻¹(dφ,dφ)/2=u²/2 with u the Einstein proper-time field velocity. X and P have dimensions of energy density and D inverse density. Material clocks and test photons couple to g+D dφ⊗dφ, with b=√(1−2DX)>0, material proper time b dt and common scale factor a. For a comoving isentropic fluid conserve a³n, write e=e(n), p=n e_n−e and require positive enthalpy and 0<dp/de≤1 when fluid is present. Initial data fix a, the fluid abundance, a regular charge branch and the expanding Einstein constraint. Spatially homogeneous time relabelings change none of the proper speed ratios. Write r=P_X and F=r+2XP_XX. The constraint, pressure, conserved charge J and its evolution are

    3M²H_E²=ρ=2Xr−P+e/b,       p_total=P+bp,
    J=a³u(r+De/b),             K du/dln a=−3uG,
    K=F+De/b³,                 G=r−Dp/b.

These follow by varying lapse, spatial scale and scalar respectively; d e/dln a=−3(e+p) gives the charge derivative. The same material-field change of variables in the frozen principal action as in the canonical calculation adds De/b³ and −Dp/b to the scalar kinetic and gradient coefficients. The uncoupled P(X) coefficients follow directly by expanding X to second order. Thus the Einstein-frame squared speeds are 1 for tensors, b² for photons, C=G/K for scalar perturbations and b² dp/de for longitudinal sound. Require K,G>0, ρ>0 and a common spacelike time slice. An equal wave speed does not remove either physical mode. The two metrics coincide at D=0; a nonlinear kinetic scalar can still have its own acoustic cone. In the normalized smooth small-X vacuum all limiting speeds approach the canonical ones.

## Exactly matched clocks and waves in vacuum

In vacuum the condition r/F=b² at all X>0 is P_XX/P_X=D/(1−2DX). On the regular connected interval containing the normalized vacuum, integration gives P_X=1/b and P=(1−b)/D; P=X for D=0. Equivalently the difference of the two metric volume elements generates this scalar action. Its vacuum pressure-to-density ratio is b, its kinetic coefficient is b⁻³ and its density is (1/b−1)/D. With nonzero charge, b⁻²=1+D J²/a⁶ and dln b/dln a=3(1−b²). Writing q for deceleration in the indicated time yields

    q_m=q_E+dln b/dln a=(7+3b−6b²)/2.

Acceleration therefore needs D<0 and b>b_c=(3+√177)/12≈1.358678. At such a point scalar and light share the faster cone and the tensor speed is smaller by the factor b. The D<0 expanding branch begins above a_min=(|D|J²)^(1/6). The entire regular accelerating interval has ln(a_end/a_start)<−ln(1−b_c⁻²)/6≈0.130042. The limiting past endpoint has divergent scalar velocity and pressure. The equation of state on this branch has p/ρ>1. This solution uses the exact kinetic action outside a small-X Taylor truncation.

On supplying finite matter to the same action,

    G−b²K=−D(e+p)/b.

An independent fluid with positive enthalpy splits the two cones whenever D≠0 on a regular branch. No choice of a fixed vacuum P(X) can cancel independently variable enthalpy for all states at a fixed X. A pointwise coincidence for a particular density and pressure is possible. This universality test assumes fixed matter couplings; it supplies no microscopic derivation of the underlying Lorentzian metric.

## An action-independent floor on the speed spread

For general P(X), q_E=(1+3p_total/ρ)/2≥1/2 under the stated pressure assumption. Differentiating b and using the charge yields q_m=q_E+3(b⁻²−1)C. Strict acceleration needs b>1 and (1−b⁻²)C>1/6. Let S be the square of the fastest-to-slowest ratio among tensor, photon and scalar. Since the tensor speed is one, b²,C≤S. Consequently (1−b⁻²)C≤S−1, giving

    fastest / slowest > √(7/6) ≈ 1.08012.

Adding sound cannot reduce the spread. This weakens the stronger bound previously obtained with a canonical scalar. The [Lean theorem](../formalization/Kinetic.lean) checks the cleared ordered-ring inequality only. The field equations, pressure hypothesis, characteristics and limiting constructions above and below are written mathematics.

**Sharpness with a stable vacuum and causal fluid.** Fix k=−D>0. At integer m≥2 set s=7/6+1/m, X_m=(s−1)/(2k) and P_m=X_m(z+z^m) with z=X/X_m. These are normalized, monotone and convex on X≥0, with positive vacuum kinetic and gradient coefficients. At z=1, b²=s, r=1+m and F=r+2m(m−1). Choose p=1/k and e=b³(F−r/s)/k−p, positive for sufficiently large m. The local affine equation of state p(e′)=p+e′−e has dp/de′=1 and positive enthalpy near this point. An isentropic realization has e(n)=(e−p)/2+(e+p)(n/n₀)²/2 at n=n₀. This specifies each background independently.

Now K=G/s>0, so scalar, light and fluid sound all travel at b; the tensor alone travels at one. The total pressure stays O(1/k) while ρ grows as m²/k. Thus q_m=1/2+O(m⁻²)−3(s−1)=−3/m+O(m⁻²)<0 for large m. The spread approaches √(7/6) from above. This is an infimum over actions and fluid states, not a claimed attractor. With one fixed k and a fixed smooth action having P_X>0 from the normalized vacuum, approaching this infimum would force b²→7/6, X→1/(12k) and p_total/ρ→0. Scalar pressure at that X is strictly positive, K>0 bounds e from above, and nonnegative fluid pressure then prevents the limit. Negative total pressure, an independent cosmological constant, or a varying D changes the bound. A local speed gap alone requires a history and source calibration for an astronomical arrival test. [Synthetic replay](../experiments/kinetic_cones.py)

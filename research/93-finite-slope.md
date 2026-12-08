# The least speed spread at finite scalar slope

At 58c18e4 the open endpoint was q_E≥2. More generally, can a regular point with 0<m≤2 improve on the stiff-fluid example of [note 91](91-log-slope-gap.md) at finite λ? A point above the required acceleration change at a smaller spread would disprove that example's optimality. Use the positive potential, canonical scalar, constant disformal coupling, material proper time, fluid pressure cap and local hyperbolicity assumptions of [note 90](90-rolling-potential.md). The cosmological history, clock calibration and observational transfer in that note still apply. Only a single event is optimized. [Original disformal dynamics](https://arxiv.org/abs/1205.3167v2) · [Canonical logarithmic slope](https://arxiv.org/abs/gr-qc/9711068v2)

For fixed D<0 the infimum of d=R²−1 is the unique root in (0,m/3] of

    m = 3d + λ d · 2(f−1)√(3/f)/(2+d),     f=3(4+d)/[4(1+m)].

It is also the infimum when either coupling sign is allowed, and when the fluid sound mode is included. At m=2 the equation reduces to

    2 = 3d + λ√3 d²/[4(1+d/2)√(1+d/4)].

Thus √λ d tends to √(8/√3) at this endpoint. For fixed m<2, note 91 gives the faster decay proportional to 1/λ. Positive coupling cannot reach q_E≥2 at all with V>0 since its total pressure is strictly below the total density.

## Maximize the available force

We give a cone cap R²≤1+d, with d≤m/3≤2/3. Use t,z,c,y of note 91, r=b²K>0, k=3/[2(1+m)]. At fixed rolling and material data the deceleration condition is c≤k(t+y). The force ceiling is λ√(3t/c)(c−t/2−z)/r. It increases with c since the positive potential is proportional to c−t/2−z. Setting q_E=m maximizes the allowed force and minimizes the required change. A turning point cannot give opposite acceleration signs.

For D<0 set a=b², s=G/K, U=s−1, L=1/(1+aw), h=(a−1)/a and A=t/r. Both a and s lie in [1,1+d]. Direct substitution gives y=rU, z/r=UL, r=a/(1+UL), A=h(1+UL). The force coefficient per λ, divided by √(3/k), becomes

    J = √[A/(A+U)] N,       N=(k−1/2)A+(k−L)U.

For positive fluid and a rolling event, U,A>0. Holding a,U fixed, divide ∂J/∂L by U√[A/(A+U)]. The result is

    (k−1/2)h−1 + N h U/[2A(A+U)]
       ≤ h−1 + 3U/[4(1+UL)] < 0.

Here k≤3/2, N≤k(A+U), h≤2/5 and U≤2/3. Thus maximal pressure w=1 maximizes the force. At this pressure L=1/(1+a), and

    J=(k−1/2)√[A(A+U)] + (1/2−L) U √[A/(A+U)].

Both terms increase with a and U (allowing a constant zero term). Indeed A=(a−1)/a+U(a−1)/[a(1+a)] increases in both, since 1+2a−a²>0 throughout the cap. The function U√[A/(A+U)] also increases separately with A and U. The corner a=s=1+d maximizes the force. Hubble damping contributes 3(1−1/a)s≤3d, with equality at the same corner.

There t=d, z=d/2, c=df and |D|V=d(f−1)>0. A smooth positive exponential with M V′=λV and u>0 realizes the force. The sound and material light speeds coincide. The corner is regular, with the two decelerations and three characteristics as in note 90. The displayed change increases strictly from zero on this interval and is at least m at d=m/3. Strict acceleration requires approaching the root from above. If λ=0 the same family has change 3d on either side. Absolute D fixes dimensional densities but drops out of this comparison.

## Could the opposite sign reduce the cost?

For D>0 use a=1/b², U=1−G/K, L=1/(1+b²w). Then z/r=UL, y=rU and A=t/r=(a−1)(1−UL). The same expression for J holds, now with L≥1/2. Thus J≤(k−1/2)√[A(A+U)]. Since U≤d/(1+d) and A≤d(1−U/2), the product is at most

    A(A+U) ≤ d²(2+d)(4+d)/[4(1+d)²].

To see this, the derivative in U after substituting the upper value for A is d[1−d−(1−d/2)U]>0 on this cap. At the negative-sign corner A=2d/(2+d), U=d. Its product 2d²(4+d)/(2+d)² strictly exceeds the preceding bound, because 8(1+d)²−(2+d)³=d(4+2d−d²)>0. The second term in its expression for J is nonnegative. Positive-sign damping further decreases the change. This comparison suffices for the infimum over both signs. The optimum with a mandatory positive coupling at 0<m<2 remains separate.

The [offline replay](../experiments/finite_slope.py) compares the analytic threshold with the sourced background and challenges the ceiling away from the stiff family on both signs. The result is written mathematics under the stated pressure cap. It requires neither a measured scalar arrival time nor a cosmological likelihood.

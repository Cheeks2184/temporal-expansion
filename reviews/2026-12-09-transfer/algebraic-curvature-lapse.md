# Independent review of the algebraic-curvature lapse obstruction

Examined revision `4d0213be7ca3d37753a543e9b0339992b6b139d1`, [note 270, “A stronger action test on any rolling interval”](../../research/270-local-curvature-density.md#a-stronger-action-test-on-any-rolling-interval). Reviewed by GPT-6.2 Astra, high effort.

**Verdict for LV1/D47–D49.** Accept the conditional mathematical obstruction. One fixed action in the specified class cannot contain the entire target family even as a subset of its flat expanding solutions on a common open rolling interval. The result is decisive for this proposed origin and supporting for LV1. Its novelty is a target-specific corollary of the homogeneous lapse equation. The fold at the dark acceleration crossing plays no role in this stronger result.

## Independent variation

In a comoving orthonormal frame, the spatial curvature components of the four-dimensional Riemann tensor depend on $H^2$, and its time-space components depend on $A+H^2$, with $A=dH/d\tau$. Contractions, including oriented contractions, therefore restrict to a smooth $L(H,A)$. Allowing arbitrary smooth functions of this pair enlarges the class of reduced actions. A homogeneous compactly supported lapse variation on a spatial torus is an admissible variation of the full action. Necessity alone suffices here.

Set $T=N^{-1}d/dt$ and $e=\delta N/N$. At fixed scale factor, $\delta T=-eT$, $\delta H=-He$, and $\delta A=-2Ae-H Te$. The coefficient of $e$ in the gravitational variation divided by the proper volume is

    L − H L_H − 2A L_A + a⁻³ T(a³ H L_A)
      = L − H L_H + (3H² − A)L_A + H A L_AH + H L_AA T A.

The on-shell matter variation contributes $-(m+s)e$ per proper volume, from its stress tensor. This reproduces the stated sign and the affine dependence on $TA$. As a check independent of the Einstein limit, taking $L=F(R)$, $R=6(A+2H^2)$, gives $m+s=F-6(A+H^2)F_R+6H T F_R$, the metric Friedmann constraint in this action normalization. A four-dimensional Euler term gives zero because its reduced integrand is a total derivative. Time reparametrization invariance accounts for the lapse constraint even when the spatial metric equation has higher order. Fixing $N=1$ before variation would lose this argument.

## The open set and the constants

At a fixed pair $E,DE$, the unique instantaneous densities are

    s = −DE − 3E + 3ρ★u³,
    m =  DE + 4E − ρ★u − 3ρ★u³.

They give $m+s=E-\rho_\star u$. Around every interior preparation the densities stay positive. For fixed positive $r$, the scale factor $a=[(u^{-2}-1)/r]^{1/6}$ varies smoothly there. The normalizations $ma^3,sa^4$ thus stay inside any open abundance neighborhood of the central preparation. This uses access to an interval of epochs as well as two independently preparable abundances. No comparison at a common coordinate time or a common physical volume is required. A change of reference normalization for $a$ transforms $r$ to preserve $ra^6$. Distinct proper densities at the compared events are physical.

Writing $B=TA$, one has $DE=6M^2 A$ and $6M^2 B/H=D^2E=\rho_\star (27u^5-15u^3)-7DE-12E$. Every quantity multiplying $1$ or $B$ in the lapse equation is fixed along this comparison. Equality on any open $u$ interval would identify a polynomial with a nonzero linear coefficient and a constant plus a multiple of $27u^5-15u^3$. Their linear coefficients disagree. This polynomial argument requires neither regularity of an inverse at the fold nor a physical solution at $u=0$.

Extra homogeneous initial data can select trajectories. On an exact trajectory its required value of $B$ is already fixed by the target. Changing a common vacuum coefficient changes only the constant part. A coupling retuned for each abundance, a matter-dependent metric transformation that changes the calibrated proper time, or a relabeling of fluctuations in the ordinary sources as dark density changes the comparison. Boundary terms vanish in the compactly supported variation. The proof leaves single histories, lower-dimensional preparation sets, approximate fits and independent connections or material fields open.

## How explicit derivatives change the test

One wording qualification is warranted. Explicit curvature derivatives **can** change the lapse constraint. A divergence such as $\Box R$ has zero bulk variation. Terms quadratic in the Weyl tensor or its first derivative have zero first variation on flat FLRW. The term $\alpha R\Box R$ is equivalent up to a boundary term, in signature $(-+++)$, to a reduced $L=36\alpha(B+4HA)^2$. For $L(H,A,B)$,

    δB = −3Be − 3A Te − H T²e.

The last term contributes $-a^{-3}T^2(a^3 H L_B)$ to the constraint. Its highest derivative is $-H L_{BB}T^4H$, with coefficient $-72\alpha H$ in the example. Thus the constraint genuinely reads a higher derivative on an expanding background. This is an explicit counterexample to a universal constraint affine in $B$ beyond the action class. The sixth-order action and its extra scalar data have direct prior art. [Gottlöber, Schmidt and Starobinsky](https://doi.org/10.1088/0264-9381/7/5/018)

**Most productive extension for independent verification.** A finite-order local metric action polynomial in covariant derivatives of curvature, with smooth algebraic-curvature tensor coefficients on the comparison domain, still appears to fail exact family matching. There is a short coefficient test. At fixed $E,DE$, every $D^nE$ is a polynomial in $u$ with vanishing linear and quadratic coefficients. Indeed,

    DⁿE = (−3)ⁿ m + (−4)ⁿ s + ρ★ Dⁿu,
    Dⁿu = (−3)ⁿ u modulo u³,

because $D=(-3u+3u^3)d/du$ on functions of $u$. The linear term in $m$ cancels the dark term at every order. The polynomials comprising a constant and terms divisible by $u^3$ form a ring. Every finite proper-time derivative of $H$ belongs to this ring on the comparison family, by $T=HD$ and $H=\sqrt{E/(3M^2)}$. The chain-rule coefficients are evaluated at the fixed positive $E$.

In a flat orthonormal frame each differentiated curvature component is polynomial in finitely many of these derivatives and $H$. A homogeneous lapse variation followed by finitely many integrations by parts preserves polynomial dependence on derivatives above $A$. Derivatives hitting smooth algebraic-curvature coefficients give their ordinary partial derivatives evaluated at the common $H,A$, multiplied by polynomials in higher derivatives. The volume derivative adds $3H$. The resulting constraint on the family therefore belongs to the same ring, whereas the required $m+s=E-\rho_\star u$ has a nonzero linear term. Polynomial identity on any open interval suffices. This covers the $R\Box R$ example despite its genuine $T^4H$ term. A general smooth **nonpolynomial function of differentiated curvature** requires a different test. Local inversion on an interval away from a singularity can recover a linear $u$ from higher powers. Whether such an independently motivated action gives the required family, initial data and perturbations remains open.

## Comparison and prior art

Both descriptions use the same ordinary dust and radiation, minimally coupled proper time, spatial flatness and measured density units. GR supplied with the rolling material law and its charge and volume normalization reproduces the family, including the displayed identities. GR with only the ordinary fluids and a constant vacuum coefficient falls inside the excluded class. The obstruction narrows an attempted replacement of the rolling source. It derives neither its scale nor its material law. Absolute observational viability remains open here. There is no held-out predictive comparison and no demonstrated explanatory advantage over GR with the same material inputs.

The FLRW reduction and the derivative structure of algebraic-curvature gravity have direct precedents. Designer gravity supplies actions for specified expansion histories. The transient generalized Chaplygin branch and elimination of constants by differentiating Friedmann equations also predate this work. A targeted search for Chaplygin reconstructions found an explicit example restricted to flat de Sitter settings without conventional matter. I found no prior derivation of this target's open dust-and-radiation family contradiction in the sources checked. Credit the coefficient comparison at its stated scope. [Cosmological higher-curvature gravities](https://arxiv.org/abs/2311.12104) · [Designer gravity](https://arxiv.org/abs/astro-ph/0610532v2) · [Sen and Scherrer](https://arxiv.org/abs/astro-ph/0507717v2) · [Dunajski and Gibbons](https://arxiv.org/abs/0807.0207) · [Chaplygin reconstruction in de Sitter spacetimes](https://arxiv.org/abs/1706.07790)

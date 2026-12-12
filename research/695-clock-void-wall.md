# 695 · A redshift caustic before matter shells cross

**LV2/P2, LV3/O1.** [Protocol 00fee7e](../predictions/clock-void-wall.md). The distant-observer Jacobian is standard in [Nadathur and Percival](https://academic.oup.com/mnras/article/483/3/3472/5237729). [Massara et al.](https://academic.oup.com/mnras/article/517/3/4458/6754744) study velocity sampling and the Jacobian with simulated tracers. Here construct a family of growing compensated spherical dust profiles with a common strict separation between two invertibility tests under [693](693-clock-void-shell.md)'s assumptions.

## Sensitivity of a shell

At fixed growth time τ and seed d=lim u/D>0 put A=∂ ln y/∂ ln d, θ=3y′/y=uw, p=A′/A. Varying the equation for ln y gives

    A″+(λ−1+2θ/3)A′=λ(1−u)A,     A∼dD/3.

Both A and A′ stay positive by the integrating factor. Hence p′=λ(1−u)−(λ−1+2θ/3)p−p². At the trial value p=1−u the right side minus the trial derivative is (1−u)(u+θ/3)>0. Since both tend to one and the difference equation has positive damping, p≥1−u. In particular A grows, so a nonincreasing seed profile is most vulnerable to real crossing at the final time.

## A compensated wall

At evaluation choose a smooth nonnegative bump B(ln q) with maximum .91, strictly below one, supported on an interval of width .5. Let ln y(q) be its integral from ln q to infinity. Then 0≤u≤1−exp(−1.365)<.8, the center is uniform and the exterior exactly unperturbed. Invert y to a seed shell by shell using 693 and A>0. At zero seed ∂y/∂d=D/3, so the inverse stays smooth there. Normalize the radial scale well inside the Hubble radius at evaluation. This is the formal Newtonian growing history, with no relativistic past extension asserted.

The logarithmic real slope is J=1+A d ln d/d ln q=1−B at evaluation and no smaller earlier. Use continuity for zero seed. Enclosed mass is proportional to q³, so local density relative to background is (1−u)/J, exceeding two at maximum B. The net excess enclosed by the outer boundary vanishes. A finite uniform core and the unperturbed exterior avoid endpoint singularities.

The observed comoving position is shifted along the fixed line of sight by fθ times the real parallel coordinate divided by three. At directional cosine μ the determinant from real to observed space is therefore

    J_s=1+fθ/3 + (fμ²/3) dθ/d ln r
       =1+fθ/3 − fμ² p B/(1−B).

Here ∂θ/∂ ln d=3A′. At maximum B and μ²≥.95, [694](694-clock-void-envelope.md) gives f≥.6^.555>.75, f≤1, θ≤.8(1.264) and p≥.2. Consequently

    J_s ≤ 1+.8(1.264)/3−.75(.95)(.2)(.91)/.09 < −.10.

Continuity gives an open negative region. Along the same line of sight the map is the identity sufficiently far away. A strictly decreasing segment between increasing exterior segments forces multiple preimages for an open range of observed coordinates. No generic order of degeneracy at a critical point is assumed.

**Judgments.** Conditional proved-math supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-void-wall.md). Even exact pointwise velocity calibration cannot guarantee a single inverse for a cold redshift map. The construction specifies a common final mass profile and selects the seed separately in each history. It does not identify actual voids with such walls, rule out models incorporating dispersion, or diagnose a pathology of the lapse action. Both histories admit the obstruction with common GR dust input. There is no predictive or explanatory ranking.

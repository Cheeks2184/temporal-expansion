# Can a rolling potential hide acceleration from the characteristic speeds?

The question at 362441b was whether a material clock can register accelerated expansion in a decelerating Einstein geometry while the tensor, material light and scalar speeds come arbitrarily close. The [zero-potential baseline](21-fluid-cones.md) requires a speed ratio above 2/√3. Before the replay we required a fixed Einstein deceleration margin, then tested a bounded scalar force and removed that bound. A single regular family approaching equal speeds would defeat a uniform pointwise gap. This is a calculation within a specified matter coupling. No arrival-time data enter it.

## Background and the quantity a clock measures

Take flat expanding Einstein gravity with reduced Planck mass M, a canonically normalized homogeneous scalar φ, smooth potential V, and one comoving isentropic fluid with e>0 and p≥0 in its rest frame. All material clocks and test photons use the metric g+D dφ⊗dφ with constant D. In Einstein proper time write u=dφ/dt, H=d log a/dt>0, b²=1−Du²>0, s=b⁻² and N=log a. Material proper time obeys dτ=b dt. Work in units c=ℏ=1. D has inverse energy-density units and V′ is the derivative with respect to the canonical field. Coordinate time changes preserve the two deceleration parameters defined with these proper times.

The comoving particle number is fixed, hence de/dN=−3(e+p). Variation of the lapse and scale factor gives
```
ρ = u²/2 + V + e/b = 3M²H²,     p_total = u²/2 − V + bp,
q_E = (ρ+3p_total)/(2ρ),         H_m = H/b.
```
The canonical momentum P=a³u(1+De/b) obeys dP/dt=−a³V′. Its two partial derivatives at fixed comoving number are ∂P/∂u=a³K and ∂P/∂N at fixed u =3a³uG, where K=1+De/b³ and G=1−Dp/b. Thus K du/dt=−3HuG−V′. These equations conserve total Einstein stress, dρ/dN=−3(ρ+p_total). The expanding Friedmann root together with regular initial a,φ,u and particle density specifies a local solution for a smooth equation of state.

The material deceleration is q_m=q_E+d log b/dN. At a rolling event set σ=V′/(Hu). Then
```
q_E − q_m = (1−s)(3G+σ)/K .
```
At u=0 the finite-force expression d log b/dN=−Du(du/dt)/(b²H) vanishes. At D=0 the two clocks agree. A potential contributes no derivatives of the perturbations to the principal part. For K,G>0 the three frozen Einstein-frame speeds are 1, b, √(G/K). Their largest-to-smallest ratio R is the same in material time. The separate longitudinal mode has speed b√(dp/de) under the acoustic hypotheses in note 21. These are local characteristics. [Koivisto, Mota and Zumalacárregui, Eq. 7](https://arxiv.org/pdf/1205.3167v2) · [Zumalacárregui, Koivisto and Mota, §IV.A](https://arxiv.org/pdf/1210.8016v2)

## Sharp pointwise bound

Require q_E≥q₀>0, q_m<0 and |σ|≤Λ. This prior bounds the force in units of H times the rolling field speed. Write X=R². For D<0, K≤1 and G≥1, so X=max(b²,G/K). In particular 1−s≤1−1/X and (3G+σ)/K≤(3+Λ)X. For D>0, K≥1 and G≤1, so X≥s. Here q_E−q_m=(s−1)(−3G−σ)/K≤(X−1)Λ. The D=0 case cannot meet both acceleration signs. It follows that
```
R > √[1+q₀/(3+Λ)] .
```
For 0<q₀<1 the threshold is an infimum even with smooth positive potentials. Set D=−d<0, choose b²=X above threshold squared, take u=√[(X−1)/d], e=bu², and cold dust p=0. Then K=1/X, G=1, both light and scalar travel at √X, and ρ+p_total=2u². Choose
```
V = u²[3/(1+q₀)−3/2],      H = u/[M√(1+q₀)],      V′ = ΛHu .
```
The resulting q_E=q₀ and q_m=q₀−(X−1)(3+Λ) attain the claimed limiting ratio from above. A smooth positive exponential realizes the given value and derivative. For Λ>0 its dimensionless logarithmic slope M V′/V is constant along the family, so changing the initial field value suffices in one fixed potential. A constant positive potential at each prescribed value works when Λ=0. For q₀>1 this dust construction requires a negative potential. At q₀=1, a differentiable globally nonnegative potential with value zero has zero derivative. Dust gives a three-speed sharpness result and has zero acoustic stiffness.

## Removing the slope bound and measuring duration

A fixed theory supplies an obstruction even when longitudinal sound is included. Take D=−d, the stiff equation of state e∝n², p=e and V=Aφ+Bφ² with B>0. At φ=0 take u>0, e=bu², and x=1+du². Then b²=x, K=1/x, G=x, both light and sound travel at √x, and the scalar travels at x. Substitution gives
```
R=x,     H=u/(√2 M),     q_E=1+x,
q_m=1+x−3x(x−1)−√2 MdA .
```
With √2 MdA>2, q_m stays strictly negative as x decreases to one, and q_E>2. This defeats a uniform gap without a relative slope limit for every 0<q₀≤2 in the stated class. The dimensional force A is fixed. The potential is bounded below and takes negative values away from the event. Each example is regular with H>0. The limiting H=0 state is outside the class. If different globally positive potentials are allowed, the dust family above also defeats the gap for 0<q₀<1 by choosing σ=(q₀+c)/(X−1)−3 to fix q_m=−c<0 as X decreases to one.

For sustained acceleration the [two-metric kinematics](49-two-cone-paths.md) gives an independent constraint. Integrating the exact identity yields log(b_initial/b_final)=∫(q_E−q_m)dN>q₀ΔN. For D<0 both endpoint lapses are at least one, hence the initial R exceeds exp(q₀ΔN). For D>0 both are at most one, hence the final R exceeds the same threshold. Approaching equal speeds at a single event therefore cannot preserve both acceleration signs and a uniformly small spread for a fixed positive number of e-folds. Application to arrival observations needs emission times, path integration and clock transfer.

The [offline calculation](../experiments/potential_cones.py) reuses the fluid characteristic block and differentiates the material Friedmann rate along the sourced background as an independent numerical check. It checks both coupling signs, the minimal-coupling and turning limits and both analytic families. The next question is whether the conventional bound on |M V′/V| with V>0 forces a uniform separation without a prior lower bound on the kinetic energy fraction.

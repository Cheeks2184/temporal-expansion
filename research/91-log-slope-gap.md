# How far apart must the speeds be for a positive scalar potential?

The [rolling-potential calculation](90-rolling-potential.md) bounded the force relative to Hu. At 9cb0a69 the open test was to replace that dynamical prior with |M V′/V|≤λ on a positive potential, while allowing the kinetic fraction u²/ρ to approach zero. A family with R approaching one at fixed finite λ would disprove a speed gap. The canonical logarithmic slope is familiar from exponential-potential cosmology. We use it in the universally coupled material geometry of note 90, with its separate clock and scalar characteristics. [Copeland, Liddle and Wands](https://arxiv.org/abs/gr-qc/9711068v2) · [Koivisto, Mota and Zumalacárregui](https://arxiv.org/abs/1205.3167v2)

Use the same regular expanding branch, ideal material clocks, canonical scalar, constant nonzero D and homogeneous isentropic fluid. Impose V>0, 0≤w=p/e≤1, e>0, q_E≥m>0 and q_m<0 at the marked event. For a propagating sound mode also require 0<dp/de≤1. Write X=R², Δ=X−1 where R compares the tensor, material light and scalar speeds. The following dimensionless variables remain regular as the kinetic fraction vanishes:
```
t=|D|u²,   z=|D|e/b,   y=z(1+b²w),   c=|D|ρ.
```

## A uniform finite-slope bound

Here t=|1−b²|≤Δ. Both b² and G/K lie between 1/X and X since they are squared speeds relative to the tensor. From the definitions, y=b²K |G/K−1|. Also 1/X≤b²K≤X. To see this for D<0, use 1≤b²≤X and 1/X≤K≤1 (since G≥1). For D>0 use 1/X≤b²≤1 and 1≤K≤X (since G≤1). Thus y≤XΔ. The Friedmann acceleration equation and the pressure cap imply
```
c = 3(t+y)/[2(1+q_E)] ≤ 3(1+X)Δ/[2(1+m)],
(t/2+z) ≥ (t+y)/(1+X),
V/ρ = 1−(t/2+z)/c ≤ 1−2(1+m)/[3(1+X)].
```
Use ρ=3M²H² in the magnitude of the force term |Du V′|/(b²HK) to bound it by λ√(3tc)(V/ρ)/(b²K). The Hubble damping part of q_E−q_m is at most 3Δ by note 90. Hence
```
m < q_E−q_m ≤ Δ [3+λ F_m(X)],
F_m(X) = X [3(1+X)−2(1+m)] / √[2(1+m)(1+X)].
```
For fixed finite λ this excludes a neighborhood of X=1 for 0<m≤2. If m>2, positivity of V/ρ alone requires X>(2m−1)/3. The inequality uses the pressure cap and the total Einstein energy balance. Bounding V′/(Hu) directly would lose control as u approaches zero. At u=0 the two measured accelerations agree.

## Sharp cost of a steep positive potential

For fixed 0<m<2, let d_m(λ) be the infimum of Δ over the accelerating events just specified, at any prescribed nonzero constant D. Then
```
lim_{λ→∞} λ d_m(λ) = m√(1+m)/(2−m).
```
Indeed F_m(1)=(2−m)/√(1+m)>0. Any sequence with bounded λΔ as λ tends to infinity has X tending to one. The preceding inequality therefore gives the lower limit, including sequences of arbitrarily near-minimal events.

For D<0 set b²=X, t=Δ, z=t/2 and take the stiff fluid p=e with u>0. Then G/K=X, b²K=(1+X)/2 and the squared sound speed is also X. Set q_E=m by choosing c=t f, where f=3(3+X)/[4(1+m)]. The required local potential V=(c−t)/|D| is positive. Take M V′=λV. Direct substitution gives
```
q_E−q_m = 3Δ + λΔ [2(f−1)/(1+X)] √(3/f).
```
The bracket including the square root tends to F_m(1). Thus Δ=h/λ gives strict material acceleration for all sufficiently large λ whenever h>m/F_m(1). For D>0 choose b²=1/X, t=1−b², z=t/2 and M V′=−λV. Now G/K=b², b²K=(1+b²)/2, c=t·3(3+b²)/[4(1+m)] and t/Δ→1. The damping term is −3t and the positive force has the same leading coefficient. These are regular initial data in a positive exponential potential of the specified slope for each λ. Sound coincides with material light. Including longitudinal sound in the spread therefore gives the same sharp leading cost.

At m=0.4 the [numerical brackets](../experiments/log_slope_gap.py) give 0.295723 < λ d_m(λ) < 0.295740 for λ=10,000 (bounds rounded outwards). The limiting value is 0.29580399. The replay solves the displayed finite-slope ceiling and the explicit stiff family and checks strictly accelerating points against the background equations. The ceiling is increasing for 0<m<2. Continuity and opposite signs across the regular witness crossing supply events arbitrarily close on the accelerating side. Double-precision time derivatives are checked only at moderate slopes. These pointwise results give neither a best finite-λ threshold nor a cosmological likelihood. The vanishing coefficient F₂(1) leaves a separate endpoint asymptotic problem.

# 275. Preparing the radiation that accompanies a rolling dark packet

**LV2/D42.** At the resonance of [note 263](263-moving-clock-acoustic-source.md), each incident carrier individually lies off the radiation cone. The [compact launch calculation](271-travelling-compression-data.md) gives two adjustable radiation readings. Determine both values for a specified incoming prescription and bound their departure from it during linear transport, uniformly over a finite packet band. The baseline is GR with the identical constrained material and ideal radiation. A pole or a large free acoustic component in this preparation would invalidate its use as the incoming branch. The [earlier single-mode calculation](252-forced-radiation-wave.md) gives a frozen forced-density ratio. The issue here is the time-dependent initial pair including gravity and its error after transport.

## Exact two-fluid evolution

Use conformal time η, ℋ=a′/a, reduced Planck mass M and Newtonian gauge, with equal scalar potentials Φ=Ψ. Use only positive rolling dark density and perfect radiation, without ordinary dust, on the expanding compact flat background of note 271. Consider nonzero scalar modes, infinitesimal amplitudes and no anisotropic stress. The matched local dark fluid has enthalpy h_d, rest-frame speed c²=1/(1+ra⁶), and background pressure derivative b=p_d′/ρ_d′=−3c². The enthalpy of radiation is h_r=4e/3 and its squared sound speed is s²=1/3. Define g_j=a²h_j/(2M²), with dimensions of inverse conformal length squared. Use the peculiar velocity divergence θ_j in the convention δ_r′=−4θ_r/3+4Φ′. Define dimensionless pairs

    X=(u,v)=(δρ_d/h_d+3ℋθ_d/k², θ_d/k),
    Z=(z,w)=(3ζ_r, θ_r/k),      ζ_r=δ_r/4−Φ.

Here u is the comoving dark density divided by enthalpy. The absence of anisotropic stress and the separate perfect-fluid conservation laws give

    Φ=−[g_d u+g_r(z+3ℋw/k)]/(k²+3g_r),
    u′=−k v+3ℋ b u+3g_r(w−v)/k,
    v′=k c²u−ℋ v+kΦ,
    z′=−k w,                  w′=k s²z+2kΦ.

In the dark Euler equation the rest-frame correction to the pressure converts the density into u. Differentiating u uses Φ′+ℋΦ=(g_d v+g_r w)/k and ℋ′−ℋ²=−g_d−g_r. These formulas retain the radiation contribution to its own potential. The metric has no independently chosen scalar potential once both fluid pairs are fixed. [Ma and Bertschinger](https://arxiv.org/abs/astro-ph/9506072) · [Rest-frame sound-speed convention](https://arxiv.org/abs/astro-ph/0307100) · [Fixed-winding reduction](260-quadratic-winding-mode.md)

## Incoming state and a finite transport bound

Let J_c have rows (0,−1) and (c²,0), and define J_s likewise. Collect the exact equations above as

    X′=(kJ_c+B)X+E Z,           Z′=G X+(kJ_s+D)Z.

This defines B,E,G,D by coefficient extraction. In particular G has only the lower left entry −2k g_d/(k²+3g_r). Work on a closed time interval with a positive gap |c²−s²|, and c bounded away from zero. A matrix T(η,k) specifies both accompanying radiation readings via Z=T X. Its residual in the equations is

    R(T)=(kJ_s+D)T+G−T(kJ_c+B+ET)−T′.

Use the following prescription for every carrier and sideband at launch:

    T₀ = [2g_d/((s²−c²)(k²+3g_r))] I,
    R₀ = R(T₀),
    T₁ = −(J_s R₀+R₀ J_c)/[k(c²−s²)],      T=T₀+T₁.

The first term satisfies k(J_s T₀−T₀ J_c)+G=0 exactly. The identity J_s²=−s²I and its dark counterpart give k(J_s T₁−T₁ J_c)=−R₀. Thus the second term corrects the change of the forced mode during flight, including the slow Euler terms. For example, at the specified c²=13/27 with equal radiation and dark rest densities one has g_r=ℋ² and g_d=7ℋ²/18. There T₀=−(21/4)ℋ² I/(k²+3ℋ²). Both velocity and curvature are fixed by the prescription.

There is a directly evaluable error bound. Let L=Z−TX and use the radiation norm |(z,w)|_s²=s²|z|²+|w|². The exact equation is L′=(kJ_s+D−TE)L+R(T)X. Since kJ_s is skew-adjoint in this norm, launch with L_i=0 to obtain

    |L(η)|_s ≤ ∫ᵢ^η exp[∫ₜ^η ||D−TE||_s dη′] |R(T)X(t)|_s dt.

The bound also transports a launch mismatch by the same exponential. One can bound X without a mode integration. Use the combined time-dependent norm c²|u|²+|v|²+s²|z|²+|w|² for the squared amplitude. Its square root grows by at most the exponential of the integral of |c′/c| plus the induced norm of the full nonprincipal block matrix with rows (B,E),(G,D). This follows by differentiating that squared norm. It gives a conservative bound in terms of initial amplitudes alone.

For scale dependence, let H_* bound ℋ, with its first two derivatives bounded by constants times H_*²,H_*³, respectively. On this regular compact background c,b and g_j/H_*² and their first two derivatives in H_*η are bounded. Fix those bounds and the speed gap. Uniformly for k≫H_*, B=O(H_*), E,G,D=O(H_*²/k), T₀=O(H_*²/k²), R₀=O(H_*³/k²), T₁=O(H_*³/k³). Derivatives of these slowly varying coefficients cost at most one H_* per derivative used. The uncancelled terms in R(T) are DT₁−T₁B−T₀ET₁−T₁ET₀−T₁ET₁−T₁′, hence O(H_*⁴/k³). Over a fixed interval of duration at most a constant times 1/H_*, the residual radiation is O((H_*/k)³) in units of the incoming dark amplitude. The estimates sum in the squared Fourier norm using the lowest retained k for a finite band. They require a common nonzero speed gap throughout the interval. Extrapolation to c²=s² or beyond the material theory's range of wave numbers requires a different calculation.

## Physical launch on the compact slice

At launch normalize a=1. For a selected X_i and Z_i=TX_i, the rest-density profile of note 271 is f=−u. If the radiation velocity relative to the clock normal is grad U, Fourier velocity divergences give U=(v−w)/k. The longitudinal shift constraint gives σ=−k v−3g_r U. Finally choose the radiation rest-density shift d from

    d=[z/3−ζ₀]/[1/(4e)+1/(2M²k²)],
    ζ₀=−h_d f/(2M²k²)+ℋσ/k².

These choices solve both initial matching equations of note 271 simultaneously, including the change of dark coordinate velocity when the shift changes. Reality and inversion parity can be imposed by reflecting the two lobes. The gauge-invariant curvature derivative is ζ_r′=−kw/3. One may prescribe v for the desired direction in each lobe. This is a linear preparation; the choice of the accompanying radiation has a specified approximation order. The residual L is the departure from that prescribed graph and includes any remaining forcing error.

**Judgments.** The initial free-sound uncertainty for this preparation now has a transport bound. A mixed second-order outgoing amplitude, nonlinear constraint propagation and an upper wave number from the material theory still enter a finite scattering test. No empirical amplitude has been measured. Predictions tie for the identical GR matter system, and this preparation supplies no independent dark scale. The next test is the mixed radiation datum on the initial slice after the two incident branches and the quadratic constraint correction have been specified.

The [independent referee](../reviews/2026-12-09-transfer/transported-incoming-radiation.md) verifies the linear transport and identifies the remaining initial freedom explicitly. At nonzero output K, the mixed derivative of any smooth two-parameter readout equals its Hessian on the two incident arms plus its linear response to their mixed initial data. The two strictly positive coefficients of note 271 therefore permit an arbitrary mixed radiation pair, even with both single arms fixed.

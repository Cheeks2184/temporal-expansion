# 457. A dynamical square-root amplitude that stays constant on the entire rolling background

**LV2/P4 and P1.** A positive scalar can turn the calibrated square root into a theory affine in the clock kinetic invariant. A particular choice of amplitude coordinate makes its aligned value constant for every charge sector and expansion history. Giving it an ordinary kinetic term then leaves the original homogeneous solution exact at finite mass. The same choice supplies a closed, causal linear pressure response with two extra initial data. Its gap is free. This provides a concrete dynamical comparison for the effective theory rather than a bound on the base action. [Registration](../predictions/dynamical-volume-amplitude.md) · [Frozen pole test](456-gapped-clock-pole.md)

## Action, stationary branch and input cost

Let Y=−g⁻¹(dφ,dφ), s=1−AY, 0<s<1, l=−λ>0, and let J denote the oriented four-label Jacobian divided by √(−g). Use signature −+++, ordinary minimally coupled matter, Einstein gravity, and the original constants A,b>0. The base matter density in the action is −l√s/b+lJ. Introduce a positive scalar z of units √l and constant F²>0, with the extended covariant material Lagrangian per unit proper four-volume

    L = lJ − [√l/(2b)] [s z+l/z] − (F²/2)g⁻¹(dz,dz).

Without the kinetic term this is the elementary stationary representation of the square root, with zₛ=√(l/s). The difference from the base Lagrangian off shell equals −√l(√s z−√l)²/(2bz) before adding the kinetic term. On the stationary branch its first variations in λ, φ, the metric and the reference labels therefore agree with the base variations. Promoting an auxiliary scalar to a propagating amplitude, and the presence of two acoustic branches in such realizations, are prior art. The point specific to the constrained material is the choice of amplitude coordinate using the physical charge-to-winding relation. [Babichev and Ramazanov](https://arxiv.org/abs/1704.03367) · [Babichev, Ramazanov and Vikman](https://arxiv.org/abs/1807.10281) · [Constrained clock and winding](130-covariant-family.md)

On the original aligned solution write C=Q/W for the conserved clock charge per positive spatial winding. Then l=Cs at every volume, even if the ordinary expansion history changes. It follows that z=√C, dz=0 solves the *full* amplitude equation for every F. The amplitude stress from derivatives vanishes; the same pressure, density, metric, matter proper time and both conserved quantities solve the extended theory. This is an exact embedding of the prepared branch. The action does not set z to √C for arbitrary incoming data. Away from the algebraic branch the multiplier equation is J=(s z+3l/z)/(4b√l), which need not coincide with the original J=√s/b. A microscopic postulate imposing the original volume equality on every configuration would distinguish these theories.

The construction chooses the variable to which the constant kinetic coefficient is assigned. Giving a kinetic term to a different, l-dependent reparametrization of the algebraic amplitude generally yields a different theory. The choice uses the known charge law. It does not derive that law or either original scale. The extended action also still contains a nondynamical multiplier, and is stated on l,z>0. A continuation through l=0 or a complete quantization has not been supplied.

## A local finite-frequency response

First freeze an aligned timelike background on a prescribed flat metric and take a nonzero harmonic. Spatial-label variation still makes λ uniform on each clock leaf. With constant background λ this sets δλ=0. Varying the multiplier fixes the nonzero label-volume perturbation, which can be lifted by a longitudinal displacement on a periodic cell. Fixed integrated winding imposes no extra condition on this linear harmonic. The spatial zero mode needs the separate charge constraint.

Write z₀=√C, μ=√Y, π=√K δφ, χ=F δz, K=A√l z₀/b. Expanding the material density yields canonical luminal gradient and kinetic terms for π and χ, together with −m²χ²/2+gχπ̇. There is no linear clock potential. Explicit differentiation gives

    m² = l^(3/2)/(bF²z₀³) = s^(3/2)/(bF²),
    g = A√l μ/(bF√K),       g² = √s(1−s)/(bF²),
    M² = m²+g² = √s/(bF²).

Both kinetic norms and the conserved quadratic energy are positive for nonzero q. Both high-frequency scalar characteristics in this frozen matter calculation have the ordinary light speed. The low-frequency speed squared is m²/M²=s. The light pole is exactly the upper two-field endpoint of note 456, with coefficient +(1−s)²/M² multiplying q⁴. Thus a positive sign is possible while preserving all aligned expansion histories. Equality with a particular higher-derivative operator's on-shell pole at one epoch would not identify its full stress tensor.

## Full linear closure with metric and ordinary radiation

The following perturbation equations retain the expansion and do not require q≫H. Work first in the uniform-clock slicing for a nonzero Fourier mode. Spatial labels enforce δl=0 there. Let α be the matter-metric lapse perturbation, q=k/a, h=ρ+p, and U=δz/z₀. Since the background amplitude is constant, U is gauge invariant. The amplitude gradient stress and momentum start at quadratic order. The remaining material momentum vanishes on the clock slices, so these are also the total dark rest slices at this order. The topological lJ has no metric stress. With δY=−2Yα, variation of p=L−lJ and ρ=2Y L_Y−(L−lJ) gives

    δp_rest/h = −α,       D ≡ δρ_rest/h = −α+U.

In particular the term ∂ρ/∂z=2Y L_Y/z₀ survives even though ∂p/∂z vanishes. In the amplitude equation the perturbation of its instantaneous stationary point on this slice is δzₛ/z₀=−(1−s)α/s. The background derivative of z vanishes, so metric lapse, shift and volume terms acting on the background in its wave operator also vanish. Eliminating α gives the exact linear closure in proper background time:

    Ü+3H U̇+(q²+M²)U = M²(1−s)D,
    δp_rest/h = sD + [(1−s)D−U],        M²(a)=√s/(bF²).

Use this pressure in the total dark energy and momentum conservation laws, which are coupled to Einstein gravity and the ordinary radiation variables with their own initial state. In Newtonian gauge D=δρ_d/h+3ℋθ_d/k²; the pressure transformation uses the background adiabatic derivative −3s. This procedure keeps the metric response. The amplitude equation in isolation does not solve for D. In the special flat, fixed-metric limit, total fluid conservation gives D̈=−q²(D−U). Combining it with the amplitude equation yields the same two poles as the canonical Lagrangian, including the heavy pole for finite q.

For a slowly varying particular solution put J₁=(1−s)D. The exact equation for U−J₁ has forcing −(∂t²+3H∂t+q²)J₁. Formally the first excess pressure divided by h is M⁻²(∂t²+3H∂t+q²)J₁. Uniform control of higher derivatives, any incoming homogeneous solution and the coupled metric is needed to use this expansion. In the frozen bare mode the expression gives precisely +(1−s)²q²D/M². The derived time dependence and the transient are both missing from a scalar-only frozen bound.

**Judgments.** Conditional analytic construction, supporting, pending independent challenge. Empirical viability gains a specified extension and a calculable test of the base pressure approximation. Its physical normalization F, prepared branch, perturbations and status at high frequency remain open, and no observation selects this extension. Predictive superiority over ΛCDM remains untested. Relative to the base constrained material it adds one field, one constant, its kinetic coordinate prescription, and a scalar displacement and velocity state. GR supplied with these identical inputs gives the same result. No explanatory superiority is established. Next compare the coupled radiation-density event for finite physical gaps and explicit oscillator preparations before using the construction in a thermal error budget.

[Symbolic replay](../experiments/dynamical_volume_amplitude.py) checks the stationary action variations, two rest-stress derivatives, physical gap and equality of both characteristic polynomials with SymPy 1.14.0.

[Independent scientific review at 74fb154](../reviews/2026-12-10-transfer/dynamical-amplitude-and-gap.md) verifies the result on the stated domain and records the gap, background and boundary-state limitations.

# Independent review of the matched dust holes and the active-mass crossing

**Revision examined:** `7562dfde2452d0ea5e72ff95a7127592c2a34e40`. **Assignment:** GPT-6.2 Astra, high effort, independent T3 scientific reviewer for [389](../../research/389-curved-dust-holes.md) and [390](../../research/390-dust-crossing-and-curvature.md). The question for LV1/D47 and LV2/D47 is whether conserved ordinary dust, with its own proper time, can generate the calibrated rolling history by spatial averaging. A full matched hole exceeding the proper-mass bound, or uniform dust expansion matching the target slope at the crossing, would overturn the respective claims.

**Verdict.** Accept both results as conditional mathematical corollaries of Einstein dust. The first rules out exact agreement on any regular expanding interval at the same rest mass. The second rules out agreement through the third derivative for a specified class of crossing slices. Both are supporting results. The nonuniform positive-density example below matches the third derivative and gives the next investigation a concrete starting point. This last construction is original work of this reviewer and requires separate scientific review before promotion.

## Matched holes

An independent route combines the averaged Hamiltonian and Raychaudhuri equations to eliminate the expansion variance and shear. For synchronous comoving dust at zero cosmological constant this gives

    V̈ = 12πGD − ∫ ³R dV.

For a full LTB shell, ³R = −4(ER)′/(R²R′). Write W=√(1+2E). The exact primitive including both endpoint terms is

    ∫ (ER)′/W dr = [R(W−1)] − ∫ R′ (W−1)²/(2W) dr.

Indeed E/W + (W−1)²/(2W) = W−1. The regular center removes the lower boundary and matching to a flat exterior removes the upper one. With W>0 and R′>0 the integrated scalar curvature is nonnegative and vanishes only for parabolic shells throughout. Contracting shells obey the same identity. Cutting the boundary inside an expanding homogeneous open dust patch gives ³R<0 and reverses the inequality. A radial neck requires a new proper-volume treatment. The target requires negative integrated curvature to reproduce its volume acceleration with dust alone, because its excess above 12πGD is 12πGV(s−p)>0. The sign concerns V̈. For a∝V^(1/3), ä/a=V̈/(3V)−2V̇²/(9V²). Even a decelerating flat dust universe has positive V̈.

The mass held fixed matters at first order. At a reference slice use R=r, m∝r³, and E=±εf with f a nonnegative smooth bump supported strictly inside the ball. Small ε admits regular expanding initial data and a flat collar. Relative to the same boundary gravitational mass M=m(b)/G,

    D−M = ∓(ε/G) ∫ m′ f dr + O(ε²),
    ∫ R′ (W−1)²/(2W) dr = O(ε²).

Thus V̈−12πGM has either sign, while the note's proper-rest-mass inequality holds for both profiles. Replacing the counted mass by a mass inferred from a homogeneous fit therefore loses the proof. No free choice of bang-time profile can change the sign for the registered readout. A time reparametrization would introduce an extra term proportional to V̇ in the second derivative. Dust proper time and the same comoving worldlines on each side fix that freedom up to a common time origin and units. No light propagation, source population or observational clock calibration enters.

[Note 266](../../research/266-dust-volume-moments.md) allows arbitrary fixed windows in parabolic LTB and independent target dust mass for its non-affinity test. Its curved homogeneous regional sum assumes a simultaneous bang. The closer predecessor is [268](../../research/268-matched-dust-curvature.md), which uses the same squared primitive and a simultaneous bang to fix an early-time coefficient, even if the target mass floats. Note 389 adds arbitrary regular epochs and variable bang times for complete matched holes at fixed proper mass. These are complementary domains.

Sussman gives the LTB proper-volume, gravitating mass and binding-energy framework. Lavinto and Räsänen explicitly find positive averaged curvature in examples with opposite central contrasts. Bolejko shows cancellation of the dipole for full-shell averages in the quasispherical Szekeres model, so adding that dipole alone does not evade the monopole test under the same matching and regularity conditions. Credit the target-specific obstruction as a corollary. [Sussman](https://arxiv.org/abs/0807.1145v4) · [Lavinto and Räsänen, §2](https://arxiv.org/pdf/1507.06590v3) · [Bolejko, §IV](https://arxiv.org/pdf/0808.0376v2)

## Uniform expansion at the crossing

At V=√2 U the rolling component satisfies w=−1/3, dw/d ln V=4/9 and V̇/V=3H. Thus d(s+3p)/dt=4sH, giving Q̇_target=−16πGsH. Ordinary dust of mean density d=D/V still makes ä/a=−4πGd/3 there. At uniform expansion, Q=0 forces the smooth shear to vanish everywhere. Every first derivative of the two quadratic fluctuations then vanishes pointwise, including their changing average weights. After matching V,V̇,V̈, the dust value of V⃛ exceeds the target by 16πGVsH. Proper time measured from this slice suffices. A common age from an assumed simultaneous bang is unnecessary.

For the periodic torus metric, multiplying the transverse scale factors gives one. Their opposite logarithmic gradients give mixed spatial Ricci eigenvalues (−2h′²,−h″,+h″). Isotropic extrinsic curvature at constant H satisfies the zero-current momentum constraint. Substituting 16πGρ=6H²−2h′² into the Hamiltonian constraint gives mean d, minimum d−s and mean curvature −16πGs for the stated amplitude. Smooth positive dust therefore realizes the claimed Cauchy data at d>s. The periods and amplitude are adjustable data. Buchert supplies the averaging equations and curvature integrability condition. Roy and Buchert illustrate how imposing a fluid closure can prescribe an effective history. Their standard Chaplygin closure differs from the restricted pressure here, p=−(U²/K²)s³. [Buchert, Eqs. 10 and 13](https://arxiv.org/pdf/gr-qc/9906015v2) · [Roy and Buchert](https://arxiv.org/abs/0909.4155v2)

## Original reviewer construction: positive dust matching the crossing slope

Keep note 390's torus geometry and H, but take the mixed expansion tensor Θⁱⱼ=−Kⁱⱼ to have diagonal entries (H+u(x),H,H). Write q=h′²=q₀(1+c), c=cos(2kx), q₀=8πGs. Choose the smooth density and longitudinal expansion by

    d=2s,   r=3/4,   ρ=d(1−r²)/(1−2r c+r²),
    4H u=16πGρ−6H²+2q,     3H²=8πG(d+s).

The Poisson kernel on a circle gives ⟨ρ⟩=d and ⟨ρ c⟩=dr. Its minimum is d/7. The definition of u enforces the pointwise Hamiltonian constraint and gives ⟨u⟩=0. For the longitudinal momentum constraint, ∂ₓΘˣₓ=∂ₓθ=u′ and the opposite transverse connections h′ and −h′ cancel since the transverse expansions coincide. The other momentum components vanish. The expansion variance is ⟨u²⟩>0 and the squared shear is 2u²/3 pointwise, so Q=0 on this slice.

To obtain the first proper-time derivative, use the Buchert integrability condition at Q=0.

    Q̇ = −d⟨³R⟩/dt − 2H⟨³R⟩.

On the closed torus, variation of the integrated scalar curvature for ġ=2Θ with covariant indices gives ∂ₜ∫³R dV=∫(θ ³R−2 tr(Θ Ric))dV. The divergence terms integrate to zero. Here Ricˣₓ=³R=−2q, and normalization by V gives Q̇=−2⟨u q⟩. In particular,

    4H⟨u q⟩ = 16πG q₀ d r + q₀² = 4H² q₀.

This gives Q̇=−2Hq₀=−16πGsH exactly. Thus V and its first three proper-time derivatives agree with the target at one regular slice. The result is a local counterexample to dropping the uniform-expansion premise of note 390. It supplies no open-interval solution. As a separate arithmetic check in units 8πG=s=k=1, 1,024 equally spaced samples and mixed-index dust evolution Θ̇=−θΘ−Ric+4πGρ I gave Q=0 and Q̇=−1.9999999999999982 against −2. This check differentiates the expansion invariants, including their volume weights, independently of the integrated-curvature formula.

## Scientific disposition

**Empirical viability.** These are necessary conditions for an exact proper-time domain history. Neither compares optical distances, measured expansion rates or structure data. Absolute observational adequacy remains open.

**Predictive superiority.** Einstein gravity with identical dust data, coupling, cell and clock predicts every volume reading in these tests. The nonuniform profile uses the target slope to set its density correlation. Agreement on this slice earns no prospective score.

**Explanatory superiority.** Count GR, zero vacuum, conserved dust and its proper-time foliation once. The holes require mass, curvature and bang-time data modulo radial relabeling, plus the matched boundary. The torus requires periods, intrinsic geometry, extrinsic curvature and a constrained dust preparation. The restricted source takes K and U as inputs. Prescribing the geometry and its velocity correlations using K,U supplies their effects through initial data. The hole mechanism fails on its stated domain and the broader dust origin remains open. The next discriminant is evolution of the *fixed* nonuniform data, starting with the fourth volume derivative. Deriving the preparation independently would be necessary for explanatory credit. Neither note changes the project's publication assessment.

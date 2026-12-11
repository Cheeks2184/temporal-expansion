# Independent review of the generalized McVittie exterior

**LV2/P3 · Accept [498](../../research/498-mcvittie-exterior.md) as conditional proved-math, supporting corollary.** An evolving mass cannot restore this exact metric with the stated sources. Keep the result as a restriction on local matching. P3 remains open. Before publication, sharpen the citation at line 3 and the derivative wording at line 17.

I reviewed the working draft over `f88f9557e2f55a35899e8408b8eeb261906b824c`, SHA-256 `0d06ade538bcd73b7812e893c876dce89ff3e742c462307d9fad4b4c9e39decc`, as GPT-6.3 Astra at high effort. My assignment was to challenge isotropy, radial mixtures, exact-solution precedents, relevance and the minimal escape. The test was whether positive radial streams or compensating density gradients could support the annulus in Einstein gravity.

## Independent check

At fixed isotropic radius, write B=a(1+z)². With zero shift and K=−½ £ᵤγ for the future unit normal u, the expansion per direction is

    L = ∂t ln B / n = H + 2z ṁ/[m(1−z)],
    ∂ᵣL = −2z ṁ/[rm(1−z)²].

On each frozen slice set R=Br. The spatial metric becomes dR²/F+R²dΩ² with F=1−2m/R=n². Its mixed Ricci eigenvalues are (−2,1,1)m/R³. The radial eigenvalue of the lapse Hessian is nF″/2 and both angular ones are nF′/(2R), with primes in R. Thus the scalar curvature vanishes and D²n as a tensor equals n Ric. The radius change here acts only within a slice. No shift has been dropped in evolving the original metric. The mixed trace-free evolution equation has zero left side and its purely geometric source vanishes, forcing zero trace-free spatial stress even at nonzero ṁ.

Each individually spherical timelike perfect component contributes (ρᵢ+pᵢ)sinh²χᵢ to radial minus angular stress in this frame. Radial rapidity χᵢ changes sign with the stream, its square contribution does not. Strict enthalpy positivity forces every occupied component to align. A constant vacuum term contributes neither flux nor anisotropy. This step would fail for merely spherical *total* stress with constituents carrying angular momentum, or for compensating negative enthalpy. The momentum constraint now gives 2DᵢL=0. Hence ṁ=0 on the interval, and the Hamiltonian constraint fixes ρₜₒₜ=3M²H², including vacuum. Independently, the spatial trace gives pₜₒₜ=−M²(3H²+2Ḣ/n), which allows inhomogeneous pressure even at homogeneous density.

Alignment throughout a spacetime region matters. It fixes each acceleration to D ln n, whereas instantaneous alignment leaves a velocity derivative free. The regular label equations give dλ∧dφ=0 locally ([175](../../research/175-compact-scalar-lift.md)). Thus Dλ=0 on the aligned leaves, even for evolving λ. Differentiating the [421](../../research/421-static-winding-in-a-well.md) product gives the stated clock slope. Replace “positive finite spatial pressure derivative” with “finite positive slope cᵢ² in Dpᵢ=cᵢ²Dρᵢ on each aligned leaf”. The radial pressure derivative itself is negative. When dust is absent, separate Euler equations give

    ∂ᵣρₜₒₜ = −[2z/(r(1−z²))] Σᵢ (ρᵢ+pᵢ)/cᵢ² < 0

for the rolling clock and any ideal radiation, contradicting the constraint. Positive dust fails Euler directly. Minimal coupling alone would not exclude exchange forces between components. No torus argument, division by H or extension to the lapse zero is needed.

## Prior art and counterexamples to broader readings

* [Carrera and Giulini, review §V.D](https://arxiv.org/pdf/0810.2712#page=18) impose alignment in (71). Cite their [dedicated paper, (32a–d), (33–35)](https://arxiv.org/pdf/0908.3101#page=9) for the general radial obstruction. Their a m is the draft’s m. [Guariento et al., after (2c), then (3–6)](https://arxiv.org/pdf/1207.1086#page=2) already discuss the phantom cancellation required for two tilted perfect fluids and construct a heat-conducting source for variable mass. The positive sum is a direct extension.
* [Nolan, (23–25)](https://arxiv.org/pdf/1707.07612#page=7) displays the perfect-fluid density and pressure distinction. [Abdalla et al., §§III.C–D, especially (49–51)](https://arxiv.org/pdf/1312.3682#page=6) supply an exact scalar control. Their cuscuton has ρ independent of kinetic rate at fixed field while p varies, evading the finite-slope argument. A new kinetic law or a heat current would change the model. The rolling mixture application warrants a short record, with no general novelty claim.

## Smallest escape and judgments

Keep an initially scalar-flat Schwarzschild annulus, uniform normal densities summing to 3M²H², zero flux and Kⁱⱼ=−Hδⁱⱼ. Choose spatially uniform initial clock rate and lapse. The constraints hold locally, while the proper derivative of the expansion shear is −Ricᵀᶠ, nonzero for m>0. This releases the spacetime ansatz without changing the annular intrinsic geometry on the first leaf. The working [499](../../research/499-expanding-compensated-annulus.md) pursues this route with compensation outside. Global charge and winding, sustained evolution and matching to a physical source require their own checks.

**Empirical viability remains open.** Neither a measured force or light path nor a lower bound on a post-Newtonian residual follows. Positive dust also fails in this metric with Λ. Vacuum Schwarzschild–de Sitter is an exact control only with that exterior source.

**Predictive superiority is unsupported.** No held-out observable enters. Einstein gravity with the same material has the identical restriction.

**Explanatory superiority is unsupported.** Both descriptions use the Einstein equations, specified geometry, separate conservation and the same material state. The rolling side additionally requires its calibrated clock law and regular labels. The argument derives no scale or boundary preparation and removes no independent ΛCDM input.

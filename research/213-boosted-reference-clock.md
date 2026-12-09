# 213. Does a broken bulk boost select the finite-volume clock?

**LV1/D47.** The planar wave criterion leaves an additive offset in the restricted scalar family. Test whether the nonlinearly realized Lorentz group of a spacelike brane embedding can eliminate that offset at finite volume. The baseline gets the same ambient metric, material references, boundary data and candidate symmetry. This is an off-shell local test in the flat decoupling limit, followed by a homogeneous clock comparison. The [preceding referee](../reviews/2026-12-09-transfer/anomaly-thermal-publication.md) proposed testing the full reference term and the determinant of the material gradients. [Probe-brane symmetry](https://arxiv.org/abs/1003.5917v2) · [Fluid relabeling invariants](https://arxiv.org/abs/1107.0731v1)

### Identifying the clock with the transverse coordinate

Use ambient signature (−++++) and static gauge in flat space. Y is the transverse position, with length units; h=η+dY⊗dY and volₕ is its induced volume. Three material lengths Bⁱ give C=dB¹∧dB²∧dB³. Choose the positive oriented reference branch. For a constant infinitesimal covector b defining an ambient Lorentz transformation, restoration of static gauge gives ξᵃ=Y bᵃ,

    δY=bₐxᵃ+ℒξY,       δh=ℒξh,       δBⁱ=ℒξBⁱ,       δλ=ℒξλ.

The curvature-normalized embedding length has absorbed the coefficient of dY². Examine S=∫λ(e volₕ+d volη−dY∧C), with constant e,d and worldvolume scalar multiplier λ. The flat reference form volη has fixed components in this gauge. Subtracting the total Lie derivative of the complete integrand gives exactly

    δS modulo an endpoint = −∫λ [d (bᵃ∂ₐY) volη + (bₐ dxᵃ)∧C].

The first d in the bracket is the scalar offset. The material term follows from δ(dY)=ℒξ(dY)+bₐdxᵃ. Off shell λ may have arbitrary compact support inside a patch. Vary the three spatial label gradients at fixed Y to change the second term while remaining on the oriented branch. No constant d cancels it for all interiors. Even at d=0 the corresponding four-form is exact *before* multiplication by λ; its integral weighted by a nonconstant multiplier is not a pure boundary variation. Thus this representation of the boost is not a symmetry of the identified-clock action for any offset. Evaluating only at constant λ would lose the obstruction. A different transformation of the material or a compensating field is a different hypothesis.

### An invariant completion and a rival with the same symmetry

Give the material an independent worldvolume reference scalar Θ transforming by ℒξΘ. Then dΘ∧C and volₕ separately transform as volume forms. The offset term λd volη still breaks this transformation at d≠0, while the action with d=0 is invariant. The transformation is induced by the target Lorentz group followed by reparametrization, so its action on these worldvolume tensors inherits closure. There is now one more scalar reference than in the identified-clock proposal. Its equation dλ∧C=0 fixes λ constant along the material flow; it does not set Θ=Y.

Define D as the determinant of the three-by-three Gram matrix of the covectors dBⁱ in the inverse metric h⁻¹. D is a scalar and is invariant under internal unit-Jacobian relabelings. With the same fields, bulk boosts and three-label relabelings the complete action can therefore be

    S_F = ∫λ [e F(D) volₕ−dΘ∧C].

A single dimensionless deformation F(D)=1+βD suffices. For an untilted uniform material cell with positive label volume U=∫C and ordinary volume V, D=(U/V)². Compare homogeneous solutions in flat cells at different fixed volumes, or instantaneous homogeneous sources under a slow prescribed change of V; no finite-volume boost charge or dynamical cosmology is assumed. The bulk Ward test itself is local. Take the positive-tension branch σ=−λe>0, fixed nonzero transverse momentum P, and ordinary time τ. Let c=√(1−(dY/dτ)²). Eliminating the cyclic velocity in the full homogeneous action yields

    E=√[(σ VF)²+P²],     c=σ VF/E,     dΘ/dτ=e(V/U)F c.

The last equation is the multiplier constraint. A negligible clock riding on the brane reads induced proper time at rate c. The material reference Θ has a different rate. The fixed-momentum energy includes the moving source; the reference Jacobian carries no direct metric stress. Its isotropic pressure is −∂E/∂V at fixed P,σ,U. The undeformed case recovers the ideal moving source of [note 207](207-proper-clock-load.md), including its wrong energy curvature for the restricted stress.

The induced clock has c⁻²−1=P²/(σ VF)². At V=U and P=σU compare F=1 with F=1+D. Both give nonsingular positive homogeneous energies, with c²=1/2 and 4/5 respectively. Even a free constant recalibration of P/σ cannot recover the same clock slope: −(1/2)d ln(c⁻²−1)/d ln V equals 1 for the undeformed source and zero at V=U for the deformed source. No new dimensionful scale occurs in this example, because Bⁱ already carry their material length calibration. This only requires a regular homogeneous branch. It makes no stability or observational claim for the deformed medium.

**Decision.** In the standard scalar representation the original reference term breaks the proposed selecting symmetry. Separating the reference clock makes an invariant construction possible and excludes that particular bare offset, while allowing a different invariant function that changes the observable finite-volume rate. The embedding, reference calibration, constant tension or multiplier sector, momentum, reference scalar and probe prescription are physical inputs. The background Minkowski limit does not specify a generally covariant coupling of the entire bulk group to a dynamical ordinary metric. A common vacuum shift for ordinary gravity remains independent in the conventional minimally coupled extension. No new empirical test or predictive advantage follows. Reopen with a specified representation or additional material principle that preserves the full Jacobian, forbids the F deformation and identifies a measurable clock without tuning a trajectory. The induced volume by itself already has the known brane symmetry.

The undeformed separated theory also preserves joint unit-Jacobian changes of all four reference fields. That larger group excludes the displayed three-label deformation. Its effect on observable clocks and stresses requires a separate test. [Independent action, pressure and symmetry review](../reviews/2026-12-09-transfer/boosted-reference-clock.md)

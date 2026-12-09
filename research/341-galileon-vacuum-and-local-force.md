# Can a nonlinear scalar suppress local forces while cancelling arbitrary vacuum shifts?

**LV1/D49.** The [test at 14da47f](../ROADMAP.md) examines a specific escape from [the linear exchange obstruction](340-spectral-vacuum-lens.md). Use the ordinary four-dimensional flat decoupling theory of a single Galileon and a diagonal Einstein tensor mode. At leading order in the physical metric let h_phys=h̄+2βπη with nonzero fixed β. Matter couples as h̄_μν T^μν/2+βπT. Retain the Galileon interactions to all orders present in that decoupling theory, while neglecting scalar stress in the tensor equation as prescribed there. Work on a local Minkowski patch with η of signature (−+++), M²>0 the fixed tensor normalization, and a constant separately conserved spectator stress T_μν=−Vη_μν. No global quadratic metric perturbation on an infinite patch is assumed. [Nicolis, Rattazzi and Trincherini, equations 34–45](https://arxiv.org/pdf/0811.2197v2)

With π assigned mass dimension one, β has dimension inverse mass. Write Π^μ_ν=∂^μ∂_νπ. The equations in elementary symmetric polynomials e_j of this four by four matrix, e₀=1, are

    M² G⁽¹⁾(h̄) = T,       Σⱼ₌₀⁴ kⱼ eⱼ(Π) = −β T^μ_μ .

The first T here is the source tensor. The trace on the right of the scalar equation is −4V. Fixed kⱼ absorb the factorial conventions of the five flat Galileon Lagrangians, with k₁>0 on a healthy linear kinetic branch and kⱼ of mass dimension 3−3j. The scalar can have arbitrary boundary gradients compatible with staying in the weak-metric patch. The proposed cancellation requires zero physical linearized curvature for each V in an open interval, using identical couplings and the same bare offset convention.

## Flatness fixes the Hessian without assuming a scalar ansatz

The conformal perturbation gives G⁽¹⁾_μν(2βπη)=−2β(∂_μ∂_νπ−η_μν□π). Zero physical Einstein tensor thus sets the traceless Hessian to zero and the trace fixes Π=cI, c=V/(6βM²). Vacuum tensor waves cannot change this Einstein-tensor condition. They can introduce free Weyl curvature. Choose zero free Weyl for a locally flat solution when the condition is met. Affine pieces of π do not alter c. This argument tests all smooth Hessians in this patch.

Substituting the forced Hessian and eliminating V gives the necessary polynomial identity

    k₀+4k₁c+6k₂c²+4k₃c³+k₄c⁴ = 24β²M² c .

On an open vacuum interval it follows that k₀=k₂=k₃=k₄=0 and k₁=6β²M². Thus none of the nonlinear interactions responsible for Vainshtein suppression survives in this particular universally conformal model. A fixed bare vacuum offset shifts a constant in this argument. A tuned root at a single V, or even several isolated roots of a fourth-degree polynomial, does not give the identity. The calculation gives no lower bound on errors for a finite tolerance in a limited interval.

## What the surviving scalar does to a mass measurement

For an extra weak static mass m in this tuned branch, ∇²π=βmδ³(x)/k₁ about the flat physical solution. The extra matter potential βπ is −β²m/(4πk₁r). The ordinary tensor potential is −m/(8πM²r). Their ratio is 2β²M²/k₁=1/3, independent of r within the weak decoupling domain. A conformal perturbation leaves the traceless-light deflection unchanged at this order. An orbitally calibrated mass therefore predicts a deflection ratio 3/4 relative to GR for the same weak point lens. There is no nonlinear screening radius in the surviving equations. This matches the massless equality case in note 340 and fixes the force normalization without a spectral decomposition.

**Standing.** Fixed nonlinear Galileon coefficients can allow screened local solutions in other backgrounds. The incompatibility here is between exact cancellation across an independent interval of V and local screening in the stated tensor-plus-one-scalar decoupling model. A branch with residual physical curvature, tensor-scalar kinetic mixing beyond the diagonal system, a derivative matter coupling, additional fields or a finite-gravity completion calls for a different stress and local-force test. Equal-input Einstein gravity with the same universal scalar sector obtains the same polynomial and exchange ratio. The calculation neither derives the κ=2 source nor establishes a measured deviation from GR. This is a conditional mathematical obstruction. The scalar force of the surviving linear theory also occurs in the ω=0 Brans–Dicke self-tuning example discussed by [Charmousis et al.](https://arxiv.org/pdf/1106.2000v2)

A concrete comparison is the [bi-Galileon analysis of Padilla, Saffin and Zhou, section IV](https://arxiv.org/pdf/1008.3312v5). Its second Hessian can vary along the tuned branch while only the matter-coupled conformal combination is fixed by the metric. Their published action-polynomial construction and their backreaction limit for large vacuum energies apply to that separate theory. They preclude treating the single-field argument as a general rejection of nonlinear self-tuning. Reopening with two fields requires the controlled equations in the physical patch and the restricted cosmological material in that same theory.

## What survives kinetic mixing on a flat branch?

The [follow-up test](../ROADMAP.md) at b4febe2 keeps the same decoupling tensor equation but allows any finite number of scalar Hessians Πᴮ and constant conformal charges β_A. The scalar equations are E_A(Π)=−β_A T, with no dependence on scalar values or first derivatives. On a differentiable interval of vacuum energies take Πᴮ=qᴮ(V)I. Assume the linear response is regular, comes from an action, and its kinetic matrix is positive definite. This hypothesis applies to a candidate region of the Lorentz-isotropic Hessian branch. Other branches may have anisotropic Hessians.

Lorentz invariance at this background forces the first variation to have the form δE_A=Z_AB tr δΠᴮ. This defines the symmetric kinetic matrix in the physical field normalization. An isotropic variation δΠᴮ=δqᴮ I therefore has coefficient 4Z_AB. Differentiating the scalar and flatness conditions along the branch gives

    Z_AB dqᴮ/dV = β_A,        6M² β_A dqᴬ/dV = 1 .

Thus 6M² βᵀZ⁻¹β=1 everywhere on the regular interval. Directions orthogonal to the source may modify the fields' individual responses and the nonlinear interactions. The susceptibility measured by matter along its charge vector is fixed.

In the linear static response to a weak additional mass, Z_AB∇²δπᴮ=β_A mδ³(x). Relative to the tensor potential, the extra force fraction is 2M²βᵀZ⁻¹β=1/3. The corresponding orbit-calibrated light deflection is again three quarters of GR in the common linear regime. The ratio describes linear response on that flat vacuum. Local nonlinear screening may survive with multiple fields. Testing the response requires that a weak-source region, a roughly constant background and the decoupling validity patch actually overlap. A singular kinetic matrix, anisotropic Hessians, derivative matter couplings or backreaction can invalidate the inference. The identity also follows by differentiating the stationary action polynomial used by Padilla, Saffin and Zhou. Its relevance here is to specify which local force test survives a proposed rescue of the one-field construction.

The [independent referee](../reviews/2026-12-09-transfer/galileon-vacuum-susceptibility.md) also found a regular two-field counterexample when only the **charged sum** of Hessians is Lorentz isotropic. With positive time and spatial kinetic matrices its static extra-force fraction can be 15/56 and its orbit-calibrated bending ratio 56/71. One mode is superluminal on that example. The individually isotropic theorem survives. A family of flat solutions changes scalar boundary data with V. Adjustment through a physical vacuum transition requires conserved total stress and a retarded evolution. The individual tensor and conformal perturbations must also stay small on the physical patch, requiring |V|L²/M²≪1 for the centered background.

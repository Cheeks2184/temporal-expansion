# Can magnetic flux support the rolling stress and a propagating transverse mode?

**LV1/D47–D49.** Magnetic flux through a comoving face is conserved by the Abelian Bianchi identity. Three fields with equal flux on orthogonal faces give exactly isotropic background stress without statistical averaging. Magnetic nonlinear electrodynamics has been proposed as a source of cosmological acceleration. Test the simplest such triad, with identical independent gauge actions, for the restricted stress on a finite interval. A well-posed principal part on the accelerating branch is necessary for this realization. [Novello et al.](https://doi.org/10.1103/PhysRevD.69.127301) · [Interacting magnetic triad of Piazza et al.](https://arxiv.org/abs/1706.03402)

### The background fixes one polarization

Use the Einstein metric for matter and all three gauge fields, with ordinary matter light speed one. Let the action of each field be the integral of the same smooth, parity-even Lagrangian L(s,p) against proper spacetime volume, with s=(B²−E²)/2 and p=E·B in a local orthonormal frame. There are no cross-field invariants or derivative corrections. A comoving flux sector with zero electric fields and equal magnetic magnitudes B=B₀/a² solves the sourceless equations. In a compact flat cell the flux is an initial or topological datum. Equal orthogonal fields cancel the anisotropic stress in the sum even if there is only a discrete field permutation symmetry. Write f(B)=−L(B²/2,0). Each field has rest energy f, longitudinal pressure −f and transverse pressure Bf′−f by metric variation. Thus ρ=3f and P=2Bf′−3f. The result is unchanged at the same a if ordinary radiation is varied.

On the restricted history x=(aₜ/a)⁶=(B/Bₜ)³, Bₜ=B₀/aₜ², and w=−x/(1+x). Matching the entire energy on an open interval gives

    f(B) = (S/3) √[x/(1+x)],       S>0, Bₜ>0.

This reconstructs the constitutive law along its magnetic axis. It supplies the correct background pressure by conservation. A constant exchange between the magnetic and vacuum actions would leave all derivatives below unchanged. An action smooth near the empty Maxwell vacuum with finite nonzero Maxwell coefficient gives an excess proportional to B² at small B, whereas continuation of the target to B=0 requires B^(3/2). The finite-interval test only assumes smoothness at B>0.

At an epoch, orient the magnetic field of the first species along z. Take a perturbation of that species alone with vector potential δA_y(t,x). Its electric field points along y and its magnetic perturbation along z, with p=0 identically. It is transverse and obeys the Gauss constraint. Parity implies L_p=L_sp=0 on p=0, so the other electric polarization is unsourced to first order. A nonzero wave number with periodic potential preserves integrated flux. Locally the quadratic action density for this mode, with the linear spatial derivative discarded, is

    ½ [ (f′/B)(∂ₜδA_y)² − f″(∂ₓδA_y)² ].

This follows by expanding s about B²/2, keeping the quadratic electric term in s as well as the first-order change B δB_z. Equivalently, the kinetic coefficient is −L_s and the magnetic stiffness is −L_s−B²L_ss. Minimal Einstein coupling leaves this matter principal part in a local freely falling frame: the stress perturbation contains one derivative of the gauge potential, and the Maxwell equation contains at most first derivatives of the metric perturbation. To interpret the local mode physically, the theory must apply between its microscopic length and the Hubble length.

Since f′>0 on the rolling branch, the squared normal speed is fixed by the stress,

    c² = B f″/f′ = ½ − (9/2)x/(1+x) = (1+9w)/2.

It vanishes at x=1/8, or a=√2 aₜ. It is negative for w<−1/9, including every epoch of dark-driven acceleration with nonnegative dust and radiation and no separate vacuum. A smooth completion in the second invariant p leaves this polarization unchanged. This is a condition on a transverse gauge characteristic, distinct from the pressure derivative of an averaged fluid. At a single epoch matching only energy and pressure fixes f and f′ and leaves f″ free. The obstruction needs agreement over an interval.

### Costs and scope

The triad uses three gauge potentials (six local polarizations on a regular branch), gauge and permutation symmetry, three matched fluxes, their orientation, the shared function L and its two physical normalizations after field units have been fixed. The gauge symmetry admits an additive vacuum term. Flux dilution alone supplies neither a material clock readout nor a physical transition redshift. Ordinary GR given the same action, matter, fluxes and boundary conditions yields the same stress and polarization. The construction makes no held-out prediction or absolute data comparison. Its proposed explanation relies on the reconstructed f and loses a real physical characteristic in the required interval. These statements concern the classical leading-derivative system.

Positive magnetic stiffness requirements and the strong energy condition for causal single-field nonlinear electrodynamics have published derivations. The calculation here identifies the target-specific polarization and threshold, including a nonaccelerating portion of the rolling curve. Internal cross-field invariants can alter the quadratic action while vanishing in the homogeneous stress. The published interacting magnetic triad illustrates this freedom on a different, quasi-de Sitter background. Its stability inequalities used a slow-roll relation between derivatives of the background action. Applying them to this target requires a new calculation. [Shabad and Usov](https://doi.org/10.1103/PhysRevD.83.105006) · [Russo and Townsend](https://doi.org/10.1007/JHEP06(2024)191) · [Piazza et al., Appendix A](https://arxiv.org/abs/1706.03402)

**Review status.** The [independent review](../reviews/2026-12-09-transfer/magnetic-flux-characteristics.md) confirms the conditional obstruction for the separable magnetic realization. Reopen with a specified cross-field coupling and its complete constrained characteristic spectrum, or an independently calibrated finite-wavelength completion.

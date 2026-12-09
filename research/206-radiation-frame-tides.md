# 206. What does radiation measure when two dark compressions begin to evolve?

**LV2/D42.** Start with the fixed-winding, fixed-charge standing data of note 202. The test is whether the mixed tidal field can disappear when the longitudinal Einstein constraint and the radiation observer's motion are included. A nonzero first proper-time derivative of the magnetic Weyl tensor at the sum harmonic would require any evolution through overlap to carry more than the mixed scalar expansion. The control is parallel wavevectors; the baseline is GR with the same matter and data. No empirical measurement enters. [Initial data and units](202-crossing-clock-compressions.md) · [Covariant Bianchi propagation, Ellis and van Elst](https://arxiv.org/abs/gr-qc/9812046v3)

### The initial tidal tensor

Let U be the four-velocity of separately conserved perfect radiation and let τᵣ denote its proper time. On the initially flat proper torus U equals the future normal to the clock leaf. Both fluids are at rest there, the total spatial stress is isotropic, and the radiation energy density eᵣ is spatially uniform. The initial extrinsic curvature is K=−H I+S with S=D²u, where u solves the Hamiltonian constraint and H is constant on that leaf. Choose the electric Weyl convention Eᵢⱼ=Cᵢαⱼβ UᵅUᵝ and the magnetic convention B=curl σ at zero vorticity, where σ is the radiation shear. For any spatial symmetric tensor X, curl Xᵢⱼ=εₖₗ₍ᵢDᵏXⱼ₎ˡ. The trace-free contracted Gauss relation gives

    E = [ (tr K)K−K² ]ᵀᶠ = [−H S+(tr S)S−S²]ᵀᶠ.

The intrinsic Ricci tensor is zero and the anisotropic stress is zero pointwise at the initial instant. The radiation shear is σ=−Sᵀᶠ and its vorticity vanishes there. Consequently B=0 on the whole initial leaf, since the symmetrized curl kills both a Hessian and a pure trace. The momentum and winding constraints used to prepare these data have not been changed. H and S have units of inverse proper length in matter light units.

Differentiate first in each of the two independent density amplitudes at the homogeneous solution. Use nonparallel plane waves with nonzero wavevectors k,l. Their Hessians are aP and bQ, where P and Q project onto the respective unit vectors and a,b are the linear Laplacian responses of note 202. The first derivatives of H vanish. At each product harmonic p=k±l, the unknown mixed Hessian and all its trace terms have zero transverse trace-free (TT) projection relative to p. The remaining mixed term before trace subtraction is

    ab (P+Q−PQ−QP) = ab sin²θ (I−nnᵀ),

where n is the unit normal to the plane of k,l. At each p let t be a unit vector in that plane perpendicular to p. Projection orthogonal to p and trace removal in the transverse plane gives the explicit polarization

    (∂ε∂η E)ᵀᵀ(p) = (ab)ₚ sin²θ (ttᵀ−nnᵀ)/2.

Here (ab)ₚ means the Fourier coefficient of the product, including the factor from multiplying two real harmonics. At nonzero parallel sum or difference wavevectors the mixed term is zero without choosing a plane normal. This test excludes zero modes and assumes distinct harmonics initially. Projecting is a spatial diagnostic on a specified flat leaf; the full local Weyl tensor is defined without a Fourier projection.

### First evolution in the radiation frame

The Euler acceleration of radiation is −D ln eᵣ/4 and vanishes initially. The acceleration of the clock normal is D ln N, in general nonzero. These accelerations belong to different observers. On the initial leaf the total energy flux, anisotropic stress and their spatial gradients vanish in the radiation frame. The magnetic Bianchi propagation equation therefore reduces exactly to

    (∇ᵤ B) projected and trace-free = −curl E.

In this equation U differentiates along the physical radiation worldlines. Connection or basis transport of the initial zero B contributes nothing. At p the trace and longitudinal Hessian both have zero symmetrized curl. The TT curl rotates the polarization and multiplies its Fourier norm by |p|. The mixed proper-time derivative has Frobenius norm |p| |(ab)ₚ| sin²θ/√2, with units of inverse proper length cubed. Thus nonparallel standing compressions with nonzero product coefficient immediately generate magnetic curvature in the radiation frame, whose acceleration vanishes at the initial instant. Its first acceleration derivative is DΘ/3 there and can be nonzero. For a smooth solution this gives the term linear in τᵣ near the initial slice. Initial data in the scalar sectors alone generated this signal without freely specified incoming tensor shear. This is a local evolution coefficient, with no estimate yet for the remainder at one packet crossing time. [Weyl variables and curl conventions](https://arxiv.org/abs/gr-qc/9704059)

Radiation also supplies a scalar readout. Its conservation law is eᵣ′=−4eᵣΘ/3 where Θ=−tr K initially and primes are derivatives along U. Raychaudhuri gives the next derivative exactly on this leaf,

    eᵣ″/eᵣ = 20Θ²/9 + (4/3)σᵢⱼσⁱʲ + (4/3)Rᵤᵤ,
    Rᵤᵤ = (ρ_dark+3p_dark+2eᵣ)/(2M²).

This assumes zero separate vacuum source as in note 202. Although radiation develops gradients later, its acceleration is identically zero on the initial slice and orthogonal to U, so its spacetime divergence there vanishes as well. The dark fluid can have a pressure gradient at the same instant. These equations give initial derivatives for the matched radiation rather than imposing uniform radiation on the evolved leaves.

**Assessment.** This is a necessary condition on a coupled classical evolution at finite positive charge and regular clock speed, under the initial geometry and radiation prescription of note 202. The physical ADM metric, ordinary proper-time units, radiation equation of state, dark stress, winding, charge, branch and absence of separately prepared tensor shear are common inputs with the GR comparator. GR reproduces the same tidal signal. Scalar-induced tensors and observer-dependent magnetic Weyl observables have prior derivations. The specialization here supplies the signed initial condition on the fixed-charge leaf. [Clarkson](https://arxiv.org/abs/astro-ph/0311505v2) · [Ananda, Clarkson and Wands](https://arxiv.org/abs/gr-qc/0612013v1) · [Comeau](https://arxiv.org/abs/2309.14624v1) · [Independent sign, acceleration and normalization checks](../reviews/2026-12-09-transfer/radiation-frame-tides.md)

The magnetic field is observer dependent, and its nonzero derivative here neither determines the outgoing gravitational wave energy nor isolates the connected four-scalar action. Empirical viability receives no observational update. Predictive performance ties with the equal-input comparator. Neither a physical normalization nor a law of the dark material follows. To change the early-domain decision, propagate initially separated finite packets through overlap at fixed charge, including the incoming and outgoing state normalization and the radiation and tensor response; use the derivative above as an initial condition check.

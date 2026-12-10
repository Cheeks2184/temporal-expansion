# 410. Does a compensated velocity launch fix the Weyl rate once radiation can free-stream?

**LV2/P1.** Test the extension of the [ideal-radiation bound](409-finite-abundance-matching.md) to massless collisionless neutrinos and perfect-fluid photons on a finite matching slice. The discriminator is two constraint-compatible preparations with identical dark data, total density, total momentum and initial Weyl potential, but different initial Weyl rates at order α. This would require a species preparation even at leading order. Work at first order in perturbation amplitude with fixed k>0. Use the Einstein convention ds²=a²[−(1+2Ψ)dη²+(1−2Φ)dx²]. No fit, scan or observed spectrum enters.

Let both species be present and the dark scalar have enthalpy F>0 and negligible anisotropic stress (zero in the linear scalar closure). Keep the component densities fixed between preparations with their sum compensating the dark density. In each case set all collisionless brightness multipoles of order two and higher to zero initially. Hold v=ℋθ_d/k² fixed and share the compensating momentum in different proportions p:

    (4ρ_ν/3)θν = −p F θ_d,       (4ρ_γ/3)θγ = −(1−p) F θ_d.

All velocities are infinitesimal at fixed nonzero species fractions. Fourier profiles have zero spatial mean. In particular p=0 loads the photons alone and p=ρν/(ργ+ρν) gives a common initial radiation velocity. The Hamiltonian, momentum and traceless spatial constraints then give Φ=Ψ=Φ_N=0 in each case, since the total density, momentum and initial shear vanish. These conditions leave the species dipoles separately free.

Write W=(Φ+Ψ)/2 and N=ln a. The traceless Einstein equation and the collisionless quadrupole equation, in the convention σν=Fν2/2, give at launch

    k²(Φ−Ψ)=12πG a² (4ρν/3)σν,
    (σν)_N = (4/15) θν/ℋ − (3/10)(k/ℋ) Fν3.

At that instant Fν3=σν=0. In differentiating the first equation, the term from the changing background coefficient is therefore zero. Substitution of the momentum allocation and 8πG=M⁻² gives

    (Φ−Ψ)_N = −(2/5) p α v,          W_N = (1/5) p α v,
    α = F/(M²H²).

Thus a common radiation velocity also produces an initial Weyl rate when v is nonzero. For example, at p=2/5 and unit normalized v the rate is 0.08α. The launch amplitude can be multiplied by any sufficiently small common factor. In the band of note 409, α/α₀=(1−β)/(1+x)³ᐟ² is close to one. The ideal-fluid transfer has zero initial rate, so its 0.002 α₀ output budget cannot cover this extension for the unit velocity column. This is an absolute derivative mismatch in the declared units. Both potentials themselves still vanish at launch. A smooth solution has a Weyl-potential difference beginning linearly in N−Nᵢ. The identity supplies no integrated lower bound at last scattering or in shear. Additional collisions, a pre-existing quadrupole or octupole, finite mass, or a different matching surface change the calculation.

**Judgments.** The claimed extension of the ideal-fluid error budget is rejected for the specified finite-slice example. Thermal empirical viability and predictive superiority remain open. The background expansion and homogeneous BBN result are unaffected by this first-order nonzero mode. The two examples differ by a photon–neutrino relative velocity. Regular primordial or collisionally prepared data could fix its amplitude. Total compensation alone leaves it undetermined. GR with the same materials, state and couplings gives the identical coefficient. Flat ΛCDM also admits the ordinary relative-velocity mode, although it lacks the rolling dark momentum that sets its normalization here. No explanatory saving. Next propagate a common-velocity, common-fractional-density radiation launch through a resolved collisionless hierarchy, including the generated slip, and compare against an independently evolved Einstein constraint. Physical support for the initial norm and a real observational transfer remain separate requirements.

**Prior art and reproducibility.** This is a specialization of the linear traceless Einstein equation and the massless collisionless hierarchy. The primordial neutrino velocity isocurvature mode already establishes that cancelling total momentum leaves a relative velocity. Here the finite-slice coefficient tests a particular material approximation and its stated error budget. The formula follows directly from equations (23d) and (50) in the first reference; all input data are specified above. [Ma and Bertschinger](https://arxiv.org/abs/astro-ph/9506072v1) · [Bucher, Moodley and Turok](https://arxiv.org/abs/astro-ph/9904231v2)

[Independent derivation, prior-art audit and finite-slice qualification](../reviews/2026-12-10-transfer/finite-density-and-free-streaming.md)

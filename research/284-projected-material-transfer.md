# Growth of a resolved gravitational potential through the end of acceleration

**LV2/D42.** Does expansion suppress the instability of the exact upper-band material of [note 283](283-dark-state-material.md)? Use one fixed comoving Fourier mode, the full scalar Einstein constraints, a finite physical cutoff and a specified interval. A lower bound much greater than unity on a regular initial datum obstructs smooth barotropic evolution on that band. No observational amplitudes or data are used. Generalized Chaplygin fluids with negative adiabatic compressibility have a known instability. Here the equation of state is p=−ρ³/T² (generalized Chaplygin index −3). The finite transfer estimate is a corollary. [Transient Chaplygin cosmologies](https://arxiv.org/abs/astro-ph/0507717v2) · [Perturbative instability precedent](https://arxiv.org/abs/astro-ph/0212114v2)

## Fixed geometry, mode and initial data

Take flat Einstein gravity filled solely by the exact constrained barotropic material with T=mv>0. There is no additional offset, ordinary dust, radiation, anisotropic stress or entropy perturbation. Start at x=n/v=1 and end at x=1/√2, where acceleration ceases. A constant population of the positive band is an invariant sector of the local projected action: in the moving basis (s,d), the connection vanishes along the only material parameter x. The local Hamiltonian is proportional to the same Pauli matrix at every x. With only convective internal derivatives the eigenvectors therefore stay fixed in this basis along each worldline. The normalization constraint and current yield a perfect fluid in this sector. Spatial dispersion, a finite bright gap and additional bands require separate equations.

Write y=ln(a/aᵢ), ℋ=aH, L=ln(2)/6. Then x=exp(−3y), w=−x²/(1+x²), and cₐ²=3w. Use k=60ℋ_f. The scalar gravitational potential Φ in longitudinal gauge equals the gauge-invariant Bardeen potential in this zero-shear-stress case. Prescribe Φᵢ positive and infinitesimal, Φ_y(0)=0; the energy and momentum constraints set the density and velocity rather than independently imposing them. This datum need not be the late descendant of any specified primordial mode.

The spatial trace of the perturbed Einstein equation with δp=cₐ²δρ and its energy constraint give, in conformal time, Φ″+3ℋ(1+cₐ²)Φ′+[cₐ²k²+3(cₐ²−w)ℋ²]Φ=0. With d ln ℋ/dy=−(1+3w)/2, equivalently

    Φ_yy+B Φ_y−C Φ=0,
    B=(5+15w)/2,        C=−3w (k/ℋ)²−6w.

On 0≤y≤L the conformal Hubble rate is nondecreasing, w ranges from −1/2 to −1/3, −5/4≤B≤0 and C≥3600. As long as Φ>0 its slope cannot cross from positive to negative, since at a zero of the slope Φ_yy=CΦ>0. Positive initial Φ and zero initial slope thus give Φ>0, Φ_y≥0 throughout. It follows that Φ_yy−3600Φ≥0. Integrating this nonnegative source with the retarded kernel sinh(60(y−z))/60 gives the finite, analytic bound

    Φ_f/Φᵢ ≥ cosh(60L) = (1024+1/1024)/2 > 512.

This includes the time dependence of k/a, expansion and self-gravity without a frozen-coefficient or slow-drift approximation. The exact constraint |δρ_com/ρ|=(2/3)(k/ℋ)²|Φ| also yields an amplification bound for the comoving density contrast, reduced by (ℋᵢ/ℋ_f)². The result concerns a solution of the linear equations; Φᵢ can be scaled down to retain linearity throughout.

## Required physical bandwidth

Here ℋ_f/ℋᵢ=2^(1/6)(2/3)^(1/4)<1.02. The largest proper wave number is below 61.2 Hᵢ. The proper logarithmic growth rate is H Y with Y=Φ_y/Φ. It starts at zero and satisfies Y′=C−B Y−Y². Since C≤1.5(61.2)²+3 and −B≤1.25, the vector field at Y=80 points strictly inward. Thus 0≤d ln Φ/dτ<80Hᵢ. The interval takes between L/Hᵢ and L/H_f in proper time. A model valid throughout this interval for spatial and temporal scales up to 100Hᵢ resolves this test. A finite-gap or dispersive medium must independently justify its corresponding pressure law and its accuracy on this band.

**Judgments.** This is a conditional mathematical instability in a single-component universe and a prospective viability criterion for an exactly barotropic completion. Equal-input GR with this fluid recovers the same transfer. The calibrated κ=2 scalar has a different rest pressure response. The bound neither propagates the earlier Coulomb orbit nor fixes a primordial population, mixed-matter transfer or observed power. Empirical and predictive superiority over ΛCDM remain open. No new explanatory saving is established. The next distinct viability question for the orbital mechanism still requires its own time-dependent radial and phase dynamics. [Different scalar response](131-induced-volume.md) · [Circular wave matrix](281-circular-coulomb-stability.md)

The [independent reviewer at fa44357](../reviews/2026-12-09-transfer/projected-transfer-and-publication.md) reconstructed the constraints, transfer and cutoff. Choosing zero slope at the *final* endpoint gives an admissible decaying example with Φ_y(0)/Φ(0)≈−73.08 and Φ_f/Φᵢ≈0.000964. The actual growing witness has Φ_f/Φᵢ≈1332.55 in two independent integrations. The analytic lower bound on the comoving-density gain is about 497.7. The [offline replay](../experiments/projected_material.py) prints both forward gains and checks step refinement.

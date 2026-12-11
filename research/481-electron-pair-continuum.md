# 481 · The full instantaneous derivative of the hidden mass-number perturbation

**LV2/P1.** Complete the [480 neutral calculation](480-neutral-pair-continuum.md) on the [registered electron bath](../predictions/electron-pair-continuum.md) at 9b85de1. Use the three-active charge-symmetric preparation and fixed-energy analytic shape of 461, real mixing, zero chemical potentials in the equilibrium bath and the pinned [FortEPiaNO](https://bitbucket.org/ahep_cosmo/fortepiano_public/src/6cac851dcc8224693937dbf8d1cbd3367c26af53/) collision prescription. The mass-three number difference initially increases at a fractional rate **+0.110178 per e-fold** on the refined grids. This is the linearized collision projection at 3 MeV, with the native expansion normalization, before any finite-time transport. It is not the background particle production rate.

## Linearization in the electron channels

In the mass basis write G_L=lI+δPₑ, G_R=rI, where Pₑ projects on electron flavor. The [instrumented launch](../experiments/native_collision_launch.f90) reads l=−0.26879000664, δ=1, r=0.23120999336, and dimensionless effective electron mass m=0.22748033453 including the same no-log plasma correction as the native collision routine. Let V=diag(v) be the spectral perturbation matrix and w=|Uₑ₃|²=0.0224. Because Pₑ V Pₑ=0, for each chirality pair a,b the external and partner sensitivities are

    C_ab = (G_a G_b)₃₃,     D_ab = (G_a V G_b)₃₃/v₃
         = C_ab − δ² w 1_{a=b=L}.

The real symmetrization gives a factor two. With h, M and R as in 480 using energies in the occupations, the annihilation derivative after removing v₃ is −2R(C_ab h₁+D_ab h₂). The scattering derivative is 2R(−C_ab h₁+D_ab h₃). These are the derivatives of the native gain and loss products at equilibrium. In annihilation contract C or D with the LL and RR entries of PI2_nn_f respectively, plus 2m² PI1_12_full times LR. In scattering multiply LL+RR by the sum of PI2_ne_f entries and subtract 4m² PI1_13_full times LR. Divide each integrated result by M. The cross contractions are real. Scattering need not conserve the population of a mass projector which does not commute with the electron coupling.

The annihilation simultaneous reversal of labels within each pair exchanges h₁ and h₂ at unchanged angular weights. Scattering under incoming/outgoing reversal exchanges h₁ and h₃. Thus a second computation replaces the two expressions by −2R(C+D)h₁ and 2R(D−C)h₁ respectively. Agreement checks the integration and symmetries, but shares the angular functions.

## Energy partitions

Use total energy t and two independent external energies. The factors p/E on the native electron variable convert dp to dE. Each side admits total three-momentum magnitude in [|p₁−p₂|,p₁+p₂] or its outgoing counterpart. These intervals must intersect.

* **Annihilation.** For outgoing electron energy c∈[m,t−m], momenta p₃,p₄, the incoming neutrino energy a lies between (t±(p₃+p₄))/2. Break also at (t±|p₃−p₄|)/2. Split c at t/2 with a square map from the nearer mass endpoint.
* **Scattering.** By reversal consider outgoing neutrino energy c≤a and evaluate both orientations. With p₂=√((t−a)²−m²), p₄=√((t−c)²−m²), c+p₄≥a+p₂. The lower support edge has p₄−c=a+p₂ and the change of active lower momentum edge has p₄−c=|a−p₂|. A prescribed p₄−c=v gives c=[(t−v)(t+v)−m²]/[2(t+v)]. Split a at a=p₂ and use a square map near the upper endpoint in each segment.

## Controls and limits

The [driver](../experiments/electron_pair_continuum.py) reproduces the native electron-only central difference +0.0148392096650 per e-fold on the same 40/30 product grid within 9×10⁻¹⁴. Both channels use the same positive factor 0.03324608533065. The [split results](../data/electron-pair-continuum.csv) at order 24 and cutoff 65 are +0.710135224 for annihilation and +0.164631340 for scattering in reduced units. The finest symmetry discrepancies are below 4×10⁻¹⁴ relative. Both higher orders and both larger cutoffs agree well inside 0.001 relative in each channel and in the sum with the neutral result. The earlier full-grid sign ambiguity remains a real failure of that discretization for this sensitive observable. The refinement changes coordinates and domain partitions without adjusting a physical coupling.

**Judgments.** Conditional computed supporting corollary, independently checked. The number projection is a signed linear functional of a spectral shape. Its growth need not imply unstable dynamics or decreasing entropy. The instantaneous electron-flavor reading still vanishes to first order by symmetry. A cooling evolution, changes to neutron rates and a late massive stress prediction remain open. There is no observed abundance test or predictive winner. With the same plasma, mixing, kinematics, expansion and imposed preparation, both cosmologies use identical physics here. This resolves no independent cosmological input.

[Independent verification](../reviews/2026-12-11-transfer/electron-pair-continuum.md) used a four-dimensional quadrature with different integration coordinates and no native angular polynomials. Its finest result is +0.110177636945 per e-fold, within 4×10⁻¹² of the split calculation under the same supplied conversion factor. The original-grid sign and both sector normalizations were checked separately.

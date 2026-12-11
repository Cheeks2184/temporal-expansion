# 480 · Why the neutral weak number rate changed sign

**LV2/P1.** The [462 grid reversal](462-exact-collision-launch.md) leaves the derivative of a thermally hidden mass perturbation unresolved. Isolate the neutrino–neutrino channels in the charge-even 3 MeV launch. The signed **reduced neutral derivative is positive** in the refined quadrature. The old negative neutral result can be reproduced from the same operator on its original nodes. Those nodes give a nonzero integrated elastic term larger than the pair contribution. The electron channels remain outside this result. [Partition registration](../predictions/neutral-pair-continuum.md) · [Retrospective native-grid test](../predictions/neutral-native-bridge.md)

## Mass basis and detailed balance

Use the real three-active mixing and identical charge populations of [461](461-native-collision-launch.md). The neutral coupling is the identity in this space. At all momenta the occupations are simultaneously diagonal in the mass basis. For species i set fᵢ(y)=f(y)+b vᵢ H(y), with f the equilibrium Fermi function, Σvᵢ=0 and the same fixed-energy charge average H as in [451](451-lepton-mass-flavor-readout.md). The H used here is a spectral shape. The incoming number derivative is v₃ times M=∫y²H dy=0.00105811642022. The expansion rate has zero linear response because the perturbation is traceless. The neutral kinematics use ultrarelativistic energies, without resolved neutrino mass splittings.

On y₁+y₂=y₃+y₄ define hᵢ=H(yᵢ)/[f(yᵢ)(1−f(yᵢ))] with i now a momentum slot, and R=f₁ f₂(1−f₃)(1−f₄). Detailed balance equates the reverse product with R. For each gain-minus-loss term its derivative is R times the sum of outgoing logarithmic odds perturbations minus the incoming ones. In the [pinned FortEPiaNO implementation](https://bitbucket.org/ahep_cosmo/fortepiano_public/src/6cac851dcc8224693937dbf8d1cbd3367c26af53/sources/interactions.f90), each direct partner sum includes three flavors and an extra same-flavor exchange copy. The extra copy gives weight one to the partner perturbation after Σvᵢ=0. Dividing out v₃ and the common R, the two structures are

    E = 4(h₃−h₁) + h₄−h₂,
    P = h₃+h₄−4(h₁+h₂).

The scattering matrix term contains E and the particle–antiparticle term contains E+P. Let W₁₄ and W₁₂ be entries one and two of PI2_ne_f at the massless energies. The number measure cancels the external 1/y₁². The neutral factor 1/4 and real Hermitian doubling give

    I = ∫ R [(W₁₄+W₁₂) E + W₁₄ P] dy₁ dy₂ dy₃ / (2M).

The positive conversion factor removed is overallFactor × collTermFactor × correction_GF_I /(x³√ρrad) in the native units. See [Bennett et al.](https://arxiv.org/abs/2012.02726) for the decoupling framework. This is a derivative at b=0. No finite-amplitude response law is inferred.

The involution (1,2,3,4)→(3,4,1,2) preserves phase volume, R and the angular weights (paired factors exchange within the products). E changes sign. In the integral P can therefore be replaced by −3(h₁+h₂). This is number conservation for elastic collisions, not pointwise stationarity. The pair process can move population among mass labels. A positive number derivative for this signed distortion does not imply a growing kinetic eigenmode.

## Numerical test

Use total energy t and fractions x=y₁/t, z=y₃/t, with volume element t² dt dx dz. Break the unit square at x=1/2 and z=x,1−x. These partitions keep the angular absolute-value branches smooth. The cut on t respects the involution. Integrate both original and reduced expressions. The [driver](../experiments/neutral_pair_continuum.py) compiles just the angular functions from the pinned Git object in a temporary directory. [Nine rows](../data/neutral-pair-continuum.csv) retain the failures too. At order 10 and cutoff 65 the elastic residual is −1.09×10⁻⁶ and the relative comparison 4.95×10⁻⁷ misses 10⁻⁷. At orders 16 and 24 the relative discrepancy is below 5.63×10⁻¹² at both larger cutoffs. The final reduced value is +2.43923674956. Varying 50→65 at order 24 changes it by less than 3×10⁻¹⁰, and varying 16→24 at 65 by less than 6×10⁻¹². These are convergence checks, not rigorous tail bounds.

## Recovering the negative grid result

Use the [native bridge](../experiments/neutral_native_bridge.py) to reconstruct the 40-node cutoff-30 launch with exact positive fourth-momentum support and the electron channels disabled. Strip y² from the external number weights for all three unweighted quadratures. The measured positive conversion factor is 0.03324608533. On those nodes the analytic linear derivative gives elastic −0.05061077648 and pair +0.03093902133 per e-fold, totaling −0.01967175514. The full matrix central difference at b=±0.05 gives −0.01967175527. The difference is below 1.3×10⁻¹⁰ per e-fold. The reverse process generally needs a fourth momentum off the three-node product grid. The negative sign here comes from a spurious integrated elastic residual. Even the isolated pair integral requires refinement. This diagnostic concerns a cancellation-sensitive initial perturbation and does not assess the published accuracy of standard decoupling predictions.

**Judgments.** Conditional computed supporting corollary. The neutral sector passes the registered finer checks. Neither the full weak derivative nor a cooled distribution, neutron yield or observed abundance follows. Both cosmologies share the input plasma, initial shape and weak laws. There is no predictive ranking or derivation of a cosmological input. Next integrate the electron channels separately with the same normalization and electron dispersion before combining rates.

[Independent review](../reviews/2026-12-11-transfer/neutral-pair-continuum.md) confirms the mass rotation, angular symmetries and positive reduced derivative. All three order-10 cases miss cancellation. The reviewer replayed the table before the temporary wrapper was extended to expose the electron angular kernels. The neutral replay after that change is byte-identical.

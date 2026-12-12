# 630 · Matching every occupation integral at launch

**LV2/P3.** [Protocol a8d3649](../predictions/clock-relic-casimirs.md). The [629](629-clock-relic-support.md) projection matches low moments but generally changes the kinetic entropy. For the distinction between Vlasov Casimirs and dynamically accessible perturbations compare [Hadžić and Rein](https://arxiv.org/abs/1205.6198), who study a different static problem. Use canonical momentum volume on the initial flat leaf. Its product with coordinate volume is invariant under the geodesic Hamiltonian flow even for time-dependent metrics.

## Equal-size shells

Set z=4π|q|³/3 so radial integrals have measure dz. Fix a smooth nonnegative bump χ supported in (−1,1) with unit integral. For E>m use z(E)=4π(E²−m²)^(3/2)/3. In the interior of a fixed momentum annulus, write

    L_j(E,d) = ∫ χ(t) [E(z(E)+dt)]^j dt,     j=1,−1,−3,

where within the brackets E(z) is the inverse energy map. At d=0 these are E^j. The maps are smooth jointly for sufficiently small |d|.

Choose three distinct interior energies. The Jacobian of the three sums Σ_i L_j(E_i,0) with respect to the energies has columns (1,−E_i⁻²,−3E_i⁻⁴), with nonzero determinant by Vandermonde. Every pair of columns of the first two rows is also independent. Therefore a nearby second triple with the same first two sums and different third sum exists. Indeed along the first two sums' level curve every energy moves with nonzero derivative, as does the third sum. Choose a fixed small step so all six centers are distinct. Keeping the first triple and one energy of the second fixed, solve for the remaining two energies by the implicit function theorem as d increases from zero, preserving the first two equalities. The third difference stays nonzero by continuity. Take d>0 small enough that all six z intervals of radius d are disjoint. Order the triples to give positive third difference.

Use smooth compact isotropic f₀ with a constant positive plateau containing every shell. Add to f₀ the bump ε b(x) χ((z−z(E_i))/d) for each center of the first triple and subtract it for the second. Define the other state by reversing all signs. Take ε small for positivity and, if desired, a common upper occupation limit. Outside the spatial ball nothing changes.

The two perturbations exchange three congruent positive and three congruent negative radial profiles. Thus at each x the value distributions agree for every C(f) integrable against momentum volume, including entropy with the zero-occupation convention. The perturbation of particle density vanishes by equal shell counts. The integrals of E and E⁻¹ against either perturbation vanish by the equalities above. This fixes the full stress since E v²=E−m²/E. The fourth-weight contrast U in 629 is 2ε b(x) d m⁴ times the positive third difference. Hence the exterior cubic term survives even with identical phase-volume invariants.

## What the result costs

If both profiles are radially nonincreasing at each point, their positive superlevel sets are concentric balls. Equal occupation integrals imply the same volumes by approximation of indicators, fixing the radii almost everywhere and therefore the distributions. Even one decreasing profile minimizes the energy among equimeasurable nonnegative profiles, uniquely up to null sets. Layer by layer any exchange out of a filled ball increases the integral of the strictly increasing E. Thus equality of energy and occupation statistics rules out that case as well. The constructed profiles are nonmonotone.

**Judgments.** Conditional proved-math supporting corollary. This tests dependence within a class sharing all usual Casimirs. Equimeasurability does not exhibit a smooth canonical map or a physical production law. The additional phase structure is imposed. The result supplies no observed anomaly, independent predictive gain or explanatory advantage over the common local GR control.

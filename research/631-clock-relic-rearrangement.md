# 631 · A compact Hamiltonian rearrangement with the same exterior effect

**LV2/P3.** [Protocol e22e481](../predictions/clock-relic-rearrangement.md). In [630](630-clock-relic-casimirs.md) equal radial shell volumes supplied the Casimirs. Replace shells by translated identical momentum balls so the exchange can be effected by a symplectic map. See [Hadžić and Rein](https://arxiv.org/abs/1205.6198) for the role of canonical generators in kinetic stability. Here the map acts on initial data only.

## A finite permutation

Use the six centers per energy given by ±√(E²−m²) e_i along the Cartesian axes i=1,2,3. Take a nonnegative smooth radial unit-integral bump χ on the open unit three-ball. For packet radius d now in momentum units replace L_j of 630 by

    ∫ χ(y) [m²+|√(E²−m²)e₁+d y|²]^(j/2) d³y.

All six centers give the same integral. The d=0 Jacobian is unchanged. Repeat the two-triple construction for this function. At each of the resulting 36 centers c add ±ε b(x) χ((q−c)/d) to a common plateau f₀, with sign according to triple and reversed in the second state. The total particle count of the perturbation vanishes, the two weighted moments cancel, and the U difference equals 12 ε b(x) d³m⁴ times the strictly positive difference of third sums. Inversion symmetry eliminates all odd moments. Signed-permutation symmetry makes the second-rank stress isotropic, so the trace cancellation gives pointwise equality of the full stress. The 629 first streaming derivative still vanishes in the trace by oddness. The exterior data remain isotropic, and the same cubic coefficient follows.

## A compact generator

Choose an open connected annulus of constant f₀ enclosing the centers with room to spare. In the point limit choose smooth paths implementing the permutation that exchanges paired opposite-sign packets. With an unused temporary location, move one point at a time through the annulus avoiding the other finitely many points. Smooth the start and stop of each motion. Finite compact paths have positive minimum distance from the boundary and stationary points. The centers at small d move continuously from those limits, so short endpoint corrections preserve a common clearance. Choose d smaller than one tenth the clearance. This avoids assuming that an arbitrary finite-size packing admits the permutation.

In a spatial coordinate ball containing the bump support choose a cutoff equal to one on a neighborhood of that support. For a moving center c(s), multiply

    −(x−x₀)·c′(s)

by this spatial cutoff and a smooth momentum cutoff equal to one near the moving radius-d ball and zero outside a tube of radius 3d. Along each packet the Hamiltonian flow in canonical (x,q) keeps x fixed and translates q with c′. It misses all stationary packets. Extend by zero outside the coordinate chart. The generator is supported entirely in the constant phase-density plateau of the unperturbed state. Hence f₀ is invariant, including where the cutoffs vary. Successive flows transport every signed packet to its partner. This gives an exact compact Hamiltonian isotopy of the launch phase space relating the distributions, with no change to the ordinary Hamiltonian in either ensuing cosmology.

**Judgments.** Conditional proved-math supporting corollary. The initial states belong to one canonical orbit, a stronger condition than equality of value statistics. Intermediate rearrangements need not preserve stress or solve the gravitational constraints. This comparison supplies neither a physical switching process nor an empirical exclusion. It relaxes full isotropy of the local distribution and still requires specially structured, nonmonotone data. GR with common local dynamics has no corresponding exterior effect. No explanatory saving follows.

# What stress would a ring with the exact rolling-clock gap have?

**LV1/D47.** A massive seed with a gapless spectator can have algebraic finite-size corrections. Test this proposed reopening of [note 295](295-massive-ring-clock.md) without choosing the spectator spectrum or fitting its correction. Fix a material rest transition m>0 which adds the same energy at every seed circumference. A candidate must match both the transition frequency and the energy per comoving cell of the restricted material. The comparison is ordinary Einstein gravity with the same seed, deformation, adiabatic winding and readout. This inverse calculation supplies a necessary condition on any such seed. It makes no existence claim for a microscopic quantum field theory with a reconstructed spectrum.

## A translation identity between two physical energy levels

For a circle at rest use the positive deformation t>0 and the regular zero-total-momentum characteristic E(R)=C(R+tE(R)). If the undeformed excited level has energy C(L)+m, subtract m from its dressed energy. The result obeys the vacuum equation at circumference R+δ, where δ=t m>0. On the same single-valued branch connected to large R this gives the exact relation

    E₁(R)=m+E₀(R+δ),        ω(R)=m+E₀(R+δ)−E₀(R).

Thus the clock compares the same vacuum energy at two lengths even though the spectroscopic measurement is performed at one length. A size-dependent seed gap or nonzero total momentum requires another calculation. Different boundary sectors still obey the identity if their two seed functions differ by exactly m and follow the same flow. [Cavaglià et al.](https://arxiv.org/abs/1608.05534v2) · [Smirnov and Zamolodchikov](https://arxiv.org/abs/1608.05499v2)

On an unbounded tail of this branch assume the bulk-subtracted dressed level has a finite limit E∞. Allow any massless finite-size physics compatible with that assumption. Winding once under isotropic expansion gives V proportional to R³. Grant exact equality with the restricted proper frequency after choosing its late calibration:

    ω(R)=m/√(1+B/R⁶),       B>0.

Telescope the translation equation from R to R+Nδ and take N→∞. The unique level compatible with the frequency and that limiting datum is

    E₀(R)=E∞ + Σ_{j=0}^∞ [m−ω(R+jδ)].

The terms are positive and O((R+jδ)⁻⁶); each decreases strictly with R. The corresponding derivatives are uniformly summable on closed positive tails, hence E₀′=−Σω′(R+jδ)<0. The excited level also has E₁′<0 by translation. Without a limit the difference equation admits an additional δ-periodic function, which would constitute new finite-size data. Its ring force can oscillate indefinitely even when the corresponding three-dimensional pressure tends to zero. Agreement of the gap at just finitely many measured lengths does not imply the tail hypothesis.

## Full stress and the first correction

Any nonempty mixture with fixed nonnegative populations of these two levels has decreasing energy per ring, so it has positive mean pressure −R E′/(3V) under isotropic stretching. The target at fixed positive charge has energy proportional to the increasing ω and negative pressure. This sign conclusion even allows a constant E∞ of either sign. The asymptotic energy mismatch is more general. Comparing the sum of the decreasing terms to the integral and its first endpoint gives

    E₀−E∞ = m B/(10δ R⁵) + O(R⁻⁶).

The same leading coefficient occurs for the excited level. The target comoving energy approaches its positive rest limit from below with leading correction proportional to −R⁻⁶. A nonempty population necessarily retains the positive R⁻⁵ term, independent of its vacuum offset or excitation fraction. Common terms proportional to R from a string tension or R³ from a spacetime vacuum cannot render the source equal on the tail. A counterterm inserted before deformation is already included in C. If it leaves a dressed extensive term τR, subtract that known term for the sum and recalibrate the limiting gap to m+τδ>0. The remainder obeys the same difference equation with the gap deficit measured from that new limit; a positive R⁻⁵ term remains even if the extensive energy is canceled by a separate tension.

**Decision.** A gapless common spectator may repair the sign or the power of the spectral shift in this class. Exact repair of the frequency tail forces the wrong stress from the two populated levels. This is a conditional obstruction to one microscopic identification, with no parameter scan, cosmological likelihood or determination of the seed from independent principles. Explanatory superiority is unsupported here. A seed with an independently derived size-dependent rest transition, a different state contributing its own compensating stress, or a different embedding has a new physical input to test. The rolling scalar itself retains its own stress and sound cone.

The [independent referee](../reviews/2026-12-09-transfer/ring-stress-and-publication.md) obtained a finite version with no infrared limit. Across a single step δ, the mixed energy changes by n₀[ω(R)−m]+n₁[ω(R+δ)−m]. If both observed gaps are below m and the second is larger, the fixed-population energy falls while the target comoving energy proportional to ω rises. This compares the two-level contribution with fixed subtraction and embedding; additional size-dependent sources must be included in full.

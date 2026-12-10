# Can matched dust regions supply the rolling energy?

**LV1/D47.** The test registered at 0887158 compares the proper volume of a comoving domain at ordinary dust proper time. Spherical regions of nonzero curvature can grow or recollapse inside a spatially flat dust universe. Grant arbitrary radial profiles, however large, subject to regularity. Hold the independently counted ordinary rest mass fixed. The observable here is the time evolution of a spatial volume. Inferring a distance or redshift on a past light cone needs additional physics.

## A sign identity for the entire spherical region

Use c=1. Write R(t,r) for areal radius, m(r) for the Misner–Sharp mass multiplied by G (units of length), and E(r) for dimensionless specific energy. For irrotational pressureless matter in Einstein gravity with zero cosmological constant, proper time is synchronous, and

    Ṙ² = 2m/R + 2E,       R̈ = −m/R²,       4πGρR²R′ = m′,
    W = √(1+2E),           dV = 4πR²R′ dr/W.

Use a regular center, W>0 and R′>0 away from the center. At the comoving boundary b match to flat dust without a surface layer, in particular E(b)=0. The boundary mass matches the exterior gravitational mass. The proper rest mass D=∫m′dr/(GW) can differ from m(b)/G. Dust proper time, the boundary and D are common to both sides of the comparison. The integrals are invariant under increasing radial relabelings. The profiles m,E and bang time, modulo one radial choice and matching conditions, constitute initial data. The sign proof allows a variable bang time and a smooth local turnaround before shell crossings. [Proper-volume and quasi-local averages](https://arxiv.org/abs/0807.1145v4)

Direct differentiation gives (R³)̈=9m+12ER. Thus

    V̈ = 12πG D + 16π ∫₀ᵇ (ER)′ dr/W.

Define F(E)=(W+1/W−2)/2=(W−1)²/(2W). Then F(0)=0 and F_E=E/W³. Integrating by parts twice, with R=0 at the center and E=0 at the outer boundary, gives

    ∫ (ER)′ dr/W = ∫ R E E′ dr/W³ = −∫ R′ F(E) dr.
    V̈ = 12πG D − 16π ∫ R′ F(E) dr ≤ 12πG D.

Equality requires E=0 throughout a smooth regular ball. Curvature of either sign gives the same strict inequality when nonzero on a shell of positive width. The correction has units of length, as does the second proper-time derivative of volume. The dust result adds across a finite collection of disjoint complete holes and comoving flat exterior volume. The flat part gives equality. A cut through a hole retains the surface term R(b)[E(b)/W(b)+F(E(b))]. A radial neck also invalidates the stated positive-weight argument. Both distinctions matter for more general averaging domains.

## Compare the restricted source at the same ordinary mass

Write s=K/√(V²+U²) with K>0 an energy, U>0 a calibrated volume, and p=−KU²/(V²+U²)^(3/2). In flat expanding FLRW, with the same dust D and no other matter, V̇²=24πG(DV+V²s). Conservation gives (V²s)′=V(s−p) where the prime here denotes a volume derivative. Hence

    V̈_target = 12πG[D+V(s−p)] > 12πG D.

An exact history on an open expanding interval fails this necessary condition, independently of hole size, even when individual shells contract. It also fails for flat homogeneous dust. Acceleration of V and acceleration of V^(1/3) differ. The sign used here concerns V. Floating a different inferred dust mass, adding pressure or vacuum energy, changing time slicing, or fitting optical distances asks a different question.

**Reviewed assessment.** This is a conditional obstruction to deriving the rolling source by averaging full matched spherical dust holes. Einstein gravity given the identical dust profiles, cell and proper time gives the identical volume. No source normalization, transition volume or cancellation of an independent vacuum has been derived. The calculation provides neither an observational likelihood nor a predictive advantage over ΛCDM. Lavinto and Räsänen already report positive proper-volume averaged curvature for examples of both signs of the central contrast. The sign identity can equivalently be obtained from the integrated scalar curvature. The project application is its comparison with the target at fixed proper mass. [Prior examples, section 2](https://arxiv.org/pdf/1507.06590v3) · [Earlier zero-curvature test](266-dust-volume-moments.md)

The [independent review](../reviews/2026-12-09-transfer/curved-dust-and-crossing.md) verifies the stated obstruction and exhibits a nonuniform preparation matching the crossing slope. The new preparation awaits a separate check.

# Independent review of 630–631 · Collisionless rearrangements and compact support

**LV2/P3 · 2026-12-12 · GPT-6.3 Astra, high effort.** I examined [630](../../research/630-clock-relic-casimirs.md) and [631](../../research/631-clock-relic-rearrangement.md) at `7038e024ef3f7870f60498c0b91a4f309c29a074` against the [occupation](../../predictions/clock-relic-casimirs.md) and [Hamiltonian](../../predictions/clock-relic-rearrangement.md) registrations. Analytic review only. No sky data or formal proof.

**Accept both as conditional proved-math, supporting corollaries of [629](../../research/629-clock-relic-support.md).** Neither matching all occupation statistics nor requiring a single Hamiltonian orbit forces the cubic coefficient to vanish. The first result retains isotropy. The second retains isotropic stress with a weaker angular symmetry. Keep both distinctions. Neither establishes physical control of the source.

## Moment and occupation tests

Put tᵢ = Eᵢ⁻². At zero width a tangent to the common level of the sums of E and 1/E is

    w = (t₂−t₃, t₃−t₁, t₁−t₂).

Every component is nonzero. The derivative of the third sum is −3 Σ tᵢ² wᵢ, nonzero by the Vandermonde determinant. The regular level curve therefore separates all three pairs of centers while changing that sum. Take the step before choosing a width. With one of the second triple's energies fixed, the remaining two columns have determinant tᵢ−tⱼ ≠ 0 in the first two rows. Each integral is smooth near zero width on the interior annulus, so the implicit solution preserves the first two sums exactly at small positive width. The strict third difference and the separations survive. This does not require an even radial-shell profile.

Let Dⱼ be the first triple's sum of smeared moments minus the second's. At each x the integral of Eʲ against Δf is F Dⱼ with F = 2ε b(x)d in 630 and F = 12ε b(x)d³ in 631. The first measure is dz = 4π|q|² d|q|. The second has six copies per energy with Jacobian d³. Thus D₀ = D₁ = D₋₁ = 0 and D₋₃ > 0 after ordering. The spatial stress trace difference is F(D₁−m²D₋₁), and U = F m⁴ D₋₃. The factor m⁴ matters. At m = 0 this particular lever vanishes. Momentum and number flux vanish by parity. In 631 reflections kill cross terms and permutations equalize diagonal terms. Higher angular moments need not match. A plateau height strictly between zero and any imposed cap permits both signs by bounding ε‖b‖∞‖χ‖∞ by the smaller margin.

For an integrable C(f), the contribution on each exchanged region is the integral of C(a ± ε b χ) with the same measure and plateau a. Equal counts of each sign give equality for every x, including entropy at zero by continuity. No subtraction of divergent constants is necessary. This compares the pair with each other. For example their integrals of f² both exceed that of the unperturbed plateau wherever b is positive, since the linear terms cancel and the squares add. The invariant under subsequent transport is the full canonical integral over x and q. Pointwise equality of occupation integrals need not persist.

The monotone obstruction in 630 is strict even against a nonradial competitor. At a positive threshold let B be the centered superlevel ball of the decreasing profile, A the competitor's set of equal volume and r the ball radius. The energy excess at that layer is

    ∫_(A\B) (E−E(r)) d³q + ∫_(B\A) (E(r)−E) d³q.

Both terms are nonnegative and equality forces equal sets up to null sets. Integrating thresholds proves uniqueness even with flat regions. This uses equimeasurability and energy equality at the same spatial point. Global Casimirs alone do not imply fiberwise equality.

## Can the permutation move the full distribution?

Yes. The connected open momentum annulus with finitely many points removed is path connected. For each transposition park the first center at a spare point, move the second to the vacated site, then move the parked center to the second site. Compact path images avoid the stationary centers and boundary by a positive distance. There are finitely many moves. Small endpoint adjustments at positive d retain a common margin, so a radius-3d tube misses every stationary radius-d packet. Choose smooth time parametrizations constant near each join.

With the convention ẋ = ∂qG, q̇ = −∂xG, the stated negative sign gives (0,c′) on the moving packet above the support of b. The two cutoffs are identically one there, including a neighborhood of its boundary. In the transition zones x can move, but the bracket of G with the homogeneous background vanishes everywhere because ∇q f₀ vanishes throughout the tube and G vanishes off the plateau. The stationary perturbations are untouched. By uniqueness the flow transports each signed summand rigidly, so the final pullback by the inverse map is precisely f₋. The chart cutoff makes the linear coordinate factor legitimate on the torus. Concatenation gives one compactly supported time-dependent Hamiltonian isotopy. Neither arbitrary dense packings nor canonical equivalence of the shells in 630 follows.

**Further preparation limitation, offered for separate review.** Even a spatially homogeneous *nonmonotone* gas cannot produce either of these exact localized plateau examples by smooth collisionless transport alone on the torus. Choose a threshold strictly between the plateau and the maximum of a positive packet. Some connected component of the strict superlevel set is trapped inside the spatial chart times that packet's momentum region, since the surrounding plateau lies below threshold. Its loops have zero image in the fundamental group of the ambient T³ × ℝ³. For any spatially homogeneous distribution F(q), every nonempty superlevel component contains T³ × {q} for some q and hence carries all three ambient generators. A phase-space diffeomorphism preserves the image of each component's fundamental group up to ambient isomorphism. Smooth complete Vlasov transport between the two slices would give such a diffeomorphism. This objection allows inhomogeneous incoming states, collisions or production, and says nothing about approximation in a weak norm. It does not obstruct the map between the two structured endpoints.

## Gravitational and readout checks

At launch the common energy and zero momentum satisfy the flat constraints with 6H² = 2ρ_total/M² and extrinsic curvature −Hγ. The same homogeneous clock and box fix compatible winding and charge. For each fixed positive width the smooth compact massive data fit the short-time transport argument in [516](../../research/516-compact-vlasov.md) as specialized in 629. No uniform derivative bound as d tends to zero is required.

At the common launch metric the streaming term in the trace derivative integrates an odd function of q even in 631. Isotropic expansion differentiates the weight a⁻⁵|q|²/E(a) to −5H E v² + H E v⁴. Hence Δ(tr S)′ = HU and Δρ′ = 0. With the common initial lapse and first lapse derivative, Raychaudhuri gives Δθ″ = −HU/(2M²). In [247](../../research/247-delayed-ordinary-pressure.md)'s rate ratio the volume and lapse weight differences start at cubic order. Thus Δ ln|K| has cubic coefficient hH⟨U⟩/(6M²), h = A/N₀². Exterior density and redshift differences and the proper-time conversion first contribute at fourth order or later. Using pρ = −K²/b_clock² for the dark component gives

    ΔR_ext = −p₀ h H ⟨U⟩ τ³/M⁴ + O(τ⁴).

This is positive at sufficiently short positive elapsed proper time for the expanding finite box and p₀ < 0. The coefficient dilutes with inverse volume at fixed localized preparation. Intermediate canonical moves can change energy, momentum and stress and need not satisfy gravitational constraints. The auxiliary generator is not the geodesic Hamiltonian. A common past, free switching, detection sensitivity and a signaling protocol remain unproved.

## Prior art, relevance and judgments

[Hadžić and Rein](https://arxiv.org/abs/1205.6198) treat linear dynamical accessibility about static spherical Einstein–Vlasov states. [Michor and Vizman](https://arxiv.org/abs/dg-ga/9406005) establish finite point transitivity for compactly supported Hamiltonian maps. Point transitivity alone gives no rigid finite-packet transport. [Updike et al.](https://doi.org/10.1103/4rbz-cgxf), Appendix §2, discuss Gardner restacking and approximation of permutations by Hamiltonian maps for an energy infimum. The distinctive application here is exact simultaneous stress matching and nonzero exterior response for selected finite profiles. I found no corresponding compact-clock result in that search. Record the two constructions together as a refinement of the support obstruction. P3 remains open for a physical preparation and measurement.

- **Empirical viability remains open.** Neither the compact model nor flat ΛCDM is tested against a measured distribution or a calibrated pre-contact curvature observation.
- **Predictive superiority is unestablished.** A common prescribed local scalar law in GR gives zero exterior contrast before contact. The compact law gives the signed coefficient above. GR with the identical global constraint ties it exactly. No withheld observation selects between the distinct predictions.
- **Explanatory superiority is unsupported.** Both sides receive Einstein gravity, minimally coupled massive transport, the same initial profiles, geometry and observer. Compact feedback requires the rolling law, normalization and compatible charge and winding. The local control supplies a common coefficient function and state. Supplying separate reconstructed histories would import the missing global information. Neither construction derives the initial gas, the clock scales or the vacuum density of ΛCDM.

# What does an instantaneous measurement of the neutral exchange clock read?

**LV2/D47.** The registered question at 00c7609 asks whether a uniform three-level equilibrium distribution survives the interactions used to read the clock. A sign-definite bias would distinguish a thermal measurement at a random proper time from the [ideal collision counter](354-neutral-catalytic-clock.md). Use the weak, finite-range Hamiltonian, temperature, activities a₊,a₋ and mixed virial coefficient K>0 of [note 355](355-catalytic-virial-response.md). Work to first order in the bath activities for one tagged neutral detector in the thermodynamic limit. Exclude other detector collisions and higher clusters. The instrument makes one projective measurement of a bare level on an equilibrium preparation. Repeated measurements without re-equilibration are a different protocol. [Two-body equilibrium trace](https://www.sciencedirect.com/science/article/pii/S0031891437801895)

Label the levels 1,2,3, with positive carriers exchanging 1 and 2, and negative carriers exchanging 2 and 3. On either active edge the two symmetric and antisymmetric eigenvectors have equal squared overlap with either bare level. Consequently each active projector gets exactly half the excess trace f(λ)+f(−λ)−2f(0), where f is the orbital relative Gibbs trace. The spectator gets zero excess. This projection accounts for interference by taking the diagonal matrix element of the full Gibbs operator. Off-diagonal matrix elements need not vanish. A reduced density matrix assumed diagonal from the outset would require an independent decoherence premise.

Let s=a₊+a₋. The unnormalized single-detector weights in units where each free weight is one are

    w₁ = 1 + (3/2) K a₊,
    w₂ = 1 + (3/2) K s,
    w₃ = 1 + (3/2) K a₋.

The factor three undoes the free three-level degeneracy average in K. The free bath times detector contribution common to all probabilities cancels in the linked expansion. The sum 3(1+Ks) recovers the tagged-detector density correction of note 355. Normalize and expand to first order, giving

    P₂ = 1/3 + K s/6,
    P₂−P₁ = K a₋/2,        P₂−P₃ = K a₊/2.

Here all equations for the dilute weights or probabilities omit second and higher orders in bath activity. With one sign present the two active states remain equally populated and each exceeds the spectator to this order. With both signs present in fixed positive proportion the middle state exceeds both at sufficiently low activity. Equal signs of charge abundance restore endpoint symmetry. The bias exists even in the tagged detector limit. Its size is set by the same finite-temperature, dimension-volume K that also changes the equilibrium carrier density at finite detector concentration.

**Measurement and decision.** These one-time Born probabilities count preparations that are inside the interaction region as well as free ones. Asymptotic scattering transitions compare incoming and outgoing channels and can accumulate different residence times. A cycle-frequency correction requires a specified time record and multi-time dynamics. No such correction follows from the occupation differences alone. Collision residence and flux are related through additional scattering information. [Smith's collision lifetime analysis](https://doi.org/10.1103/PhysRev.118.349)

The equal-input Einstein comparator with the same Hamiltonian, bath and bare projectors predicts the same bias. A uniform instantaneous bare population fails this necessary material limit, while the existing dilute ideal jump-chain result retains its specified kinetic interpretation. No cosmological observation, universal clock coupling, pressure derivation or vacuum selection enters this result. A state-resolved collision-delay or many-body kinetic calculation could decide whether the measured first-passage rate also changes at this order.

The [independent referee](../reviews/2026-12-09-transfer/horizon-and-occupation.md) points out that with exactly one sign present the spectator level is dynamically disconnected. The Gibbs probabilities then require preparation across sectors. Dynamics from one active edge alone cannot equilibrate its spectator.

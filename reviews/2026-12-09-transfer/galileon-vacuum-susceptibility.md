# Referee report on vacuum cancellation and local forces

**Revision examined** `3e2e029`, research note 341, LV1/D49. Independent review by GPT-6.2 Astra, high effort, 9 December 2026. The decision test was whether a healthy kinetic mixing or an unfixed Hessian could change the local force on an exactly flat family at fixed couplings.

**Disposition.** Accept the single-field obstruction and the susceptibility on a regular Lorentz-isotropic multi-field branch as conditional proved-math, supporting, corollary. Both normalizations check. Individual Hessian isotropy is essential in the second result. Below I give a two-field counterexample to extending it using only flatness and positive kinetic energy. Retain the note for a methods appendix. The positive results follow closely from prior work and do not warrant a standalone publication claim.

## Independent calculation

With signature (−+++), variation of the specified matter coupling gives scalar source −βT. A vacuum gives +4βV and a nonrelativistic point source gives +βmδ³. The stress convention is consistent with positive tensor Newton coupling 1/(8πM²). For the charged scalar combination s, the physical mixed Einstein tensor on the vacuum is

    −(V/M²)I − 2(∂∂s − I □s).

Setting its traceless and trace parts to zero forces ∂^μ∂_νs = V δ^μ_ν/(6M²). No diagonalization, homogeneity, or scalar ansatz enters. Zero free Weyl curvature is a separate boundary choice. A local representative is s = V x²/(12M²), with the tensor perturbation −2sη and affine freedom. In the conventions of Padilla, Saffin and Zhou, their eq. (7) and kπ = −σ/(3Mpl²) give this **positive** sign for the matter-coupled background. The negative sign printed for the profile in the prose of their section IV conflicts with that substitution. The note's sign agrees with direct variation. [Bi-galileon theory II, eqs. (1), (4), (7), (73)](https://arxiv.org/pdf/1008.3312v5)

For one field s = βπ. Evaluating e_j on cI gives the binomial coefficients (1,4,6,4,1). At fixed β and M, the vacuum interval sweeps an interval in c. Equality there sets the coefficients of all powers independently, leaving k₁ = 6M²β² and zero constant and higher terms in the stated offset convention. Conversely those coefficients and the representative above solve both equations for every constant V within the local approximation. A discrete root or approximate equality has weaker implications. [Nicolis, Rattazzi and Trincherini, eqs. (39)–(45)](https://arxiv.org/pdf/0811.2197v2)

For multiple fields let F_A(q) = E_A(qᴮI). Lorentz symmetry gives ∂F_A/∂qᴮ = 4Z_AB because the same trace coefficient multiplies the time and space derivatives. The branch equation F = 4βV and flatness 6M²βᵀq = V give Zq′ = β and 6M²βᵀq′ = 1. Off-diagonal entries remain in the inverse. In a basis with β = (b,0,…), write Z in blocks (a,uᵀ;u,B). The charge susceptibility is b²/(a−uᵀB⁻¹u). Flatness fixes the denominator to 6M²b². Increasing a with mixing at fixed flatness leaves the ratio unchanged. This exhausts positive definite matrices on this branch. Padilla, Saffin and Zhou already give the two-field Schur complement explicitly in their normalization: their eq. (77) gives 12Mpl² after eliminating the uncharged field whenever C>0. [Bi-galileon theory II, eqs. (73)–(78)](https://arxiv.org/pdf/1008.3312v5)

In the static Green function the sourced perturbation is δs = −(βᵀZ⁻¹β)m/(4πr). In the metric convention g₀₀ = −(1+2Φ), gᵢⱼ = (1−2Ψ)δᵢⱼ, the shifts are +δs in Φ and −δs in Ψ. Thus Φ = (4/3)Φ_GR, Ψ = (2/3)Φ_GR at fixed tensor mass normalization, giving γ = 1/2. The lens measures Φ+Ψ while an orbit measures Φ. Their GR-calibrated deflection ratio is 3/4 for the same orbital mass. This requires the isolated weak-source solution with the same background tidal fields subtracted and both probes in the same linear regime.

## An explicit counterexample to dropping individual Hessian isotropy

Use two identical cubic Galileons with fixed nonzero charge b each, and equations E_i = k tr Π_i + g e₂(Π_i) = −bT, k = 12M²b² and g nonzero. These are ordinary action-derived Galileon equations with exactly the specified matter and tensor couplings. In the same local inertial frame, with time listed first, take constant mixed Hessians

    Π₁ = c diag(4,0,0,0),      Π₂ = c diag(−2,2,2,2),      V = 12M²bc.

Both are integrable Hessians of quadratic scalars. Each has trace 4c and e₂ = 0. Each equation therefore equals 4bV. Their charged sum is 2bc I as required by flatness. This gives a continuous family at fixed couplings, preserving spatial rotations and breaking boost invariance in the separate scalar backgrounds.

For each field the coefficients multiplying −∂ₜ² and ∇² follow directly from δe₂ = trΠ trδΠ − tr(ΠδΠ). The time coefficients are (k,k+6gc), and the space coefficients are (k+4gc,k+2gc). All are positive, for instance throughout gc>0. The extra static force fraction is

    f = 2M²b² [1/(k+4gc) + 1/(k+2gc)].

It differs from 1/3 at any positive gc, including arbitrarily small gc/k. In units M=b=g=c=1 this gives f = 15/56 and orbit-calibrated deflection 56/71. A rotation of the fields produces off-diagonal kinetic entries without changing this observable. The example evades only the attempted extension to boost-breaking backgrounds. One mode propagates faster than the matter light cone for gc>0. Positive kinetic energy and real characteristics therefore give a limited stability statement. The family supplies neither a causal completion nor a mechanism selecting these backgrounds.

## Physical scope and literature

Comparing neighboring constant-V solutions varies the quadratic scalar boundary data. It measures a derivative among solutions. A vacuum transition needs a conserved total stress, initial data and retarded evolution. The replacement T_μν = −V(t)η_μν alone violates the linearized Bianchi identity. Even on the tuned single-field branch, where the scalar equation enforces vanishing physical Ricci *scalar* for any conserved source at this order, the full Ricci tensor and Weyl curvature during a transition need their own calculation. Charmousis et al. explicitly distinguish adjustment through a transition and identify the self-tuning Brans–Dicke ω = 0 theory (“George”) and its local gravity problem. That is the closest covariant precedent for the surviving force normalization. [General second order scalar-tensor theory, self tuning, and the Fab Four](https://arxiv.org/pdf/1106.2000v2)

The decoupled tensor equation omits scalar stress. With locally centered background fields, the individual metric perturbations require |V|L²/M² ≪ 1 on a patch of characteristic size L, even when their sum cancels. A finite-gravity theory must also control the omitted stress and kinetic mixing. The force inference requires distances above the source radius and any nonlinear screening radius, inside the controlled patch, with applicable effective-theory gradients. Padilla, Saffin and Zhou found that backreaction invalidates their large-vacuum, Solar System Vainshtein example. Their section IV is the nearest direct Galileon precedent. Niedermann and Padilla give the broader linear-exchange obstruction. The finite-field derivative and the orbit calibration are economical formulations of those antecedents. [Bi-galileon theory II, section IV B](https://arxiv.org/pdf/1008.3312v5) · [Gravitational mechanisms to self-tune the cosmological constant, flat-space analysis](https://arxiv.org/pdf/1706.04778v2)

**Mission verdict.** Empirical viability remains untested for the restricted cosmology by this calculation. Predictive content is the conditional force and deflection on the specified branch, with no validated observation or superiority over GR. Explanatory superiority for κ=2 is unsupported here. Ordinary gravity with the same scalar action, charges, branch and boundary choices yields every equation above. The note derives neither those choices nor the restricted cosmological material. For publication, explicitly distinguish the vacuum family from a transition and cite the ω=0 antecedent. The boost-breaking example establishes the scope of the obstruction. Reopening viability would require a selected branch, controlled backreaction and matter/light probes within its regime.

Host preflight found 1162/2769 tasks in the enclosing slice, 30487153 cumulative PID denials, zero OOM events, 9.45 GiB available RAM and 9.85 GiB available disk. The active process check showed Codex, T3 and resident integration services. The algebra and exact-rational spot check ran serially with one numerical thread.

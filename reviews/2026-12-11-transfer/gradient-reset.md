# Independent review of the finite density reset

**LV2/P1 · Accept as a conditional proved-math result.** At fixed dark velocity the reset leaves a positive fifth-power clock residual per unit positive initial temporal potential. A correlated velocity change can remove it at the endpoint. This is a supporting corollary worth retaining for specifying initial-data errors. It does not close P1.

I reviewed [492](../../research/492-gradient-reset.md) and [491](../../research/491-growing-entropy.md) in the working tree over `79a1bdaea678daa5c1f39dbbaf859f25b33ab8a1` against [450](../../research/450-collisionless-clock-margin.md) and [406](../../research/406-radiation-era-matching.md) at that revision. The respective working SHA-256 digests were `2dbc0fa04b26ccbac09e2a6916b15b09fda1ecd366900c0b683e7c3223c4c9e5` and `961bb4d76216debb5605b86c8ca3f700be523d9f56d3bab74b2eb5b725af9ff3`. I also checked the unchanged equations of 491 after its review status was updated at `793f176`. My assignment as independent reviewer (GPT-6.3 Astra, high effort) was to challenge the sign, normalization, uniform bounds and velocity restriction.

## Launch and propagation

Take reset minus regular, Ψᵢ = 1, k > 0, t = kη, 0 < u ≤ 1/2 and u ≤ t ≤ 1. Use the regular adiabatic hierarchy of 450 with constant massless free-streaming fraction 0 ≤ f ≤ 1, prescribed radiation geometry, negligible dark gravity and limiting unit rest sound speed. Normalize by the rolling enthalpy before taking the limit. The common time-slicing shifts cancel in E and in the velocity difference between preparations. The radiation and metric histories coincide because the dark perturbations have no gravitational feedback at this order.

The 450 recurrence gives I₂ = −0.060 − 0.016f. The order-four bound is 0.427/84 and the higher even orders cost at most (0.340/126)·2/3 after extracting t⁴, totaling less than 0.0069. With 2vᵣ = tΦₜ + Ψ, the velocity tail and leading term together cost at most (0.1795 + 0.162·2/3)t² < 0.288t². Subtracting the two energy equations gives E′ = 12I + t²(v−vᵣ), with prime denoting d/d ln t. Hence

    |E(u) − 6I₂u²| ≤ (12·0.0069 + 0.288)u⁴/4 = 0.0927u⁴.

This gives 0.336825 ≤ −E(u)/u² ≤ 0.479175 on the launch band, inside both bounds in 492. The negative E is the change in d required to set the new discrepancy to zero.

For an independent normalization check write U = Q/D for the field ratio called u in 406. On the common geometry q̇ = 5HD and the scalar momentum density gives Δv = HQ/q̇ = U/5. The energy variation gives Δd = (U′−U)/5, so Δy = (U′+3U)/5 and ΔI = (U′+2U)/5. Thus fixing the fluid velocity sets the field displacement difference to zero while leaving U′(u) = 5E(u). In 406's notation w = (t/u)³U = 5E(u)V and w′ = 5E(u)Y. Its equation is Vₜₜ + 6Vₜ/t + V = 0 with V(u) = 0 and uVₜ(u) = 1. This checks the logarithmic derivative and the factor u³ at entry.

Integrating (t⁶Vₜ)ₜ = −t⁶V gives the kernels in 492. Until a putative first return to zero, V ≤ B, and the loss from B is bounded by B(t)(t²−u²)/10. This excludes that return. At t = 1 the lower bound on V−Y is 0.9·31/160 − 1/32 = 0.143125. The upper bound is 1/5 + 1/35 = 8/35. The signed change is −u³E(u)(V−Y), opposite to the launch change ΔI(u) = E(u). Even using the looser constants in the draft, 0.143·0.1746 = 0.0249678 and 0.229·0.6414 = 0.1468806 justify both strict inequalities. The sign reversal implies an intermediate zero. No lower bound holds throughout the trajectory. A general Fourier amplitude multiplies the transfer, so the sign is not pointwise on a real spatial profile.

## Velocity counterexample and independent calculation

Let R and A denote the endpoint V−Y for initial (V,Y) = (0,1) and (1,0), respectively. For the second column replace B by 1 in the integral equation. The same first-zero argument gives 0.9 ≤ V ≤ 1, with Y(1) < 0, hence A > 0.9. With Δd = E and Δv = hE, the initial pair is (h,1+4h), giving

    ΔI(1) = −u³E [R + h(A+4R)].

For every allowed u, h = −R/(A+4R) lies strictly between −1/4 and 0 and cancels the endpoint exactly. The single choice h = −1/4 reverses the sign. These finite, order-u² velocity corrections preserve the density match. Neither preserves the specified velocity, and vanishing of a single readout does not restore the full growing solution.

I evaluated the two transfer columns independently with single-thread Python rational arithmetic. For p = 0, −5 take a basis starting at tᵖ with coefficient one, then cₙ₊₂ = −cₙ/[(n+2)(n+7)]. Form M(t) with each basis and its logarithmic derivative as a column. The row (1,−1)M(1)M(u)⁻¹ equals (A,R). For the independent ideal-radiation check f = 0 use Φ₀ = 1, v₀ = 1/2 and even n ≥ 2,

    Φₙ = −Φₙ₋₂/[3n(n+3)],
    vₙ = [(4n+12)Φₙ − vₙ₋₂]/[(n+3)(n+8)],
    Eₙ = −3(n+1)Φₙ/2 − Φₙ₋₂/2 − (n−1)vₙ + Φₙ.

Here the last row uses the Hamiltonian constraint and dark Euler equation directly. The following values changed by less than 2·10⁻³⁷ in absolute value between 16 and 32 recurrence steps. This is a computed regression, separate from the continuum proof.

| u | A | R | cancelling h | fixed-velocity ΔI(1)/u⁵ at f = 0 |
| ---: | ---: | ---: | ---: | ---: |
| 1/1000 | 1.0656246035 | 0.2131249349 | −0.1111111152 | 0.0767249738 |
| 1/10 | 1.0666909916 | 0.2134675048 | −0.1111485153 | 0.0768208592 |
| 1/4 | 1.0723079676 | 0.2140669024 | −0.1109974143 | 0.0768921967 |
| 1/2 | 1.0913567647 | 0.1811012800 | −0.0997384522 | 0.0646161055 |

## Prior art and judgments

[Ballesteros and Lesgourgues, §3](https://arxiv.org/pdf/1004.5509v3) already distinguish equal normalized densities from a radiation-era attractor for a fluid with nonadiabatic sound speed. [Doran et al.](https://arxiv.org/abs/astro-ph/0304212v2) classify regular early quintessence modes. [Ma and Bertschinger](https://arxiv.org/abs/astro-ph/9506072) supply the Einstein and radiation conventions. The useful result here is the two-sided signed entry error for this particular finite reset, combining the rolling homogeneous response with the actual shear-dependent mismatch. The general decay of initial transients is established prior art.

**Empirical viability** remains open against flat ΛCDM. No observed spectrum, permissible EFT start or finite-abundance metric error was tested. At nonzero dark enthalpy holding the geometry and radiation fixed generally violates the energy constraint. The next test should enforce compensation and recompute the matched density on the same physical slice.

**Predictive superiority** is untested against flat ΛCDM, which lacks this material clock. Equal-input GR ties the specified transfer. There is no withheld observation.

**Explanatory superiority** is unsupported for this prescription. GR with the same radiation state, minimal couplings, rolling material law and calibrations, initial potential, launch time and two dark data reproduces the result via 406. Neither the density reset nor the velocity tuning derives a primordial state or selects its probability law.

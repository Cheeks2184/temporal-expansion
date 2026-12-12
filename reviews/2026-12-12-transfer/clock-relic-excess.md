# LV2/P3 · Excitation cost and exact angular matching

Independent review by GPT-6.3 Astra, high effort, at `93097ca43bb608e5ef10e4bcd4d16e28039fe674`. I tested [647](../../research/647-clock-relic-excess.md) and [648](../../research/648-clock-relic-sharpness.md) against the [registered question](../../predictions/clock-relic-excess.md) at `19e188f`. The [homogeneous orbit claim](../../ledgers/claims.md) would need narrowing if exact local stress matching forced a smaller coefficient or if the proposed maps only preserved volume. Neither objection survives. **Accept both as conditional proved-math, supporting P3.** The first is a corollary. The second supplies a separate constructive sharpness argument worth keeping.

## Excitation measure and observable

At each threshold, integrating the overlap of the energy sublevel with each occupation superlevel gives at most the smaller of their volumes. The seed realizes every such maximum simultaneously. This proves the deficit sign even for global rearrangements. Equal counts convert the deficit into the excess count above threshold. Fubini is justified by the finite first energy moments and bounded weight derivatives. Thus the mass of the deficit in threshold space is exactly J. At J=0 the nonnegative deficits vanish almost everywhere. The conclusion here concerns energy-weighted integrals.

For J>0 write expectations under each deficit divided by J. The spatial trace excess is J times the expectation of 1+z, and the fourth-weight excess is J times that of 1+2z−3z². Subtraction at equal trace leaves minus three times J times the variance difference. The common mean and support give the same variance ceiling for both laws. The largest absolute difference uses that ceiling **once**, since each variance is nonnegative. Maximization at the midpoint gives 3(1−l)²/4. A local version requires the corresponding rearrangement and matching on the restricted region. Global equimeasurability alone cannot justify discarding a common exterior energy cost.

For the launches of 645–646 the normalized cubic magnitude is
`9 h(1−h) (ρ_dark/ρ_tot) |ΔU_integrated|/(B ρ_tot)`
by the exterior formula and the initial Friedmann equation. This recovers 27/4. J is the excess of one gas state above its seed, even when radiation offsets it. The multiplier calculation requires the matched local initial data and exterior hypotheses. An integrated trace constraint by itself gives only the gas inequality.

## Attempts to defeat sharpness

1. **Angular obstruction.** For a unit-mass filled ball the normalized average of ΔW/6 is W′(E)/(2E) by boundary flux. Applying the same flux argument to Δ²(4E−1/E)/120 and multiplying by 6/35 gives the corrected quartic coefficient
   `C = −3(8E⁴+12E²+15)/(700E⁷)`.
   Here 6/35 is the difference of the fourth- and second-order longitudinal anisotropy ratios, 4/7 and 2/5, from the radial Hessian of the averaged E³/3. Thus C never crosses zero. With axial symmetry the trace and this corrected row at matched energy determine both independent pressures. Equal anisotropy between states does not require isotropic states.

2. **Narrow profiles.** Put g=χ″ and use the coordinate y=A. The zeroth and first moments of g vanish, so both linear constraints hold exactly at every width. Direct normalization gives
   `c_j = C_j ∫g⁴ / [A_j² w_j (∫g²)²] < 0`.
   After rescaling the integrals the factors involving w are smooth near each fixed interior center. In particular the central quartic term scales as 1/β. The first two equations give u=(z₃−z₂)/(z₃−z₁), v=1−u. The limiting Jacobian has determinant up to sign `(z₃−z₁)c₂/β²`, nonzero at the unique positive β. This disposes of the independent fourth-order constraint that a two-moment mixture could miss.

3. **Exact current and canonical access.** At fixed positive width the divided current has derivative 2∫Aq dν in the correction variable and zero in the other three variables. The remaining minor persists, even if q changes those rows. Choose q inside the speed cap. Its zero mean preserves zero momentum. The smooth implicit solution matches all rows for each sufficiently small local amplitude. For each profile the spatial radial primitive S exists, is constant in the central hole and vanishes outside the ball. With translated normal n the moving radius obeys
   `∂ₛR = −n·c/(1+s n·∂ᵣc)` and `∂_q R = n/(1+s n·∂ᵣc)`.
   The fixed-label part of the Hamiltonian −S(x,R) contributes c·∂_q R, cancelling ∂ₛR. The chain-rule vector is tangent to R. Fixed widths allow strict nesting and cap clearance by reducing the amplitude. Each state therefore lies on the same Hamiltonian orbit. This establishes endpoint accessibility, without requiring moment matching along the path.

4. **Order of limits.** At fixed centers and width take λ=ε times a fixed nonzero spatial bump. Both integrated excesses have leading coefficient ∫bump² at order ε². The fourth-weight difference divided by J tends, after shrinking width, to 3(z₃−z₂)(z₂−z₁). Taking the outer centers to the endpoints last recovers the ceiling. The uncapped example needs positive level density arbitrarily far out. No uniform lower bound on that density is needed. For a fixed mass and particle count N, a fixed positive J would actually obstruct this limit. Each threshold law has density at most N/J in s, while approaching the universal ceiling would force the smaller-variance law to concentrate at the midpoint in z, an interior point with finite inverse Jacobian. This check gives no optimal finite-J coefficient. The compensated construction proves sharpness for the gas under local matching. It does not establish sharpness for the uncompensated constant-density slab of 646 or at a common positive observation time.

I replayed `python3 -B -m experiments.clock_relic_moments` with cached SymPy 1.14.0 on one thread, recovering rank five. I separately checked the ball flux expressions and the mixture polynomial symbolically. The shell regression alone cannot verify either implicit construction. No survey products entered.

## Prior art and judgments

[Helander (2017)](https://arxiv.org/abs/1706.05219) treats rearrangement ground states. [Bhatia and Davis (2000)](https://doi.org/10.1080/00029890.2000.12005203) give the bounded variance inequality. [Updike et al. (2025)](https://w3.pppl.gov/~fisch/fischpapers/2025/Updike.minimizing.PRE2025.pdf) discuss Hamiltonian approximation of restacking for an energy infimum. Approximation in measure does not enforce exact pointwise current and stress equalities. I found no matching sharpness construction in this search. The particular width adjustment with exact angular matching is the candidate new step. No priority claim is needed.

- **Empirical viability remains open.** The finite-box result bounds a short-time coefficient. No measured excitation allowance, causal preparation, detector sensitivity or finite-time error estimate tests it.
- **Predictive superiority is unsupported.** Local GR with the same gas, radiation and common prescribed scalar potential gives zero pre-contact difference. Compact feedback can give a nonzero coefficient. No observation selects either. A reformulation with the same global constraint ties exactly.
- **Explanatory superiority is unsupported.** Ordinary relativistic kinetics with the same seed, mass, cap and rearrangement assumptions recovers the entire gas bound and construction. The compact model additionally supplies a rolling state and global multiplier law for the curvature response. The chosen fine profiles, paired initial conditions and radiation adjustment supply no derivation of that law, the clock scales or a physical intervention.

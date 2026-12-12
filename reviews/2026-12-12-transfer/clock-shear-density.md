# Independent review of note 586 at a30f89c3ba5631286a04452e583bad040a6aebb1

GPT-6.3 Astra, high effort. **LV2/P2 · Accept as conditional proved-math, supporting corollary.** I checked [586](../../research/586-clock-shear-density.md) against the [registration](../../predictions/clock-shear-density.md) at 2ff537c. A missing trace term, a sign-changing retarded response or cancellation when synchronizing the dust would defeat the claim. I find none. The sign applies to the quadratic coefficients for fixed initial shear normalization and every allowed finite k on the expanding orbit.

## Constraint and driver

Use local minus compact throughout. In [585](../../research/585-clock-helical-shear.md), the trace-free rates are (ξ̇+β̇, ξ̇−β̇, −2ξ̇). Half their squared norm is 3ξ̇²+β̇². The Ricci difference is 2K sinh(4β) and the scalar curvature is −2K sinh²(2β), with K=k² exp(4ξ−2n). Thus

    β̈+3Hβ̇=−K sinh(4β),      ξ̈+3Hξ̇=−(2/3)K sinh²(2β).

The second equation has zero initial displacement and rate. Consequently ξ starts quadratically and its kinetic energy starts at fourth order. The first equation gives the linear frequency 2|k| exp(−n) with Ḃ(0)=1 because the initial directional split is 2s. Converting between proper time and n shifts the linear wave only at cubic order. The constraint therefore adds s²U to 3H² on both sides. At launch H_i²=H_b²+s²/3, independently fixing the log response L(0)=1/(6H_b²). There is no polarization or averaging factor.

Put P=4k² exp(−2n)B². The wave equation gives

    (exp(6n)U)′=4 exp(6n)P,       (exp(2n)U)′=−4 exp(2n)Ḃ².

Both products start at one. This proves the stated envelopes for n≥0, even at turning points. The lower one is attained in the k=0 control. Holding initial metric amplitude fixed instead would change U(0).

## Forced response and sign

For the [fixed local action](../../research/576-clock-local-tracker.md), write d=hu for the s² coefficient of ln(ρ_d/D). The squared sound speed varies by −2gh(6y+u) at this order. Conservation in n gives d′=−6gh(6y+u). Using h′=6gh and the positive field rate gives

    u′=−12g(u+3y),      y′=(3g−E)y+(g−hΩ/2)u−L.

The −L comes from dividing the physical field rate by the actual H. Fixing ψ′ at launch would change the normal rate and density. With z=u+3y, the coefficient of u in z′ is E−3hΩ/2=e. Differentiating u′ adds −g′/g=6h to the damping, giving J=6+3g+E and source +36gL.

I checked the proposed shift by 4 and independently used w=u′+6u. Then

    u′=w−6u,
    w′=−(3g+E)w+[18g+6E−12ge]u+36gL.

The bracket is at least 6g(3−e)≥6g since E≥ge and e≤2. The positive quadrant is invariant. From zero initial data a positive source gives w>0 and then u>0 by the integrating factors. Applying this to differences of sources orders u between the two envelope solutions with L replaced by exp(−6n)/(6H_b²) and exp(−2n)/(6H_b²). The lower bound is positive at each fixed n>0. This controls the coefficient uniformly in k. It supplies no common finite-s radius. A zero source gives zero for these aligned data. For an added regular comoving isotropic component with density εf(n) to first order on the common orbit, use L=f/(6M²H_b²) per ε. Separate conservation and fixed action coefficients matter. Varying a preexisting matter normalization also requires retaining the same dust reference when comparing the pair.

## Synchronization and normalization checks

Dust obeys ρ_m=m exp(−3n) exactly, so fixing its reading selects n uniquely for the common m. The mean expansion H=−(d ln ρ_m/dτ)/3 can differ at that reading. At fixed n the compact density is D by charge and winding. The respective log differences divided by s² tend to hu and Ωhu/2. Neither fixes total density or compares the same elapsed times. As a launch check, [585](../../research/585-clock-helical-shear.md) gives the initial pressure derivative difference 4ph(θ_i−θ_b). Conservation then gives the initial second n derivative of the log density difference as 12gh(θ_i−θ_b)/H_i. Its s² coefficient is 6gh/H_b², exactly h u″(0). This survives the cancellation in the directional observable.

I also integrated the exact geometric equations above in n using the expanding constraint and local field velocity q=dY/dτ, with ψ̇=qH_b(ψ)/√h(ψ), q̇=(1−q²)[6√h(ψ)H_b(ψ)−3Hq] and ρ_d=ρ⋆g(ψ)/√(1−q²). A small classical RK4 check used 1,200 equal steps to n=.6, M=H_b(0)=r=1, m=.9, ρ⋆=2.1√2, no radiation, ψ(0)=0 and q(0)=1/√2. At k=5, s=.04,.02,.01 gave log density differences per s² of .05636298, .05636879, .05637024 against .05637073 from the forced equation. The corresponding H values were .02155609, .02156076, .02156193 against .02156232. The residuals also decreased at k=0 and 23. This is a normalization check only.

## Prior art and judgments

[Pontzen and Challinor, p. 20](https://arxiv.org/pdf/1009.3935#page=20) and [Pereira and Pitrou, §4.1.1 and Table V discussion](https://arxiv.org/pdf/1909.13688) establish the rotating VII₀ basis and standing tensor interpretation. [Padmanabhan](https://arxiv.org/abs/hep-th/0204150) reconstructs tachyon potentials from expansion histories. [Barvinsky et al., §§4–5](https://arxiv.org/pdf/2011.06521) explain the initial-data dependence of reconstructed scalar laws. I found no equal-dust sign theorem for this pair in those sources. The useful result is the signed response to a common constraint contribution even after the synchronization change. Retain it as a limit on transferring nonlinear predictions. P2 remains open.

**Empirical viability.** The two classical models admit this preparation on finite regular intervals. No measured tensor amplitude, survey transfer, uncertainty or absolute comparison with flat ΛCDM enters.

**Predictive superiority.** The sign separates the two fixed laws conditionally. No withheld measurement ranks them. The same sign for extra positive energy prevents attributing it uniquely to a tensor wavelength.

**Explanatory superiority.** Unsupported. Both use Einstein gravity, minimally coupled dust, zero offset, calibrated density and transition, the same torus and initial shear. The compact model adds the label and volume constraint with fixed winding and charge. The local rolling scalar requires the reconstructed potential including the dust abundance and aligned initial state. GR with each corresponding stress law recovers each response. Reconstructing anew for every preparation supplies the changed history. No calibration or independent ΛCDM input is derived.

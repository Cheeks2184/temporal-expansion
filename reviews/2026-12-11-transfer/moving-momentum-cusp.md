# Independent review of the moving massive Fermi cusp

**LV2/P2 · 2026-12-11 · GPT-6.3 Astra, high effort.** I accept [517](../../research/517-moving-momentum-cusp.md) as a conditional proved-math result on the [registered domain](../../predictions/compact-cusp.md). Supporting, worth recording as a corollary. This removes the massive low-momentum regularity obstruction of [516](../../research/516-compact-vlasov.md) for this supplied spectrum. It uses the larger state of [515](../../research/515-curvature-frame-lifespan.md). I found no derivative loss, divergent shell sum or failure of the constraint limit. Two qualifications concern the initial vertical covector and the meaning of conserved charges.

Analytic audit at base `f1d04bc0eca69dca713d1d0ad961484865256594`. Working text SHA-256 values were

    515  4e2646d671dc39cae56921cfa854510fb0f320dba71ea6d388508d6289bbc296
    516  07919b05fe496f763890c9c94a16ff020e4f7f885d64e9ad31273425696fc7d1
    517  2ffca89b8ef6920db8fe55932b1aaa9627344563081eb313f5b95e9de6ccece6

I also checked the updated 516 at `92c1a009e6d3ca8ecbd54051fc5834b761067145`. Its revised judgment on particle number leaves the estimates used here unchanged.

## Dual geodesic deviation

Use signature −+++ and the curvature convention of 515. A tangent to the massive shell is a pair (J,Z) with arbitrary spacetime J and Z perpendicular to p. Along the affine flow its derivative is (Z,R(p,J)p), from commuting the two variation derivatives. Thus the derivative of the pairing with (H,V) is

    (∇ₚH)(J) + V(R(p,J)p) + (∇ₚV + H)(Z).

Invariance for every pair fixes the first two terms to sum to zero. The last term determines ∇ₚV + H only modulo p♭. Evaluate on p using V(p)=0, ∇ₚp=0 and H(p)=0. Since p²=−m² this remaining multiple vanishes. Conversely the full evolution preserves H(p) by antisymmetry and then preserves V(p). An endpoint shift along the spray contributes H(p), so dividing the equations by dt(p) introduces no derivative of this time conversion. In flat spacetime H is constant and V changes by minus affine duration times H, as required by differentiating free streaming.

**Initial representative.** Write q for spatial momentum, p=(e,q) and d for the ordinary three-component q derivative of a partition piece. Its action on a vertical tangent (q·z/e,z) must equal d·z. Together with V(p)=0 this gives

    V₀ = −e(q·d)/m²,       Vᵢ = dᵢ + qᵢ(q·d)/m².

Hence a longitudinal derivative can cost e²/m² at launch. Read the statement about avoiding a projection as applying to the **evolution**. The initialization really has this polynomial cost, harmless for fixed m and an exponential tail. It would matter for a general power tail. At low R, d=O(1/R), V₀=O(1/m) and EⱼV=O(m/R) in every fixed scaled derivative norm. For an isotropic piece the spatial frame rotation drops out of Hᵢ and the initial boost term gives e Kᵢₖ dₖ with the sign of 515. Then H₀=−qⁱHᵢ/e. Spatial derivatives through n use K through n, already available. No estimate of the unscaled third momentum derivative at zero enters.

## Uniformity and derivative count

The identity ∇ᵥL=R(v,·)v−L² follows by commuting ∇ᵥ through ∇ₓv and subtracting L(∇ᵥX). Initially L restricted to the slice is −K with a raised spatial index, and L(v)=0. A bounded smooth boost and the projected L in the frame connection set Γⁱ₀₀ identically to zero even for trial states. This last extension is essential. A residual acceleration independent of q would give a term of size m/R in the scaled velocity and its differences. With the extension, dt(p)/e is bounded above and below by the lapse and boost margins. The remaining scaled velocity terms are linear in P or quadratic in P times R/e, times bounded smooth factors. In particular |q̇|≤C|q|, so a time shorter than log(2)/C keeps each initial annulus in its enlarged annulus. A single congruence covers the central graph on this short interval. The spatial characteristic flow of the smooth timelike v is invertible there.

Put Gⱼ=(fⱼ,H,EⱼV), wⱼ=R³Eⱼ and Sᵣ=Σ wⱼ‖Gⱼ‖ᵣ with the local spatial supremum inside the sum. On scaled patches the curvature coupling has factors pᵃpᵇ/(Eⱼ dt(p)), and the reverse coupling Eⱼ/dt(p). All are uniformly smooth since e/Eⱼ and its reciprocal are bounded with their scaled derivatives. With compact P cutoffs as in 516 the equation is scalar transport on each component plus a matrix times Gⱼ. Both coefficient types depend algebraically on the enlarged state U, including curvature and L. Commuting n derivatives therefore costs at most n derivatives of curvature. The Bianchi source uses parallel identification of the massive fibers, which preserves d³q/e and parallel transports both momentum slots. It gives ∇T by integrating H in place of f. Frame conversion to the clock tetrad is algebraic.

On the bounded bootstrap set, the two moments together satisfy

    ‖δ(T,∇T)‖ₙ₋₁ ≤ C (Σ wⱼ‖δGⱼ‖ₙ₋₁ + Sₙ ‖δU‖ₙ₋₁).

Here ∇T denotes the independent moment source until comparison identifies it. The transport difference contains δvelocity times ∂Gⱼ and δmatrix times Gⱼ, with weighted sum bounded by C‖δU‖ₙ₋₁ Sₙ. Compare at the same scaled coordinates in each solution's own moving frame. Comparing at fixed clock-frame momentum instead could differentiate the moving center at cost 1/R. The six-dimensional product estimates at n−1≥5, the spatial shrinking balls of [231](../../research/231-uniform-winding-lifespan.md) and the normalized k estimate of 515 give the joint contraction. Low shells cost O(R²) apiece, including partition derivatives. The high end converges at every fixed order. Higher tame estimates propagate smooth geometry and stress on the same low-order interval. For 515 the K,a block is symmetric under the stated weight, the discrepancy from replacing the trace gradient is algebraic current on physical solutions, and the radiation gradient commutator costs curvature. No kinetic gradient is needed beyond H in the Maxwell blocks.

## Constraint-preserving limit

Start with the full Hamiltonian and momentum constraints including the original gas. Choose radial nonnegative partitions. For omitted energy density Δρ and a fixed radial bump b with ∫e b d³q=1, adding Δρ b preserves energy pointwise and keeps the kinetic current zero initially. The pressure changes, so the electric curvature components must be initialized again from spatial Einstein and Gauss. The correction tends to zero in all stated norms, including those for the lifted derivatives. **The unchanged integrated charges here are clock charge and winding.** The change in particle density is Δρ ∫b d³q minus the removed number density, generally nonzero. It vanishes in the limit. No exact kinetic number matching is required by the protocol.

For each finite truncation freeze its own reduced k and multiplier. The physical wave-coordinate comparison then involves a smooth compact massive gas with algebraic stress, geodesic coefficients using first metric derivatives and conserved stress. Transform back, evolve the same geodesic frame and use the actual shell differentials. These data satisfy the enlarged equations and agree by fixed-profile uniqueness. At a restart retain the evolved v, L and shell labels. Resetting v to the new clock normal would change the construction. Smooth closedness of the auxiliary identities allows continuation of the comparison without a uniform wave-chart time.

The lower-order difference estimate gives strong convergence on the common slab, with time derivatives one order lower by the equations. This suffices for the geometric constraints and identifies the limit of the differentiated moment as the derivative of the limiting stress. Pass the integrated identities on each fixed torus before making any box-uniform statement. Off q=0 there is locally finite overlap. The graph q=0 is invariant in this frame, and smooth massive characteristic pullback of the original Lipschitz spectrum fixes its continuous value to 1/2. Finite truncations vanish there and need not converge there pointwise. The graph has zero fiber measure, and even an excised small sphere has flux bounded by O(|q|³) from the linear velocity bound and bounded occupation. There is no singular transport or stress term.

## Prior art and three judgments

[Taylor, §§4 and 8](https://pmc.ncbi.nlm.nih.gov/articles/PMC6507450/) uses geodesic variations to control Vlasov derivatives. A closer precedent for the lifted matter block is [Joudioux, Thaller and Valiente Kroon, §§3 and 6](https://arxiv.org/pdf/1903.12251), who introduce horizontal and momentum derivatives as unknowns and use curvature commutators and bounded annular momentum support for conformal massless matter. [Rendall, theorem 4.1](https://arxiv.org/pdf/gr-qc/9604001) gives the ordinary smooth local comparison framework. I found no direct treatment there of this moving massive cusp with both shell ends and compact clock feedback. The useful contribution is their combination on this restricted domain. The lift itself has substantial precedent.

- **Empirical viability remains untested** against flat ΛCDM. Smooth local stress for one prescribed distribution supplies neither a decoupling calculation nor an observationally calibrated duration.
- **Predictive superiority is unestablished** against flat ΛCDM. The geodesic evolution ties on an identical supplied metric and launch. The self-consistent cosmological metrics need not agree. No held-out statistic was tested.
- **Explanatory superiority is unsupported** by this result. Einstein gravity, positive radiation, minimal kinetic coupling, the mass, temperature, distribution and constrained data are supplied. GR with the identical rolling action, clock sector and boundaries recovers the full argument. Flat ΛCDM can use the same kinetic construction with its own vacuum density and regular foliation. The frame, gradient and covectors carry no independent physical data. No rolling law, scale or initial state is selected.

P2 stays open beyond the regular short slab. In particular this argument gives no uniform massless or cold limit, control through a congruence caustic, or survey-scale error bound.

# Independent review of 674 at bd127de296f97060465d993de99d25255b84d92a

GPT-6.3 Astra, high effort. **LV2/P3 · Accept as a conditional proved-math supporting corollary.** I find no blocking error in [674](../../research/674-clock-trapped-data.md) against the [registration at 4b39d2d](../../predictions/clock-trapped-data.md). A failure of either global integral, a forced zero of Γ, or loss of timelikeness at a marginal sphere would have defeated the construction. All three checks pass on one clock leaf. The multiplier value is fixed there. Its time derivative is a separate issue.

## Constraints, compensation and regularity

Write k and l for the radial and angular mixed extrinsic eigenvalues. The radial momentum divergence is 2[(k−l)/R−l′], zero even where Γ varies. The Hamiltonian left side is

    2[R(1−Γ²)]′/R² + 4kl + 2l² = 4m′/R².

Thus m is the total geometric mass, including the background. The dust residual on the unit plateau is exactly ρ_b + M² B_y/R². The peak excess scales as M²/r_s². The dark integral cancels locally in that residual even if its integrand changes sign. On the fixed transition the correction is 2M²χ′[r_s/2+O(H²r_s³)]/R². This stays small compared with fixed positive ρ_b. Where the charge correction later varies s at fixed m, dust absorbs the opposite density change. Dust can be momentarily normal despite a nonzero clock acceleration. The dark Euler equation is compatible since Dp_d = −(ρ_d+p_d)D log N for spatially constant K.

At the center U=0, m is proportional to R³ and Γ²=1+O(R²) with smooth even coefficients. Through the rise the negative constant U supplies strict clearance. On the adjoining B=1 collar the interpolation must increase |U| relative to the extended test function pointwise, which is possible by shortening the collar and choosing a sufficiently large constant. Beyond b₁ the positive margin in 1−1/y suffices until U=HR cancels the background term. Smooth cutoffs and a separate compact correction annulus give exact matching without a surface layer. The statements involving the mass integral and “elsewhere” dust in the first construction apply **before** the separate s correction. Recomputing m from the final s there would change the intended data.

## Two crossings on the slice

For [673](../../research/673-clock-horizon-flow.md), nᵃ=−N∇ᵃφ gives n(R)=−Nμc/(g²y²) with Nμ=Γ_test. Substitution gives Γ_test²−U²=1−1/y. The coupled correction to Γ² is O((Hr_s)²) in scaled smooth norms on the fixed annulus. With φ constant on the leaf and n(φ)=1/N, X=−(1−c²)/A stays strictly negative. At y=1, c=g² and Γ_test=1/√(1+g+g²+g³). There is no lapse pole. The shifted zero of D=1−2m/R has D_y=1+O((Hr_s)²). Since U+Γ=D/(Γ−U) there with positive denominator, the outgoing expansion crosses outward with positive derivative and the ingoing one stays negative. A regular center also requires a transition back out of the trapped region on the inside. No uniqueness or global outermost assertion is needed.

Independently, the outgoing local sound direction n+c e_R acts on R as

    U+cΓ = c Γ_test [1−1/(g²y²)] + O((Hr_s)²).

Its leading y derivative at 1/g is 2g c Γ_test>0. The instantaneous zero persists near 1/g at fixed 0<g<1. This tests radial propagation relative to areal radius. It establishes neither an acoustic event horizon nor the signature of a marginal tube. The timelike object checked here is the clock gradient. There is no uniform claim as g approaches either endpoint, no fixed curvature cutoff along the sequence and no evolution or formation theorem.

## Global tests and a counterexample to a stronger reading

With F=Nρ_d=−K(s+A/(b²s)), the columns for one-sign nonzero U and s bumps u,v have factors −4πH∫R³u dR and 4π∫R²v dR. The remaining determinant is s₀F′−F=2KA/(b²s₀)≠0. Even at F′=0 the correction works. The initial defects tend to zero by bounded convergence for the two dark integrands, which do not contain the diverging dust peak. The inverse acts in an unchanged annulus at fixed H>0. Its neighborhood need not be uniform as H tends to zero.

One can even keep exterior labels. Relative to homogeneous labels use the radial map L with L³=(3/s₀)∫₀ᴿ s(r)r²dr/Γ(r). It is smooth with positive linear term at zero, increasing, and exactly L=R on the exterior collar by restored W. This verifies the leaf part of [175](../../research/175-compact-scalar-lift.md) directly. For continued winding, [188](../../research/188-finite-time-volume-response.md) gives the necessary initial clock-time rate (dK/dφ)/K=−2A∫sNθ dV/∫sN² dV with θ=U′+2U/R in the ball. This is finite for each member. Importing a time-independent K from the test flow would be unwarranted.

At fixed K,Q,W the exact identity

    2(V_bg−V) = ∫ (s−s₀)²/(s s₀) dV

forces a strict deficit for the specified profile. **Fixed volume alone does not prohibit trapping.** Set s=s₀ everywhere, drop the dark excess integral and retain B, χ and the prescribed U. The same strict margins and simple metric zero persist. The lone U bump restores V by its nonzero derivative above, automatically restoring W and Q. This control loses the nonuniform transonic clock profile. Neither version fixes total proper dust mass.

## Prior art, relevance and judgments

[Malec and Ó Murchadha](https://arxiv.org/abs/gr-qc/9208008v1) already study trapped surfaces in closed cosmological initial data. [Helou, Musco and Miller, Eqs. 11–13](https://arxiv.org/pdf/1601.05109v6#page=8) give the expansion test. [Babichev, Dokuchaev and Eroshenko, §3.3](https://arxiv.org/pdf/astro-ph/0505618v1#page=8) give the stationary Chaplygin critical flow. The part worth retaining beyond [499](../../research/499-expanding-compensated-annulus.md) is the simultaneous compact charge correction with that limiting infall profile. It removes a kinematic objection and leaves P3 open.

- **Empirical viability remains open** against flat ΛCDM. No measured population, formation history or local gravity observable enters.
- **Predictive superiority is unsupported.** GR with the same initial geometry and normal stress reproduces both metric expansions exactly. Matching the sound crossing also requires the same local cone. No withheld outcome was predicted.
- **Explanatory superiority is unsupported.** Einstein gravity with the same dust, square-root scalar, normalization and chosen data supplies the local result. The compact theory additionally imposes the winding and charge conditions. It supplies neither the infall and compensation profiles nor the cosmic scales from this argument.

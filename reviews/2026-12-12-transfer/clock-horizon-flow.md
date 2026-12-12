# Independent review of 673 at 476e1868e0434ee2fdb6d7bf92645111316cb850

**LV2/P3 · Accept the local result as a conditional proved-math supporting corollary.** GPT-6.3 Astra, high effort, independent analytic review of [673](../../research/673-clock-horizon-flow.md) against the [protocol at 273deb9](../../predictions/clock-horizon-flow.md). A zero or pole in either slice density would have extended the concern about [static alignment](../../research/421-static-winding-in-a-well.md) to this transonic preparation. Neither occurs. The positive flux precludes a source-free stationary exterior with a single absorbing boundary. One minor wording correction below. No numerical jobs or formal proof.

## Constant multiplier and horizon tests

On the regular label branch the spatial equations allow K(φ). For a stationary stress with this ansatz, X and c_s are independent of Killing time and ∂ₜp = μK′c_s/b. Thus stationarity itself requires constant K over the sampled range. This says nothing about its constancy on a cosmological evolution. With constant K the determinant term has zero bulk field variation for compactly supported variations, and the clock equation reduces to ∇ₐ(∇ᵃφ/c_s)=0. Its integration constant μC has the units of the clock rate times area.

Write u=fψ′/μ. Then u=C c_s/r² and u²−1=f(c_s²−1)/x. Since f−x changes sign outside the metric horizon, finite strictly positive c_s² there forces C²=r_*⁴. The denominator f−xC²/r⁴ is strictly increasing. Canceling the common simple zero gives the reported positive expression and yields c_s²(r_*)=g/(1+3x) and c_s²(r_s)=g⁴. For C>0 the ingoing radial derivative is

    (∂ᵣφ)ᵥ = μ(u−1)/f = μ(c_s²−1)/[x(1+u)].

It tends to −μ(1+g+g²+g³)/2 at r_s. The opposite sign has u→−1 and fails future regularity. The regular branch extends through the future horizon locally, with no claim of a regular bifurcation surface.

The principal inverse metric is proportional to gᵃᵇ−A∇ᵃφ∇ᵇφ/c_s². Its covariant inverse has tr entry Aμψ′=c_s at r_* in static coordinates, so the raised outward radial normal there is +∂ₜ/c_s, future directed. Inside, the radial normal is timelike for this metric. An acoustic null vector k obeys g(k,k)=−A(k·dφ)²<0. These are local characteristics at fixed K. They do not establish causal isolation from a global constraint.

**Minor correction.** Narrow “None of these margins is uniform” to the positive lower bound on c_s² and the magnitude of the acoustic determinant in the displayed normalization. In fact c_s²≤g implies −AX≥1−g. Timelikeness stays uniformly strict as g decreases to zero at fixed A. Conversely the x→0 clock degeneration assumes fixed A and μ→0. Varying A to zero at fixed μ would change the theory.

## Winding, charge and energy

The coordinate change from (t,r) to (φ,r) gives N√h=r²sinθ/μ directly by the four-volume Jacobian, including the radial shift. The induced radial coefficient is (1−u²)/f=(1−c_s²)/x. For P=c_s/b, the constraint gives NP and the full clock charge gives NK(2XP_X−P)=−NK/(bc_s) per proper volume. Using only the reduced scalar shift current would miss the −KNP term. This reproduces both shell formulas, their reciprocal ratios to the homogeneous values and the factors g^(±3/2) at r_s. In local Euclidean label coordinates a radial map of radius R with R²R′=r²c_s/(bμ) and R>0 realizes the required volume form on a small annulus.

Neither a local Jacobian nor radial flux balance supplies a global degree-one map. Both integrals grow as the cube of the outer cutoff. A finite insertion needs compatible geometry, label and current matching, winding W on every full slice and the prescribed total charge Q on one slice under the hypotheses of [175](../../research/175-compact-scalar-lift.md). Constant K makes the winding check particularly important because charge conservation alone cannot recover it. Q is a shift charge, while W measures winding. Their stationary shell values need no separate topological protection.

With signature −+++, the outward component of the Killing energy current is −Tʳ_t. The inward rate is 4π(−K/b)xC, equal at the horizon to 4πr_s²Tᵥᵥ since c_s(r_s)=g². It also equals 4πr_s²(ρ∞+p∞)g^(−3/2). Translated horizon-penetrating cuts cancel in the stationary balance law, leaving a required influx at the outer surface. Independently, zero shear and expansion on a regular Einstein Killing horizon imply Rχχ=0 by Raychaudhuri, including for nonaffine χ. The scalar contributes (−K/b)A(χφ)²/c_s>0 and other NEC matter cannot cancel it. This rules out the specified stationary backreaction even with supply. It leaves finite-time accretion and a dynamical compact completion open.

## Prior art and judgments

The [Babichev, Dokuchaev and Eroshenko Chaplygin solution, §3.3, Eqs. 35–42](https://arxiv.org/pdf/astro-ph/0505618#page=9) gives α=(K/b)², α/ρ∞²=g, critical radius 2M/g and accretion coefficient 4g^(−3/2) in geometrized units. The closer scalar antecedent is [Akhoury et al., Appendix A, Eqs. 30–37 and following](https://arxiv.org/pdf/1103.2454#page=7), with their W=u, c∞²=g and c₁=4M²/g². [Barvinsky, Kolganov and Vikman, Eqs. 4.12–4.18](https://arxiv.org/pdf/2011.06521#page=6) give the charge and boundary terms. The [isolated horizon argument](https://arxiv.org/pdf/gr-qc/9907068) supplies the zero-flux antecedent. Worth recording for the two simultaneous compact-sector density checks and the limit on extrapolating static failure. The accretion solution and horizon obstruction are established prior work.

- **Empirical viability remains open.** Agreement with the GR test-fluid solution on a prescribed patch establishes no measured black-hole growth rate, local-gravity bound or cosmological adequacy against flat ΛCDM.
- **Predictive superiority is absent on the shared domain.** GR with the same square-root scalar, asymptotic rate, geometry and regular ingoing choice fixes the same sonic radius and flux. No held-out observation tests the extra slice conditions.
- **Explanatory superiority is unsupported here.** Both accounts use the metric, minimal coupling, one rolling scalar, normalization and supplied reservoir. Regularity selects C in both. The constrained description adds the label map, multiplier and global sector conditions. A matched evolution deriving the supply and enforcing both integrals from independently fixed compact data could change the assessment.

# 421. Can a stationary rolling clock fill a gravitational potential well?

**LV2/P3.** Before using a hydrostatic dark profile to interpret local gravity, ask whether that profile is compatible with the winding of the base action. A regular positive-density solution for every static lapse at every W>0 would remove this concern for the stationary preparation. A finite minimum winding depending on an invariant redshift distribution would delimit it. Use a prescribed static metric with compact, connected torus slices, positive smooth lapse n(x), zero shift and smooth fixed spatial metric γ. Compare GR supplied with the identical material, geometry and charges. Hydrostatic scalar dark energy around matter sources has been treated with an exterior equation of state and sound speed. Here the total spatial winding and the shift charge are fixed separately. [Novosyadlyj, Kulinich and Tsizh](https://arxiv.org/abs/1404.0276) · [Constrained covariant action](https://arxiv.org/abs/2011.06521v1)

## A condition in terms of measured redshift ratios

Let t be static Killing time and dV the proper spatial volume element. A clock aligned with the static observers, with stationary local rate and future orientation, has φ=μt+constant, μ>0. Its local rate is μ/n. Seek stationary material stresses and regular degree-one spatial labels of total winding W>0 at a fixed positive shift charge Q. With A,b>0 and minimally coupled matter time in light units, the base multiplier constraint fixes the pulled-back spatial-label density s=dU/dV and the local rest speed c:

    s(x) = √(n(x)²−Aμ²)/(bμ),       c(x)² = 1−Aμ²/n(x)².

Regularity requires 0<μ<n_min/√A everywhere including the minimum. Comparing ∫s dV with the independently fixed W yields the exact criterion

    W > W_crit = (√A/b) ∫ √[(n(x)/n_min)²−1] dV.

Indeed ∫s decreases strictly and continuously from infinity to W_crit across the open μ interval. The endpoint follows by bounded convergence. Equality would give s=0 and c=0 at a minimum. Below the threshold there is no regular clock of this aligned stationary form. Above it there is a unique μ for the chosen time coordinate. Rescaling Killing time changes μ and n by the same factor; the threshold uses proper volumes and ratios of the frequencies of identical static clocks. For constant n it gives W_crit=0, and inversion recovers the homogeneous clock law.

For sufficiency within the material equations, choose a smooth positive spatial label map with volume form s dV, using equal total volume and the [compact lift](175-compact-scalar-lift.md). The integrated clock momentum, evaluated before imposing the auxiliary equation, fixes the constant multiplier:

    Q = −λ ∫ [s+Aμ/(b√(n²−Aμ²))] dV.

The integral is positive and finite in the strict interior, so λ<0. A constant λ satisfies the spatial label equations. The clock current is stationary with vanishing spatial flux for time-independent labels and zero shift, and the clock equation holds. The dark pressure and proper energy density seen by a static observer are p=λc/b and ρ=−λ/(bc). They obey dp=−(ρ+p)d ln n, an independent hydrostatic sign check. The geometry is an input; this argument proves sufficiency for the test material on it. It does not construct an Einstein source for every prescribed lapse.

## Local response and a smooth counterexample

For two static observers x and y on a regular solution, ρ(x)/ρ(y)=c(y)/c(x). About a constant lapse n₀ write ln(n/n₀)=δh(x) to first order at fixed proper spatial geometry, W and Q. Differentiating the winding fixes δlnμ=⟨δh⟩_V. Consequently the difference in log densities is −(1−c₀²)[δh(x)−δh(y)]/c₀² at first order. The constant multiplier cancels in this ratio. The density rises in the deeper potential as required by the Euler equation. The coefficient grows at small sound speed; the expansion requires the lapse perturbation to be small compared with the local distance to the square-root boundary. The exact inequality remains applicable for finite contrast.

As a smooth test choose one proper Cartesian coordinate of period L on a flat torus, and n²=n_min²[1+e sin²(πx/L)] for e>0. Then bW_crit/(√A V)=2√e/π. At e=0.01 the most widely separated static clock rates have ratio √1.01, about 1.005. The threshold is 0.063662 in the dimensionless winding density bW/(√A V): a preparation at 0.05 fails the stationary test while one at 0.08 admits a unique regular clock. Q fixes the density normalization in each allowable state and cannot rescue a failure of this inequality. This synthetic extended lapse is a calculable domain test.

For a localized well, let n=n_out outside a set occupying fraction f of the proper volume, and n_min≤n≤n_out inside. Define r=n_min/n_out and d=√(r⁻²−1). Directly bounding the same integral gives

    (1−f)d ≤ bW_crit/(√A V) ≤ d.

Thus a small source need not have a small effect on *existence* of an aligned stationary branch. The minimum lapse sets the largest permissible μ throughout the connected box. Take f→0 with fixed depth r<1, fixed W/V and η=bW/(√A V). For η>d every box admits the branch; for η<d all sufficiently large boxes fail. Away from equality this is equivalently a test of the homogeneous exterior state: its squared sound speed is c_h²=η²/(1+η²), and the branch survives precisely on the side c_h²>1−r². Equality supplies no uniform regularity margin. For a shallow well, 1−r² is approximately twice the fractional redshift depth. This conclusion concerns the existence of a globally stationary solution. It compares entire preparations and entails no instantaneous propagation of a local disturbance.

**Judgments.** This conditional domain criterion and density response use physical clock ratios, a static geometry and an aligned state. They supply no empirical comparison to a star, time variation of Newton's constant, or PPN parameter. An evolving cosmological clock can carry flows outside this ansatz. GR with the same material and global data obtains the same threshold. Flat ΛCDM supplies a spatially uniform vacuum stress and has no analogous clock preparation. Comparative predictive and absolute performance on local observations remain open; explanatory superiority is unsupported. Supporting for P3, model-specific corollary, pending independent review.

The next test is a localized weak-field source on a fitted expanding background: propagate its allowed incoming dark data, impose the same matter and metric boundary conditions on GR, and compare the resulting dynamical force with light deflection. A static threshold alone neither establishes the stationary preparation in that problem nor predicts the metric potentials after backreaction.

**Independent review.** At equality with the limiting exterior criterion, the strictly smaller finite-box threshold still permits a regular solution for each nontrivial smooth well. Its sound-speed margin tends to zero as the volume fraction shrinks. [Derivation and qualifications](../reviews/2026-12-10-transfer/static-and-retarded-local-clock.md)

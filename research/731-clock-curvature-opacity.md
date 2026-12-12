# 731 · A regular radiation solution without an analytic collision history

**LV2/P1 and P2.** [Protocol db6be8e](../predictions/clock-curvature-opacity.md). Use the constant massless fraction and units of [729](729-clock-curvature-streaming.md). Now use **absolute** perturbations until taking differences. Add −aD and −cd to the relative equations with a,c≥0, and add K(x)F on ℓ≥2 with Re⟨F,KF⟩≤0 in the angular norm weighted by 2ℓ+1. All rates are per log expansion and measurable with locally integrable absolute or operator norms on (0,1]. The modifications of the two monopoles and dipoles are opposite in energy-weighted sum, leaving total energy and momentum unchanged. This linear closure allows sudden changes and arbitrarily large earlier damping. A physical collision integral can depend on momentum and energy exchange beyond this class, as in [Oldengott, Rampf and Wong](https://arxiv.org/abs/1409.1577).

## A bound near zero

Select the bounded solution in Φ,Z,D,d,V,I and the angular Hilbert norm of F/x², with Z→−1, d→0. No finite limit of K or power-series expansion is required. To construct it start at any ε>0 with 729's reset, set h=Φ−Z=−w, and let

    L²=|h|²+(9f/8)Σ_{ℓ≥2}(2ℓ+1)|Fℓ/x²|².

In the scaled angular variables the free tail has damping two and skew streaming. The coupling to h cancels as in 729 since w=−h. As h′=−3h+S−Z−Z′, the norm obeys

    (L²)′/2 ≤ −2L²−|h|²+|h| |Z+Z′|+1.265 L |D|.

For ε≤x≤.001 bootstrap |Z+1|≤.2x², L≤.355 and |D|,|d|,|V|,|I|≤x². Then |Φ+S|≤|Z|+√2.6 L<1.58, so |Z′|<.264x², improving the first bound. At L=.355 the right side is below −2(.355)²+(1+.464·10⁻⁶)²/4+1.265·.355·10⁻⁶<0. The relative rows close by |bF₂|/2≤.211 Lx², and the dark rows by |w|≤.355 and |Φ+S|/6<.264. In particular the dark I face has forcing below (6+.000001+.355)x² against damping nine. Extra damping on the relative rows only improves these estimates. These data and the constraints fix the individual radiation densities and velocities for fixed 0<f<1. Drop absent species at the endpoints.

## Limit and uniqueness

Between an earlier reset and a later one at u≤7·10⁻⁶, the difference in 729's X at the later slice is at most u²(.355+.2u²), by the triangle inequality for Φ=h+Z. The other initial bounds of 729 follow directly. The difference equations retain the same dissipative terms. In particular the absolute integrated bound for d survives by the integrating factor with c≥0. For convergence the logarithmic factor must be retained as u tends to zero.

Put P=u²[1+ln(1/u)] and bootstrap X≤.36u²+6Px². The bounds on |Z| and |D| are then below 2.27P and 4.02P since u² ln(1/u)≤P. This closes X by the identical coefficient 5.233<6. The V,I estimates use 6P. On every fixed [x₀,1] the sequence is Cauchy as u→0, including F/x² for each f>0, and d by its integrated bound. The integral equations pass to the limit by the locally integrable operator bounds. Continuation away from zero is linear with bounded streaming. The launch estimates pass to the limit too.

For uniqueness subtract two bounded solutions with the stated limits. On a prefix ending at x≤.001 let H denote the supremum of the difference L. Integration gives sup |Z|≤x²(sup |Z|+√2.6 H)/12. Likewise sup |d|≤x² sup |D|/6 and sup |D|≤sup |d|+.211 x² H. These estimates use boundedness to send the lower endpoint to zero in the damped D row and the given limits in Z,d. Consequently |Z|,|Z′|,|D| are each below x² H for H>0. Dropping the extra negative square in the energy inequality gives D⁺L≤−2L+3.265 x²H. Boundedness towards the past yields H≤1.633 x²H, forcing H=0. The homogeneous V,I block has negative logarithmic maximum norm at most −1 for x≤1, so boundedness forces its difference to vanish also. This proves uniqueness even if individual potentials oscillate towards the formal origin.

## Transfer with one common history

For the actual registered comparison keep 729's original U=(7·10⁻⁶)² and u² ln(1/u)≤11.88U. Comparing a finite reset with the limiting solution gives exactly 729's five upper bounds over 10000u≤x≤1. The proof uses the same collision operator in both trajectories. Its action on a difference is dissipative. For two histories there is an additional source with no such sign.

**Judgments.** Conditional proved-math supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-curvature-opacity.md). A constant radiation fraction, a shared dissipative linear law and the normalized past solution are supplied to both GR descriptions. This is a passive clock test without finite dark backreaction. The past selection is mathematical and does not license the early EFT. No measured agreement, superior prediction or origin of the damping law or clock normalization follows. The changed-history test is separate.

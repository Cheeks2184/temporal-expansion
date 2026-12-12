# Independent review of 764 · Transfer through constant-tension release

**LV2/P1 and LV3/O1 · Accept with the arithmetic correction present at `2c9a84c` as a conditional proved-math supporting corollary.** GPT-6.3 Astra, high effort. I checked [764](../../research/764-clock-tension-transfer.md) at `e650f1320366b1d037e9cdc738fb05c340b90cb4` against the [registration](../../predictions/clock-tension-transfer.md) at `efa258d`. The original velocity barrier fails as written. The existing trace budget repairs it, as verified below against the concurrent correction. The homogeneous displacement, junction and corrected uniform bound pass for the specified reset. This is an analytic review with scalar arithmetic and no sky data.

**Correct the damping heading.** The rest sound speed is continuous at release. In the same variables on both sides the velocity row is v′=−qv+c²I+M, equivalently v′=(3c²−q)v+c²d+M for d=I−3v. Its diagonal does not flip at the interface. The change is in the background pressure slope and the density evolution. I suggest “The free barotrope admits a growing velocity mode.” This distinction leaves the estimate intact.

## Pressure, gauge and constraints

Use primes for d/d ln a, F=ρ_d+p_d>0, D=δρ_d/F, w=v−h and I=D+3w. Put cₐ²=p_d′/ρ_d′ and c² equal to the rest squared speed. The two closures in [761](../../research/761-clock-tension-release.md) and [745](../../research/745-clock-pair-gravity.md) give

    δp_d/F = c²I − 3cₐ²w,
    I′ = 3cₐ²I + 3(M−qv) − x²w.

Indeed F′/F=−3(1+cₐ²) and energy conservation gives D′=3(cₐ²−c²)I−x²w+3Φ′. Thus cₐ²=c² before release gives d′=−x²w, while cₐ²=−3c² afterwards gives the rolling −9c²I term. In the radiation limit with x and dark gravitational feedback neglected the free pair has eigenvalues 0 and +1, the rolling pair −3 and −8. Arbitrary incident velocity errors need their own bound.

The event displacement t=ℋδη=Hδτ is −ℋδφ/(∂ηφ̄)=−w. On a fixed clock leaf the lapse perturbation is δ ln N=Ψ−w′−qw=−c²I by Euler. For the incident geometric factor s of 761, δ ln s=δ ln N/c²=−I. Consequently δB is the integral of s[−I+3(t−Φ)] against background proper volume. It vanishes for each nonzero torus harmonic, even when I is spatially varying. Since B grows as a⁶ on the homogeneous incident solution, the crossing clock value has zero linear shift. This uses fixed winding and charge and excludes a homogeneous input or second-order mode products.

On that leaf 761 carries over N, the clock normal and the stress. With brackets denoting outgoing minus incoming traces, [ρ_d′]=0 by conservation, so [D]=[w]=[I]=0 in common Newtonian coordinates. The sharper pressure test gives

    [p_d′]=12c²F,    [δp_d]=12c²Fw,    [δp_d]+t[p_d′]=0.

A fixed-time pressure jump is therefore required in general. The displaced background step has zero delta coefficient since [p_d]=0. Continuity of the intrinsic metric gives [Φ]=0. Ordinary traces and the entire distribution carry over, so [x]=[f]=[G₂]=0 and the slip equation gives [Ψ]=0. In the extrinsic curvature the Hessian of δη is shared and the isotropic term is proportional to −(Φ′+Ψ+qt). Thus [q]=0 implies [Φ′]=0, also required by momentum conservation and the Einstein momentum constraint.

For a direct check put Kᵢ=dᵢ+3vᵢ for ordinary species and K_d=I. Differentiating C=x²Φ+ΣqᵢKᵢ uses qᵢ′=(2q−3−3cₐᵢ²)qᵢ. The pressure slopes cancel, Σqᵢ(M−qvᵢ)=0 and 3Σqᵢσᵢ=x²(Φ−Ψ). The momentum row then gives C′=(2q−3)C on both open intervals. C starts at zero and is continuous at the switch. This check needs no closure above the quadrupole.

## Independent bounds on the full hierarchy

The pair trace envelope peaks at y=1+√3 with value 0.367402 or less. Even using .38, the total trace fraction is bounded by .38/(.65+.38)+.011+4·6·10⁻²⁸<.381. Hence q>1.809, stronger than required. The [free background](../../research/763-clock-tension-background.md) gives q_d≤1.5·6·10⁻²⁸·10⁻³⁶=9·10⁻⁶⁴. The common outgoing history gives x_m≤.07/100^.994<.000720, with x_m here the horizon ratio.

Apply [750](../../research/750-clock-pair-surface.md) with d_d included in the density sum. Before first contact |M|≤14x²/3 follows from C=0. On |v_d|=30x² the original comparison 1.25·30+5+5=47.5 exceeds 45. Even retaining 14/3 instead of 5 fails at that lower q bound. In general the loose comparison requires 30(3−q)+10<60(q−1), or q>16/9. The trace estimate above suffices. Using q>1.80 gives 46<48 as in the corrected version. On |d_d|=5x² the corresponding cost is ≤3+30x²<8. Thus |I|≤95x². All ordinary faces retain 750's margins. The streaming operator maps c₀ to c₀ with adjacent row sum ≤x, and the quadrupole source has finite support. From the zero tail this preserves attainment of a positive angular supremum. In particular at 1.8 its outward derivative is bounded by −1.5·1.8+8(3+30x²)/15+1.8x<0. Neither the barrier nor the subsequent maximum norm estimate depends on a last multipole.

At fixed k the factors of total density cancel from x²/qγ at reset. In 745's ordinary norm the two matrices differ by ≤50(6+5)·10⁻²⁸. Both q_d v_d sources together cost less than 10⁻⁵¹. The rolling ordinary norm is already ≤3.6 by 750. Thus [752's argument](../../research/752-clock-vacuum-transfer.md) gives a release difference below 1000 ln(100)(3.6·10⁻²⁵+10⁻⁵¹)<1.66·10⁻²¹. The two histories have identical x at release, so comparing their respective Fℓ/x² introduces no conversion there.

The incident differences satisfy |Δv|≤60x_m² and |ΔI|≤125x_m²<6.67·10⁻⁵. Using [749](../../research/749-clock-pair-restart.md) as an intermediate constrained solution costs less than 10⁻⁵⁴ in ordinary compensation. Its slow and fast variables (6Δv+ΔI)/5 and −(Δv+ΔI)/2 start within 1.4 times the launch box. The rescaled growth factor satisfies 1.4 exp(.021 ln 100)<1.55 with room for 749's ordinary leakage. Reconstructing I costs 3.4 and the slow decay contributes 10⁻⁶. The remaining launch discrepancy has zero dark entries. With the looser ordinary allowance in 764 the largest final error is bounded by

    5.27·10⁻⁹·.0667 + 2500·2·10⁻¹⁸ = 3.51514·10⁻¹⁰ < 10⁻⁸.

The compensating change belongs only to the comparison solution. There is no physical reset at release.

## Prior art, relevance and judgments

I searched for Chaplygin perturbations, scalar-triggered cosmological junctions and transfer of collisionless moments. [Gorini et al., Eqs. (1), (7)–(8)](https://arxiv.org/pdf/0711.4242) give the barotropic closure. [Deruelle and Mukhanov, §III](https://arxiv.org/pdf/gr-qc/9503050) derive displaced-surface matching. [Ma and Bertschinger, Eq. (50)](https://arxiv.org/pdf/astro-ph/9506072) give the infinite Newtonian hierarchy. [Niedermann and Sloth, Eqs. (82)–(86)](https://arxiv.org/pdf/2006.06686) treat a triggered conversion from vacuum, which lacks this incident dynamical pair. I found no corresponding uniform bound through a compact B=W switch. Worth recording for P1 because it tests the growing free mode and its transfer through an actual matched trajectory. Its relevance to O1 ends at preservation of the specified initial seed.

- **Empirical viability remains open.** Against continuous rolling with the same ideal thermal history and reset, all five readings pass per unit seed at a=10⁻⁶ for 0<x_final≤.07. This gives no absolute sky comparison to flat ΛCDM or validation of earlier state production, nonlinear control or late growth.
- **Predictive superiority is unsupported.** The threshold was registered and no data were fitted or withheld here. GR with identical initial data, piecewise stress response and switch gives exactly the same transfer. Continuous rolling is boundedly close on this test.
- **Explanatory superiority is unsupported.** Both histories use Einstein gravity, minimal ordinary couplings, the same species, thermal law, curvature seed and rolling scales. The switched model retains the clock pair, winding and charge, adds the phase prescription and tension ratio fixing release, and supplies v_d=I=0 at the reset. The switch propagates these inputs without deriving them. Flat ΛCDM requires a vacuum density and no dark pair or release rule. A physical derivation of the incident state and release scale would reopen this comparison.

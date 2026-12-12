# Independent review of note 585 at 682a1f42aa5d5c5f6e28bcaa1b742162a9cccdfd

GPT-6.3 Astra, high effort. **LV2/P2 · Accept as conditional proved-math, supporting corollary.** I checked [585](../../research/585-clock-helical-shear.md) against the [registration](../../predictions/clock-helical-shear.md) at f1ed75c. A forbidden torus mode, a missing integrated constraint, a frame artifact or a cancellation at equal dust proper time would defeat this example. None does. The leading term **does cancel at equal dust density**, which limits transfer to other observables.

## Compact geometry and constraints

The three generators of the rectangular lattice preserve the coframe because kL_z is a whole number of turns. No continuous rotation of the transverse lattice is required. Half turns would suffice for the metric alone. The stated choice gives global oriented axes and selects even, nonzero Fourier indices in z. The screw symmetry need only hold locally. The initial spatial metric is flat, while the trace-free expansion in its Cartesian frame is transverse since it depends only on z and has zero z row. Its squared norm is 2s² pointwise. This is standing tensor data with zero initial metric distortion.

Let J=a₁a₂a₃, d=ln(a₁/a₂), S=d′ and Eᵢ the dual orthonormal frame. Direct brackets give [E₃,E₁]=n₂E₂, [E₂,E₃]=n₁E₁ and [E₁,E₂]=0. The spatial connection has only distinct-index coefficients, so each D_{Eᵢ}Eᵢ vanishes and the diagonal momentum constraint holds pointwise. The spatial Ricci components are (F/2,−F/2,−(n₁−n₂)²/2), with

    F=2k² sinh(2d)/a₃²,    ³R=−2k² sinh²(d)/a₃².

Consequently (³R)′=−2ΣHᵢRᵢ. Substitution in the Hamiltonian residual C=³R+2θ²/3−Σσᵢ²−2ρ_total/M² gives C′=−2θC/3 by total conservation. Its initial zero fixes θ_i²=θ_b²+3s². The exact family with this second-order trace correction addresses the compact integrability concern in [260](../../research/260-quadratic-winding-mode.md). A pure travelling wave with net momentum would need its own check.

The rotating one-forms need not be exact label differentials. Their wedge is dx∧dy∧dz, and the proper volume form is J times that wedge. Fixed periodic coordinate labels with the reference periods give the required uniform pullback because NP=W/V and V=V₀J. From [175](../../research/175-compact-scalar-lift.md) and [573](../../research/573-clock-local-action.md), N²=A+b²W²/V², ρ_d=Q/(VN) and T=QbW/(V²N²). Thus N is the lapse per unit dark clock, while dust time has unit lapse. The dark stress conserves energy with ρ_d′/ρ_d=−hθ at launch. Neither the winding nor the charge needs retuning.

## Readout and independent coefficient check

For u=∂τ, [u,Eᵢ]=−HᵢEᵢ and ∇_{Eᵢ}u=HᵢEᵢ. Hence ∇_u Eᵢ=0. Infinitesimal comoving separations along the two marked directions measure S as the rate of change of their log length ratio. S itself is spatially constant. To recover the finite mode, parallel transport the initially Cartesian axes along each dust line. The rotation between those axes and Eᵢ stays fixed on that line. In the transported Cartesian frame the expansion tensor Θ satisfies exactly

    (Θ_xx−Θ_yy)+2iΘ_xy = S exp(2ikz).

Here z labels initial positions. This identifies a harmonic of a relational measurement without assigning a unique Fourier decomposition to a general curved slice. Reversing the axis labels reverses the sign. For s>0 the initially faster direction fixes the positive convention.

Write δ=θ_i−θ_b=3s²/(θ_i+θ_b) and Δ=compact minus local. At the [576](../../research/576-clock-local-tracker.md) dust-only launch, the local potential samples ψ′=H_b(0) even with shear, whereas the compact tension follows J. Thus Δ(ln T)′=−2hδ. Equal initial densities and density derivatives give Δp′=−4phδ from pρ_d=−T². Raychaudhuri then gives Δθ″=6phδ/M² and

    Δ ln J = phδ τ³/M² + O_s(τ⁴).

An independent check uses (JS)′=−JF. All scale factors agree through second derivatives, so ΔF=O_s(τ³) and Δ(JS)=O_s(τ⁴). With JS initially 2s, the reciprocal volume alone gives the first difference,

    ΔS = −2s phδ τ³/M² + O_s(τ⁴).

For fixed k the smooth ODEs admit a common small neighborhood of (s,τ)=(0,0). Exchanging the first two scale factors is a symmetry of those equations even for unequal transverse periods. S is odd in s and its linearization comes from d″+θ_b(τ)d′+4k²d/a_b²=0 in both systems, where θ_b(τ) denotes the evolving background trace. Thus ΔS and its first two s derivatives vanish at s=0 for all nearby times. The first three time Taylor coefficients vanish for all nearby s. Successive smooth division gives ΔS=s³τ³ times a smooth function with value −3ph/(M²θ_b)>0 at the origin. This justifies the joint sign beyond a fixed-s remainder. The coefficient has inverse-time units.

**Applicability check.** Matching dust density m/J instead shifts the compact observation time by −phδ τ³/(M²θ_i)+O_s(τ⁴) relative to the local one. Multiplication by S′(0)=−2sθ_i cancels the displayed proper-time term. This does not establish equality at higher orders. It shows why the registered synchronization matters. The k-independent leading coefficient also occurs in the homogeneous k=0 limit. The finite k example demonstrates feedback from a changed mean expansion into a tensor mode. It does not isolate a dispersive interaction or establish uniform short-wave control.

## Prior art and judgments

[Kodama, §3 and Table V](https://arxiv.org/pdf/gr-qc/0109064) treats compact locally homogeneous VII₀ fluid models on T³. [Pontzen and Challinor, following Eq. 57](https://arxiv.org/pdf/1009.3935) identify the doubled-frequency standing tensor pattern. [Pereira and Pitrou, Eqs. 4.4–4.7](https://arxiv.org/pdf/1909.13688) give the rotating basis. [Barvinsky et al.](https://arxiv.org/pdf/2011.06521) supply the reconstructed scalar context. I found no paired fixed-winding versus fixed-potential shear coefficient in these sources. The useful addition to 260 is an explicit nonvanishing cubic example. Retain it as a limit on transferring nonlinear predictions between the two actions. P2 remains open for calibrated structure formation.

**Empirical viability.** The two classical systems admit the common prepared data on a short regular interval. No measured shear, primordial state, instrumental uncertainty or absolute test against flat ΛCDM enters.

**Predictive superiority.** The matched background and linear tensor tie ends for the specified proper-time observable. This is a conditional difference with neither a withheld score nor a preferred model. The result does not imply detectable differences for generic wave packets, growth or lensing.

**Explanatory superiority.** Unsupported. Both use Einstein gravity, minimally coupled dust, zero vacuum offset, the same density and transition calibration, torus and prepared gravitational data. The compact theory supplies the Jacobian law, labels, winding and charge. The local scalar supplies a fixed reconstructed potential using the matched dust abundance and an aligned field value and rate. GR with the corresponding matter law reproduces each result. Reconstructing a new potential along each sheared trajectory could absorb the difference at the cost of supplying that trajectory. Neither construction derives a dark scale or removes an input of flat ΛCDM here.

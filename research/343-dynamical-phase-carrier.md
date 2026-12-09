# Can a dynamical condensate carry the calibrated phases through expansion?

**LV1/D47 and LV2.** The [test fixed at 4822831](../ROADMAP.md) makes the phase carriers of the [finite-gap probe](339-finite-landau-gap.md) dynamical. Three neutral relativistic complex scalars Ψᴵ provide one primitive phase each wherever their amplitudes are nonzero. Their global U(1)³ symmetries protect phase shifts. Permutation symmetry gives them equal parameters. In signature (−+++) the common scalar Lagrangian is

    L_phase = −Σᴵ [gᵘᵛ ∂ᵤΨᴵ* ∂ᵥΨᴵ + λ(|Ψᴵ|²−v²)²/2],    λ,v>0.

Use natural units. The field and v have mass dimension one, λ is dimensionless and the vacuum radial pole has m_R²=2λv² in this normalization. Couple ordinary dust minimally to the Einstein metric, independently of these scalars. Around the normal probe configuration h=0, use Xᴵ=arg Ψᴵ/(2π) as the unit-period twists of the bundle and spatial kinetic operator of note 339, with the same μ and finite gap Δ. This specifies the static quadratic probe coupling where each Ψᴵ≠0. Its phase variation starts at quadratic order in h, so the normal-state Hessian is block diagonal. The microscopic continuation through a zero of a carrier and the nonlinear condensed probe action are additional physics. No dynamical identification with an independent Maxwell field is assumed.

## Does a wound texture remain stable at the proposed transition?

On a flat cubic torus of physical side L consider Ψᴵ=f exp(iqxᴵ), q=2πn/L, for an integer n≥1 and zero phase velocities. At a stationary nonzero amplitude f²=v²−q²/λ. The material period is L/n and there are n³ cells. The energy of an individual carrier is q²f²+λ(f²−v²)²/2. Its static Hessian includes the mixing of amplitude and phase. Set δΨ=exp(iqxᴵ)(s+it) for real periodic s,t. After one integration by parts the quadratic energy is

    ∫ [ |∇s|²+|∇t|²+2λf²s²+2q(s∂ᴵt−t∂ᴵs) ] d³x.

For a Fourier momentum k=2πj/L the two squared frequencies in canonical relativistic time are k²+λf² ± √[(λf²)²+4q²kᴵ²]. At zero momentum the phase mode implements the global symmetry. For k≠0 the determinant is k²(k²+2λf²)−4q²kᴵ². The direction parallel to the winding realizes |kᴵ|=|k| at the smallest nonzero |k|=q/n. Thus the exact finite-box condition for positive quadratic energy apart from the phase modes is

    q² < 2λv²/(6−1/n²) = m_R²/(6−1/n²).

At equality an additional mode is marginal. The formula covers arbitrary three-dimensional periodic perturbations of each of the three carriers at this background. A large box containing many identical cells admits a longer mode than a one-cell calculation. The same finite-circumference instability is known in Ginzburg–Landau rings; a measured superconducting ring has a gauge field, a different time evolution and a physical temperature. [Lu-Dac and Kabanov](https://doi.org/10.1103/PhysRevB.79.184521) · [Petković et al.](https://doi.org/10.1038/ncomms13551)

The internal twists wind n times on each transverse cycle. In the oscillator calculation of note 339 the twist slope is multiplied by n, so the local synthetic field is b=2πn²/L²=q²/(2π). The compact bundle cocycles remain integral, and the same lowering argument computes the lowest energy independent of its degeneracy. The probe changes sign at q²=πμ²(1+μ²/Δ). A linearly stable phase carrier can therefore support that measured onset only if

    m_R² > (6−1/n²) πμ²(1+μ²/Δ).

This tests the proposed material directly with two independently measurable spectra. Varying λv² at fixed probe parameters, geometry and winding can put the carrier on either side of the instability. Integer winding and the filled-level gap do not guarantee a stable calibration. The test concerns the normal carrier sector. At equality of the probe eigenvalue the complete system already has a marginal probe mode. The nonlinear evolution, nucleation of phase slips and stability of the emerging condensate require other information.

## Phase stress and a necessary early-time test

In a flat expanding background with a dimensionless scale factor a and a fixed comoving period, let q=q₀/a. The texture with a common real amplitude f(t) and fixed winding is a consistent reduction of the normal phase equations. It has zero net momentum density and isotropic spatial stress. Direct metric variation and the amplitude equation give

    ρ = 3[ḟ² + q² f² + U(f)],      p = 3ḟ² − q² f² − 3U(f),
    U(f) = λ(f²−v²)²/2,           f̈+3Hḟ+[q²+λ(f²−v²)]f=0.

These equations conserve the phase stress and hold when the dust abundance is changed independently. The instantaneous static branch has ρ=3(v²q²−q⁴/(2λ)) and p=−v²q²−q⁴/(2λ) at rest. Following that minimum at every time would require radial motion. At large a, minimizing the exact normal-state energy over f and ḟ already gives an a⁻² leading lower bound, which exceeds the restricted a⁻³ density eventually for fixed nonzero q₀,v. This late test applies if the normal phase sector and its energy persist. The probe becomes unstable as a grows.

A second obstruction tests the *early*, nominally normal phase without an adiabatic assumption. Suppose it contributes to the restricted dark stress down to arbitrarily small positive a. Other allowed dark contributions have nonnegative enthalpy independently and do not force the amplitudes. The target satisfies ρ_R+p_R=O(a⁶), from [the restricted solution](131-induced-volume.md). Since the phase enthalpy is 6ḟ²+2q²f², any such solution must have ḟ=O(a³), f=O(a⁴). A constant vacuum subtraction cannot alter this inequality.

Suppose H≥H₁ a⁻ˢ near zero, H₁>0 and s>1. Ordinary positive dust or radiation in a flat GR universe matching the finite early dark density gives such a bound. It holds for independently varied positive dust abundances. Multiply the amplitude equation by a³. With G(a)=sup₀<z≤a |f(z)|, the bracket in that equation is bounded in magnitude by C/a². Changing the integration variable to a gives

    |d(a³ḟ)/da| ≤ C₁ aˢ G(a),      |df/da| ≤ C₂ a²ˢ⁻³ G(a).

The second inequality integrates the first from zero using a³ḟ→0 and divides by a⁴H. Since f→0 and s>1, another integration gives G(a)≤C₃ a²ˢ⁻²G(a). For sufficiently small a this forces f=0. Uniqueness of the regular amplitude equation at each positive a extends the zero on the normal branch. No nonzero smooth homogeneous winding carrier of this action realizes the required asymptote under these assumptions. The zero field has no phase and supplies no reference cell. This argument concerns an extrapolation of the classical equations. A finite initial cutoff, phase creation after a transition, a direct amplitude source, or negative enthalpy in another sector changes the test. A family that starts at finite a needs an explicit preparation and matching history.

**Assessment.** The independent radial pole fixes the range in which a prepared face calibration can be stable. Empirical viability of a cosmological model using these fields from the early dust or radiation regime fails the stipulated stress limit. A finite-epoch material realization remains open. No cosmological measurement or predictive superiority over ΛCDM follows. The common inputs include the Einstein metric and coupling, ordinary matter densities, three canonical complex fields, λ and v, topology, winding integers, homogeneous amplitudes and velocities, and the full microscopic probe with its filling, gap and bare coefficient. The zero of potential energy is also supplied. Ordinary Einstein gravity with identical material derives the same threshold and obstruction. Explanatory superiority for the cosmological scale is unsupported.

The [independent referee](../reviews/2026-12-09-transfer/finite-vacuum-and-carrier.md) verified the derivation and its physical domain.

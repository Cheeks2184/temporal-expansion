# Independent review of 625–626 · Pressure inversion and coupled clock onset

**LV2/P2 · Accept both as conditional proved-math supporting corollaries, with computed inputs for 626.** GPT-6.3 Astra, high effort, reviewing `7da19de7180987dc89eade548e36615110ef879f` against [registration bf16931](../../predictions/clock-thermal-fluid.md). I tried to break the pressure inversion, the normalized conservation laws and the uniform margins after charging both species, the metric derivatives and the random curvature. The registered criteria survive.

**Narrow the last paragraph of [626](../../research/626-clock-thermal-development.md).** Say that finite electron mass and self-gravity are compatible with onset on this interval. The coupled evolution runs from Tγ≈2.796 to 1.123 MeV, entirely above mₑ=.511 MeV. [625](../../research/625-clock-thermal-pressure.md) controls the ideal pressure even through pair disappearance. The coupled lifespan estimate does not follow the bath that far. This qualification leaves the registered result intact.

## Rest pressure

Keep physical momentum fixed while varying inverse temperature. With y=E/T at the reference temperature, extracting the degree n coefficient of the pair occupation and taking absolute values gives the density bound in units of T⁴

    2 Σ_{l≥1} lⁿ ∫₀^∞ yⁿ⁺³ exp(−ly) dy / (π² n!)
      = 12 ζ(4) binom(n+3,3)/π².

The integrable absolute sum for |θ|<1 justifies the operation. The pressure factor is between zero and 1/3. Add the photons, divide by the full reference density and subtract the constants. This gives both coefficient bounds. For the actual first derivatives the occupation weight is y exp(y)/(1+exp(y))², positive after taking the minus sign out. Hence −f′(0)≥4/3 and 0<j′(0)/f′(0)≤1/3. This uses chemical equilibrium with no independent composition perturbation.

On the complex .01 disk the nonlinear f tail and its derivative cost .00306107 and .618429 rounded up. Dividing by |f′(0)| gives an image radius below .008297 and contraction factor below .464 for |u|≤.008. The uniform fixed point is holomorphic in the interior. The pressure majorant there is below .042. With r=.000011/.008 and A=.042/.008² the quadratic and differentiated constants are

    A/(1−r) < 657.154,      A(2−r)/(1−r)² < 1315.213.

The triangle inequality for the frequency gives the same factor n on the first moment of an n-fold product. Even 1/3+1320×.000011<.348. The rest pressure estimates hold in the stated algebra.

## Bath and initial slice

I replayed [622](../../experiments/clock_thermal_rate.py) and the [scalar event](../../experiments/clock_offset_boost.py) offline with one numerical thread, NumPy 2.5.5 and SciPy 1.18.1. No survey products were used. The 96 to 192 node rate calculation changed by at most 7.94×10⁻¹² fractionally. Independently integrating in (E−mₑ)/T on [0,∞) and solving the entropy equation gave x_D=.559169397813, ρνa⁴/R=.403648751574 and the following reference values before adding dust and the plateau.

| x | Tγ in MeV | h | wγe | c²γe |
| --- | ---: | ---: | ---: | ---: |
| .6 | 2.796129 | .908863 | .332335 | .332823 |
| 1.25 | 1.345546 | .909988 | .329274 | .331160 |
| 1.5 | 1.122890 | .910604 | .327666 | .330237 |

There is also a direct check of the envelopes without trusting quadrature near the .9 floor. Write P=π²/15, N=7π²/40, z=mₑ/T_D, U_D=a_D T_D and A=10¹²(8πG_N/3)/Hᵣ² for temperatures in MeV and Hᵣ in eV. Relative to massless pairs, the density and pressure deficits at the split in T_D⁴ units are bounded by z²/6 and z²/12. Indeed the two weights relative to the massless integrands are (1−z²/y²)₊ to powers 1/2 and 3/2. Lower bounds are 1−z²/y² and 1−3z²/(2y²), and ∫₀^∞ y/(exp(y)+1) dy=π²/12. Consequently

    11π²/45 − z²/4 ≤ s_D/T_D³ ≤ 11π²/45,
    U_D³ = (4P/3) T₀³ / (s_D/T_D³).

This gives .55879<x_D<.55936 and .40257<AN U_D⁴<.40420. Conservation and nonnegative pair trace put the thermal h² between A(N+11π²/60−z²/6)U_D⁴ at the lower end and A(P T₀⁴+N U_D⁴) at the cold limit. Thus .90729<h_thermal<.99753. Dust adds ≤7.5×10⁻⁷ to h² and the plateau adds <3×10⁻³⁵. The reference η=3(ρ_total+p_total)/(2ρ_total) lies in [1.49,2]. Also aTγ≥U_D after the split, so even the analytic lower bound on Tγ at x=1.5 exceeds 1.117 MeV.

The mixed initial expansion is homogeneous and all momenta vanish. Since R_spatial=Hᵣ² R_D/(a²b²), the Hamiltonian density correction in R/a⁴ units is **+x₀²R_D/6** in addition to the scalar residual relative to the plateau. Dividing by the massless share alone costs at most (.36×7.5×10⁻¹³+10⁻⁸⁰)/.40257<6.71×10⁻¹³. This gives the required initial E. It fixes a particular relative density perturbation.

I independently counted 132940 signed modes by weighting nonnegative triples by two per nonzero coordinate. Using the rounded h₀, tilt and amplitude in the [609 review](clock-boost-curvature.md), I get curvature cost .000220735484 and norm .025236647 rounded up from the signed power sum. The scalar event costs <.000283656506 with initial norms <.025351 and 147.173. The union bound gives success above .9994956. No independent probability is assigned to the deterministic compensation. These are numerical checks of the input constants.

## Conservation, inversion and the analytic estimate

With zero shift and spatially constant lapse, physical normal energy has volume damping −(3+β) and work −tr[(I+B)P] in reference Hubble units. The physical covariant momentum has the same volume damping and the spatial stress divergence. In the mixed-index divergence of the spacetime stress, the two extrinsic-curvature terms cancel for the covariant momentum. Dividing by ρᵢ and Laρᵢ respectively adds 3(1+w) and 3(1+w)−1. Both spatial derivatives acquire x/h. This gives exactly the two rows in 626, including the −1 in the momentum coefficient. The radiation limit recovers [607](../../research/607-clock-boost-evolution.md). No derivative of w occurs. The reference subtraction uses the actual homogeneous pressure in the expansion equation.

Write a=e−1, q=J·m_s⁻¹J, R_p=p−w−c²a and Q=J^sharp⊗J/(e+p). Eliminating velocity gives u=a−q/(e+p). At l≤10⁻⁵ the denominator perturbation about 1+w costs ≤1.385l. The inverse costs <1.001 and the contraction costs ≤1.055×1.001²×.35l²<.4l². Thus ‖u‖≤l+1.06l², ‖R_p‖≤[660(1+1.06l)²+1.06/3]l²<670l² for l>0 and ‖Q‖≤1.06l². The zero case is exact. Physical speed is ≤√1.055×1.001l. The stress deviation costs ≤√3(l/3+670l²)+1.06l²<.60l for l>0.

For the gradient let K=κE₁ and C₀=E+10⁻⁶. Differentiating the inverse metric costs ≤1.055²(1.054E+10⁻⁶)<2C₀. Hence

    (1−1.055×1.003×.35l²) ‖Du‖
      ≤ (1+2.11×1.001l+1.055×1.003l²)K + 2.002l² C₀.

This fits 1.01K+3l²C₀. The dyad derivative uses the same bound as Dq before division. Adding √3×.35‖Du‖ for the isotropic derivative gives <2K+10l² away from zero. For the divergences charge √3 per trace on this derivative and on 1.055K+2lC₀ for raised J. The remaining terms cost at most √3(2E+10⁻⁶)(1.055+.60×2)l since ∇I=0. This fits the stated allowance per species.

The mixed source ΔP+(a−tr ΔP)I/2 is exactly

    [(1−c²)a−R_p]I/2 + Q−(tr Q)I/2.

Its norm is ≤[√3(1+670l)/2+2.5×1.06l]l≤.872l. Lowering with the barred metric and multiplying by 3Ωᵢ fits 2.71E in total. The redshift terms together cost ≤l+(3×670+√3×1.06)l² per species. The two leading expansion terms cost ≤(8/3)1.735E and the remaining products with β,B are quadratic. Lowering the expansion equation adds 2B_l m̄⁻¹B_l. Its algebraic linear cost is at most (1.51+1.735×1.733)E. The dust contribution includes the factor 100 from the weighted density and remains below .001E.

Using [609](../../research/609-clock-boost-curvature.md), the linear allowances sum to 4.6+2.71+.001+4.7+1.1+.22=13.331. The redshift quadratic is already included in 1.1. The remaining 2000E²+.001E fits easily. The first moment coefficient before radius loss is at most (30×1.5²/.9²+60×1.5/.9+2)κ<186κ. Both 200κ and 25κ are below .01. The static curvature source costs 10⁻¹¹x²/.9², leaving room for the scalar residual. With s=ln(x/.6) this yields

    E ≤ exp(16s)[10⁻¹² + .36×2×10⁻¹¹(1−exp(−14s))/14] < 3.526×10⁻⁶.

The fractional drift after removing the prescribed scale and initial conformal factor is ≤10E<.0000353, below .001. The fixed seed itself need not be that small. The scalar derivative coefficient costs (2/.6+4×1.5³)/.9<19 in units of κ. The additive cost .004+.01×1.5³/.9=.0415 fits .05. Integration gives M<158.469 and |ΔZ| in norm below 2.327×10⁻⁷ at the inherited d=2×10⁻⁸. The [605](../../research/605-clock-offset-boost.md) field inverse closes and the radicand stays positive. The spatial pressure series is uniform in reference time. Projecting whole right sides as in [608](../../research/608-clock-boost-development.md) preserves the auxiliary gradient relations, and the smaller-radius limit recovers separate conservation and Bianchi propagation. This establishes analytic existence on the stated interval. It makes no general Sobolev stability claim.

At zero radius κ×160/(.0408 exp(1))<.009. Using metric compatibility for G/F gives a traced divergence below .019 including the connection and negligible F corrections. With the draft's looser bounds the metric length of G is <1.028×1.814=1.864792. Taking the positive term at 1.25, the divergence loss at 1.5 and the βU loss at 1.25 gives U/x²>2.15194 throughout. Multiplication by F preserves the gap. The joint event therefore clears .99 on all of [1.25,1.5].

## Prior art, relevance and judgments

[Grohs and Fuller](https://arxiv.org/abs/1706.03391v2) separate finite electron mass, plasma corrections and neutrino transport. [Gourgoulhon, §§5.2–5.3](https://arxiv.org/abs/gr-qc/0703035v1) gives the underlying conservation and perfect-fluid identities. [Ma and Bertschinger](https://arxiv.org/abs/astro-ph/9506072v1) exhibit the collisionless neutrino hierarchy already at linear order. [Fournodavlos](https://arxiv.org/abs/2104.03771v2) proves that a regular massless scalar with positive Λ can lose timelikeness in the future. I found no equivalent quantitative onset result for this potential and two-fluid preparation in these works. Keep 625 as a technical lemma and 626 as the supporting application. The useful change from 621 is control of a spatially varying, nonconformal pressure together with gravity. No priority claim follows.

**Empirical viability.** The local theory passes this finite internal consistency test. Actual thermal preparation, neutrino transport, abundance predictions and observational parity with flat ΛCDM remain open. The launch at .6 is fresh data and cannot be concatenated with [623](../../research/623-clock-thermal-onset.md) or homogeneous tracking to claim one physical history.

**Predictive superiority.** GR with the identical scalar and data ties exactly. The probability describes the supplied synthetic law. No withheld observation or advantage over flat ΛCDM is established.

**Explanatory superiority.** Unsupported here. Both comparisons can use the same Einstein equations, dust, thermal calibration, equilibrium assumptions and ideal split. Ordinary GR supplied with the square-root mode, reconstructed potential and scales, compact spatial box, displacement, resting epoch, noise, curvature and compensation reproduces the onset. Flat ΛCDM supplies a vacuum density and needs no rolling state. The force explains motion conditional on those inputs. Neither their origin nor a continuation of the compact clock through a spacelike phase follows. Reopen the physical transfer question with a specified incoming distribution and a coupled evolution retaining free streaming and matching across the split.

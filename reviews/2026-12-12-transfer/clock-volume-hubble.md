# Independent review of 688 · Clock-volume expansion at equal volume

GPT-6.3 Astra, high effort, 2026-12-12. I reviewed [688](../../research/688-clock-volume-hubble.md) at `a5d0fa25a22d102a53aeec320a3f41afbb933545` against [registration 965a3bd](../../predictions/clock-volume-hubble.md).

**LV2/P2 · growing volume sign. Accept as a conditional proved-math and computed supporting corollary.** A free curvature contribution at quadratic order could change the sign while passing the acceleration test. I find no such freedom for the specified scalar tangent on the full flat background torus. The independent integration passes all nine comparisons. Keep the result for its check of the volume observable and its distinction between expansion and acceleration. P2 remains open.

## A curvature check retaining the longitudinal metric

Write r=q² and use t for the expansion perturbation in H units. At a flat metric the first variation of ∫R₃ dV in direction h is the integral of ∇ⁱ∇ʲhᵢⱼ−Δ tr h. It vanishes by periodicity even if h is the unknown second-order metric coefficient. The integral itself and its linear term vanish, so dividing by V adds no quadratic term. The equal-volume retiming in [566](../../research/566-clock-growing-lift.md) also leaves the linear tangent unchanged.

For a single scalar wave take x along its wavevector on the cover. A representative retaining both longitudinal and transverse diagonal variations has metric

    A(x)² dx² + U(x)² (dy² + dz²),      ds=A dx.

Here A and U are spatial scale factors. Its scalar curvature is −4U_ss/U−2(U_s/U)². Multiplication by U² ds and periodic integration gives exactly 2∫U_s² ds per unit transverse coordinate area. Equivalently the integrand in x after integration by parts is 2U_x²/A. The argument works by periodic phase averaging on an oblique lattice as well. With U=a(1+εζ cos kx), the longitudinal change in A enters only at cubic order. From the linear curvature 4H²rζ and the linear constraint C=b(M+3z)+fD−t, one has ζ=C/r. Thus ⟨R₃⟩/H² contributes 2C²/r after removing ε² and the cosine mean square. An arbitrary second-order tensor is harmless here. A first-order tensor, a boundary term or changing the time slicing would require another calculation.

## Hamiltonian and acceleration

Let α=N/⟨N⟩, ℓ=α₁=−gD and L=rz−P. The exact relation 3H_V=⟨θ⟩+Cov(α,θ) uses proper averages. Squaring, replacing ⟨θ⟩² by ⟨θ²⟩−Var θ and using the Hamiltonian constraint gives the shear and variance combination (L²−t²)/9 and the cross term 2ℓt/3. The square of the covariance starts at fourth order. There is no independent mean lapse variation because ⟨α⟩=1 on each leaf.

At fixed dust mass the normal energy in excess of rest mass is ρ_rest Γ(Γ−1), giving b r z²/3 in units of 3M_P²H². For the dark fluid the label volume perturbation in [561](../../research/561-clock-average-stress.md) is D, since ℓ=−gD. Its proper fractional excess is g(1−g)D²/2, giving gfD²/3 in the same units. Both use the same suppressed mean square, including the sine for tilt. I obtain

    B = B₀ − C²/(3r),
    B₀ = (gfD²+b r z²)/3 + (L−t)(L+t)/9 + 2ℓt/3.

The differential test has a kernel. Adding a constant times a_V⁻² to H_V² would leave ä_V/a_V unchanged. The explicit curvature integral above is therefore essential. For a check before the weighted Hamiltonian substitution of [564](../../research/564-clock-volume-general.md), write E₀,E₁,E₂ for the background, linear amplitude and mean quadratic increment of (ℰ+S)/(M_P²H²). Dust contributes the half kinetic energy and the full spatial trace. Expanding the proper density and pressure averages of 561 gives

    E₀ = 2b+(3−2b)(1−3g),
    E₁ = 2b(M+3z)+2f(1+3g)D,
    E₂ = 3b r z²+fg(7+9g)D².

Direct averaged Raychaudhuri gives the quadratic acceleration shift A₂ in H² units,

    3A₂ = 2(t+3ℓ)²/3 − 3ℓ(t+3ℓ) + tℓ′
          − 2L²/3 − rℓ² − (E₂+2ℓE₁+ℓ²E₀)/2.

The second term uses the differentiated proper mean of α. I independently expanded the following two residuals with SymPy using [541](../../research/541-acoustic-growing-bound.md), r′=2(n−1)r and primes in ln a_V. Both vanish identically.

    (C/r)′ − (bz+ℓ) = 0,
    (1−n)B₀ + B₀′/2 − A₂ − C(bz+ℓ)/3 = 0.

The omitted curvature term contributes precisely −C(bz+ℓ)/3 to the derivative test. The check differentiates the full amplitude before dividing by M². It is an algebraic consistency check of two reductions of the same dynamics.

## Limit and numerical challenge

At fixed late a the estimates of [565](../../research/565-clock-growing-acceleration.md) give C=bM+O(1/r), rz=P+O(1/r) and L,t,D=O(1/r). Hence rB/M² differs from b[(P/M)²−b]/3 by O(1/r) using the **finite** k ratio, with no numerical constant supplied. In the smooth limit F=P/M obeys F²<2b/3 by the [growth barrier](../../research/543-smooth-second-order.md). The limiting speed coefficient is then below −b²/9, whereas the acceleration coefficient is b(2b/3−F²)/2>0. Even the formal EdS values b=3/2 and F=1 give −1/4 and zero respectively. Pure EdS lacks the stipulated clock. Take the small-amplitude coefficient first. No uniform finite-amplitude or early-time sign follows.

I replayed the [driver](../../experiments/clock_volume_hubble.py) on one numerical thread with Python, SciPy 1.18.1, NumPy 2.5.5 and SymPy 1.14.0. Its exact residual was zero. The maximum absolute leading residuals at K=150,300,600 were .00011835795, .00002956185 and .00000738873. The largest coarse-to-fine movement was 1.052×10⁻¹⁵ or less. The registered .0025 and .00001 thresholds pass.

Independently I integrated ratios F=P/M, U=D/M, w=z/M with SciPy Radau in a from 10⁻¹², starting at (1,5/59,2/59), with relative tolerance 2×10⁻¹¹ and absolute tolerance 2×10⁻¹⁷. For μ=F+3fw the right sides before division by a are

    F′=b+fU+(n−2−μ)F,
    U′=F−(r+3b)w−(9g+μ)U,
    w′=gU−(n+μ)w.

I used t/M=−U′−(9g+μ)U, recovered C from the linear constraint and evaluated the uneliminated acceleration above. Each entry gives (rB/M², rA₂/M²) in order of background redshift. The ratio calculation assumes M stays positive on this growing branch.

| K | 1 | .5 | 0 |
| ---: | ---: | ---: | ---: |
| 150 | (−.1550241955, .0109931440) | (−.0944400670, .0133406325) | (−.0299906864, .0089350866) |
| 300 | (−.1549353975, .0109456588) | (−.0943982247, .0133170284) | (−.0299806918, .0089302069) |
| 600 | (−.1549132239, .0109337979) | (−.0943877793, .0133111260) | (−.0299782029, .0089289736) |

The largest absolute expansion discrepancy from the fine driver was below 6.4×10⁻¹⁵. The acceleration values agree with 565 at its displayed precision. These are numerical regressions without certified error bounds.

## Prior art, relevance and judgments

[Buchert, Eqs. 13–15](https://arxiv.org/pdf/gr-qc/0102049#page=10) gives the averaged perfect-fluid equations and curvature integrability relation. [Umeh, Larena and Clarkson, Eq. 17](https://arxiv.org/pdf/1011.3959#page=4) give the volume rate with lapse and shift and compare averaging prescriptions. [Li and Schwarz](https://arxiv.org/abs/gr-qc/0702043) use integrability to recover leading second-order terms from linear fields in synchronous dust. [563](../../research/563-clock-curvature-response.md) already gives the conformal integral. I found no fixed-charge rolling-clock sign pair in these sources. The contribution here is the application to the constrained growing preparation, including its curvature normalization.

- **Empirical viability remains open versus flat ΛCDM.** The reference is homogeneous κ=2 at the same V,W,Q and dust mass. These are spatial volume coefficients on a mathematical dust history. No calibrated finite-amplitude error, thermal transfer, light-cone measurement or absolute data test enters.
- **Predictive superiority is unestablished.** The preregistered internal sign test passes. A GR fluid with identical sector and clock ties exactly. Flat ΛCDM has no distinguished rolling slice and needs a specified observable and slicing for comparison. There is no withheld observation.
- **Explanatory superiority is unsupported for this result.** Share Einstein gravity, ordinary dust, compact geometry, averaging and comparison conditions. The rolling law adds a clock degree of freedom, calibrated lapse law, winding, charge, boundary prescription and full regular growing preparation. Supplying GR the same inputs reproduces both signs. ΛCDM supplies a vacuum density without this mode. The calculation derives neither dark scale nor the preparation. The next useful test would control the remainder for a calibrated finite band and amplitude on constraint-compatible solutions.

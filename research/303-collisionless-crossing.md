# 303. What do freely streaming particles record at the sound-speed crossing?

**LV2/D42.** The ideal-fluid calculation excited a radiation acoustic mode when the rolling dark sound speed passed 1/√3. Freely streaming radiation samples all projected velocities μ between −1 and 1. Does its monopole retain an acoustic enhancement, or follow the bounded retarded response of that continuum? The [registered test](../ROADMAP.md) uses exactly the expansion, dark preparation, conformal units and exit times of [note 296](296-linear-speed-crossing.md). Both dark material and radiation source the metric. Equal-input Einstein gravity is the baseline.

## Equations and readout

Use Newtonian gauge with time potential Ψ and spatial curvature potential Φ. For integrated temperature brightness Θ with fractional energy perturbation 4Θ₀, set Y=3(Θ−Φ) and expand Y in Legendre polynomials with coefficients (−i)ˡ(2l+1)Yₗ. Thus Y₀=3ζᵣ is the radiation uniform-density curvature, Y₁=θᵣ/k and the scalar shear stress parameter is σᵣ=2Y₂/3. The shifted distribution obeys

    Y′ + ikμY = −3ikμ(Φ+Ψ).

All its moments vanish on the launch slice. The dark comoving density per enthalpy and velocity (u,v) start at (1,icᵢ) with an arbitrary overall small wave amplitude. With the enthalpy weights gⱼ=a²(ρⱼ+pⱼ)/(2M²) of [note 275](275-transported-incoming-radiation.md), the density and trace-free Einstein constraints give

    Φ = −[g_d u + g_r(Y₀+3ℋY₁/k)]/(k²+3g_r),
    Φ−Ψ = 2g_r Y₂/k².

The dark equations are u′=−kv−9ℋc²u+3g_r(Y₁−v)/k and v′=kc²u−ℋv+kΨ. The time-potential terms cancel in u′ by the momentum constraint. The hierarchy has Y₀′=−kY₁, Y₁′=k[(Y₀−2Y₂)/3+Φ+Ψ], and free streaming for l≥2. These equations include the two-way gravitational response and radiation anisotropic stress. The readout ζᵣ/(Φ+Ψ) is a complex linear transfer ratio at exit. The observed CMB has a different initial state and an angular projection to the observer. [Ma and Bertschinger, Eqs. 23, 47–50](https://arxiv.org/pdf/astro-ph/9506072v1)

## A reference response independent of the hierarchy

Integrating the angular equation from the initial zero gives the exact retarded monopole as a convolution of Φ+Ψ with −k j₁(kΔη). For a constant-amplitude drive proportional to exp(−ikcη) switched on adiabatically in the past the dimensionless susceptibility is

    χ(c) = −∫₀^∞ j₁(x) exp(icx) dx
         = −1 + c atanh(c) − iπc/2,       −1<c<1.

The retarded prescription inserts exp(−εx) before taking ε↓0. Integrating j₀′=−j₁ by parts leaves the sine integral and the logarithm from j₀=sin(x)/x. The streaming direction μ=c is resonant in the angular distribution. Its angular average has the finite imaginary term above. The susceptibility is regular at c=1/√3 and has logarithmic endpoints at |c|=1. The calculation below tests how well the monochromatic response predicts the complex exit ratio for a finite launched, chirping, self-gravitating wave.

## Finite crossing

The [numerical replay](../experiments/collisionless_crossing.py) integrates the full linear system through the crossing. It closes the numerical hierarchy by setting the moment above L to zero, starts at L=ceil(2kW)+16 for half-window W=k^(−2/5), and repeats with twice L. It separately halves the RK4 time step. The table uses both refinements. Error is the complex distance from χ(c_exit) divided by the magnitude of the full ratio.

| k/ℋ* | Exit speed | ζᵣ/(Φ+Ψ) | Phase (rad) | Error | (Φ−Ψ)/Φ | Absolute ζᵣ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 512 | 0.48524 | −0.74606−0.77101i | −2.33975 | 0.871% | 1.591×10⁻⁵−3.966×10⁻⁶i | 3.91450×10⁻⁶ |
| 2048 | 0.52353 | −0.69411−0.81517i | −2.27615 | 0.689% | 1.145×10⁻⁶−2.044×10⁻⁷i | 2.51699×10⁻⁷ |
| 8192 | 0.54620 | −0.66615−0.85577i | −2.23224 | 0.220% | 7.898×10⁻⁸−7.946×10⁻⁹i | 1.60833×10⁻⁸ |

Halving the time step changed the complex ratio by at most 6.8×10⁻⁸ in relative magnitude. Doubling the angular cutoff gave identical binary64 ratios. The largest k used L=924 and 17,832 steps. These are refinement checks on one calculation. The finite response meets the 1% convergence and 15% susceptibility criteria. The test measures the angle-averaged radiation curvature while driven. Individual angular bins and the perfect-fluid forward acoustic projection in note 296 are different observables.

**Judgments.** This is a conditional linear viability result for collisionless massless radiation coupled gravitationally to the specified dark state. For this preparation a local continuum response accounts for the complex monopole even as the dark speed crosses the former fluid sound speed. A cosmological signal would require the actual abundances, primordial state, physical validity band and line-of-sight projection. A finite collision rate would change the angular equation. Equal-input GR predicts the same transfer. No new scale or reduction of the gravitational assumptions follows, and no observed datum or model preference enters.

The [independent angular-ray calculation](../reviews/2026-12-09-transfer/collisionless-crossing.md) evolved Φ with the momentum constraint and recovered its value from the density constraint to relative error below 2.2×10⁻¹³ at exit. It reproduced all three complex ratios within 3.2×10⁻⁸ relative error. This also checks spurious reflection from the high-multipole closure on these finite windows.

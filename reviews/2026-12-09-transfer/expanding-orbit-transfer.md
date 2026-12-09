# Independent referee report on the expanding orbital transfer

**Disposition.** Accept note 292 as a computed, conditional finite amplification for the specified orbital material and preparation. The independent signed transfer is **17,074.16777**. The registered criterion was an absolute gain above ten. It survives a change of variables, time coordinate, integrator and Einstein equation used to determine the potential. One physical qualification matters when describing this result as a dark-energy instability. The solidly amplified part includes an accelerating epoch, but the endpoint itself is slightly decelerating.

**Assignment and record.** Independent referee, GPT-6.2 Astra, high effort. Examined revision `dcf076b8f6352f219c04e79ff2c92c6fe858d4d7`, including the trace action in note 280, the frozen circular calculation in note 281, the prospective specification at `696eee9f99a30ef57732fcb8191c041c866ea77c`, and the actual numerical experiment. The falsification target for LV2/D42 was loss of the factor-ten gain after imposing the constraints with the canonical charge and the registered displacement. The protocol fixed the state, mode, observable, endpoint and decision threshold before the finite evolution. It required a stated cutoff assumption and did not register the numerical value ten for the cutoff. No observation entered. Host preflight found 931/2769 tasks in the enclosing T3 slice, 30487153 prior pids-limit events, zero recorded OOMs or OOM kills and 10366248 kB of available system memory. Execution was serial with numerical libraries limited to one thread.

## Reconstruction from the matter action

Write the lapse as N=1+Φ, the proper coordinate-cell volume as V=a³(1−3Φ), and put g=4πG. At linear order the trace material has a single scalar metric potential. Indeed, with F=√(1+1/r²) and Z=1+∂q·∂q (spacetime contraction), its covariant stress is Tμν=(F/√Z)∂μq·∂νq+gμν L. The background spatial gradients vanish, so the first spatial stress perturbation is isotropic. For zero shift let S be the spatial gradient squared, contracted with the inverse spatial metric, and let p be the internal momentum per proper volume. Legendre transformation of the trace square root gives the normal energy D√(1+S)−1/r, where D²=1+1/r²+p². The Hamiltonian density carries the factor NV. Thus the quadratic polar gradient energy on the homogeneous background is a³D[(∇δr)²+r²(∇δθ)²]/(2a²). The out-of-plane field decouples by reflection symmetry. This argument uses the single trace in the square root.

Take the polar canonical radial momentum and angular charge per coordinate volume to be B and Lc. On the background b=B/a³, n=Lc/a³ and Lc=1. In the perturbed cell the denominator is V. Write subscripts on E for partial derivatives at fixed other arguments. The homogeneous equations in material proper time follow from

    D² = 1+b²+(1+n²)/r²,       E = D−1/r,
    E_r = 1/r²−(1+n²)/(Dr³),   E_b = b/D,   E_n = n/(Dr²),
    ṙ = E_b,    θ̇ = E_n,    Ḃ = −a³E_r,    L̇c = 0,
    H² = 2gE/3,    h = ρ+p_material = b E_b+n E_n,    Ḣ = −g h.

The pressure from the volume derivative at fixed coordinate charges is h−E, also the homogeneous Lagrangian. It gives Ė=−3Hh. Since E≤E₀, n≥1/√2 and E₀=1/√2<1, the exact mass shell yields a simple independent regularity check. Specifically, 2Er=(1−E²+b²)r²+n², so r≥n²/(2E)≥1/(2√2) in this interval. This bound uses existence of the expanding solution to that scale factor and is weaker than the sampled minimum.

For the wave write (X,Y,U,W)=(δr,δθ,δB,δLc). In internal Cartesian variables the momentum potential is J=p·δq=bX+nY, so δT⁰ᵢ=−∂ᵢJ. The momentum and energy constraints in this convention are Φ̇+HΦ=gJ and K²Φ+3H(Φ̇+HΦ)=−gδρ, with K=k/a. Thus δρ_c=δρ+3HJ and K²Φ=−gδρ_c for the nonzero mode. The independently reduced polar system uses

    δb = U/a³+3Φb,              δn = W/a³+3Φn,
    δρ = E_r X+E_b δb+E_n δn,
    Φ = −g[E_r X+(E_b U+E_n W)/a³+3HJ]/[K²+3gh],
    Ẋ = δE_b+ΦE_b,             Ẏ = δE_n+ΦE_n,
    U̇ = −a³[δE_r−2ΦE_r+D K²X],
    Ẇ = −a³D r²K²Y.

The denominator is positive. The −2Φ in the radial canonical equation is the perturbation of NV/a³. Written in Cartesian proper momentum, differentiating V adds the 3Φ̇p term in note 292. These derivations recover its lapse, volume, gradient and force terms independently. The metric evolution below tests them through equations omitted from the reduced evolution.

## Preparation and independent numerical test

At a=1 set r=X=√2, b=B=0, n=1 and Y=U=0. A radial displacement with unchanged Cartesian physical momentum changes the angular momentum per proper volume by δn=1. Its coordinate-density perturbation is therefore W=1−3Φ₀. Imposing W=0 would silently select a different preparation. Here E_r=0, J=0 and δρ_c=E_n=1/√8, hence δρ_c/E=1/2 and Φ₀=−0.000075 per unit infinitesimal amplitude. Neither a near-zero initial fractional density nor a gauge mode accounts for the amplification.

I evaluated the equations above independently in Python without importing project code. I used an adaptive embedded Cash–Karp 5(4) pair in proper time, a separate algebraic evaluation of Φ at each stage, and complex-step directional derivatives of the three polar energy derivatives with imaginary step 10⁻²⁰. Each run started at time zero with step 0.1, componentwise relative tolerance as below and absolute tolerance one thousandth of it. I located the first a=2^(1/6) by bisecting the final accepted time step. Integrating a background with constant Lc eliminates its angular conservation residual identically. It supplies no independent numerical check of charge conservation in this implementation.

For independent Einstein checks I advanced two passive copies of the metric potential. The first obeyed Ṁ=gJ−HM. The second obeyed Z̈+4HŻ+(2Ḣ+3H²)Z=gδp_material, where δp_material=bδE_b+nδE_n−E_r X follows from the matter stress. Both started at Φ₀, with Ż₀=−H₀Φ₀. Neither copy was fed into the polar dynamics. Errors in the table are the sampled maxima of the absolute difference from the algebraic potential divided by max(|Φ|,|Φ₀|).

| Relative tolerance | Accepted steps | Signed gain | Momentum check | Spatial stress check |
| --- | ---: | ---: | ---: | ---: |
| 10⁻⁷ | 174 | 17074.16787514 | 9.4×10⁻¹⁰ | 1.3×10⁻⁹ |
| 10⁻⁹ | 417 | 17074.16776945 | 6.8×10⁻¹² | 1.3×10⁻¹¹ |
| 10⁻¹¹ | 1041 | 17074.16776853 | 6.2×10⁻¹⁴ | 1.3×10⁻¹³ |

The endpoint time was 68.6038730143. A separate execution of the committed Cartesian RK4 experiment gave 17074.164867460, 17074.167561817 and 17074.167754804. Its finest gain differs from my finest by 0.00001373, or about 8.0×10⁻¹⁰ relatively. Its finest reported energy-constraint and angular-charge residuals were 6.17×10⁻¹⁰ and 2.26×10⁻¹¹. The agreement and convergence meet the registration. These errors are numerical diagnostics, without a certified enclosure.

## Physical domain, relevance and prior art

The independent finest run sampled r≥0.8544295, at most 2.273% departure from the instantaneous circular radius, and an angular rate up to 0.55651. K decreased from 0.17678 to 0.15749 and K/H stayed above 98.57 at sampled times. As a check on the temporal scales of the wave as well as of the orbit, I applied the reduced polar wave derivative to four coordinate unit vectors at each accepted background point. The resulting instantaneous four-by-four matrices had maximum absolute imaginary part 0.61394 or less and maximum positive real part below 0.15908 in proper-time units. Those frozen eigenvalues depend on the time-dependent frame. They are a local scale diagnostic, neither a global temporal Fourier bound nor a substitute for evolving the mode. The assumed proper cutoff of 10 accommodates these scales. Its physical origin remains open.

Sampled p_material/E ranged from −0.50673 to −0.31693 and ended at −0.32315. The first sampled crossing of −1/3 lies between t=64.5642 and 64.6283. At the earlier sample the gain was already about 9560. Growth therefore matters during the accelerating epoch itself. The registered interval also includes a short epoch of deceleration. The statistic compares two linear responses to the same infinitesimal seed. Its final fractional density per unit seed is about 8537, so maintaining a small density contrast at the endpoint requires a fractional radial seed much smaller than 1/8537. The test specifies neither a seed population nor nonlinear evolution.

Rotating canonical complex fields, including fluctuation dynamics in an expanding universe, were studied by Boyle, Caldwell and Kamionkowski. Langlois and Renaux-Petel treat general multifield Lagrangians with a single contracted kinetic term and derive the linear adiabatic and entropy propagation laws. Hertzberg et al. give self-resonance conditions for internal-symmetry multiplets and distinguish radial and circular preparations. The growing mechanism and the perturbation framework have precedents. The numerical transfer with this trace Hamiltonian, state, Einstein source and finite expansion supplies the incremental result. [Spintessence](https://arxiv.org/abs/astro-ph/0105318v2) · [Perturbations in generalized multi-field inflation](https://arxiv.org/abs/0801.1085v2) · [Self-resonance after inflation](https://arxiv.org/abs/1408.1396v2)

**Relevance and novelty.** Supporting for LV2/D42 overall, decisive for the registered auxiliary preparation. Novelty is the computed finite transfer for this material relative to the earlier frozen-orbit result. This scoped conclusion merits recording.

- **Empirical viability.** Conditional obstruction to maintaining smoothness for the resolved, excited orbital mode. No observational statistic or bound on its primordial excitation was obtained. For the distinct geometrically restricted κ=2 scalar, empirical standing is unchanged.
- **Predictive comparison.** The preregistered mathematical threshold is passed. A predictive comparison with ΛCDM would require a specified spectrum, matter budget, physical cutoff and observable. Ordinary Einstein gravity with the same orbital material yields exactly the same linear response.
- **Explanatory comparison.** Unsupported against GR given the same action, gravitational coupling, scale calibration, angular state and perturbation. Those inputs already determine the gain in GR. The transfer supplies no derivation of a cosmological clock, matter fraction, microscopic cutoff or observed perturbation amplitude.

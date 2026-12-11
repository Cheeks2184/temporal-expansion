# Independent review of thermal feedback for one mixed source

**LV2/P2 and LV3/O1 · 2026-12-11 · GPT-6.3 Astra, high effort.** I reviewed the [registration](../../predictions/thermal-pair-feedback.md) at `605a7cb83b50c31f64b325791d97607623ed14d5`, [466](../../research/466-correlated-neutrino-cold-pair.md), and the working files through HEAD `563698b4a0c8722628adc88cb850e30536e8bb77`. The [feedback code](../../experiments/thermal_pair_feedback.py), [CSV](../../data/thermal-pair-feedback.csv), [pair code](../../experiments/correlated_neutrino_cold_pair.py) and [472 draft](../../research/472-thermal-pair-feedback.md) have SHA-256 prefixes `9c6d3dac0005e2a7`, `a3a4806bda263b64`, `345964cf979e7c4b` and `9475340f516c5557` respectively.

**Accept for this fixed driver.** The retarded inequality is proved-math under the specified Newtonian hypotheses. The finite-grid screen passes conditionally on the supplied histories. I independently checked the algebra, a signed displacement example and all 18 rows of arithmetic. I did not regenerate the native trajectories or inspect sky data.

## Response and subtraction

Let B=a²H, N=ln a, g=4πGρcb/H² and r=ρν,rest/ρcb, constant for conserved rest mass. Use Y=Xc+rXν per incident amplitude squared. At nonzero sum wavevector, −k²Ψ₂=a²H²gY. The cold equation is (B Xc′)′=BgY. With zero differences in initial cold density and velocity its integral kernel is

    K(N,t) = g(t) B(t) ∫ₜᴺ du/B(u).

Independently, a kick at t in superconformal time ds=dN/B gives the Fourier density increment −k²Ψ₂(t) a²(t) ds [s(N)−s(t)] times the velocity average of exp(−ik·v[s(N)−s(t)]). Substituting Poisson gives exactly K dt times that average. Thus the massive response kernel J obeys |J|≤K for any positive normalized homogeneous velocity law. The signed incoming perturbation belongs in the driver S, never in this probability average. A zero **phase-space** difference at launch is needed for the induced response. Vanishing initial massive density and bulk velocity alone would allow a freely streaming quadrupole.

Write D=rS, T=K+rJ. The coupled and cold-only sources are (I−T)⁻¹D and (I−K)⁻¹D. Their difference is

    (I−T)⁻¹ rJ (I−K)⁻¹ D.

This identity removes every purely cold term before taking absolute values. If B is nondecreasing and g≤G₀=1.5/(1+r), both kernels are dominated by G₀(N−t). Its n-fold integral on unity is G₀ⁿL²ⁿ/(2n)! at L=ln(3.2), ensuring absolute convergence and uniqueness. At total length n≥1 the resolvent product gives r Σₘ₌₀ⁿ⁻¹(1+r)ᵐ=(1+r)ⁿ−1. Summing and converting to one incoming cold source gives

    A r ‖S‖∞ [cosh(√1.5 L) − cosh(√G₀ L)].

The same bound covers the **sum of absolute changes** in the two weighted endpoints. Classify each surviving word by its outermost kernel, K for cold and rJ for massive. The two classes are disjoint. This justifies adding the allowance once to the absolute sum in 466. The comparison becomes equality for the auxiliary zero-drag, constant maximal g, zero-velocity kernel and a constant positive driver. The r² scaling depends on D already carrying r. An independent cold source need only incur one factor of r.

## Sign challenge to 466

For a real potential Ψⱼ cos(kⱼ·x), the first displacement is **positive** along kⱼ sin(kⱼ·x) for positive Ψⱼ. Varying the final density projection 2 cos(k·x_f) contributes the minus sign. Averaging against an incoming cosine gives −(k·kⱼ)/2 for each ordering. The unperturbed phase at the force event subtracts kⱼs from k s_f, giving kᵢs+k(s_f−s). Its component along kᵢ is kᵢs_f+μ kⱼ(s_f−s), as implemented. Each incoming (−i)ˡ Legendre coefficient picks up a second (−i)ˡ from flight. The initial photon dipole consequently projects with j₀′=−j₁. The attractive Poisson sign makes the cold response positive for a positive density source. This argument checks the outer sign and factor that a second angular integration using the same prefactor would miss.

I also tested an impulse with two equally weighted streams σ=±1. In dimensionless units let the two free phase rates be σ(0.7,0.2), the initial weight cos α+0.4σ sin α, kick time 0.5 and readout 1.4. Average twice the weight times

    cos[α+β+σ(0.7+0.2)1.4 + ε d 0.9 sin(β+0.2σ·0.5)]

over 32 equally spaced values of each independent phase and both streams. The centered ε derivative at step 10⁻⁵ gives +0.01467822866 and −0.20549520075 for d=k·kⱼ equal to −1 and 14, the two geometric factors for lengths 1 and 4 at μ=−½. Both agree within 4.1×10⁻¹⁰ with −0.45d[cos(1.16)−0.4 sin(1.16)]. The negative projection in one ordering is real. Positivity of every ordered contribution cannot be assumed.

## Arithmetic, objections and relevance

I matched the 18 keys to the [466 archive](../../data/correlated-neutrino-cold-pair.csv) and recomputed the series through n=30 at 55 decimal digits using each stored peak and rest ratio. Maximum absolute differences were below 4.6×10⁻²⁰ for both feedback and the combined result rebuilt from the signed endpoints. Maximum feedback was 6.005448×10⁻⁷, maximum combined fraction 0.000105976184 (κ=2, μ=½, coarse grid), and maximum three-grid range 5.816385×10⁻⁹. All clear the registered limits. Every peak agrees with |direct|/(Ar) to 2×10⁻¹⁷. This endpoint coincidence alone cannot certify an interior maximum.

The code differentiates the source cubic, the drag quadratic and the cubic log of (1+r)Ωcb, with the local constant and linear coefficients correctly adjusted for −3N. Endpoints and stationary points suffice for these smooth splines. The reported minimum drag exceeds 0.5516 and maximum rest fraction is below 0.9643. I verified the callback leaves the 466 dynamics intact and the code checks direct, cold and absolute endpoints separately at 10⁻¹⁰. The CSV stores only their combined result with the allowance. Raw interior histories and separate regenerated endpoints cannot be recovered from it. Grid stability is a numerical check, with no certified continuum error.

**Prior art and relevance.** [Ali-Haïmoud and Bird, equations 34–45](https://arxiv.org/pdf/1209.0461) give the collisionless response and cold limit. [Führer and Wong, equations 3.22–3.23 and 4.2–4.10](https://arxiv.org/pdf/1412.2764) already separate initial-distribution and force vertices and propagate mixed cold and massive sources. The [tree-level bispectrum calculation, equations 2.18–2.19 and footnote 10](https://arxiv.org/pdf/1804.06849) drops the incoming piece for a much earlier start. That estimate alone cannot justify a z=3 reset. This is a **supporting corollary** worth recording for the calibrated finite-interval budget.

**Empirical viability.** Both fitted backgrounds pass this internal omission test at the specified pairs and epochs. Absolute growth and lensing adequacy remain open. Holding the two linear potentials fixed preserves their existing neutrino information. Dropping the mixed vertex does not remove the linear incoming state from a self-consistent universe.

**Predictive superiority.** No observational comparison or ranking follows. The threshold concerns one final cold Poisson source, with no conversion to a fractional error in a sum-mode power, Weyl field or survey bin.

**Explanatory superiority.** Unsupported here. Equal-input GR with the same expansion, gravity, pressureless fluid, thermal state, adiabatic phases, imposed potentials and zero difference data yields this operator and bound. No new scale, law or preparation was derived. The independent quadratic initial state, two late deflections, ordinary nonlinear cold forcing and relativistic metric and stress response still require separate control.

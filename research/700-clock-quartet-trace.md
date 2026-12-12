# 700 · A nonzero curvature carrier in the coupled compact problem

**LV2/P1.** [Protocol 93db9fd](../predictions/clock-quartet-trace.md). Use [699](699-clock-quartet-launch.md)'s exact launch and its equality of distinct variations, with natural units, signature −+++ and reduced Planck mass M. Put F=ρ_d+p_d at homogeneous launch and g=24H³/√F. The statistic is

    C = M²/g · (1/T)∫₀ᵀ exp(iEt) ∂₁∂₂∂₃ R₄(t) dt,      N=ET,   h=E/H,

with derivatives in the field amplitudes at zero and R₄ the marked radiation reading. The ordered limit in the protocol gives **3i/8**. This uses [the independent proposal for 404](../reviews/2026-12-09-transfer/rolling-pair-stress-and-readout.md)'s trace cancellation, now for standing data. The input clock value defines launch, rather than a uniform radiation density. This choice is part of the preparation.

## Decoupling after taking the derivatives

Use 699 to work in the local reconstructed problem for every positive reference x. Put z=Et, scale spatial coordinates by E, and write Y=E(q−q_launch)/√F, αᵢ=E aᵢ/√F. These are reference scales, never varied with the incident amplitudes. With V the reconstructed tension define U=(V−ρ⋆)/F. The rescaled pressure after adding ρ⋆ and dividing by F is

    −U − (∂Y)²/[1+√(1+(F/V)(∂Y)²)].

Here contractions use dimensionless derivatives and the dimensionless metric. This rationalization has smooth coefficients as x→0. In fact with a=1 at launch, V=ρ⋆/(1+xa⁶), F=ρ⋆x/(1+x)^(3/2), and

    dY/d ln a = E a³ (1+x)^(3/4) / [H(a)(1+xa⁶)].

Thus U and all required derivatives extend by local inversion on the homogeneous interval at fixed h,N and radiation fraction. The homogeneous Friedmann law uses the launch radiation density 3M²H²−ρ⋆/√(1+x), diluted by a⁴, and ρ⋆/√(1+xa⁶) for the dark density. Keep strict radiation positivity. The canonical control has V=(ρ_d−p_d)/2 and dq/dt=√(ρ_d+p_d), giving the same limiting U and Y by substitution. Use the same standing normal variations and compensate the canonical density separately.

The exact Einstein trace eliminates ideal radiation, including its tilt. Subtract the constant 4ρ⋆ from M²R and divide by F. The resulting trace tends to (∂Y)²+4U. The conversion from its third α derivative to C is h³/24. No inverse power of F remains. To see that the matter event and geometry also have a regular limit, choose common wave coordinates with fixed initial lapse and shift and gauge-compatible first derivatives. At each distinct order through three there are finitely many Fourier coefficients on the homogeneous background. The differentiated Einstein, Euler and rescaled scalar equations are linear ODEs for that order with smooth lower-order products. The scalar time kinetic coefficient tends to one in a proper frame, and the positive radiation Euler block remains invertible. The rescaled stress enters the metric equations with F/(M²E²), and the initial radiation density contrast from compensation is O(F/ρ_rad). All initial scalar coefficients on the selected subsets are bounded by 699. Inductively the metric and fractional radiation variations vanish as x→0 by finite-interval ODE dependence. The flow and proper-time variations obey the same conclusion by integration along the unperturbed worldlines. This argument discards no background trace evaluated at a shifted event since the large subtracted term is constant. Fixed finite h,N are essential.

## Short interval on the radiation background

Now take ρ⋆/(M²H²)→0 with fixed E,h,N, using fractional radiation variables. This only changes the smooth background coefficients after the first limit. Then H(a)=H/a², Y_background=h(a⁵−1)/5 and U=−(1+5Y/h)^(6/5). At launch its derivatives of orders one through four are −6/h, −6/h², 24/h³ and −216/h⁴. Over fixed z≤N, a=1+O_N(1/h) and these derivatives have relative errors O_N(1/h).

In the h→∞ limit the linear waves approach sin z for each selected spatial coefficient in C¹, with error O_N(1/h). The distinct pair solution has zero initial data and forcing −U''' times two linear waves. It is O_N(h⁻³) in C¹. After division by 24/h³ it tends to the retarded unit oscillator response with **negative** product forcing at its own spatial frequency. The third field is O_N(h⁻⁴) in C¹ since its sources are U'''' times three waves and U''' times a wave and a pair. These estimates follow by the bounded fundamental matrices on the fixed interval, with continuous coefficients in 1/h. They include any finite resonant growth in the constants. Hence the trace terms involving the third field times a background gradient or U′, and U″ times a pair and a single, vanish after normalization. Only the explicit 4U''' product and the three kinetic single–pair contractions remain.

## Frequency count

Write sin z=Σ_{σ=±1}(iσ/2) exp(−iσz). For each choice of signs take null covectors pᵢ with temporal components −σᵢ and spatial components (+k₁,+k₂,−k₃)/E. A pair has summed covector P and spatial length d=√2 or 1. Its temporal frequency is 0 or ±2, so P² never vanishes. Stripping the incident coefficients, the normalized particular pair is −exp(iP·X)/P² in dimensionless spacetime coordinates X. The retarded homogeneous additions have frequencies ±d. No combination ±d±1 equals the selected frequency one. Their averages therefore vanish as N→∞.

For a resonant triple Σσᵢ=1 the total covector is null. Each kinetic contribution is 2pᵢ·P/P²=−1 by nullness of the unpaired arm and total. Thus the trace coefficient is 4−3=1. There are three resonant sign choices, each with product i/8. The spatial Fourier projection has unit coefficient for each selected incident sign because of the factor two in 699. This gives the claimed result, in particular magnitude above .1 for sufficiently separated finite parameters in the stated order.

**Judgments.** Conditional proved-math supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-quartet-trace.md). E can stay fixed well below [165](165-restricted-early-interactions.md)'s derivative scale by varying H and M in this family. No error at a fixed measured M, x and H follows. The physical amplitudes admitting a timelike clock can shrink with √F/E. The result tests the cubic potential trace, not the quartic scattering cutoff, a large classical signal or a primordial population. Canonical reconstruction ties in this limit by supplying the matched potential and initial data. Flat ΛCDM lacks the dark incident waves. No empirical exclusion, predictive preference or explanatory saving follows.

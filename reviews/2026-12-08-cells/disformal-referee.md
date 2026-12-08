# Referee report: disformal clock cluster

Cell: Claude Fable 5.2. Revision examined: 7f86afd. Scope: notes 11, 12, 15, 21, 27, 48 and ledger rows D6–D12, D21. The cell was read-only, was told to try to break the results, and did not see the review's conclusions. The report is reproduced as returned. Its scripts are in [disformal-scripts](disformal-scripts/); they were run from a scratch directory and have not been rerun since being copied here.

I found no algebraic or numerical error in items 1–5. The weaknesses are physical: every accelerating branch needs D<0 at a strength that makes the scalar ill-posed inside any real overdensity, and published solar-system bounds already exclude the regime without GW170817.

Everything was rederived from the minisuperspace Lagrangian L = −3M²aȧ²/N + a³N·P(X) − a³e(n)√(N²−Dφ̇²) before comparing with the notes. Commands:

- `uv run --no-project --with sympy==1.14.0 --with mpmath python sym_derive.py`
- `python3 brute.py`, `python3 path.py`, `python3 conformal.py`
- Repo replays: `python3 -m experiments.disformal`, `python3 -m experiments.disformal_dust`, `python3 experiments/fluid_cones.py`, `python3 experiments/kinetic_cones.py` (all reproduce the quoted numbers).

## Items 1–5

**1. Clock relation and scalar-only deceleration: CONFIRMED.** g̃₀₀ = −(1−Dφ̇²) gives dτ = b dt. Photons have dx/dt = b/a and tensors 1/a, so c_T/c_γ = 1/b. q_m = q_E + dln b/dln a = (2+s)/(1−s) = 3r²−1 (sympy residual 0). In the accelerating branch (D<0, b>√3) gravitational waves are the slow wave, c_T < 0.577 c_γ. The notes' signs are consistent.

**2. Dust case: CONFIRMED-WITH-GAP.**

- P, ρ_d, p = u²/2, K, q_E, q_m, the zero-charge branch, the (x,p) chart, N(x) and its six t-coefficients all reproduce exactly.
- q_m by finite differences from the charge alone agrees with the formula (≤3×10⁻³ at |q|≈44, 19,977 states).
- Persistence: 4.8M grid points over p∈[10⁻⁴,10⁴] show no violation; none of 169 backward integrations decelerates; p<0 always gives q_m<−1.
- Gap: the zero-charge branch is admissible only at mean density. P=0 is a pitchfork: for a³<kμ the static state has K<0 and rolling is forced with b = kρ̃. It rejoins static dust at K=0 with q_m jumping from −5/2 to +1/2.
- In every branch acceleration comes first and deceleration later, the reverse of the observed order.

**3. Three-speed bound: CONFIRMED.**

- q_m(s,K) and the 16Q identity have residual 0. A 3000² grid gives min (max/min)² = 1.33393 at s=K=0.74967, approaching 4/3; none of 2×10⁵ random points in [3/4,1]² accelerates.
- Scalar speed: the principal tensor derived covariantly is g^{μν} − (D/B)T̃^{μν}, with B² = 1+D(∂φ)², by eliminating ∂T̃ with matter conservation. This gives K = 1+Dρ̃/b³ and G = 1−Dp/b.
- The full principal symbol is block-triangular: only the fluid equations contain ∂²φ. The frozen-coefficient speeds are therefore the true characteristics.

**4. Fluid and P(X) generalisations: CONFIRMED.** No counterexample exists inside the hypotheses.

- Fluid: 3×10⁶ samples give min spread² 1.3344 (at h=0); h′(0) = 8/5 and q_m′(0) = −8/15 check.
- P(X): 3×10⁶ samples give min 1.1732 > 7/6; the sharp family tends to √(7/6); D>0 never accelerates.
- Note 27: dF/dln a > 0 on all 477,132 sampled F=0 states.
- What carries the result:
  - The real statement is spread² > 1 + q_E/3. Flatness, V=Λ=0 and p_tot≥0 only supply q_E ≥ 1/2. Allowing p<0 with q_E>0 drives spread² to about 1.001.
  - Constant D ties dln b/dln a to C = G/K. With D(φ) there is a free extra term and the pointwise bound disappears.
  - Universality: uncoupled Einstein-frame dust lowers the canonical bound from 2/√3 to √(6/5).

**5. Observational step: CONFIRMED-WITH-GAP.** The mathematics holds; the application to GW170817 is outside the model's well-posed domain.

- Inequality: Monte Carlo on the exact stiff background (5,498 cases with Δ≥0) gives max LHS/RHS = 0.999996. Numbers check: 13.6603 light-seconds, 1.3660 ly, ratio 9.53×10⁷; dust 4108.4 light-seconds and 410.8 ly.
- The lag assumption is harmless: evasion needs a lag of about 9.5×10⁷ yr (scalar-only) or 3.2×10⁵ yr (dust).
- Gap (i), ill-posedness: note 15 cites Koivisto–Mota–Zumalacárregui Eq. 7, but the next sentence there reads "Positive density keeps the correct sign of the time derivative term if D > 0." With D<0 and |D| fixed by acceleration, local K<0 wherever ρ_loc > b²/k = 2ρ_tot/(3−s−2K), which lies in (2/3, 2)·ρ_tot. The host, the neutron stars and the detector all sit where the scalar equation is elliptic, unless b_loc ≳ (kρ)^{1/3}.
- Gap (ii), emission: orbital speeds of 0.3–0.4c against c_T<0.58c mean GR templates and the coalescence marker are unjustified.
- Detection is fine (δg̃_ij^TT = h_ij), Etherington reciprocity holds in g̃, and the SBF calibration shifts by only percents through G_N ∝ r³.

## 6a. Gravitational Cherenkov radiation

The tensor is slower than photons in every accelerating branch, because D<0 is necessary. A premise of "at least 8% slower" is wrong, though: the spread bounds are max/min over three speeds.

- In notes 12, 15 and 21, r→1 pointwise while the scalar speed diverges.
- In note 48 the scalar can be slower than the tensor (C<1).
- Fixed gaps exist only in note 11 (≥42%) and the DBI vacuum (≥26%). Moore–Nelson (c−c_g < 2×10⁻¹⁵c) excludes these by about 14 orders.
- Dust and fluid: while accelerating, dln r/dln a = q_E−q_m ≥ 1/2, and persistence holds. So 10 kpc of light travel ago 1−r ≳ 10⁻⁶, still more than 8 orders too large. A scaling estimate is that protons above roughly 40 TeV could not cross the Galaxy.

So this is a lag-free exclusion, conditional on φ̇_local ≈ cosmological.

Two stronger exclusions follow from Ip, Sakstein and Schmidt (arXiv:1507.00568, text checked on 8 December 2026):

- They derive γ = β = 1−Υ, α₁ = −4Υ, α₂ = −Υ and G_N = G/N³, with Υ = Dφ̇² = s, and bound |Υ| < 4×10⁻⁷. Acceleration needs |s|>2 in note 11. The cell obtains γ = b² exactly.
- It follows that Ġ_N/G_N = 3H_m(q_E−q_m) ≥ 1.5H₀ ≈ 1.1×10⁻¹⁰/yr in every accelerating state, including r→1. That is about 700 times the lunar-laser-ranging bound of 1.5×10⁻¹³/yr they quote.

## 6b. Conformal analogue g̃ = A(φ)²g

With ã = Aa, dτ = A dt and α = dlnA/dln a:

**q_m = [q_E − α′/(1+α)]/(1+α)** (exact; numerically verified to 8×10⁻⁵).

- Scalar plus dust: q_E = 1/2 + x²/4 and α = βx, where x = dφ/(M dN), β = M dlnA/dφ, β₂ = M²d²lnA/dφ². Then α′ = β₂x² − (3/2)β(1−x²/6)(x+2β).
- Stiff test matter (x = √6): q_m = [2 − 6β₂/(1+√6β)]/(1+√6β).

Matter-frame acceleration with Einstein-frame deceleration and c_T = c exactly is possible. It needs dln(1+α)/dN > q_E. Constant β never achieves it at the scaling fixed points, where q_m = q_E/(1+α) > 0. A field crossing a minimum of A with β₂ = 3 gives q_m ≈ −2.4 at α = β = 0, where γ = 1 and Ġ = 0 at that instant.

Sustained acceleration forces α_past ≤ e^{−ΔN/2}−1 and ln(A_past/A_now) ≥ 5.8% over 0.5 e-fold, or 21% over one. The constraints that then apply:

- Cassini: 4β₀²/(1+2β₀²) < 2.3×10⁻⁵, so |β₀| < 2.4×10⁻³ (number from memory).
- Lunar laser ranging: |α₀| ≲ 10⁻³, so "today" must lie within about 10⁻³ e-fold of the minimum.
- G_eff = GA²(1+2β²) varied by ≳10% since z≈0.6, against stellar and pulsar bounds of order 10⁻¹²/yr (memory).
- With chameleon, symmetron or dilaton screening, Wang–Hui–Khoury gives ΔA/A ≲ 10⁻⁶ (memory): a no-go.

## Prior literature the notes should cite

- Ip, Sakstein & Schmidt, arXiv:1507.00568
- Sakstein, arXiv:1409.1734
- Moore & Nelson, hep-ph/0106220
- Wang, Hui & Khoury, arXiv:1208.4612
- Bettoni, Ezquiaga, Hinterbichler & Zumalacárregui, arXiv:1608.01982
- Creminelli & Vernizzi, arXiv:1710.05877; Ezquiaga & Zumalacárregui, arXiv:1710.05901
- Lombriser & Taylor, arXiv:1509.08458
- Damour & Nordtvedt 1993

## How general is the exclusion?

D8 is the only genuinely general result. It is kinematic and needs just a common scale factor and q_E ≥ 1/2; D6, D9 and D12 are corollaries. D10, D11 and D21 are correct but carry no observational content, since the scalar speed is unobserved. Their constants also depend on p_tot ≥ 0, constant D and universal coupling.

The persistence theorems imply something the notes do not draw: no decelerated era at all. In the scalar-only branch H_m never exceeded 1.22H₀, which contradicts any H(z) measurement, BBN and the CMB without GW170817. Together with γ = b², Ġ_N ≥ 1.5H₀, Cherenkov and local K<0, nothing in the lapse-only family with q_E ≥ 1/2 survives.

Adding V or Λ escapes only by becoming ordinary dark energy with the clock effect switched off (|q_E−q_m| ≲ 10⁻¹³ along the GW170817 path). The simplest genuine escape from every cone-based result is the unanalysed conformal coupling, with the field crossing a minimum of A(φ) today. It is limited only by the coincidence tuning, G_eff history and screening no-go above, and should be the next target.

# Independent review of note 653 at b98a76d0c1564bb16c2dfc1678556656428675b5

GPT-6.3 Astra, high effort. **LV2/P3.** I tried to defeat the [registered comparison](../../predictions/clock-driven-scalars.md) at 9663823 by matching the stress with a turning multiplet, enforcing the Friedmann constraint instead of integrating the difference of accelerations, and retaining the forced reference clock in the receiver. **Accept [653](../../research/653-clock-driven-scalars.md) as conditional proved-math, supporting corollary.** None cancels the leading difference. The lower limit 3/4 is sharp across the stated class. This is a homogeneous test with ordered supports. It supplies no separate evidence of spacelike propagation.

## Matching the stress

Use proper time, V=a³, P=Vπ and cell energy U=Vρ(q,P/V). The Legendre differential is dρ=v·dπ−L_q·dq. Thus at fixed (q,P),

    U_V = −p,    U_VV = πᵀG⁻¹π/V = D/V.

Since v·π=W>0 and G is positive definite, D>0 even with mixing. A regular change of field coordinates leaves the contraction invariant. At fixed canonical state the local derivatives with respect to ln a are −3W and −3D for density and pressure. On the [compact branch](../../research/131-induced-volume.md) eliminating V gives p=−b²ρ³/C² at fixed normalization, hence the same density derivative and pressure derivative +9gW. Here W denotes enthalpy, with the winding held fixed separately. The derivative along the unforced scalar orbit can still agree with the compact one. The difference concerns the immediate response at fixed phase-space point.

With zero incoming variations the perturbed local canonical equations have the form ż=A(t)z+B(t)y. No derivative of the metric enters the cell action. Even fast internal forces with fixed finite coefficients cost an integration of y. The three ordinary rods keep their affine profiles on unit masks, so δρ_X=−2ρ_X y. Put u=Ṫ>0, E=u²/2, F=F_A(T), e=u δu+F. Then ė+6He=6HF−6Eẏ and the reference enthalpy variation is 2(e−F). This fixes the positive direct acceleration F/M² in both experiments. Bounded linear evolution gives e,ẏ=O(I₀), y=I₁/M²+O(I₂) and z=O(I₂). A field turn cannot contribute at order I₁.

## Forced clock and independent constraint check

Write Δ for compact minus local, Y=Δy and Θ=ΔδT. For the clock momentum J=a³u, the full linear equation is

    (δJ)̇ = −a³ F_A′(T).

Its right side uses only background fields. The two δJ agree **throughout** the pulse as well as afterwards, though neither need vanish. Equivalently Ė=−6HE gives (Δe/E)̇=−6Ẏ. With the registered incoming data,

    Δe=−6EY,    Θ̇=−3uY.

Let S=3gW+D and r=Δδρ_d+3WY. The pressure difference is 3S I₁/M²+9gW Y+O(I₂). Subtract dark conservation and the expanding Friedmann constraints to obtain

    ṙ = −3Hr − 3H Δδp_d + (9HW+3Ẇ)Y,
    6M²H Ẏ = r − (3W+6E+2ρ_X)Y.

On the regular expanding slab this first-order system gives r=O(I₂), Y=O(I₃). Substituting back and using ∫I_j dt=I_{j+1}/(j+1) from launch gives

    r = −9HS I₂/(2M²) + O(I₃),
    Y = −S I₃/(4M⁴) + O(I₄),    Θ=O(I₄).

This verifies the sign and moment order without presuming that the two perturbed expansion rates coincide. Smooth varying coefficients can be taken at reception at a cost of one higher moment.

Direct variation of B=−∫F_B(T)dVol₄ gives the negative integral of 3F_B Y+F_B′Θ. Integrate the second term by parts using (a³/u)̇=6Ha³/u and the time buffers. The result is

    Δ(R_A B) = −6∫ F_B (Y−HΘ/u) dVol₄
             = 3/(2M⁴) ∫ F_B S I₃ dVol₄ + O(∫ F_B I₄ dVol₄).

Thus narrowing the receiver cannot enhance a neglected mask derivative. Dropping its clock term would halve the coefficient. Positive ordered masks make the leading integral strictly positive. I₄≤δ I₃ for δ the full span from earliest source to latest receiver. Shrinking the widths alone at fixed gap would not establish this limit.

## Attempt to saturate the bound

For the square-root control D/W=g. Use [576](../../research/576-clock-local-tracker.md)'s construction with H_b including **the actual references** of [573](../../research/573-clock-local-action.md), whose densities scale as a⁻⁶ and a⁻². Its illustrative dust and radiation H_b cannot simply be reused. Equivalently prescribe [651](../../research/651-clock-causal-transfer.md)'s common background K once. This gives 6gW/M⁴=−6ph/M⁴ as the reference coefficient. The positive weight F_B I₃ dVol₄ and continuity at a common regular epoch give the limiting ratio 3/4+D/(4gW), strictly above 3/4 for each fixed action.

As a falsification check take a field q with time units, X=−(∇q)²/2 and

    L=p(q)+W(q)(X−1/2)+λ W(q)(X−1/2)²/2,    λ≥0.

Supply the target functions along q=t once. At X=1/2 one has π=W, ρ=W−p and the field equation Ẇ+3HW=ṗ by dark conservation. Thus the match is dynamical on the whole interval. G=(1+λ)W, the gradient coefficient is W and D=W/(1+λ). Taking the short-window limit first, arbitrarily large finite λ approaches 3/4 from above. No greater universal constant follows even for a single subluminal scalar. This check imposes only the registered background match. It need not preserve nonzero harmonics. The proof supplies no shared duration across actions, no cutoff guarantee and no result for singular kinetic matrices, material gradients, new constraints or modified couplings. Positive homogeneous G alone does not certify the spatial characteristics of a general multiplet.

## Prior art, relevance and judgments

[Langlois et al., equations 22–28](https://arxiv.org/pdf/0806.0336#page=4) cover general kinetic mixing and FLRW stress beyond a single traced kinetic invariant. [Arroja and Sasaki, equations 13–18](https://arxiv.org/pdf/1002.1376#page=2) separate the one-field propagation and adiabatic slopes. [Creminelli et al., §2 and equation 4.4](https://arxiv.org/pdf/0811.0827) exhibit freedom in the quadratic kinetic term at fixed history. [Barvinsky, Kolganov and Vikman](https://arxiv.org/pdf/2011.06521#page=12) discuss the matter dependence of reconstructed K. Internally [129](../../research/129-spectator-family.md) varies unforced environments and [232](../../research/232-axion-gauge-pressure.md) compares initial expansion rates. I found no corresponding forced relational receiver coefficient in these sources. Retain the result because even allowing every nonzero harmonic to change leaves this obstruction for the specified local fields. P3 remains open.

- **Empirical viability remains open** against flat ΛCDM. The matched background is stipulated. No calibrated experiment or accessible short-duration regime is established.
- **Predictive superiority is unsupported.** The registered ordinary source distinguishes these equations in principle. No withheld observation selects a response. The proof says nothing about a discrepancy in spontaneous growing modes.
- **Explanatory superiority is unsupported.** Einstein gravity, torus, ordinary rods and clock, periods, rates, potentials and retarded preparation are shared. The compact law supplies a volume constraint, rolling charge and winding calibration. Local multiplets supply their kinetic and potential functions and prepared orbit. GR given the same compact constraint and sector recovers the response. Failure of an unconstrained replacement to reproduce it derives neither dark scale nor any input of ΛCDM.

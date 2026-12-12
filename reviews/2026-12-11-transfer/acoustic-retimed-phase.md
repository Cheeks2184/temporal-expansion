# LV2/P4 · Independent review of the calibrated phase

I reviewed [537](../../research/537-acoustic-retimed-phase.md) and its [interval code](../../experiments/acoustic_retimed_phase.py) at `57ff9d191d2656ee4d14f35d4f899623f40923a1` against the [registration at 95c44d9](../../predictions/acoustic-retimed-phase.md). Assignment was independent challenge by GPT-6.3 Astra at high effort. All arithmetic ran single-threaded.

**Pass.** The registered 1% test survives over the full positive budget including zero. The comparator needs the supplied constant β, the harmonic and both endpoint maps. [536](../../research/536-acoustic-uniform-objection.md) still rules out the coefficient-independent free rotation. Keep 537 as a conditional proved-math and computed supporting corollary. LV2/P4 remains open. No formal proof or observational test was performed.

## Action and endpoint challenge

Undoing only the base boundary integration in [534](../../research/534-acoustic-phase-band.md) gives the flux equation

    (m Z² π′)′ + Z²(k² − 3a²Ḣ)π = 0.

The flux becomes J²π_ν with J²=√m Z². Multiplying the equation by √m gives the same weight J² on the second term. Thus Y=Jπ has potential J_νν/J+3a²Ḣ. Using d/dν=√m H_s d/dN gives (ln(√m H_s))_N=4−n−3x+gL/2. The derivative of w is 3x_N+[g(1−g)L²−3g x_N]/4. Both the mass sign and absence of a further m on Ḣ check out.

The boundary term matters for comparison. In the old coordinates p=mZπ′+lU, so

    Y_ν = m^(−1/4) p + m^(3/4) [g l + (ln m)′/4] U.

Upon normalization the second coefficient is divided by k. The resulting map T is symplectic in two dimensions and reduces to the identity at zero β. At maximum β, r=(425/69)a⁻⁸√(0.85/x) decreases since L=−5−3x. Hence 1≤m<7.16. The diagonal plus shear norm bound for T and its inverse is at most 7.16^(1/4)+7.16^(3/4)·6/2100 < 1.649. The difference from T₂⁻¹ R(kΔν) T₁ in the original normalized coordinates costs at most the product of the two norms. This compares identical initial canonical vectors, with no assumption of identical velocities across β.

## Arithmetic and independent bound

After removing the rotation the perturbation has spectral norm |V|/k. Integration against dν=c da/(a²H√m) reproduces I in 537. Ordered integration gives exp(I)−1≤I/(1−I) for I<1. The rational implementation uses all four multiplication corners, reverses positive reciprocal endpoints, and uses floor(sqrt(floor(S²v))) for the lower root with one extra unit for the upper root at S=10¹⁰. All denominators stay positive. The delay lower integrand is nonnegative since the lower root of m is at least one. Truncation toward zero is therefore safe for the delay. The added unit on the error rounds up even at an integer. Summing before maximizing is valid for constant β.

Running `python3 -B -m experiments.acoustic_retimed_phase` reproduced I ceilings 0.001757808961125 and 0.00074242050278125. The fine ceiling gives I/(1−I)=23757456089/31976242543911 < 0.000743. Even using 1.66 twice gives less than 0.002048. The fine lower bound for k(Δσ−Δν) at β=10⁻⁸ M² is 54588297107877637/32000000000000 radians.

I independently eliminated the β partition. With H in H₀ units and ρ in M²H₀² units, expanding the potential gives

    V/(m H_s²) = P − gD − g²(5+3x)²/16,
    P = 5−3x+18x²−(1+6x)n,
    D = [15+21x+36x²−(5+15x)n]/4.

Here P≥1.5 and D>0 by 0≤n≤1.5. For reproducibility, on each of 32 equal cells [a,b] let X=x(a), y=x(b), A=m(a) and B=m(b) at maximum β, G=1−1/A. Both H and x decrease. Bound n below by u=max(0,(3−Xρ(a)/H(b)²)/2) and above by v=min(1.5,(3−yρ(b)/H(a)²)/2). Set

    p = max(1.5, 5−3X+18y²−(1+6X)v),
    d = [15+21X+36X²−(5+15y)u]/4,
    q = max(P(X,u), P(y,u), Gd+G²(5+3X)²/16−p).

Convexity in x at fixed u bounds the positive side. The last term bounds the negative side. I used q√A H(a)/(15000√y) above for the error integrand and 15000√y(1−1/√B)/(b²H(a)) below for the delay. With rational arithmetic, enclosing each root by its floor and successor at scale 10¹⁶, then rounding the two integrands similarly outwards, the sums divided by 32 give

    I ≤ 199786653698364/(32·10¹⁶) < 0.000625,
    k(Δσ−Δν) ≥ 553651413617507376546/(32·10¹⁶) > 1730.

These are independent checks, with no need to tighten the published thresholds. The reported delay is the unwrapped reference phase difference. Even for the exact transformed trajectory the discrepancy from its rotation is at most arcsin(0.000744) radians for any nonzero input, since the same error disk applies to every prefix and excludes the origin. This cannot establish a large final separation modulo 2π or a measured arrival delay.

## Prior art, relevance and judgments

[NIST DLMF 1.13.26–31](https://dlmf.nist.gov/1.13.viii) gives the Liouville transformation with weights mZ² and Z² here. [Khoury and Piazza, Eqs. 2.1–2.4](https://arxiv.org/pdf/0811.3633#page=5) use sound-horizon time and a canonical field for cosmological perturbations. [Baake and Schlägel, Theorem 1](https://arxiv.org/pdf/1011.1775#page=4) give the ordered-integral majorant. The useful specialization is the finite, uniform transfer certificate with endpoint conversion. Because m depends on k, ν is a mode-dependent integration variable. This construction supplies no universal matter clock.

- **Empirical viability remains open** against flat ΛCDM. The prescribed background, cutoff and single quadratic insertion omit metric feedback, other operators and an instrument. Large r is admissible in this exact equation while perturbative control of a physical derivative expansion still needs evidence.
- **Predictive superiority is unsupported.** No observation was withheld or scored. A scalar with the identical quadratic action and preparation ties exactly. Flat ΛCDM has no corresponding rolling oscillator.
- **Explanatory superiority is unsupported for this step.** Given the same expansion, mode and boundary preparation, the restricted branch supplies Z and c from its chosen volume law and sector. A scalar given those functions and the same β recovers the entire result. Retiming derives neither β nor a bound on the omitted terms. A physical calibration with uncertainties propagated through the secular phase and endpoint maps would change the assessment of control.

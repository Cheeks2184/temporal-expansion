# 534 · A simultaneous phase and interaction window on a finite interval

**LV2/P4.** [Registration 838ffa0](../predictions/acoustic-phase-band.md). Prescribe the rounded flat history of [172](172-restricted-future-window.md) over 1≤a≤2 with H₀=1.44×10⁻³³ eV, M=2.435×10²⁷ eV, x=c²=17/(17+3a⁶), ρ=2.07 M²H₀² c/√0.85 and H²/H₀²=0.31/a³+0.69 c/√0.85. The ordinary component supplies only the background. Work with a nonzero harmonic k=15000 H₀ supported by the torus and a proper momentum cutoff above k=2.16×10⁻²⁹ eV. Adopt only the acceleration insertion of [423](423-clock-acceleration-matching.md) and the regular derivative diagnostic of [533](533-clock-derivative-monopole.md). The coefficient and momentum reach are hypotheses.

## Comparing finite transfers

In the [inverse clock variable](530-expanding-clock-hessian.md), uᵢ=∂ᵢπ and the acceleration is ∂ᵢπ̇ at first order on this external metric. Thus the extra term multiplies π̇² by an additional r=βx(k/a)²/F, F=ρ(1−x), relative to its original coefficient. Take acoustic conformal time dσ=c dt/a, prime=d/dσ, Z=a√(F/c), U=Zπ and l=Z′/Z=(aH/c)(1+3x). This Z includes a scale factor relative to the proper-time normalization of 530. After a boundary integration on the base action the mode Lagrangian is

    2L=U′²−(k²−P)U² + r(U′−lU)²,
    P=(a/c)²[(1+6x)Ḣ+(5−3x+18x²)H²].

Indeed P=Z″/Z+3a²Ḣ. The canonical momentum is p=U′+r(U′−lU). For 1+r>0 the Hamiltonian is the free oscillator plus

    −P U²/2 − r(p−lU)²/[2(1+r)].

Compare the exact propagator in (√k U,p/√k) with free rotation through kΔσ using identical initial canonical coordinates. In that basis the two perturbations of the Hamiltonian matrix are rank one. Their spectral norms, unchanged by the symplectic rotation generator and the free interaction-picture rotations, give

    I=∫ [ |P|/k + k |r/(1+r)| (1+l²/k²) ] dσ,
    ‖transfer−rotation‖₂ ≤ exp(I)−1.

This follows by iterating the integral equation and bounding the ordered integrals by Iⁿ/n!. It controls both amplitude and accumulated phase in this norm. Equal initial physical velocities would require transforming the momentum at the endpoints.

## Signed budgets

Throughout this interval 17/209≤x≤0.85, 0.285<c<0.923, 0.5<H/H₀≤1 and F/(M²H₀²)>0.30. For F the sole interior extremum of √x(1−x) is a maximum. The first coarse estimate c>0.28 and c₀<0.93 did not certify H/H₀>0.5. The sharper rational endpoints above do. The dust and rolling pressures give 0≤−Ḣ/H²≤1.5, so |P|≤20(aH/c)². With ω=ck/a, H/ω≤1/2100 and ω/H≤30000. Also E₀⁴=(6π/5)ρc⁵ exceeds (10k)⁴ throughout by the mass hierarchy M/H₀>10⁶⁰. These are per-mode diagnostic scales.

For |β|≤10⁻¹⁶ M², |r|≤6.375×10⁻⁸. Substituting k dσ=(ω/H)d ln a and ln 2<0.7 gives I≤0.006667+0.001339. The [rational replay](../experiments/acoustic_phase_band.py) gives exp(I)−1≤I/(1−I)<0.008071 using unrounded bounds. Thus a common mode passes all three screens. For β=−10⁻⁸ M² at a=1 the same k gives r≈−6.1594. The isolated quadratic model loses kinetic positivity there. This refutes extending this mode guarantee to the whole larger interval. It does not rule out another k or predict a physical ghost in an EFT extrapolated past its derivative range.

**Judgments.** Conditional proved-math supporting corollary with an arithmetic replay. No data bound β here. The construction covers a finite phase interval on a prescribed background with an assumed momentum cutoff and single additional coefficient. It excludes dynamical gravity, nonlinear clustering, other operators and the asymptotic future. A scalar with identical reduced mode functions ties the transfer. No empirical advantage or explanation of the required coefficient follows.

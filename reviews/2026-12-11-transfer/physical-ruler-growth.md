# Independent review of the physical ruler and finite-mode comparison

**LV3/O1 and LV2/P2 · 2026-12-11 · GPT-6.3 Astra, high effort.** Accept [512](../../research/512-physical-ruler-growth.md) and [513](../../research/513-finite-mode-copy.md) as conditional proved-math supporting corollaries, with computed calibration shifts. I examined working drafts on 952082e5abfcf4aa3c835a40d95965d41f8fc81d, SHA-256 prefixes `e8be4b7b4eb0` and `d062b0a9e43a`, against the [protocol](../../predictions/annular-growth-copy.md) and [109](../../research/109-finite-growth.md). I used one numerical thread and no survey data. The exact obstruction is retrospective. The large-k result covers a specified forced solution. **The protocol's adiabatic origin remains open.** Neither gate closes.

## Can dimensional calibration break the copy?

For the [510 reconstruction](../../research/510-free-ruler-copy.md), the same comoving drag ruler in Mpc requires H₀* = H₀/L. Then H* = H throughout 0.295 ≤ z ≤ 2.33. The integral condition at the lower boundary fixes χ*(0.295) = χ(0.295) in Mpc. Integrating the common derivative c/H gives equality for every endpoint in the band. In flat geometry D_A(z₁,z₂) = [χ(z₂)−χ(z₁)]/(1+z₂) for z₂ > z₁, including z₁ = 0. The integrands inside the gap can differ. There is no guarantee of equality for general endpoints there.

Independently, the matched local scalar enthalpy gives m* = 1−(1−m)y(2−y). Using the rounded rolling pairs from [132](../../research/132-induced-distances.md), decimal arithmetic gives

| Calibration | m* | L = √(m*/m) | 100(1/L−1) | 100(L²−1) |
| --- | ---: | ---: | ---: | ---: |
| Shared | 0.332620778566416 | 1.0407051624 | −3.91130590 | 8.30672351 |
| Split | 0.304376485191680 | 1.0059273885 | −0.58924616 | 1.18899109 |

The critical density today scales as L⁻². The physical dust density at a given a is unchanged, even today, since m*H₀*² = mH₀². The total density and pressure agree on the band by the flat Friedmann equations and equality of H and its derivative. The local ratios from [508](../../research/508-annular-canonical-transfer.md) survive rescaling each preparation in its own critical units. Equal dimensional launch geometry or equal present dark density would be a stronger, failed requirement.

With D and D′ matched at z = 2.33 for each comoving k in Mpc⁻¹, the smooth linear dust ODE is identical. In the **Newtonian subhorizon approximation**, ∇ₓ·v = −aHD′ uses a comoving gradient and physical peculiar velocity. For a proper gradient the answer is −HD′. This velocity is longitudinal for scalar modes and uniquely reconstructed at k ≠ 0. In exact synchronous dust coordinates the dust coordinate velocity vanishes. The Newtonian-gauge relativistic continuity equation also has a metric derivative, so the simple velocity formula must stay in 512's approximation.

The dimensionless potential obeys −k²Φ = 3mH₀²D/(2ac²). The physical trace-free tidal tensor uses two proper spatial derivatives, hence the common factor k²/a² with angular projection and c² for acceleration per length. An isolated thin plane has the same projected mass and critical surface density for band endpoints. A whole light cone includes foregrounds. Fixed-Mpc smoothing requires matching the initial statistics on the full support of the window and controlling the approximation there. A top hat has no strict Fourier cutoff.

The radius 8/h in Mpc increases by L. No universal multiplicative change of σ₈ follows. For finite nonzero f, the ideal E_G changes by L² in the two native conventions while H₀²E_G stays fixed. The same fiducial reduction of identical fields agrees. An external H₀ measurement adds information. For comoving emitters, c ż/(1+z) differs by c(H₀*−H₀) per observer proper time. One free intercept common **across redshifts**, profiled for each hypothesis, projects this out. A known offset or an identical fixed offset imposed on both predictions leaves the difference intact.

## Attempt to keep the two rest responses equal

In 109's dust slicing the scalar rest contrasts are δρₓ,rest/ρₓ = uC and δpₓ,rest/ρₓ = usC. In the dust frame the pressure is u(sC−3gV) in the same units. From S′ and V′ I recover V′ = −TV+sC and C′ = P−(q²+3T)V+3gC. Since q′ = −jq and T+j = 1, W = qV obeys 513's equation. Here W is a velocity variable, distinct from the normalized Weyl transfer denoted W in 109.

Common Newtonian potentials on an open interval fix the total density, momentum and pressure by the two constraints and spatial trace. Subtraction of identical dust fixes the dark stress. Positive Xu fixes the dark velocity, and the change to dust slicing is common. Thus different s with equal rest pressure forces C = 0 throughout. This leaves a possible relative velocity, which cannot simply be discarded.

Specifically, P = (q²+3T)V, V′ = −TV. Differentiating the total enthalpy divided by the critical density gives T′ = (2T−3)T−9Xug/2. Inserting the candidate P into the dust equation leaves the left side minus the right side equal to −3M(D+3V)/2. Thus D = −3V. Differentiation gives P = 3TV, killing V for every q ≠ 0. All physical scalar perturbations vanish. This excludes common full histories even with freely adjusted acoustic data. It does not exclude coincident single-epoch readings, equality of a projection, or by itself equality of D alone. Keep the hypotheses explicit in any summary. Vacuum, zero dust, k = 0, other stresses or changed gravitational constraints need separate arguments.

## Uniform large-k check

Use 513's A and B evaluated on the reduced dust solution. With residual defined as derivative minus evolution right side, direct expansion gives

    R_C = 3TB/q⁴
    R_W = [B′+(1+3j)B + (3/2)Xu((1+3s)A−3(1+3g)P)]/q³
          − (9/2)Xu(1+3g)B/q⁵.

The apparent q⁻¹ term vanishes by sA = 3MD/2. I also checked the elimination and residual identities by exact rational substitutions at 12 interior background choices and both speeds, a regression check only. The reduced equations are closed because A′ uses P, and B′ needs at most the bounded reduced P′ and smooth background derivatives. V = W/q is O(k⁻²) on that branch, so both corrections to the dust forcing have this order.

For the exact error the fast block is skew with weight diag(s,1). Use absolute squares for complex modes. On the fixed compact interval s has a positive minimum, giving an equivalent norm N with N′ ≤ const·N + const·k⁻³ in the upper derivative sense. This yields the claimed uniform error given the prepared launch. It permits an O(k⁻³) acoustic remainder. An independent O(k⁻²) error in C at launch can already change the leading coefficient there. Absence of a primordial entropy mode has not been shown to give these endpoint data.

Dividing the direct source by MD away from zeros gives the rolling excess coefficient (3/2)Xu[1/(−w)−1] = 3Xu²/[2(−w)]. Its sign is correct. The expansion alone gives no useful numerical crossover, particularly when u is small. The dust response at the same order must enter a total Weyl comparison. No limit k → ∞ establishes physical linearity or EFT control at arbitrary momentum.

## Prior art, relevance and decisions

[Zhang et al.](https://arxiv.org/abs/0704.1932) give the lensing and velocity statistic. [Sánchez](https://arxiv.org/abs/2002.07829) discusses the changing smoothing scale. [Ballesteros and Lesgourgues](https://arxiv.org/abs/1004.5509) treat gauge, initial conditions and sound speed. [Sapone and Kunz, equations 17 and 23](https://arxiv.org/pdf/0909.0007#page=4) already obtain the small-scale pressure balance and inverse-square suppression in the matter-era approximation. [Von Marttens et al., §3.2.1](https://arxiv.org/abs/1911.02618) give related perturbative degeneracy conditions with interactions. The valuable additions here are the application to this calibrated gap construction, exclusion of the residual C = 0 solution and explicit error control for a time-dependent background and prepared branch. I would retain both notes without claiming priority for the general effect.

- **Empirical viability remains open.** The canonical copy and restricted model agree in the ideal smooth comparison with fixed incoming fields. The full linear histories differ. Neither result establishes absolute survey agreement or a discrepancy with ΛCDM.
- **Predictive superiority is unestablished.** The smooth tie is constructed. A finite-mode obstruction supplies no withheld measurement, covariance or accuracy threshold. A discriminating test needs justified incoming modes, the full response and calibrated projection.
- **Explanatory superiority is unsupported here.** Both assume flat Einstein gravity, minimally coupled dust, a physical ruler and incoming data. The rolling theory adds its volume constraint, charge and transition scale. Ordinary gravity with a canonical scalar can reproduce the smooth tie given the adjusted present fraction, field state, tailored potential and tuned gap integral. It cannot reproduce the full histories with unit rest speed. Giving a kinetic scalar the matched law and data of [108](../../research/108-mixed-modes.md) restores the linear tie at the expense of those inputs. No independent origin of the ruler, state or kinetic law follows.

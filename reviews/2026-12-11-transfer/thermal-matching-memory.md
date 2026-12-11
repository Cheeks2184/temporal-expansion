# Independent review of thermal memory at the midpoint

**LV2/P1–P2 · 2026-12-11 · GPT-6.3 Astra, high effort.** I checked the [registration](../../predictions/thermal-matching-memory.md) at `884d5fba8ad71da0864049cb687e0c416fcdbdb7` against the working [solver](../../experiments/thermal_matching_memory.py), [table](../../data/thermal-matching-memory.csv) and [474 reference](../../data/thermal-cold-seed.csv), SHA-256 prefixes `e3849c0b1c8d7205`, `340106d608bfd516` and `7ae2172760dc37e4`. The solver and table were unchanged when I read the working [478 derivation](../../research/478-thermal-matching-memory.md) at HEAD `0ddfc70fc1a7acda95f2918c645f5fc629eb71e9`. No sky vectors entered.

**Accept as a conditional computed supporting corollary.** The full radial monopole and dipole are the lowest tested cumulative projection meeting the restart budget in all six cases. At μ=+½ deleting the earlier thermal response or retaining only its monopole reverses the decision to keep the cold-driven channel in both fits.

## Independent derivation

Use N=ln a, B=a²H, ds=dN/B, g=3Ωcb/2, r=ρν,rest/ρcb and the Fourier convention exp(i k·x). Write C for the incremental cold density, h=δf/f₀ for the thermal change and Y=C+r⟨h⟩, all per A². Average over dw/2 for w=q̂·k̂ and q²f₀ dq normalized to unit weight. The cold seed X₀ already includes its own gravity and fixed external residual. Subtracting the seed history and using −k²Ψ=a²H²g(X₀+Y) for the driven potential gives

    C″ + (ln B)′ C′ = gY
    ∂N h + i(kq/mB)w h = −i(m/k)w (∂q ln f₀) gB (X₀+Y).

Here primes on C and B denote N derivatives. All differences start at zero at z=3. The factor gB=3ωcb(100/c)²/(2aH) has units Mpc⁻¹ and cancels the length in m/k or the flight time, with q and m in present temperature units. The sign follows from the force −ma²∇Ψ in s time acting on f₀. For f₀=1/(exp q+1), ∂q ln f₀=−expit(q).

At the fixed a⋆=√0.2 let b=s⋆−s(t), d=s(N)−s⋆, x=kqb/m and y=kqd/m. A kick at t contributes a factor ∂x exp(−iwx) before the split. Project onto Pℓ at fixed q and then stream by exp(−iwy). Since the angular average of Pℓ exp(−iwx) is (−i)^ℓ jℓ(x), the density weight for that kick is

    W_L = (m/k) ⟨(∂q ln f₀) Σ_{ℓ=0}^L (−1)^ℓ (2ℓ+1) jℓ′(x) jℓ(y)⟩q .

Only ℓ=0 survives at d=0. The complete sum before the radial average gives j₀′(x+y). With α=k(b+d)/m, integration by parts using ∂q[q²j₁(αq)]=αq²j₀(αq) gives W∞=(b+d)⟨j₀(x+y)⟩q, with positive sign. This identity is exact on [0,∞). The code's cut at 40 leaves an exponentially small surface term proportional to 40² f₀(40) j₁(40α). The split-density check alone cannot test the relative sign of the odd multipoles.

The free cold carry is C⋆+d B⋆C′⋆ = ∫pre gB Y(b+d) dt. Let J use the full thermal kernel and K its zero-dispersion limit. After the split,

    Y_L = C⋆ + d B⋆C′⋆ + r ∫pre gB (X₀+Y) W_L dt
          + Kpost Y_L + r Jpost (X₀+Y_L).

Deletion sets only W_L to zero. Each continuation responds to its own changed gravity. Reapplying K to X₀ or erasing the induced cold velocity would change the experiment. Both post-split kernels vanish on the diagonal, so the forward substitution is consistent.

The two ordered products of the distinct cosine modes with amplitudes A/2 and their conjugates give A²F₂ at the sum wave. F₂ is −31/112, 5/7 and 207/112 in angle order. Hence the reported fraction is A Y with A=0.2. The baryon and CDM transfers are mass weighted and normalized by their signed final values. The constant radial Jacobian cancels, and dividing the final energy density by the number-weighted mean Lorentz factor gives r=0.00458855 and 0.00460676 for vacuum and lapse respectively.

## Numerical challenge

With one numerical thread, patched CLASS binary SHA-256 prefix `9dd9bfdd6962c85f`, CAMB 2.0.5, NumPy 2.5.5 and SciPy 1.18.1, all 12 archived rows reproduced byte for byte in memory. Across both grids, the largest split monopole mismatch was below 3.46×10⁻¹⁹, full versus unsplit below 2.31×10⁻¹¹ and ℓ≤12 versus full below 7.62×10⁻¹⁶. The maximum 64→128 shift over all continuations was below 3.87×10⁻¹¹. The registered numerical controls pass.

I also integrated the two differential equations above directly on complex angular ordinates, using the same native background and cold transfers. At the midpoint I projected h(q,w) by numerical Legendre inner products, kept C and C′ intact and evolved the complete angular grid again for every continuation. This bypasses the Bessel derivatives, time map, sinc convolution and triangular quadrature. I used classical RK4 in N with 80 then 160 steps per half, Gauss–Laguerre on [0,∞) with 32 then 48 nodes weighted by q² expit(q), and 18 then 24 Gauss–Legendre directions. The maximum change was below 4.11×10⁻¹². All 48 fine final fractions agreed with the archived 128-panel results within 2.48×10⁻¹². This checks the odd-moment signs and later feedback independently of the density match.

| Thermal carry | Largest fine absolute error per incident wave | Cases above 0.000025 | Decisions changed at 0.00025 |
| --- | ---: | ---: | ---: |
| Deleted | 1.28720×10⁻⁴ | 4 | 2 |
| ℓ≤0 | 7.56785×10⁻⁵ | 4 | 2 |
| ℓ≤1 | 9.14560×10⁻⁶ | 0 | 0 |
| ℓ≤2 | 1.10115×10⁻⁶ | 0 | 0 |
| ℓ≤3 | 1.33230×10⁻⁷ | 0 | 0 |
| ℓ≤6 | 2.39180×10⁻¹⁰ | 0 | 0 |
| ℓ≤12 | 7.60080×10⁻¹⁶ | 0 | 0 |

At μ=0 both deletion and monopole fail the restart allowance without flipping the original decision. At μ=+½ the full responses are 0.000272316 and 0.000272561. The monopole gives 0.000196890 and 0.000196883. Including the dipole overshoots to 0.000281446 and 0.000281707, still within budget. The restart allowance alone exceeds the full positive-angle margins above 0.00025, so preservation follows from these actual errors and signs.

**Prior art and relevance.** [Shoji and Komatsu, Eqs. 38–44](https://arxiv.org/pdf/1003.0942) separate free propagation from forcing and display the alternating angular weights. [Ali-Haïmoud and Bird, §4.1](https://arxiv.org/pdf/1209.0461) propagate approximate thermal initial data in a gravitational response calculation. [Führer and Wong, §§3–4 and Appendix A.2](https://arxiv.org/pdf/1412.2764) give the mixed-species integral framework and initial multipole projection. The finite-budget reversal for this generated state merits recording. The transport identity is established prior art.

**Scope and judgments.** Empirical viability remains open for both fits. The test concerns a prescribed Newtonian cold history and an internal source allowance from z=3 to 0.25. Predictive superiority is untested. No withheld observable or power statistic entered. Explanatory superiority is unsupported. GR supplied the same expansion, material, abundance, force law, external seed and launch data reproduces the result. The successful projection retains two whole functions of q at one surface and then evolves unrestricted angular structure. It supplies neither a two-variable fluid closure nor a bound for other split times, incoming distributions, the other signed drivers or relativistic stress. Those extensions require separate control.

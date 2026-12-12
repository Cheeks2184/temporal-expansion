# Independent review of 659–660 · Gravity and equal initial compression

**LV2/P2 · GPT-6.3 Astra, high effort · examined `c3d9bbba2db32927d4dee6787f808374be073c4d`.** Accept [corrected 659](../../research/659-clock-solid-gravity.md) as conditional proved-math and [660](../../research/660-clock-solid-finite.md) as conditional computed, both supporting corollaries. I checked the [gravity](../../predictions/clock-solid-gravity.md) and [finite](../../predictions/clock-solid-finite.md) registrations. Failure of constraint propagation, a gauge displacement masquerading as growth, or disappearance of the finite response on imposing the Hamiltonian constraint independently would change this verdict. The original equation fails the first test. The correction passes all three.

## GR and material checks

Use 8πG=1/m². Put j=vQ−a²M Ẋ/k², so the **cosmic-time** mixed momentum component along the wave is k j sin(kx). The site velocity is opposite to the label velocity, and the scalar contributes −v∂ᵢQ. In conformal time the mixed component is divided by a, while η′=aη̇. Thus [Ma and Bertschinger, (21)–(22)](https://arxiv.org/pdf/astro-ph/9506072#page=10) give k²aη̇=a²k²j/(2am²), fixing both the sign and the factor of a² in the label term. Their time constraint uses δT⁰₀=−E. Eliminating η between that constraint and the spatial trace gives ḧ+2Hḣ=−(E+3p₁)/m².

The trace-free part of half the fractional label metric perturbation is (X−h/2−3η)(k̂ᵢk̂ⱼ−δᵢⱼ/3). Its axial stress is therefore Π=4μ(S−3η)/3. In Ma and Bertschinger's convention (ρ+p)σ=−Π. Direct differentiation using the label equation gives

    j̇+3Hj = K S+bQ+Π+v(Q̇+3HQ) = p₁+Π.

This recovers the traceless Einstein equation by subtracting the spatial trace from (21d). The pressure follows by varying nU_n−U+v²/2, so the bQ and 3HvQ terms add. The volume perturbation in the scalar equation has source −v ḣ/2. For R=Hḣ−2k²η/a²−E/m², energy conservation gives

    Ṙ+2HR = (k²/a²)(j/m²−2η̇).

With the old source at `4ff04e2` this leaves (1−a⁻²)k²j/(a²m²), even if R starts at zero. Matter conservation holds in either calculation. The correction restores compatibility of the Einstein equations with that conservation law.

Both site and dust number contrasts acquire the same time shift, so their difference X survives the gauge check. At fixed k the completed oscillator square subtracts (b²/Z₀)S², uniformly bounded by a constant times |Y|². The cross term in the energy derivative cancels the large forcing times Q̇. Since b/Z₀ and its first derivative are O(v), integration by parts controls both the endpoint and integral errors even for bounded oscillatory Q̇. This establishes the stated slow-variable limit without pointwise pressure convergence. The corrected η_s remains O(k⁻²) times X_s in that limit. Taking large k there, selecting a finite harmonic with slack, then taking v and ε small at that fixed harmonic is valid. There is no uniform cutoff claim.

## Numerical challenge

I replayed the [driver](../../experiments/clock_solid_finite.py) from the examined commit in memory with Python 3.12.3, NumPy 2.5.5 and SciPy 1.18.1, one numerical thread. Dividing only η̇ by a² restored the old cold result X=2662.83855093, normalized endpoint change 1.122×10⁻⁹ and maximum residual 0.05447855264. Endpoint convergence alone would have missed this failure. With the correction the worst residual across both tolerances on the registered 101 points was 8.45636×10⁻¹¹ and worst endpoint change 1.10588×10⁻⁹. Both pass 10⁻⁶.

For an independent check I integrated in proper time with Radau (relative 2×10⁻¹¹, absolute 2×10⁻¹⁴), evolving a until a=1. I used D=δ_m, u=Ḋ, J=a³j, r=a³Q̇ and imposed η algebraically at every step. In m=H₀=1 units the alternative equations are

    S=X+D,    η=−(a/k)²(Hu+E/2),    Ẋ=(k/a)²(vQ−J/a³)/M,
    u̇=(E+3p₁)/2−2Hu,    J̇=a³(p₁+Π),
    Q̇=r/a³,    ṙ=a³[vu−bS−(C+k²/a²)Q].

I used J₀=a₀³vQ₀, with the cold case omitting scalar forces. The largest difference from fine DOP853 divided by max(1, absolute fine endpoint) was 1.040×10⁻¹¹ for X and below 1.00×10⁻¹² for D.

| v/√W₀ | Preparation | X at a=1 | D at a=1 |
| --- | --- | ---: | ---: |
| cold limit | no clock | 2662.847673 | 0.90450017 |
| .003 | matched | 2397.207735 | 0.91380145 |
| .003 | Q=0 | 2344.718092 | 0.91570245 |
| .03 | matched | 75.752993 | 0.99548617 |
| .03 | Q=0 | 45.174751 | 0.99753945 |
| .3 | matched | 1.104308 | 1.00017078 |
| .3 | Q=0 | −0.032954 | 1.00019472 |

Here subscript zero denotes a=.95. I recover initial √C/H₀ of 1197.46666, 119.76718 and 12.18016. With c restored, k=150H₀/c≈0.050035 h/Mpc and the physical wavelength 2πa/k runs from 119.3 to 125.6 h⁻¹ Mpc. The matched launch adds −3HvQ=v² to M, giving unit dark density perturbation in enthalpy units. **Zero relative velocity refers to sites and dust.** The matched scalar carries momentum j₀=−v²/(3H), hence η̇₀≠0. Both preparations have X₀=0. The threshold measures |X| per unit common starting compression, never a ratio to X₀. Both slower cases clear ten for either launch. Neither fast case does.

## Prior art, relevance and judgments

[Battye and Moss, (54)–(57)](https://arxiv.org/pdf/astro-ph/0703744#page=9) already give synchronous elastic dynamics. In the cold limit use X=−kξˢ and zero perturbation of the material reference metric. Their formation metric need not equal the metric on this arbitrarily chosen launch slice. [Bean, Flanagan and Trodden](https://arxiv.org/abs/0709.1128v2) establish coupled adiabatic instability in a different tracking model. The useful contribution here is testing the [656 reconstruction](../../research/656-clock-driven-solid.md) with gravity, finite clock inertia and initially equal number contrasts. Keep the failed control. The general instability mechanism has prior art.

- **Empirical viability remains open** against flat ΛCDM. This is a linear response on one short late interval. Realized amplitudes, an admissible initial spectrum, nonlinear control and a cutoff covering the relevant frequencies are missing. Neither the compact model nor generic local media are excluded.
- **Predictive superiority is unsupported.** The registered threshold distinguishes these preparations and parameters internally. Neither ΛCDM nor the compact model has this site observable. A common gravitational or dust observable with specified primordial data would be needed for a predictive comparison.
- **Explanatory superiority is unsupported.** With GR and dust shared, an ordinary elastic medium and canonical scalar given the same reference structure, reconstructed potential, compression and shear laws, trajectory and perturbation data reproduce this response directly. These inputs supply the target history and extra degrees of freedom. No ΛCDM vacuum input or independent rolling calibration is derived.

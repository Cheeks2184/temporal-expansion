# 447. What can a mean radiation-energy allowance say about the incoming lepton mode?

**LV2/P1.** The [gravitating spectral calculation](445-gravitating-lepton-stress.md) gives a response per unit change in the squared chemical potential. The [registered question](../predictions/lepton-energy-amplitude.md) asks whether thermometry and a mean-energy limit bound an individual Fourier amplitude, even for a highly non-Gaussian field. Use one equilibrium neutrino–antineutrino pair in the relativistic limit and a uniform photon-temperature leaf with flat periodic volume. Hold the neutrino temperature fixed first, then allow a correlated change. Both cosmologies receive the identical radiation prescription. This calculation uses a synthetic allowance. [Equilibrium lepton density](https://arxiv.org/abs/astro-ph/0208055) · [Chemical-potential perturbations](https://arxiv.org/abs/1111.3810) · [Squared-field mechanism](https://arxiv.org/abs/astro-ph/9904231)

For a thermal pair the entropy per proper volume satisfies s/s₀=r³(1+Ax/2), where r=Tν/T₀. This follows from ∂P/∂T at fixed dimensional chemical potential and P=ρ/3. The compensated state below has s/s₀=1−Ax/4+O(x²). On a uniform photon leaf its relativistic density isocurvature vanishes while its entropy per photon varies. The preparation specifies this entropy through its occupations.

## Sharp fixed-temperature bound

Let x=ξ², ξ=μ/Tν, and 0≤x≤L. The relativistic energy relative to the uncharged pair at the same temperature is 1+C(x), where C(x)=A x+B x², A=30/(7π²) and B=15/(7π⁴). This follows by integrating q³[f(q−ξ)+f(q+ξ)] with f(q)=1/(1+exp q). Suppose the independently calibrated mean excess of this pair obeys ⟨C(x)⟩≤D. This is a physical restriction only if the reference temperature and contributions from other species are known. A weak pointwise amplitude cap is an additional assumption used to control the spectral expansion.

For a nonzero reciprocal vector on the periodic box let Xₖ=⟨(x−⟨x⟩)exp(−ik·r)⟩. The phase θ of the harmonic has uniform measure. For λ>0 put

    xλ(θ) = clip((cos θ/λ−A)/(2B), 0, L).

At λ=0 use L on the positive cosine half and zero on the negative half. If 0<D<C(L)/2 choose λ in (0,1/A) so that ⟨C(xλ)⟩=D. The cost decreases continuously and strictly from C(L)/2 to zero on this interval: a region of positive measure with interior occupancy changes for each interior λ. For D≥C(L)/2 take λ=0. At D=0 only x=0 almost everywhere is allowed. Then

    sup |Xₖ| = ⟨xλ cos θ⟩.

Indeed, rotate the phase so the Fourier integral is real. For any admissible field its value is bounded by λD+⟨max_{0≤z≤L}[z cos θ−λC(z)]⟩. Maximizing the concave integrand gives xλ. Choosing this field sets the imaginary part to zero and attains the dual bound by complementary slackness. This uses no Gaussianity, smoothness or chosen power spectrum. It is sharp over bounded measurable fields on this slice. Extra phase-space, smoothness or metric constraint conditions could narrow the physical class. The amplitude of the real Fourier pair is 2|Xₖ|. The maximizing field can carry many other harmonics; this is a single-coefficient bound. Neither a pointwise primordial power density on an infinite volume nor a stochastic confidence interval follows from it.

## Exact compensation when the temperature can vary

Keep the photon leaf and reference T₀ and impose Tν(r)=T₀[1+C(x(r))]^(-1/4). The pair then has exactly the reference relativistic energy **at every point** for any allowed field. At fixed physical momentum in units of T₀, its summed occupancy is

    f(q T₀/Tν−ξ) + f(q T₀/Tν+ξ)
      = 2f(q) + x [G(q)−(A/4)W(q)] + O(x²),
    G=f(1−f)(1−2f),    W=2qf(1−f).

Here A/4=15/(14π²) is precisely the matched projection of [note 434](434-lepton-shape-response.md). In CLASS fractional-distribution units divide the bracket by 2f. Thus a pair whose relativistic energy is uniform can prepare the very residual that sources massive stress later. For a smooth example choose ξ=ε cos(k·r/2) on a torus admitting k/2; the complex k coefficient of x is ε²/4, the signed charge averages to zero by translation through half a seed period, and the compensated energy excess vanishes exactly. This counterexample survives perfect knowledge of the mean energy. The separate temperature–composition relation is a physical preparation. Flavor equilibration, weak interactions, independent temperature or nucleosynthesis information could restrict it.

The fixed-temperature chemical perturbation itself also contains the matched thermal column. Its decomposition into that column and the residual gives the same leading x coefficient for the residual. A photon-event prediction for the *whole* fixed-temperature perturbation must add the thermal column with its constraints and matching. In the compensated example the residual is present directly at leading order. For finite mass on a finite launch surface its density is generally nonzero; exact cancellation above holds in the relativistic massless limit. Applying a unit response also needs the same launch metric and ordinary species, and a consistent treatment of the homogeneous shift and terms of order ξ⁴.

## Synthetic scale and checks

At L=0.01 and D=10⁻⁴ the multiplier is 2.2957074657. The maximum complex coefficient is 0.00022997549405 and the real harmonic amplitude is at most 0.00045995098811. Piecewise integration of the candidate and the dual support function agree within 3×10⁻¹⁹. Independent re-solution of the constraint on a 131,072-point uniform phase grid changes the complex coefficient by less than 3×10⁻¹⁸. These are numerical checks of the variational result. Under the specific linear propagation and launch of note 445, multiplying its finest a=0.1 reading by this real-harmonic limit gives a maximum absolute *residual-column contribution* of 7.33×10⁻⁹ in photon-slice massive density and 3.95×10⁻¹¹ in Weyl for κ=2, with corresponding values 7.35×10⁻⁹ and 3.96×10⁻¹¹ for ΛCDM (upper-rounded). These figures use each numerically computed transfer as given. They do not include its continuum error or the thermal column.

Direct infinite-range Fermi–Dirac quadrature at |ξ|=0.1, 0.05 and 0.025 gives compensated relative energy errors below 3×10⁻¹⁶. At 0.1 the temperature ratio is 0.998916806. Across q={0.5,1,3,6} the maximum difference between the exact occupation change divided by ξ² and G−(A/4)W is 1.5252×10⁻⁵, 3.8154×10⁻⁶ and 9.5402×10⁻⁷. The factor of four on halving ξ checks the leading spectral identification on those momenta. For |ξ|≤0.1 the derivatives required by the expansion have an exponentially decreasing tail times a polynomial in q, since the temperature stays bounded and positive. The actual evolved order-ξ⁴ observable would require its own transfer and metric calculation. Run [the synthetic check](../experiments/lepton_energy_amplitude.py) with `python -m experiments.lepton_energy_amplitude`, NumPy 2.5.5, SciPy 1.18.1 and one numerical thread.

**Judgments.** Conditional proved-math and computed illustration, supporting, corollary, [independently reviewed](../reviews/2026-12-10-transfer/gravitating-lepton-and-energy-budget.md). The allowance, cap and independent thermometry are supplied inputs. Empirical adequacy and predictive superiority on observed modes remain open. Equal-input GR inherits the extremal bound and the temperature-compensated state. Neither cosmology explains the preparation through this argument. To turn it into a physical thermal allowance, determine which temperature–charge correlations survive decoupling and whether a calibrated weak-rate or number-sensitive observable can constrain the energy-compensated direction. A second measurement of the identical relativistic energy cannot supply that information.

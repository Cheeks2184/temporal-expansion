# 452. Thermal refraction exposes the collisionless flavor null in a weak rate

**LV2/P1.** The [positive mass redistribution](451-lepton-mass-flavor-readout.md) is invisible to perfect electron spectra in vacuum with common relativistic streaming. Testing the leading charged-lepton refractive Hamiltonian removes that exact null in a static plasma. All six registered finite-window rate derivatives exceed 10⁻⁹ in magnitude. The signal depends on the prepared mass basis and on the observation time. This is a local operator calculation at three separate temperatures. [Registration](../predictions/lepton-refractive-readout.md) · [Akita and Yamaguchi, equations 6–10](https://arxiv.org/html/2005.07047)

## Rotation and readout

Use a fresh charge-symmetric bath at each T, with unperturbed electron and neutrino temperature T. In the mass basis set eᵢ=√wᵢ, P=eeᵀ, D=diag(0,Δm²₂₁,Δm²₃₁)/(2p), and H=D+V P. Use the normal-ordering parameters of the cited release (7.39×10⁻⁵ and 2.525×10⁻³ eV², sin²θ₁₂=0.310 and sin²θ₁₃=0.0224). The CP-conserving electron row can be made real. The common additive mass is immaterial to the commutator. Take V=−8√2 G_F p ρₑ₋₊/(3m_W²) as in that calculation, with ρₑ₋₊ the ideal finite-mass electron plus positron energy density. Omit the trace of the refractive potential, neutrino self-interactions, net charge asymmetry, collision integrals and evolution of this external bath. Both cosmologies share these choices.

Prepare the diagonal variation B=diag(w₂−w₃,w₃−w₁,w₁−w₂) times b times the finite H(q) shape of note 451 at ξ=0.1. Here H without a momentum argument denotes the matrix Hamiltonian. Equal neutrino and antineutrino preparations have equal electron populations in this charge-symmetric approximation. Per unit shape and spatial amplitude, the electron reading is C(t)=Tr[P exp(−iHt/ℏ) B exp(iHt/ℏ)]. Initially C(0)=C′(0)=0. A double commutator gives

    C″(0) = 2V Σᵢ wᵢ Bᵢᵢ Dᵢᵢ / ℏ².

Indeed [H,P]=[D,P] and the diagonal of [P,[D,P]] is 2wᵢ(⟨D⟩ₑ−Dᵢᵢ). The vacuum part of the double commutator has zero diagonal. The nonzero weighted mass sum and electron potential give curvature in the readout immediately, although the preparation has zero charge. Equal chemical potentials or a vacuum mass matrix alone cannot test this local effect.

Average C(t) with exp(−t/τ)/τ, τ=0.001 s. In the real energy basis the element with gap ΔE is weighted by 1/[1+(τΔE/ℏ)²]; the dephased comparison retains only the diagonal for the distinct eigenvalues here. Independently solving (Id+iτ[H,·]/ℏ) B̄=B gives the same finite-window readout to the registered 10⁻¹⁰ absolute tolerance at all nine tested momenta. At p=3T the finite readings are 0.1353420, 0.000709953 and 0.0000819510 at temperatures 3, 1 and 0.7 MeV. These multiply the signed momentum shape. One typical neutrino momentum cannot determine a rate derivative.

## Charged-current response

Insert the momentum-dependent electron occupation change in all initial and final neutrino factors of the [six Born rates](449-energy-compensated-weak-freezeout.md), including beta decay and inverse decay. Every term involves only one electron-flavor neutrino factor; taking the time mean commutes with the linear rate change. The readout below is ∂log λ/∂b at b=0. Rate normalization cancels. A single static perturbation amplitude is used for both rate directions.

| T (MeV) | n→p, 1 ms | p→n, 1 ms | n→p, dephased | p→n, dephased |
| ---: | ---: | ---: | ---: | ---: |
| 3.0 | +4.73415×10⁻⁶ | −6.71480×10⁻⁶ | +4.84465×10⁻⁶ | −6.65830×10⁻⁶ |
| 1.0 | −2.33666×10⁻⁶ | −4.92375×10⁻⁶ | −2.40732×10⁻⁶ | −5.07817×10⁻⁶ |
| 0.7 | −2.49597×10⁻⁷ | −7.18010×10⁻⁷ | −2.53378×10⁻⁷ | −7.29571×10⁻⁷ |

Doubling Gaussian quadrature order from 64 to 128 changes each derivative by less than 1.8×10⁻¹⁴. Turning off V restores the vacuum zero at every rate and window. The sign change of the forward rate across these separately prepared baths illustrates why a thermal history needs the signed transfer as a function of momentum and time.

**Reproduction and judgments.** Run [the driver](../experiments/lepton_refractive_readout.py) as `python -m experiments.lepton_refractive_readout` with NumPy 2.5.5, SciPy 1.18.1 and one numerical thread. Conditional, computed, supporting, corollary, pending independent review. The vacuum null fails the finite-window weak-rate screen for this preparation. The calculated derivatives are small; no observed sensitivity or abundance error budget is supplied by that numerical screen. General empirical adequacy and predictive performance remain open. Equal-input GR has identical matter evolution. The bath, finite momentum shape, masses and mixing, initial density matrix and time weighting supply the result. A single expanding-patch calculation with collisions, continuous flavor evolution and later massive readout is needed before using an inferred weak limit on any survey wavelength.

# Independent review of note 592 at 57cd99f5f339475108024ab027268af7667e7530

GPT-6.3 Astra, high effort. **LV2/P1 · Accept as conditional proved-math, supporting corollary.** I checked [592](../../research/592-clock-offset-gravity.md) against the [registration at c2e8302](../../predictions/clock-offset-gravity.md). A spurious constrained launch, an uncontrolled angular tail or either metric source exceeding 10⁻⁵ could break the inference from [591](../../research/591-clock-offset-forcing.md). I found none. The finite linear field-excursion result survives. A stronger inference about a monotone clock fails already on the initial slice.

## Conventions and constraint propagation

In conformal Newtonian coordinates with lapse Ψ, spatial potential Φ and Fourier convention exp(i k·x), [Ma and Bertschinger, Eqs. (22)–(23), (43), (46)–(50), (98)](https://arxiv.org/pdf/astro-ph/9506072v1) give δT⁰₀=−δρ, θν=3kF₁/4 and σν=F₂/2. The local square-root field has δT⁰ᵢ=−ρ_d v ∂ᵢZ/a in these coordinates. Thus its weighted momentum is +HvZ and its density perturbation divided by ρ_d is −λZ+vHU/G by varying V/√G. There is no linear scalar shear from this field. No inverse power of its small enthalpy is needed.

Dividing the traceless equation by k² gives 6fΩᵣσν/K²=3fT₂ exactly. Here Ωᵣ counts **all** radiation, and K²=Ωᵣu² follows from its separately conserved density. Eliminating Φ′+Ψ between energy and momentum gives

    Ωᵣ(δᵣ+4wᵣ) + Ω_m(δ_m+3w_m) + Ω_d(δ_d+3J_d) = −2K²Φ/3.

The middle term vanishes at launch. The displayed radiation choice in 592 follows, and Φ′ᵢ=−Ω_m/4−Ω_d+3Ω_d J_d/2. The independent initial Z,U already bound J_d here without assuming any subsequent forcing. This removes a possible circularity at bootstrap entry. Conservation and the linearized Bianchi identity apply to the Einstein residual because the background solves its equations. With momentum and traceless residuals zero, the spatial divergence equation reduces to ikᵢ times the isotropic spatial residual, forcing it to vanish for k≠0. The temporal divergence then gives a homogeneous first-order equation for the energy residual. The proof can therefore use energy for estimates while evolving momentum and slip. It never needs to reconstruct Φ by division of a near-cancellation by K².

## Infinite hierarchy and margins

The time conversion gives (ln ℋ)′=1−ε_H and u′=u. The dipole contribution to T₂′ is 2KF₁/(5u²)=(8/15)Ωᵣwν. The −2 diagonal on Tⱼ comes from u². For j≥3 put Xⱼ=Tⱼ/u. Its diagonal is −3, and the remaining forcing in each row is bounded by (K/u) max(|T₂|,u‖X‖∞). At ‖X‖∞≤.1 this is ≤.16. Integration from zero bounds the norm by .16/3<.1 independently of the number of moments. No supremum needs to be attained. The launch moments give a finite angular polynomial. Multiplication by −iKμ for direction cosine μ is bounded on continuous angular functions, with continuous monopole and dipole metric sources. Its projected solution agrees by uniqueness with the bounded sequence evolution for each finite nonzero k. This direction of the argument avoids assuming arbitrary bounded moment sequences are physical distributions.

I recomputed the following bounds on 10⁻¹⁰≤a≤10⁻⁶, 0<u_final≤.1, 0≤f≤1, using the [589 background](../../research/589-clock-local-offset.md) and the [591 initial box](../../predictions/clock-offset-forcing.md). Absent species can be omitted at either endpoint.

* L≤.01501, Ωᵣ≥.98499, ε_H≥1.96998. With A=5×10⁻⁶ the normalized forcing allowance is 2. The weight W≤√6.21<2.5. Also HS_Y≤1.003√.4 max[(2×10⁻⁸)⁵/10⁻²⁰,10⁻¹⁸]<6.35×10⁻¹⁹. Even using 10⁻¹⁷ instead, 66HS_Y[λ/H+|v|(2.5/G+3)]<4.1×10⁻³². The initial B correction is bounded by (2P/3)uᵢ²+50000aᵢ⁴×10⁻²⁹<Lᵢ.
* Inside the proposed box |Ψ|≤1+7.2L<1.109. Dust damping keeps |w_m|≤1, giving |δ_m|≤1.5+9L+u²/2<1.641. Radiation adds at most .4u² to the B error. The T₂ forcing in units L is ≤3.527 against 4.2. The narrowest velocity comparison gives 11.655 against at least 11.76 from damping plus envelope growth.
* Writing ΔΦ=Φ−P and ΔBᵣ=Bᵣ−B₀, the energy equation gives

      ΔΦ′+(1+2Ωᵣ)ΔΦ = S−2f/5 − (1−Ωᵣ) − K²Φ/3
                         − (ΩᵣΔBᵣ+Ω_mδ_m+Ω_dδ_d)/2.

  In particular the fraction deficit has coefficient one. The forcing is <7.259L against 3(2+2Ωᵣ)L>11.90L. Hence |Φ′|≤16.3L<.245. Restoring A gives |Ψ|<5.55×10⁻⁶ and |Φ′|<1.225×10⁻⁶. Both improve the assumed bounds, validating the use of 591 on every prefix and its final |δq|/L_t<.00167 against .01.

## Scope challenge

In physical units take d=2×10⁻⁸ and aᵢ=10⁻¹⁰. From 589, vᵢ≤2.41√r d aᵢ². The allowed amplitude of δvᵢ=HᵢUᵢ divided by vᵢ is at least 10⁻⁶(d/aᵢ)⁴/2.41>663. Thus even Zᵢ=0 and δvᵢ=−2vᵢ cos(k·x) fit the independent box, with the prescribed radiation correction. The sum of background and first-order normal derivative changes sign in space. This rules out inferring a uniform positive clock rate from these bounds. It is no counterexample to linear field excursion and makes no claim of nonlinear constraint existence. A clock interpretation would require a separate relative velocity and gradient margin.

## Prior art, relevance and judgments

Ma and Bertschinger give the leading radiation-era data and discuss finite-start constraint sensitivity in §8. [Bashinsky and Seljak](https://arxiv.org/abs/astro-ph/0310198v3) study derivative-free density variables and superhorizon free streaming. [494](../../research/494-collisionless-reset.md) already uses a bounded hierarchy for a different reset. Retain 592 for its explicit closure of the imposed metric bounds for the displaced local scalar. The leading launch is a finite choice and need not be an exact primordial growing mode. P1 remains open.

**Empirical viability.** This is an internal consistency test on one linear mode in a fixed ideal bath. There is no thermal evolution through changing species, measured initial covariance, stochastic sum or likelihood comparison with flat ΛCDM.

**Predictive superiority.** Equal-input GR with the same local scalar gives identical constrained evolution on this domain. No held-out advantage over flat ΛCDM follows. Nothing here transfers the displaced orbit to the compact theory.

**Explanatory superiority.** Unsupported. Both local descriptions use Einstein gravity, minimally coupled dust and radiation with fixed collisionless fraction, one rolling scalar with a spectator-dependent reconstructed potential and supplied dark scales, the bounded displaced branch, and specified scalar and angular data. Both derive the metric envelope from those inputs. Neither selects them, and a cosmological constant requires no independent scalar preparation.

# 403. Can direct metric exchange or the induced radiation beat cancel the early contact?

**LV2/P1.** Test the fixed quartet and radiation-era hierarchy of [note 401](401-early-tensor-exchange.md). A term of order H⁴/F in the canonically normalized mixed outgoing forcing could cancel the reconstructed contact. Start with conserved, locally massless scalar kinetic stresses in the early luminal limit, and then follow the first perfect-radiation response to their scalar metric. These restrictions isolate terms in the physical problem. Fully time-dependent constrained external states and all cubic forcings are a separate calculation.

### Conserved direct Einstein exchange

Freeze the background in a local matter frame with matter light speed one, ℏ=1 and signature −+++. Let E be the incident proper energy and use all-incoming null momenta. Take s=−(p₁+p₂)², t=−(p₁+p₃)², u=−(p₁+p₄)², with the physical outgoing legs crossed. The quartet gives (s,t,u)=(2,−1,−1)E². For a canonically normalized scalar the bilinear stress vertex is Jμν(p,q)=pμqν+pνqμ−ημν(p·q). Contracting with (p+q) gives zero on the two null mass shells, so longitudinal gauge terms drop out. With Einstein coefficient M_P²/2 and g=η+2h/M_P the source contraction in the s channel is

    J₁₂ : J₃₄ − tr(J₁₂)tr(J₃₄)/2
      = (t²+u²−s²)/2 = −tu.

Including all three pairings gives a direct massless-exchange magnitude |tu/s + su/t + st/u|/M_P² = (9/2)E²/M_P². This includes the scalar and vector constraints of the flat linearized metric between conserved sources. Adding the earlier TT result to this expression would count part of the exchange twice. The standard single-channel amplitude follows from the minimally coupled scalar vertex and trace-reversed propagator. [Alberte et al., Appendix B](https://doi.org/10.1103/PhysRevD.102.125023)

Relative to the fixed-history scalar contact 216H⁴/F, this direct term is h²F/(48 M_P² H²), h=E/H. It carries no inverse rolling enthalpy and cannot cancel the leading contact in the stated hierarchy. The null conserved source is a limit of the kinetic vertex. At finite rolling speed the scalar mixes with the background and an isolated flat kinetic vertex need not be conserved; inserting off-shell matter into this Ward identity would not prove a bound on that coupled mode.

### Radiation forced by that metric

Use the scalar Newtonian potentials Φ and Ψ, radiation fractional density δᵣ, and radiation curvature ζ=δᵣ/4−Φ. For an ideal irrotational radiation fluid, freeze proper wave number K and set Ω=K/√3. The leading local conservation equations give ζ″+Ω²ζ=−Ω²(Φ+Ψ), and θᵣ=−3ζ′, where primes are local matter-time derivatives and θᵣ is the velocity divergence. This step allows different potentials, including scalar anisotropic stress of the incident dark waves. The density and velocity being estimated are those in Newtonian gauge. [Ma and Bertschinger](https://arxiv.org/abs/astro-ph/9506072) · [Radiation-source derivation](254-radiation-beat-source.md)

Take zero incoming free acoustic data. For an incident potential (Φ+Ψ)=W(t) exp(−iωt), write A(t)=|W(0)|+|W(t)|+∫₀ᵗ|W′| du. The retarded sine integral gives a bound for both the curvature and its time derivative:

    max(|ζ(t)|, |ζ′(t)|/Ω)
       ≤ (Ω/2)[1/|ω−Ω|+1/|ω+Ω|] A(t).

Indeed, splitting the sine (or its derivative cosine) into two exponentials and integrating each envelope by parts gives the two endpoint terms and the variation. The coefficient is one for the static difference pairs; for the sum pair ω/Ω=√6 at the luminal endpoint it is √6/5. Even the static pairs can launch free sound during turn-on. A bound uniform in packet duration requires a uniformly bounded envelope variation, as for one smooth rise and fall. A phase modulation at the acoustic detuning can drive resonant growth and would increase A. This bound also requires the local frozen-coefficient and packet assumptions of note 401. It gives no propagation bound for free incoming radiation.

Consequently, if both incident scalar potentials and the envelope variation are O(U), then δᵣ and θᵣ/K are O(U) in this forced response. The change of radiation stress scales as ρᵣU. Substituting it back once into the linearized scalar Einstein constraints at hard K gives a change of potential O(ρᵣ U/(M_P²K²))=O((H/K)²U) in radiation domination. The density part follows from the Poisson constraint on the comoving perturbation; its momentum correction is O((H/K)ρᵣU). A perfect radiation fluid supplies no linear anisotropic stress. This is a first response to a prescribed metric and a first gravitational feedback estimate. A bound on a further iteration needs control of its time profile and any acoustic transient. In particular the incident pair detuning need not hold for the freely ringing radiation.

### Decision

Direct flat Einstein exchange between the two conserved kinetic vertices and this forced radiation response do not supply an equal-order cancellation. The physical three-input, one-output evolution also contains vertices linear in the rolling background, potential-derivative sources, first-order radiation dressing, and lapse and shift constraints with retarded data. The conclusions above do not bound their sum. Next solve for the outgoing dark response sourced by the background times the second-order dark solution, including the constraints and any acoustic transient in the external-state normalization. Control the scalar observables on a packet with E⁻¹≪Δτ≪(14H)⁻¹ and matching initial charges. Flat ΛCDM has no incoming dark wave of this type. A matched scalar in Einstein gravity has the same conserved-source exchange. Thermal-era empirical viability remains open; no new observation, predictive advantage or reduction of independent inputs follows.

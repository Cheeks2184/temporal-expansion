# Can two rolling compressions be prepared with independent directions of travel?

**LV2/D42.** To convert the frozen acoustic numerator of [note 263](263-moving-clock-acoustic-source.md) into a packet test, the incident dark density and its proper-time derivative must be selectable on the same compact slice. The previous [flat initial slice](202-crossing-clock-compressions.md) tied the expansion perturbation to the density and prepared a standing compression. Test instead a small conformal perturbation of the intrinsic metric at fixed physical volume, winding and charge. A solvability condition removing one of these two profiles would obstruct directional preparation. The conformal extrinsic-curvature split and the compatibility condition for translation fields are established. The new issue is compatibility with the globally normalized rolling source. [Holst, Maxwell and Mazzeo](https://arxiv.org/abs/1711.01042) · [Isenberg and Maxwell](https://arxiv.org/abs/2106.15027)

## A fixed torus with zero total momentum

Use a constant-clock leaf, metric signature −+++, K negative on an expanding homogeneous background and M²=1/(8πG). Take a flat reference torus of volume V with periodic coordinates of length dimension; ⟨·⟩ denotes its coordinate volume average. Impose inversion symmetry about the origin. Prescribe two independent small smooth even real scalar profiles f and σ of zero coordinate mean, respectively dimensionless and of inverse-length units. Pairs of packets centered away from the origin can have locally arbitrary phases if accompanied by their inversion partners. For simplicity specify positive radiation of uniform physical rest density e, initially at rest relative to the clock normal n. Both material momentum densities vanish pointwise. This choice fixes radiation on the leaf and does not by itself isolate its incoming acoustic modes.

Use a conformally flat metric γ=ψ⁴δ. Set ψ=(1+v)/⟨(1+v)⁶⟩¹ᐟ⁶ for an even mean-zero function v near zero. Then the proper volume is exactly V. Prescribe winding W>0 and choose the physical label density

    s = (W/V)[1+f−⟨ψ⁶f⟩].

It is positive for small profiles and ∫s dVγ=W. A spatial label map exists by the [volume-form construction](175-compact-scalar-lift.md), applied to sψ⁶ in these coordinates. With positive charge Q and calibrations A,b, the initial fields are

    N²=A+b²s²,     λ=−b²Q / ∫(N²/s)dVγ,     ρ=−λ N/(b²s),     p=λs/N.

Here p=λs/N is the isotropic pressure, giving p/ρ=−b²s²/N². The algebraic initial charge and winding constraints hold for every allowed ψ. At f=0 and fixed V all these scalars are spatially constant and independent of v. In particular a conformal-factor variation cannot introduce a spurious density mass term in the homogeneous linearized constraint.

Set τ=tr K=−3H+σ, with one unknown constant H near H₀=√[(e+ρ₀)/(3M²)]. Use Kⁱʲ=ψ⁻¹⁰(LZ)ⁱʲ+γⁱʲτ/3, where (LZ)ᵢⱼ=∂ᵢZⱼ+∂ⱼZᵢ−(2/3)δᵢⱼ∂·Z in the reference metric. No free transverse traceless tensor is prescribed. The momentum and Hamiltonian constraints reduce to

    ΔZ + (1/3)grad div Z = (2/3)ψ⁶ grad σ,
    −8ψ⁻⁵Δψ + (2/3)τ² − ψ⁻¹²|LZ|² = 2(e+ρ)/M².

The first source is odd, including at finite amplitude. Its coordinate integral vanishes exactly, as the three translations require. On odd periodic vector fields the operator is invertible: its Fourier eigenvalues at nonzero k are −|k|² and −4|k|²/3, with the constant kernel excluded by parity. At v=Z=σ=f=0 the derivative of the full system in the unknowns is this vector operator and the scalar map

    (δv,δH) ↦ −8Δδv + 12H₀ δH.

The latter spans all even scalars. Poisson inversion gives the nonconstant part and the expansion constant gives the mean. Work, for example, in periodic C²˒ᵅ for Z and v and C⁰˒ᵅ for the equation residuals, with σ in C¹˒ᵅ, f in C⁰˒ᵅ, 0<α<1. The nonlocal integrals are smooth at positive s,ψ. The implicit function theorem yields exact nearby data on each fixed torus in this ansatz, smooth for smooth profiles by elliptic regularity. This local uniqueness concerns the stated choice of free tensor and conformal metric only. Its amplitude neighborhood can depend on the wavelength and box.

## What can be launched

At first order the zero means imply δλ=δH=0. Let s₀=W/V. Differentiating ρ(s) at fixed λ gives

    δρ = −ρ₀ A/N₀² f.

The coefficient is nonzero on the regular branch. Since the dark perfect-fluid velocity is the clock normal, its separate conservation gives n·∇ρ=(ρ+p)τ. At first order,

    δ(n·∇ρ) = (ρ₀+p₀)σ − 3H₀ δ(ρ+p).

The perturbation δ(ρ+p) is fixed by f and has zero mean. Positive rolling enthalpy makes the map from (f,σ) onto the two even, zero-mean physical density profiles triangular and invertible. These are proper density and its normal derivative on the identified clock leaf. Later evolution and the normalization of a canonical field are separate questions.

For example choose initially separated real envelopes centered at two points and modulate them at integer wavevectors parallel to (4,3,0) and (2,0,0). On each local lobe prescribe a density profile F and a leading incoming derivative −c k̂·grad F in the matter orthonormal frame, reflecting both scalar profiles at the distinct mirror lobes. Subtract their means if necessary or start with compensated envelopes. At linear order reference and proper spatial derivatives on the perturbation agree since the background is flat with ψ=1. These data select the desired direction at leading geometric-optics order when the wavelength is much smaller than the envelope width. The mirror travels the opposite way. The profiles can be placed so the desired incident rays cross before a periodic return. The quadratic elliptic corrections above make a compact preparation available without a freely added gravitational wave or a compensating radiation boost.

**Decision and qualifications.** This resolves an initial-constraint obstacle for independent density and compression-rate data at finite wave number. It does not establish a nonzero outgoing radiation amplitude. The elliptic solution can have tails. Uniform untilted radiation in clock slicing is a physical preparation, while zero *free incoming acoustic amplitude* in the forced, gauge-completed readout requires a further matching calculation. A finite-overlap experiment must control this homogeneous acoustic solution, keep the mixed two-amplitude subtraction, normalize the packets, and bound detuning and dynamics before the first periodic return. Neither a high-frequency uniform existence interval nor an observational prediction follows from fixed-torus implicit-function existence. GR with the same constrained material and initial data has the same result. No empirical adequacy, predictive superiority over ΛCDM or new scale derivation follows.

## An initial radiation check

The [independent packet referee](../reviews/2026-12-09-transfer/travelling-compression-data.md) confirms the constraints and gives the initial acoustic readout. More explicitly δρ=−(ρ₀+p₀)f and δ(ρ+p)=(1+c²)δρ, with c²=b²s₀²/N₀². The two prescribed profiles may both be smooth. In the stated Hölder spaces the inverse also requires δ(n·∇ρ)+3H₀(1+c²)δρ to have the regularity of σ.

Normalize a=1 at launch and use a nonzero scalar Fourier mode of proper wave number k there. Let ζ be curvature on a uniform radiation density slice and use conformal time for its prime. Initially uniform untilted radiation gives ζ₀=2δv, where −8Δδv=2δρ/M²+4H₀σ, and ζ₀′=σ/3. Thus a directional preparation can carry incoming radiation sound even with an initially uniform thermometer reading. The normal momentum and energy constraints also admit small changes of the physical radiation preparation. Write d for its rest-density perturbation and ∇U for its velocity relative to n, and set hᵣ=4e/3. At first order the changes in the readings obey

    ζ−ζ₀ = [1/(4e)+1/(2M²k²)] d,
    3ζ′−σ = [k²+3hᵣ/(2M²)] U.

For example these follow directly in a conformally flat spatial gauge: the longitudinal shift is 2∇z with 2Δz=σ+3hᵣU/(2M²), and radiation conservation gives 3ζ′=div(2∇z−∇U). The Hamiltonian source acquires 2d/M². Positive coefficients permit both initial readings to be matched to a specified coupled dark incoming solution at every k>0. Reflection-even d,U preserve momentum compatibility. An explicit retarded or adiabatic incoming prescription over the packet bandwidth and propagation of the mixed quadratic data are needed to turn this initial matching into an outgoing amplitude.

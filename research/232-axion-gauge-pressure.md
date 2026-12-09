# 232. Can a propagating axion and a coherent gauge field pass the pressure test?

**LV1/D47–D49.** The dynamical axion adds an independent state variable to [note 229](229-coherent-gauge-volume.md). Its exchange of energy with a coherent gauge field is a published mechanism for slow evolution of a steep potential. Test its exact equations at a finite initial material volume, with the same dark preparation and two independently chosen positive radiation densities. If the ordinary expansion changes, can the subsequent pressure still be the same prescribed function of volume? This test requires neither early radiation domination nor an identification of the measured clock with the axion. [Adshead and Wyman, equations 1–6](https://arxiv.org/pdf/1202.2366v2)

### Pressure response to two expansion rates

Take flat Einstein cosmology with material proper time, homogeneous positive-kinetic axion χ and isotropic SU(2) gauge field. Fix a comoving unit cell of proper volume V=a³, and write its spatial connection as q δᵃᵢ. Thus e=q̇/a and m=gq²/a² in a fixed triad convention. Natural units c=ℏ=1 are used throughout. For a general smooth potential U and a topological term V c(χ) e m, the reduced action has Lagrangian

    (3a/2) q̇² − 3g²q⁴/(2a) + Vχ̇²/2 − VU(χ) + g c(χ)q² q̇.

The arbitrary function includes the axionic linear coupling locally. A periodic axion needs a globally compatible identification of the coupling. All comparisons below are in a single local patch. The Legendre transform in the dark variables gives the proper-time cell energy

    H_d = G V^(−1/3) + J V^(−1) + VU(χ),
    G = [p_q−g c(χ)q²]²/6 + 3g²q⁴/2,       J = p_χ²/2.

On a common V slice fixing z=(q,p_q,χ,p_χ) is equivalent to fixing the same signed triad amplitude and electric field, axion phase and proper velocity, up to a common gauge choice. The Hamiltonian is invariant under the induced momentum shift from changing a total-derivative convention. Radiation couples only through gravity. The metric pressure is p=−∂_V H_d at fixed z; the minimal homogeneous action has no time derivative of the metric in these variables. Its evolution on an expanding history is

    dp/dV = −∂²_V H_d + {p,H_d}/(3HV),

where the Poisson bracket uses only the dark pairs. If two different H at the same V and z yield the same specified pressure slope, subtracting the equations forces {p,H_d}=0 at that point. This removes all possibilities of compensating by a specially chosen local force from the potential or topological interaction. What remains has a definite sign,

    dp/dV = −4G/(9 V^(7/3)) − 2J/V³ ≤ 0.

At any matching positive enthalpy at least one square is nonzero. In contrast, the restricted pressure p_κ=−Cb²/(AV²+b²)^(3/2) has dp_κ/dV=3ACb²V/(AV²+b²)^(5/2)>0 at every finite positive V. The pressures can agree initially, but their volume slopes cannot agree on both expanding histories. A constant vacuum term changes the level alone. This conclusion already holds for two isolated radiation abundances with the identical incoming state. With a different dark preparation the Poisson bracket and the squared terms can change, so the subtraction no longer applies.

### Physical scope of the test

The general two-rate identity uses Hamiltonian pressure variation in canonical coordinates independent of the scale factor. Volume-dependent canonical transformations introduce expansion-dependent terms into the transformed evolution; holding their numerical coordinates fixed while varying the metric would change the pressure calculation. For an ordinary homogeneous canonical scalar with no gauge field the same sign follows by setting G=0. The negative pressure slope above is a response with the dark phase-space data held fixed after the bracket has been eliminated. It does not set the frequency or speed of a propagating wave. A solid with a gradient energy proportional to V^(1/3), for example, has a negative second derivative of its cell energy. It lies outside this convexity argument. [Separate test of isotropic elasticity](184-conserved-mixture.md)

The gauge coupling, gauge kinetic normalization, axion normalization, potential and its constant, topological coupling, axion period for a periodic model, and homogeneous physical preparation must be supplied. Field redefinitions trade a normalization for a change in couplings. A material clock readout would require its own calibration. GR with the identical action and same data inherits the same test. No observation enters and neither physical scale or vacuum cancellation is derived. A preparation selected dynamically on a radiation-dependent attractor would have to derive the required correlation from one fixed incoming prescription before the interval of comparison. This remains a separate test. The result places no bound on an arbitrary prescribed mismatch tolerance.

The [independent review](../reviews/2026-12-09-transfer/axion-pressure-and-restricted-supernovae.md) checks the canonical-coordinate change and constructs a radiation-correlated phase that matches the local pressure slope. Matching the full rolling interval by such a preparation remains open.

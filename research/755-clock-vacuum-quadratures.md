# 755 · The thermal alignment errors are conjugate

**LV2/P4.** [Protocol 6b3d4d9](../predictions/clock-vacuum-quadratures.md). Interpret [752's match](752-clock-vacuum-transfer.md) as a proposed sharp preparation of the outgoing linear mode. Test a finite set of nonzero harmonics with an irrotational barotropic thermometer. This is a reduced quantum model on the rolling side. No quantization of the topology change in kinetic phase space is assumed. For the role of added canonical modes in quantum channels see [Caruso et al.](https://arxiv.org/abs/1009.1108).

## The constraint reduction matters

Use [705's outgoing Hessian](705-clock-quartet-uncertainty.md) in spatially flat gauge, with the endpoint exact differential removed. Write L_i for each independent scalar pressure Lagrangian, Y_i its scalar, u_i its homogeneous proper rate, π_i=∂L_i/∂u_i the normal momentum per proper volume, and F_i=u_iπ_i=ρ_i+p_i>0. For the bath take an isentropic velocity potential with positive sound speed on the interval. Locally a barotropic pressure is representable by taking d ln u=dp/F so u L_u=F. The temperature is then a monotone function of the density. No independent relative baryon entropy is included.

At linear order spatial gradients make no contribution to the normal energy variation. The Legendre identity gives δρ_i=u_i δπ_i−L_{i,Y}δY_i. This already incorporates the lapse variation in δπ_i. The canonical momentum of the perturbation is the physical volume times δπ_i in a real basis orthonormal by spatial average. Indeed the scalar shift constraint fixes lapse without velocities, and elimination of lapse and shift adds no momentum from their implicit variations by stationarity. The spatial metric volume is unperturbed in this gauge. Thus, with V the proper box volume and ℏ=1, each real harmonic has

    w_i=H δY_i/u_i,     D_i=δρ_i/F_i,
    [w_i,D_j]=i δ_ij c_i,    c_i=H/(VF_i).

Here c_i denotes a commutator scale, not sound speed. Distinct species commute on this reduced slice. The two gauge-invariant errors are

    R=w_d+D_γ/3,      I=D_d+3w_d,      [R,I]=i c_d.

Indeed a time shift changes w and D in ratio 1 to −3. Restoring the metric in the density perturbation by replacing δπ with an uncorrected velocity would not implement the reduction. A sharp classical corner R=I=0 cannot hold in a normal state of this outgoing algebra. This excludes an operator prescription, without excluding a solution for the means.

## An explicit finite-precision preparation

For one real mode take an incoming bath pair (w₀,D₀) and one independent new pair (R,I) with commutator i c_d. Set

    D_γ=D₀,     w_γ=w₀−c_γ I/(3c_d),
    w_d=R−D₀/3,     D_d=I−3w_d.

These preserve the two species brackets and kill all cross brackets. In particular [w₀,−D₀/3] cancels [−c_γ I/(3c_d),R]. This is an invertible linear canonical map after the respective normalizations. A deterministic linear map of the incoming bath alone has insufficient rank to realize the two outgoing pairs. If the entire irreducible incoming algebra were carried over unchanged, a new commuting nontrivial pair would also need a larger representation. Even with an independent added pair, retaining w_γ=w₀ and D_γ=D₀ while using the displayed dark assignment fails the cross bracket. The displayed bath change has coefficient F_d/(3F_γ), very small at early times. For a given unmodified bath state already sufficiently narrow in D₀, a product preparation could instead give small errors without this particular map.

Take independent centered minimal Gaussian added pairs with equal variances c_d/2 for R and I. With both real quadratures present, the shell sum of squared basis functions at each point is the signed count n=132940. Both separate local rms errors are √(n c_d/2), optimal for their maximum by the filtered commutator. In [714's units](714-clock-quartet-survey-band.md) at a=10⁻⁸,

    n c_d = (1.501102·10⁻⁵/5) f ·10⁻²² (1+r a⁶)^(3/2),

to the precision of the supplied prefactor, since F_d=ρ⋆r a⁶/(1+r a⁶)^(3/2). For its prescribed f≤1.01, r=.178 and ρ⋆=2.72·10⁻¹¹ eV⁴ the rms is below 1.24·10⁻¹⁴, passing 10⁻¹¹. The prefactor varies inversely with ρ⋆r, so the bound is specific to that calibration. This is an absolute shell fluctuation, distinct from an error per unit incident seed. The two measurements are separate and the result gives no simultaneous precision for the unfiltered field.

**Judgments.** Conditional proved-math supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-vacuum-quadratures.md). The added state and correlation rule supply new physics if used as a transition prescription. The map has no derivation from [751's action](751-clock-vacuum-corner.md) and generally changes the bath velocity operator, so exact impulse-free matching as an operator has not been achieved. A dynamical source, energy and metric response, shorter modes and a continuum state remain open. A GR scalar with the same Hessian shares this cost. Flat ΛCDM needs no new rolling pair. No empirical, predictive or explanatory advantage follows.

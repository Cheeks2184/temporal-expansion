# Independent review of the full weak launch derivative

**LV2/P1 · 2026-12-11 · GPT-6.3 Astra, high effort.** I examined [registration 9b85de1](../../predictions/electron-pair-continuum.md), [480](../../research/480-neutral-pair-continuum.md), the working [charged integral](../../experiments/electron_pair_continuum.py) and [neutral bridge](../../experiments/neutral_native_bridge.py) (SHA-256 prefixes `f4d68d068cd6fb95` and `1e6a1803bc7860d5`). The neutral work entered f98a7ce during review. I used the pinned [FortEPiaNO source](https://bitbucket.org/ahep_cosmo/fortepiano_public/src/6cac851dcc8224693937dbf8d1cbd3367c26af53/sources/interactions.f90), one numerical thread and the supplied 40-node diagnostics. I checked the native central differences against the [archived 462 rows](../../data/exact-collision-launch.csv) without rebuilding the evolution solver.

I also replayed the default number projection after the working charged driver gained its optional argument (SHA-256 prefix `20e8fd76f0d2c2b0`). All nine rows matched the working CSV exactly as floats. The optional entropy projection is outside this review.

**Accept +0.110178 per e-fold** as a conditional computed supporting corollary for the charge-even, three-active, real-mixing 3 MeV launch of [481](../../research/481-electron-pair-continuum.md). A separate four-dimensional integral reproduces the result without the upstream angular functions or the proposed partitions. This resolves the initial sign left open by [462](../../research/462-exact-collision-launch.md). It gives no finite-time growth law.

## Normalization and the native sign

The native code divides each sector by y₁²x⁴/correction_GF_I, multiplies by collTermFactor, then applies overallFactor/√ρrad to their sum in equations.f90. The number measure cancels y₁² and x d/dx supplies one x. The real commutator contribution vanishes here. The trace-free preparation leaves the expansion unchanged at first order. Both sectors therefore use the same positive 0.03324608533064751 from the supplied launch, conditional on that radiation clock. The two charge populations would double both numerator and denominator. The neutral factor 1/4 and real matrix doubling give 1/2, versus 2 for the charged terms. In the continuum the charged p/E converts dp to dE exactly once. The grid denominator instead uses ΣwᵢHᵢ with the native number weights, and the three integration weights are wᵢ/yᵢ².

On the 40/30 grid I integrated the neutral angular polynomials independently of Fortran. With l=2 min yᵢ, q=|y₁−y₄|, t=y₁+y₂, they are l³(4q²/3+ql+l²/5) and l³(4t²/3−tl+l²/5). Positive y₄ implies triangle support for massless legs. I obtained elastic −0.0506107764763 and pair +0.0309390213375, hence −0.0196717551388 against the native −0.0196717552679. The reduced pair alone is +0.0309389350851. The large elastic residual survives on the product grid because reversal moves a generally unsampled fourth momentum into a sampled slot. The working electron replay gave +0.0148392096649185 against +0.0148392096650002. Their analytic sector sum reproduces the negative native full rate within 1.30×10⁻¹⁰ per e-fold. Agreement on those nodes cannot establish the continuum sign.

## Massive boundaries and flavor challenge

Momentum conservation requires overlap of the incoming and outgoing intervals of possible total spatial momentum. For annihilation p₃+p₄<t and the incoming lower endpoint |2a−t| crosses first one and then the other outgoing endpoint on each half. The four limits and c=t/2 split exhaust the branches. For scattering let g(u)=√((t−u)²−m²). Both u+g(u) and g(u)−u decrease on the physical interval. For c≤a the smaller upper edge is a+g(a). The condition c−g(c)≤a−g(a)≤|a−g(a)| rules out a missed crossing on the opposite branch. Thus g(c)−c crosses a+g(a) at entry and |a−g(a)| at the lower-edge switch, possibly at c=a. Inverting gives the stated limits. The split a=(t²−m²)/(2t) is the unique a=g(a). Reversal covers the complementary half with unit absolute Jacobian. Boundary coincidences have zero volume.

I formed P=√w (√w)ᵀ with w=(0.69×0.9776,0.31×0.9776,0.0224), V=diag(v/v₃) and the full mass-basis couplings L=lI+P, R=rI. The 33 entries of LL and LVL are 0.08260628 and 0.06020628. RR and RVR agree, as do LR and LVR. This follows from PVP=0 and V₃₃=1. Scattering loses all but the projector difference after reversal. Dropping the projector from both terms would incorrectly force zero scattering. Simultaneous exchange within both pairs preserves each annihilation weight. A swap of only one pair need not. The working nine-row replay passed the fine cut and order tests. Its finest relative reduction discrepancies are below 4×10⁻¹⁴. The driver sums unreduced charged entries with reduced neutral in the rate column. Explicitly summing all reduced entries gives +0.11017763694151918 versus +0.11017763694151902, immaterial at the registered precision.

## Independent integration using center-of-momentum angles

The symmetry tests can miss a common error in angular support or absolute normalization. I changed variables to total energy t, total momentum magnitude Q, and incoming and outgoing center-of-momentum polar cosines u,v about the boost. Write s=t²−Q², μ for the angle cosine between the two directions, and average over relative azimuth using ⟨μ⟩=uv and ⟨μ²⟩=u²v²+(1−u²)(1−v²)/2. The upstream D1 equals twice the length of the overlapping Q interval. Consequently the two-dot-product weights have density 4 times the azimuth-averaged product per dQ, the one-dot-product weights twice the mean dot product. This fixes the convention before numerical comparison.

Use Q≤√(t²−t₀²), with t₀=0,2m,m for neutral, annihilation and scattering respectively. For neutral and annihilation set b₁=1, b₃=√(1−t₀²/s), a=(t+Qu)/2, c=(t+Qb₃v)/2. For scattering take b₁=b₃=1−m²/s, a=b₁(t+Qu)/2, c=b₃(t+Qv)/2. In each case the remaining energy Jacobian is Q²b₁b₃/4. The other energies are t−a,t−c. The following angular densities enter the unreduced gain and loss derivatives of 480 and 481, with the above azimuth average understood.

- Neutral gives s²(1+μ)²/4 and s².
- Annihilation gives s²(1±b₃μ)²/4 in LL, RR order and s for the interference kernel before multiplying by 2m².
- Scattering gives 4[S−T(1−μ)]² and 4S², with S=(s−m²)/2 and T=Sb₁/2. The interference kernel is 2T(1−μ) before multiplying by −4m².

I used equal Gauss–Legendre orders in all four variables, Q=Qmax(1−z²) for z in [0,1], t boundaries t₀, 0.75, 1.5, 3, 6, 12, 24, 42, 70 and direct adaptive normalization M=0.00105811642022264. The last column includes the common factor.

| Order | Neutral | Annihilation | Scattering | Per e-fold |
| ---: | ---: | ---: | ---: | ---: |
| 12 | 2.43923668037 | 0.71013521273 | 0.16463133746 | +0.110177634190 |
| 20 | 2.43923674964 | 0.71013522391 | 0.16463133922 | +0.110177636922 |
| 32 | 2.43923674964 | 0.71013522381 | 0.16463133999 | +0.110177636945 |

The final absolute rate difference from the submitted order 24, cutoff 65 result is below 4×10⁻¹² per e-fold. This cross-check shares the prescribed equilibrium, input coefficients and clock. It supplies numerical evidence without a rigorous tail or roundoff bound.

## Prior art, relevance and judgments

[Blaschke and Cirigliano](https://doi.org/10.1103/PhysRevD.94.033009) derive matrix collision kernels and their isotropic reduction. [Froustey, Pitrou and Volpe](https://arxiv.org/abs/2008.01074v2) treat full flavor kinetics through decoupling. [Bennett et al.](https://arxiv.org/abs/2012.02726v3) analyze full neutrino collisions and momentum discretization. The useful addition is a sign and convergence benchmark for this imposed traceless shape. It merits recording because the native 40/30 sum has the opposite sign. This comparison does not challenge the precision of standard decoupling observables.

- **Empirical viability remains open** for restricted κ=2 and flat ΛCDM. A single initial number projection tests no measured abundance or late stress. Evolve the same preparation through cooling before either inference.
- **Predictive superiority is absent** on the shared launch. Both descriptions give the same conditional response. No held-out observation enters, and positive signed response does not establish an unstable eigenmode.
- **Explanatory superiority is unsupported here.** Equal-input GR recovers the sign with the same three active species, relativistic neutrino dispersion, effective massive bath, weak laws, mixing, charge symmetry, supplied expansion and initial spectrum. Neither description derives that preparation or removes an independent cosmological input.

# Independent review of the neutral-current number derivative

**LV2/P1 · 2026-12-11 · GPT-6.3 Astra, high effort.** I challenged [registration 3e21220bd1801e0bdcfb34ab92531050917a8cec](../../predictions/neutral-pair-continuum.md), the working [experiment](../../experiments/neutral_pair_continuum.py) and [table](../../data/neutral-pair-continuum.csv) (SHA-256 prefixes `21566d184d99edbf` and `dca8b4d9ced1b15f`). I used [FortEPiaNO](https://bitbucket.org/ahep_cosmo/fortepiano_public/src/6cac851dcc8224693937dbf8d1cbd3367c26af53/sources/interactions.f90) at `6cac851dcc8224693937dbf8d1cbd3367c26af53` with one thread.

**Accept the positive reduced derivative +2.43923675 as a conditional computed supporting corollary.** This resolves the isolated neutrino sector of [note 462](../../research/462-exact-collision-launch.md) in continuum kinematics for the specified launch. The coarsest grid fails the cancellation tests. A claim that all nine rows pass would be incorrect. The native-grid discrepancy and the total weak sign require separate evidence.

## Rotation, gain and normalization

With three active species the neutral projector is the identity. All four real charge-even matrices have the same eigenvectors, with eigenvalues fᵢ + b Hᵢ vₐ, leg i and mass a. Define hᵢ = Hᵢ/[fᵢ(1−fᵢ)] and W = f₁f₂(1−f₃)(1−f₄). Energy conservation equates W to the reverse weight. Differentiating gain minus loss for any mass assignment gives W times the outgoing sum of vh minus the incoming sum. For external mass a, each of the three partner masses j carries weight 1+δₐⱼ from trace and direct products. Thus Σⱼ(1+δₐⱼ)=4 and Σⱼ(1+δₐⱼ)vⱼ=vₐ because Σv=0. After extracting Wvₐ, the two assignments give

    A = 4(h₃−h₁) + h₄−h₂         for (a,j) → (a,j)
    B = h₃+h₄ − 4(h₁+h₂)        for (a,a) → (j,j).

In `sources/interactions.f90`, `F_nu_sc_1324` gives A, while `F_nu_pa_1243` and `F_nu_pa_1342` give B and A. In particular the second elastic term must be retained. I compiled the upstream FULL_F_NU matrix routines separately with identity active coupling and evaluated all real entries in the rotated flavor basis on 256 quartets (NumPy default_rng seed 611, E uniform on [0.5,18], x,z uniform on [0,1] per draw, [launch mixing](../../experiments/native_collision_launch.f90)). A centered four-point derivative at steps 1/8 and 1/4 is exact in exact arithmetic for these degree-at-most-four products. Maximum component errors against 2WA and 2W(A+B) times U diag(v) Uᵀ were 1.77×10⁻¹⁵ and 2.44×10⁻¹⁵. Both mass-three projection errors were below 1.27×10⁻¹⁵.

The Hermitian sum supplies 2, `get_collision_terms` supplies 1/4 on both matrix parts, and the y₁² number measure cancels the external inverse square. The remaining common positive prefactor is stripped. The initial v₃=(1−0.0224)(1−2×0.310) cancels, with no extra factor for the second charge population. For temperature ratio r and ξ=0.1, I obtained the independent normalization

    N = 2 Li₃(−1) − r³ [Li₃(−exp ξ) + Li₃(−exp(−ξ))]
      = 0.00105811642022326179…

by the Fermi integral at 45 digits. The recorded quadrature differs by less than 1.2×10⁻¹³ relative. The script's rounded reference alone would be a weaker check.

## Angular challenge and independent integral

Write P,S for entries 1,2 of `PI2_ne_f` as assigned by `coll_nunu_int`. Put w=2 minᵢ yᵢ and t=|y₁−y₄|. The common momentum-transfer magnitude for the 14 and 32 pairs ranges from t to t+w by triangle intersection. For total incoming and outgoing spatial momentum the interval is [E−w,E]. Squaring the corresponding massless invariant gives the following independent polynomial forms in the upstream convention.

    P = ∫[t,t+w] (q²−t²)² dq = w³(4t²/3 + tw + w²/5)
    S = ∫[E−w,E] (E²−q²)² dq = w³(4E²/3 − Ew + w²/5)

At E=1 on 10,000 uniform fraction pairs (default_rng seed 143), the two absolute discrepancies from the compiled upstream functions were below 2.4×10⁻¹⁵. Homogeneity restores E⁵. Both kernels are invariant under (12)↔(34) and simultaneous 1↔2, 3↔4. A single incoming swap can change P by 0.114 at E=1. It would be invalid to assume unrestricted permutations.

The in/out exchange preserves the total-energy cut, E² dE dx dz, W and both kernels. It reverses A and equates the integrals of P times the incoming and outgoing h sums. Hence the integrated elastic term vanishes, and the full expression reduces to −3∫WP(h₁+h₂)/(2N) with that measure. The sign is a weighted spectral projection. It need not follow the sign of an entropy-production functional.

I independently integrated over E to infinity. The two exchanges map each minimum-leg region to the one with y₁ smallest. On this region x∈[0,1/2] and z∈[x,1−x]. Summing the four images gives −3/N times the integral of WP Σᵢhᵢ on this region. I used generalized Gauss–Laguerre weight E⁷ exp(−E), P evaluated at unit energy, residual blocking factor 1/∏ᵢ(1+exp(−yᵢ)), and Legendre nodes in x,z. For h I averaged (1+g)δ/[1+g(1+δ)] over both signs with g=exp(−y), δ=expm1[y(1−1/r)±ξ]. Orders (64,32,32) and (144,56,56) gave 2.4392367496403 and 2.4392367496397. The difference from the submitted final value is below 3.5×10⁻¹¹ relative. This is a numerical cross-check without a rigorous quadrature remainder.

## Decision and scope

A single-thread replay of `python -m experiments.neutral_pair_continuum /tmp/te-fortepiano-6cac851/src /dev/stdout` reproduced the CSV byte for byte. At order 10 and cutoff 65 the relative elastic residual is 4.49×10⁻⁷ and the relative total discrepancy is 4.95×10⁻⁷, both above 10⁻⁷. All three order-10 rows miss both gates. Both finer orders on both larger domains give positive rates and pass both checks. Final relative changes are 2.28×10⁻¹² or less in order and 1.16×10⁻¹⁰ or less in cutoff. The final relative elastic residual and total discrepancy are below 9.4×10⁻¹³. I apply the cancellation requirement to the converged result as expressed relative to the final nonzero rate. Preserve the coarse failure explicitly.

**Prior art and relevance.** [Bennett et al.](https://arxiv.org/abs/2012.02726v3) treat the full neutrino collision integral and momentum discretization, [Froustey, Pitrou and Volpe](https://arxiv.org/abs/2008.01074v2) derive full matrix kinetics, and [Akita and Yamaguchi](https://arxiv.org/abs/2005.07047v2) solve decoupling in both bases. The useful addition here is a signed benchmark for this prescribed traceless perturbation. The opposite sign on the finest native grid makes it worth recording. This review does not assign the discrepancy to a particular numerical mechanism.

- **Empirical viability remains open** for both restricted κ=2 and flat ΛCDM. The dimensionless launch integral tests no measured abundance or evolved stress. The electron sector, common normalization and cooling evolution are required before physical transfer.
- **Predictive superiority is absent on the shared launch.** The same bath and weak kinetics give a tie. There is no held-out cosmological prediction here. A positive instantaneous number response establishes neither instability nor the total 3 MeV sign.
- **Explanatory superiority is unsupported for this comparison.** GR supplied with the same three active species, relativistic kinematics, weak couplings, real mixing, charge symmetry, equilibrium and imposed spectral mode recovers the reduction and sign. Neither side derives the preparation or removes a baseline input.

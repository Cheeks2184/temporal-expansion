# 445. Gravitating lepton stress at a fixed short wavelength

**LV2/P1.** The [prospective comparison](../predictions/lepton-free-stress-feedback.md) tests the known 40-to-80-bin instability in [note 440](440-lepton-streaming-integral.md). Hold the uncompensated spectral preparation and the photon event definition fixed. At the two nominal primary-fit cosmologies ask whether the continuum freely transported initial distribution and the remaining metric-driven hierarchy converge separately. The observable pair is the massive density contrast on the uniform-photon-density slice and the gauge-invariant Weyl potential (Φ+Ψ)/2, per unit spectral amplitude. All numbers are synthetic. A Fourier wavenumber of 0.02/Mpc and three photon events were fixed before evaluating these runs.

## Kinetic stress and Einstein evolution

In synchronous CDM gauge write the massive distribution perturbation as its freely streaming initial value plus a hierarchy driven by the evolving metric with zero initial data. For dimensionless comoving momentum q and M=m/T₀, define ε²=q²+a²M². The phase obeys dχ/d ln a=kq/(εℋ), with χ=0 on the original finite launch surface and ℋ=aH. H is the expansion of the corresponding homogeneous cosmology in inverse Mpc. Only H and the original launch epoch enter the free propagation. Define g dq as the native uncharged pair phase-space measure times the projected spectral shape. With f=1/(1+exp q), this is 2 f(1−f)(1/2−f−tq)dq/(2π)³. The analytic projection is t=15/(14π²). Each quadrature enforces its own relativistic energy null and checks its coefficient against this value.

In comoving phase-space units, dropping the common factor supplied by CLASS, the additive sources are

    E = ∫ g q² ε j₀(χ) dq,           P = ∫ g q⁴ j₀(χ)/(3ε) dq,
    J = k ∫ g q³ j₁(χ) dq,          S = (2/3) ∫ g q⁴ j₂(χ)/ε dq.

Here g denotes the weight per dq. The physical sources equal these moments times factor_ncdm/a⁴. J is momentum divergence and S is scalar shear stress. The signed homogeneous collisionless conservation laws in N=ln a are E_N=E−3P−J/ℋ and J_N=k²(P−S)/ℋ. They follow from j₀′=−j₁ and 3j₁′=j₀−2j₂. At zero phase both higher moments vanish. At zero mass the common phase factors out of each moment and all four vanish by ∫gq³dq=0. At finite mass the launch density and pressure are nonzero and have opposite leading signs. [Ma and Bertschinger, massive hierarchy](https://arxiv.org/abs/astro-ph/9506072) · [Lesgourgues and Tram, phase-space quadrature](https://arxiv.org/abs/1104.2935)

The [patch](../experiments/class-v3.3.4-free-stress.patch) adds E,P,J,S to the native stress sum before metric constraints and evolution. The driven massive distribution sees the resulting metric along with all other species. A second insertion in the perturbation recorder uses the same moments in the reported density. Only the registered k and opt-in spectral slot use this split. The [driver](../experiments/lepton_free_stress.py) checks launch equality, the direct infinite-range initial moments, integrated energy and momentum conservation, and finite signed event readings. No metric or photon history from a previous perturbed run drives the free integral. The unsplit run supplies its launch epoch and a separate comparison.

## Fixed-event results

The coarse free grid has 128 Gauss–Legendre nodes through q=40 and 4,096 equal intervals in ln a. Refinement uses 256 nodes through q=50 and 8,192 intervals. The driven hierarchy first uses 40 momentum nodes and angular cutoff 24, then 80 and 48. The comparison column is the original unsplit 80×48 hierarchy. The signed finest readings and the absolute changes (density, Weyl) are below. For each change the allowance is the larger of 2% of the more refined split reading and 10⁻⁸, separately for each event and observable.

| Fit | a | Finest split density | Finest split Weyl | Unsplit density | Unsplit Weyl |
| --- | ---: | ---: | ---: | ---: | ---: |
| κ=2 | 0.001 | -0.00026419673 | +1.1905085e-07 | -0.0002641939 | +1.1904952e-07 |
| κ=2 | 0.01 | -0.0025122051 | +1.1145628e-07 | -0.0025119772 | +1.1145331e-07 |
| κ=2 | 0.1 | -1.5926557e-05 | +8.5736485e-08 | -1.6521074e-05 | +8.5740217e-08 |
| ΛCDM | 0.001 | -0.00026467197 | +1.192921e-07 | -0.00026467171 | +1.1929091e-07 |
| ΛCDM | 0.01 | -0.0024783843 | +1.1036923e-07 | -0.0024781989 | +1.1036699e-07 |
| ΛCDM | 0.1 | -1.5966808e-05 | +8.607215e-08 | -1.6464719e-05 | +8.6075535e-08 |

| Fit | a | Free-grid change (D, W) | Driven-grid change (D, W) | Unsplit difference (D, W) |
| --- | ---: | ---: | ---: | ---: |
| κ=2 | 0.001 | 9.0678e-10, 1.6482e-12 | 2.4348e-10, 1.148e-14 | 2.828e-09, 1.3284e-12 |
| κ=2 | 0.01 | 3.1382e-07, 1.9373e-12 | 5.213e-11, 1.5726e-14 | 2.2787e-07, 2.9738e-12 |
| κ=2 | 0.1 | 1.339e-10, 7.2681e-13 | 5.6003e-09, 7.8285e-15 | 5.9452e-07, 3.7318e-12 |
| ΛCDM | 0.001 | 3.3313e-09, 1.6935e-12 | 1.764e-11, 3.1904e-14 | 2.5894e-10, 1.1881e-12 |
| ΛCDM | 0.01 | 6.8483e-08, 2.4832e-13 | 7.2671e-11, 2.2647e-14 | 1.8542e-07, 2.2392e-12 |
| ΛCDM | 0.1 | 1.4073e-10, 7.4947e-13 | 6.3585e-09, 1.7442e-14 | 4.9791e-07, 3.3849e-12 |

Every split free-grid and driven-grid refinement clears its event allowance at both fits. The absolute floor of 10⁻⁸ sets all Weyl allowances. The relative 2% rule sets all density allowances. At a=0.1 the unsplit density differs from the finest split value by 3.733% for κ=2 and 3.118% for ΛCDM. Both exceed the preregistered tolerance. The unsplit Weyl reading passes at all six events. This reproduces the direction of the late discrepancy in the previous imposed-metric calculation while allowing the moments to gravitate.

At launch a≈5.24102×10⁻⁶ (κ=2) and 5.23008×10⁻⁶ (ΛCDM), the discrete projection offsets are at most 5.09×10⁻¹⁴ on the free grids. The infinite-range quadrature check on E and P passes at both launches, and J=S=0 there. Over the full time table the maximum cumulative residuals of the two conservation identities, normalized by the individual peak moment, fall below 1.16×10⁻⁴ on the coarse grid and 2.89×10⁻⁵ on the fine grid. A retrospective background control compares the table's default CLASS expansion to that of both driven quadratures. The maximum sampled fractional H difference is 2.25×10⁻⁷. Integrating k times the absolute difference of the inverse conformal Hubble rates on the fine grid gives at most 1.53×10⁻⁶ radians of phase difference using q/ε≤1. This is a numerical diagnostic. Two successful refinements by themselves do not bound the common error in the shared metric solver.

**Replay.** Use the CLASS v3.3.4 archive and apply the lapse, spectral and stream-output patches in the order recorded in [note 440](440-lepton-streaming-integral.md), then apply the [free stress patch](../experiments/class-v3.3.4-free-stress.patch) with SHA-256 2c441f287bd4892970abd8c23890773a689b03b2a04dfa1062655baf4c4499f1. Build with make -j1 class. The executable used here has SHA-256 9dd9bfdd6962c85f02f2c554c09409f88f22062c0db205d7ada663a53d5a74ac. Use NumPy 2.5.5 and SciPy 1.18.1, set numerical-library and OpenMP thread counts to one, and run `python -m experiments.lepton_free_stress CLASS_BINARY`. The temperature-to-energy conversion, finite-launch tolerance, cosmological coordinates and precision settings are shared with the original spectral experiment. The original solver and the split solver both retain the exact background lepton mass of 0.06 eV and the nominal coordinate file. No measured data or new nuisance parameters enter.

**Judgments.** Computed, conditional, supporting, corollary. The two internal split refinements pass for this finite preparation at one k. The [scientific replay](../reviews/2026-12-10-transfer/gravitating-lepton-and-energy-budget.md) independently reproduced all 24 signed readings and all 36 refinement differences. Both fixed cosmologies retain the failed late unsplit-density comparison. This supplies no measured growth or lensing residual and no predictive advantage. Equal-input GR uses the identical metric, species, phase-space state, launch surface and photon clock. Explanatory superiority is unsupported. A physical primordial covariance, the transfer on a survey band and a certified error from the remaining operators would change P1. An independent stress and metric reconstruction can challenge the common solver before that transfer is used.

An [independent release check at 40bb5ab](../reviews/2026-12-10-transfer/release-40bb5ab.md) built the patched source and confirmed the free stress normalization by direct angular quadrature. Its coupled replay stopped before the first event result. The later [full scientific replay](../reviews/2026-12-10-transfer/gravitating-lepton-and-energy-budget.md) also reconstructed Weyl from species constraints. At a=0.1 the ordinary-radiation streaming approximation gives an absolute mismatch below 1.73×10⁻¹³, within the 10⁻⁸ allowance. This residual leaves the approximation’s dynamical error open.

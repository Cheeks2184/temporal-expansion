# 685 · Clock expansion scatter on a calibrated finite band

**LV2/P2.** [Protocol 1490c88](../predictions/clock-volume-scatter.md). Use [560](560-clock-volume-spectrum.md)'s calibrated rolling Gaussian cube with the same primordial spectrum, degeneracies and velocity convention. The [solver manifest](../data/class-growth.json) and the fixed [153](153-induced-primary.md) training endpoint apply. This is linear evolution, with no new observed vectors. For gauge conventions see [Ma and Bertschinger](https://arxiv.org/abs/astro-ph/9506072). Use x=ln a, prime d/dx in this note, g=−w and h=1−g, ℋ=aH.

## Two reconstructions

On a nonzero mode in the dark clock slicing δ ln ρ=hU, δ ln N=−gU, δh=2ghU and h′=6gh. The global multiplier has no nonzero mode. Vary (ln ρ)′=−h Nθ/(N_b H) with the unperturbed clock conversion held fixed. The required fluctuation is

    Z=δ(Nθ)/(N_b H)=−U′−12gU.

For a separate check use Newtonian gauge with temporal potential Ψ and spatial perturbation −2Φ. If t is the dark velocity divergence, direct differentiation of the normal volume gives δθ/H=t/ℋ−3Ψ−3Φ′. The time shift to dark rest slicing is t/k² in conformal time. Shifting the background scalar 3H and adding the lapse variation gives

    Z=t/ℋ−3Ψ−3Φ′−3(ln H)′ ℋ t/k²−3gU.

This check shares the same solution and U in its lapse term. It avoids U differencing. Both methods form combinations at transfer knots before interpolation, using cubic splines in log wavenumber and x.

## What the finite band tests

For a nonuniform launch [684](684-clock-volume-work.md)'s differential inequality gives √(2e_f)≤√(2e_i)+S. At first order |δv|²=gh U² for the unit vector variation, meaning the squared norm of its first derivative in amplitude. The coefficient e₂ of energy excess is the spatial average of gh U²/2. By the triangle inequality in ensemble L²,

    𝔼 e₂,f ≤ [√(2𝔼 e₂,i) + ∫ √(𝔼 mean_space Z²) dx]²/2.

This is a coefficient test under a differentiable lift, not an estimate of the nonlinear remainder. Gaussian normalization includes both signs of every mode from .05 to .20 h_Hubble/Mpc in the 1000 Mpc/h_Hubble box. The physical initial spectrum is a calibration for the amplitudes of these variations. The interval is z=1 to 0.

Run python -m experiments.clock_volume_scatter /path/to/class with the [driver](../experiments/clock_volume_scatter.py), one thread. Fine Newtonian 64-interval Simpson results are .0000361434043 by continuity and .0000361477349 by geometry. The synchronous continuity result is .0000361542773. Across both solver grids, 32 and 64 intervals and both routes the max/min ratio minus one is .00030441 or less. This clears .01 and every integral lies below .01. In the fine Newtonian run the initial and final mean coefficients are 2.96859×10⁻¹⁴ and 1.26479×10⁻¹². The continuity upper estimate is 6.62010×10⁻¹⁰ rounded upward, below .0001. Gauge dependence exceeds time refinement. These tests cannot exclude unresolved fast oscillations common to the two samplings.

**Judgments.** Conditional computed supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-volume-scatter.md). The band-limited linear inputs pass. This neither bounds actual structure formation nor estimates unseen modes, fitted parameter uncertainty, averaged curvature or volume expansion. Vacuum has no rolling material correction. A GR formulation with the same constrained sector reproduces it. No relative empirical, predictive or explanatory gain is established.

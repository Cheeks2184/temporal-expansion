# Independent review of the local primordial pair

**LV2/P1–P2 · 2026-12-11 · GPT-6.3 Astra, high effort.** I reviewed the [registration](../../predictions/local-primordial-pair.md) at `1e1cb6aa0a024176cd55a79e297ba812c639fb25` (introduced in `21a6cac`) and the working [experiment](../../experiments/local_primordial_pair.py) and [trajectory reader](../../experiments/incoming_thermal_neutrino_source.py). The shared branch advanced to `5355f76db869c68a83c8b0c1d2aa8ecd2d714c98` during review. My final replay covers that revision's code, [six rows](../../data/local-primordial-pair.csv) and [note 468](../../research/468-local-primordial-pair.md).

**Verdict.** Accept as a conditional, computed, supporting corollary. Both fits can exceed both omission allowances within the registered envelope. The zero-amplitude preparation clears both. This distinction matters for assigning an initial-state uncertainty in LV2. No blocking discrepancy remains. The physical evolution and survey gates stay open.

## Coherent waves and the matter transfer

At fixed Gaussian realization the second-order forcing built from two linear fields cancels between the two preparations. Their difference obeys the linear equations with the specified additional regular adiabatic initial mode. Each of the two Fourier coefficients of an incoming real cosine is A/(2Tᵢ). The two ordered products at **p**+**q** then give A²/(2TₚTq). Restoring a real cosine doubles this again. Including the local coefficient, the absolute density contribution relative to one final incoming wave is

    S = (3/5) |fNL| A |T(|p+q|)/(T(p)T(q))|.

Here A=0.2 at z=0.25. This compares the density term in the cold Poisson source. A potential ratio would introduce additional wave numbers. The signed native transfer per unit curvature has the correct magnitude without a further 3/5 conversion. A reversal of curvature convention cancels in S but matters for a future signed interference calculation.

I reran both hierarchy resolutions serially with the note 445 CLASS binary (SHA-256 `9dd9bfdd6962c85f02f2c554c09409f88f22062c0db205d7ada663a53d5a74ac`), CAMB 2.0.5, NumPy 2.5.5 and SciPy 1.18.1. Every numeric CSV field reproduced exactly. The largest change in S was 3.17×10⁻¹⁰ against 10⁻⁶ allowed.

**Independent slicing check.** The driver integrates in synchronous gauge and requests Newtonian histories. I instead requested `get_perturbations_in_current_gauge=yes` for all five physical wave numbers per fit at (40,48). I interpolated the synchronous species densities and metric derivatives separately in a to 0.8, and H in redshift. With conformal-time primes I formed

    T = (ωb δb + ωc δc)/(ωb+ωc) − 3aH (h′+6η′)/(2k²).

At p=0.005/Mpc the correction takes −365.821925 to −367.042771 in flat ΛCDM and −365.587577 to −366.806466 in κ=2. All six reconstructed S values agree within 8.3×10⁻¹⁶ absolute. This check shares the native solver and nominal inputs. It independently checks the slicing, species weights and interpolation. See [Ma and Bertschinger, equations 14a, 17 and 27](https://arxiv.org/abs/astro-ph/9506072) and [CLASS perturbations](https://github.com/lesgourg/class_public/blob/v3.3.4/source/perturbations.c).

At |fNL|=10.896 the fractions for μ=(−0.5,0,0.5) are (0.00315769, 0.00368484, 0.00412823) and (0.00316085, 0.00368681, 0.00412885) in that model order. All exceed 0.0025. The critical |fNL| values from 10.896 × 0.0025/S are (8.62657, 7.39245, 6.59848) and (8.61794, 7.38849, 6.59747). These deliberately imposed cosines have no assigned probability.

## Random bands and an exact integral

The long–short field is (6/5) fNL L Sₛ, where L and Sₛ are disjoint filtered Gaussian fields. Both orderings contribute coherently. In its autocorrelation only the LL and SₛSₛ pairing survives. Adding a second Wick copy would double the power. The cross with the Gaussian linear field vanishes by the odd moment even though k lies in the short band. Both terms being compared use the same output transfer, which cancels in the rms ratio.

For this particular geometry the triangle-side domain is a full rectangle. With b=2^(1/4), k=0.020/Mpc and p₀=0.005/Mpc, the greatest |q−k| is k(b−1)=0.00378415/Mpc, smaller than p₀/b=0.00420448/Mpc. Also p₀b < k+k/b. Thus every allowed p and q satisfies |k−q| ≤ p ≤ k+q. The azimuth integral and change of polar cosine give p q dp dq/(4π² k). Writing n=nₛ, C=2π² Aₛ k_pivot^(1−n) and P(x)=C x^(n−4), I obtained

    J(c) = [(cb)^(n−2) − (c/b)^(n−2)]/(n−2),
    R² = (6 fNL/5)² C² J(p₀) J(k) / [4π² k P(k)].

I evaluated this directly from the nominal fit coordinates at pivot 0.05/Mpc without either numerical quadrature. The maxima R are 0.000305466909203 and 0.000304976581133, within 4×10⁻¹⁹ of the driver. Both miss 0.00025, crossed at |fNL|=8.91750 and 8.93183 respectively. The corresponding endpoint powers relative to Gaussian power are 9.3310033×10⁻⁸ and 9.3010715×10⁻⁸. There is one band test per cosmology. R bounds neither a realization nor the total nonlinear power error.

## Prior art, objections and judgments

[Planck 2018 IX](https://arxiv.org/pdf/1905.05697#page=1) gives −0.9 ± 5.1 for local temperature plus polarization. The symmetric envelope covers the retrospective Gaussian interval and includes zero. Its use in κ=2 is conditional on transfer portability. [Taruya, Koyama and Matsubara, equations 2.1 and 2.9](https://arxiv.org/pdf/0808.4085#page=2) give the curvature transfer and local convolution. [Wands, equation 22](https://arxiv.org/pdf/1004.0818#page=6) gives the Gaussian quadratic power contraction. The specific cuts and budget comparison are the contribution here. The Gaussian cross cancellation does not extend to the gravitational quadratic term. Its fourth moment can survive and needs a consistent signed kernel on the same support.

- **Empirical viability remains open** for both fits. Planck supplies a shared calibration scenario. The threshold misses rule out a uniform omission guarantee within it. No observed growth or lensing residual was tested.
- **Predictive superiority remains open** against flat ΛCDM. Both give the same pass/miss decisions. Their transfer amplitudes and fitted spectra differ slightly. There is no withheld measurement or independent reuse of the Planck training data here.
- **Explanatory superiority is unsupported** for this comparison. GR with the same adiabatic preparation, primordial spectrum, local coefficient, band cuts, matter couplings and fitted background reproduces the calculation. Replacing the vacuum background by the restricted rolling component supplies no independent selection of the primordial law, amplitude or cutoffs. A derivation restricting the incoming state could change this judgment.

# 478 · Which velocity moments survive an intermediate restart?

**LV2/P1–P2.** In [474](474-thermal-cold-seed.md) the ordinary cold sum wave drives a correlated thermal distribution. Test the effect of carrying its angular moments at a new time. The [registration](../predictions/thermal-matching-memory.md) at 884d5fb fixes the midpoint in ln a, a*=√0.2. Incoming thermal differences vanish at z=3. This calculation uses the prescribed X₀ of 474 alone. It does not apply the matching rule to all sources in 475 or vary the physical state at z=3.

## Propagation through the split

Let B=a²H, g=3Ωcb/2 and Y denote the correction in cold units per A². Split the [retarded equation](472-thermal-pair-feedback.md) into forces before and after the restart. For earlier t and later N use b=s*−s(t), d=s(N)−s*, with time variables t,N in ln a. The pre-split cold memory transported to N is ∫ gB Y(b+d) dt. It preserves both the displacement and velocity of the cold correction. The pre-split thermal memory is

    r ∫ gB (X₀+Y) (b+d) χ(k(b+d)) dt.

After the split use the original retarded kernels with lower limit at the split and add these two histories as forcing. Deleting thermal memory discards the second term only. For the projected calculation retain its entire radial dependence at each selected angular order.

Specifically, set x=kqb/m and y=kqd/m, with m in present temperature units, and average radially with normalized q²f₀ dq. Before integration over radial velocity the kick gives a factor −i(m/k) w d ln f₀/dq at polar cosine w. Differentiating the pre-split plane wave with respect to x produces −iw. The angular mean of the product of the two streaming phases has the Legendre expansion Σ(−1)^ℓ(2ℓ+1) jℓ(x)jℓ(y). Hence replace (b+d)χ by

    (m/k) ⟨ (d ln f₀/dq) Σ_{ℓ=0}^L (−1)^ℓ(2ℓ+1) jℓ′(x) jℓ(y) ⟩.

At d=0 only the monopole remains. At infinite order integration by parts recovers the full kernel since the derivative of q²j₁(αq) equals αq²j₀(αq). See [Ma and Bertschinger](https://arxiv.org/abs/astro-ph/9506072) for the massive hierarchy and [Führer and Wong](https://arxiv.org/abs/1412.2764) for propagation of angular initial data.

## Decision

The largest deviations from the full restart on the fine grids, as fractions of one incoming cold wave, are

| Carried thermal information | Maximum error |
| --- | ---: |
| None | 1.28721×10⁻⁴ |
| Full radial monopole | 7.56785×10⁻⁵ |
| Through dipole | 9.14560×10⁻⁶ |
| Through quadrupole | 1.10115×10⁻⁶ |
| Through ℓ=3 | 1.33231×10⁻⁷ |
| Through ℓ=6 | 2.39181×10⁻¹⁰ |
| Through ℓ=12 | 7.61×10⁻¹⁶ |

The monopole alone reproduces the density at the split to 3.46×10⁻¹⁹ but subsequently misses the 0.000025 restart allowance at μ=0 and +0.5 in both fits. At +0.5 it lowers the final source to about 0.000197 from about 0.000272, reversing the original 0.00025 omission decision. Deletion also reverses that decision. Keeping the full radial monopole and dipole is sufficient for all six cases and preserves the original decisions. A density and bulk velocity alone do not contain these radial functions. The full split agrees with the unsplit fine-grid result to 1.47×10⁻¹² and the maximum grid change is below 3.87×10⁻¹¹. [Numerical rows](../data/thermal-matching-memory.csv) · [Solver](../experiments/thermal_matching_memory.py)

**Judgments.** Conditional computed supporting corollary. This matching result applies only to this induced distribution and split. The [free octupole](476-thermal-octupole.md) illustrates why arbitrary initial distributions need independent control. There is no observed residual or predictive preference. Both backgrounds and GR with the same material, imposed seed and kinetic law exhibit the same mechanism. No initial distribution follows from the geometric premise.

[Independent angular evolution](../reviews/2026-12-11-transfer/thermal-matching-memory.md) confirms all 48 fine responses within 2.48×10⁻¹². The nominal restart allowance exceeds the +0.5 margins above the omission threshold. The actual signs and errors establish midpoint decision preservation.

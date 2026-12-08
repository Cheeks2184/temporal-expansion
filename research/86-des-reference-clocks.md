# Supernova widths under two reference-clock conventions

At d3cea55 the question was how much the measured width–redshift trend moves when the reference light curves are timed differently. The baseline is a free-intercept slope within each observed passband. A common rescaling of all widths should have zero effect on this slope. A factor (1+z)^k should shift it by k. Match object and band across both archived products, require the same quality cut, and compare with a second statistic that sweeps the reference exponent before computing flux scatter. This is a retrospective audit of White et al.'s DES release. It measures sensitivity to analysis choices on the same observations. [White et al.](https://arxiv.org/abs/2406.05050v2) · [Pinned analysis release](https://github.com/ryanwhite1/DES-Time-Dilation/tree/8ebec41f9a4c82dbccd0eaea700ac4ba91e5baca)

## What a matched temporal width can identify

Let X=1+z. The width method normalizes flux using each object's SALT3 model peak, centers measured MJD on its fitted peak date, and divides each reference epoch by Xᵣ^α. It fits the multiplicative width W of the observer-frame target against the resulting reference flux. In a self-similar, single exact reference example with observer time scale s X^β,

    W(α) = (s_target/s_ref) X_target^β X_ref^(α−β).

For one filter pair at exactly matched emitted wavelength, X_ref=(λ_ref/λ_target)X_target. Constant intrinsic widths then give a free-intercept log slope exactly α for *any* physical β. Multiple reference redshifts, spectral evolution, broad filters, population changes and selection make the actual DES stack different from this limiting example. An unrestricted population drift s∝X^γ would still leave only β+γ identifiable in a self-similar observer-frame duration. This is distinct from the spectral-phase clock in [note 8](08-cosmological-clocks.md).

## Paired width estimates

Use the default and the labeled non-deredshifted tables, heliocentric redshifts, unique event IDs, and finite widths with 0<reported width error<width in each arm. On common IDs regress log W separately on log X with equal weights and a free intercept. Subtracting the slopes is exactly the regression slope of log(W_scaled/W_unscaled) on the same abscissas. The controls above are included in the replay. The eight tables contain collaboration fits; their input exposures are shared. [Source and derived cross-products](../data/des-widths.json) · [Offline replay and upstream verification](../experiments/des_widths.py)

| Observed band | Common events | Heliocentric redshift range | Scaled slope | Unscaled slope | Difference |
| --- | ---: | ---: | ---: | ---: | ---: |
| g | 361 | 0.074–0.379 | 1.090 | 1.935 | −0.845 |
| r | 1,380 | 0.060–0.838 | 0.981 | 0.896 | +0.085 |
| i | 1,465 | 0.074–1.122 | 0.984 | 0.726 | +0.259 |
| z | 1,379 | 0.207–1.122 | 0.988 | 0.489 | +0.498 |

The sign reverses in the smaller, low-redshift g sample. A single change in normalization cannot explain any nonzero paired slope. The scaled-reference slopes cluster near one. The archive does not supply a full provenance script for generating the unscaled tables, and reference time support can change which target epochs pass the fit. We attribute these numbers to the two named products. Shared photometry and references preclude treating arms, bands or objects as independent for an error budget. The paper's 1.003 ± 0.005 (stat) ± 0.010 (sys) instead fits event-averaged widths in width space with a fixed unit normalization using the scaled references. No derived summary is added as an independent datum. [Width code](https://github.com/ryanwhite1/DES-Time-Dilation/blob/8ebec41f9a4c82dbccd0eaea700ac4ba91e5baca/StretchMethod.py) · [Aggregation](https://github.com/ryanwhite1/DES-Time-Dilation/blob/8ebec41f9a4c82dbccd0eaea700ac4ba91e5baca/Plot_Generation.py)

## Flux scatter gives a distinct check on the same photometry

The dispersion code starts from unscaled reference epochs and scans t/Xᵣ^b at 30 equally spaced b from −1 to 2. Sorting those times into equal-count bins means any common rescaling leaves the bins unchanged. Thus a reference stack at one redshift has no information about b in this statistic. The archive driver specifies 15 bins in sorted time; the paper describes 30 equal-width bins. We reproduce the released arrays and plotting aggregation. Each cell below is a derived reference-stack statistic, without a released cross-stack covariance. [Window and stack construction](https://github.com/ryanwhite1/DES-Time-Dilation/blob/8ebec41f9a4c82dbccd0eaea700ac4ba91e5baca/Methods.py) · [Paper, §4](https://arxiv.org/html/2406.05050v2#S4)

The mean of the r,i,z median dispersions has its discrete minimum at b=0.96552 (0.12936 normalized flux scatter), compared with 0.13381 at b=0.03448. These are the grid points closest to one and zero. At the two fixed points, 1,143 of 1,490 valid r stacks, 1,211 of 1,541 i stacks, and 1,078 of 1,530 z stacks have lower scatter near one. The g band has 203 of 438 and its median reaches its minimum near zero. Different rows reuse many of the same light curves. The counts have no independent-binomial significance interpretation. The combined score supports closer alignment near one on this grid under the released population and calibration choices. It does not inherit the small uncertainty of the width fit.

The next check is the dependence of a width on its numerical starting point. The optimizer starts at 1+z and compares medians within moving, finite time windows. The archive provides the two width arrays, but a causal attribution to optimizer initialization needs an objective reconstructed from epoch photometry and a comparison at other starts. DES v1.0 provides a 7.4 MB compressed epoch table and a 0.66 MB metadata file. Their column names differ from the inputs in the width code. [Legacy survey data](https://github.com/des-science/DES-SN5YR/tree/0ba8126106b17934220bd433365593cc29f85332)

# Can the photonic detector archive resolve leakage at the moving front?

Mukherjee et al. imaged a driven array of 24 waveguides after successive reflections. The propagation coordinate in the chip plays the role of evolution time; a separate time-of-arrival detector tags output light by cavity pass. The nominal 50:50 directional couplers implement π/4 mixing. Reflection reverses their sequence and adjacent half-couplings on the same bonds combine to transfer light. For edge launch the ideal bright pair advances from sites (1,2) to (9,10) in five output images at 15, 45, 75, 105 and 135 mm. The published images show this motion. Exact zero intensity outside the pair is a stronger assertion. Our prospective discriminator was an independently registered, calibrated exterior signal; the following archive reduction is retrospective. [Paper and supplement, Fig. 1 and Supplementary Note 1](https://arxiv.org/pdf/1712.08145v2) · [Heriot-Watt raw data](https://doi.org/10.17861/490f2eff-e1a8-45d0-846d-3444b42af3f1)

## Counts in detector coordinates

The Fig. 1e–i file is a headerless 1024-by-1024 integer histogram. Each column sums to exactly 46,061,376, including code 0, which contains 97.21% of all entries. The dimensions and equal totals support the interpretation of columns as 32×32 detector pixels and rows as ten-bit timing codes. Code 0 is consistent with a no-event code. Use zero-based indices. For each column subtract its median count across codes [100,200) from each code in the signal window, then sum. All 1,024 columns were ranked before comparing to the supplement. The choices of baseline, windows and strip are exploratory. [Original table and attribution](../data/README.md) · [Digest-checked replay](../experiments/waveguide_counts.py)

| Raw code window | Four highest columns in order | First member’s share, columns (958,956) | First member’s share, columns (954,952) |
| --- | --- | ---: | ---: |
| [210,245) | 958, 956, 954, 952 | 52.92% | 52.86% |
| [216,240) | 958, 956, 954, 952 | 52.86% | 53.05% |
| [220,237) | 958, 956, 954, 952 | 52.70% | 53.51% |

Supplementary Fig. 2B reports integrated intensity over four and a half round trips. Its alternately illuminated pixels and order of the four brightest support a candidate mapping from its horizontal pixel label p to raw column 960−p. Integrated count ratios depend on detection efficiency, background, cavity loss and the window. In the fifth candidate pair the same three choices put the first member’s share between 51.7% and 67.0%. The project assigns no statistical error bars to these exploratory fractions.

## Testing the timing registration

The authors reconstructed each pass from peaks and normalized the optical power for that pass. In Supplementary Fig. 2C, the traced pixels p=2,6,10,14 have peaks near displayed bins 20,17,14,11. In the candidate raw columns the maxima in [216,240) occur at 228,230,224,227. Fitting a common offset gives a residual RMS of 3.03 bins; reversing the sign and fitting the offset gives 4.76 bins. The paper gives about 53 ps per bin and about 150 ps per round trip. The residual for either simple registration is at least one pass spacing. Raw maxima selected this way cannot independently assign the published normalized peaks to individual passes. This test addresses a specific strip and two registrations. Other pixel timing offsets, peak choices or instrument corrections remain possible.

The published images provide a real-space transport control at sampled outputs. To turn this release into a bound on weak neighboring bonds would require a validated pixel-to-site and code-to-pass map, a calibrated spatial response and backgrounds, and the operation norm or an independent bound on unwanted coupling. A nonzero count away from a bright pair can occur through the detector response alone. The [probability envelope](58-front-leakage.md) cannot be read directly from these raw counts.

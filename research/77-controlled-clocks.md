# Raising one clock and driving the motion of its ion

At 6da28b3 the question is whether independent mechanical changes can separate gravitational and kinetic clock responses without an orbital energy prior. The baseline is the leading Al⁺ clock law on Earth. Use Chou et al.'s height step and velocity comparison as originally reported. The motion-plot analysis is retrospective: its published data and theoretical curve were already visible before choosing the statistic. With speed spreads, vertical uncertainty bars and a free interclock offset, test the feasible response scale and separately test whether an unknown RF-field shift has the same dependence as the motion. No phase, clock or species transfer from Galileo will be assumed. [Chou et al., Science](https://doi.org/10.1126/science.1192720)

## Two controls on one optical transition

The two clocks interrogate the same Al⁺ transition with different logic ions. A phase-stabilized 75 m fiber compares their optical frequencies. A laser level located the Mg–Al apparatus 17 cm below the Be–Al apparatus before its table was raised 33 cm. The authors report a frequency increase of (4.1 ± 1.6) × 10⁻¹⁷ from roughly 100,000 s before and 40,000 s after. Take the measured local effective acceleration as approximately 9.80 m/s². Standard relativity gives 3.5983 × 10⁻¹⁷. The resulting excess response is 0.139 ± 0.445 with the quoted statistical uncertainty. The paper's 37 ± 15 cm is a conversion of the same clock result. A height-group-dependent offset would be indistinguishable from the step. [Original measurements, Figs. 2–3](https://tf.nist.gov/general/pdf/2447.pdf)

In the earlier geocentric convention, write the fractional anomalous rate as −(α ΔU + β ΔK)/c² for positive Newtonian potential U and kinetic energy per mass K. For the ground clock rising with Earth, ΔK ≈ a_rot,z Δh while −ΔU ≈ (g_eff+a_rot,z) Δh, where a_rot,z is the vertical projection of centrifugal acceleration. The measured excess is α + (a_rot,z/g_eff)(α−β), to first order in height. The second coefficient is about 0.002 at Boulder. An independent height determination and a stationary reference suffice to specify this row under the adopted model. [Frame convention](75-orbital-clock-rank.md)

A static displacement from the trap null increases harmonic motion at 59 MHz while keeping the laboratory at fixed height. Averaging a cycle cancels the first-order velocity term. For a true rms speed equal to G times the plotted speed v, the kinetic term is −(1+β)G²v²/(2c²). In the same apparatus a companion calibration describes small micromotion from sideband/carrier ratios along three probe directions and a same-sign RF Stark shift about (59/400)² = 0.02176 of nominal dilation. A free residual field shift proportional to v² is exactly degenerate with β at one drive frequency. If the plot includes the full shift with this calibration, its slope measures (1+β+0.02176)G². If corrected beforehand, only the residual field shift belongs in that formula. The main publication identifies the horizontal bars as the spread of measured speeds. The run-level large-amplitude speed calibration and applied RF correction could not be verified from the material recovered here. [Companion apparatus characterization](https://arxiv.org/abs/0911.4527v2)

## What the printed bars support

The [source manifest](../data/chou-clock-controls.json) pins the official PDF, embedded image, tick calibration and outer red glyph boundaries. Use the inset for the three lowest speeds and the main panel for the remaining four. The vertical extent represents displayed statistical error, and the horizontal extent represents speed spread. They specify neither a joint coverage probability nor a likelihood. Let each rectangle span [xlo,xhi] × [ylo,yhi] with x = 10¹⁵v²/(2c²) and y the shift in units of 10⁻¹⁵. For y=b−s x, s≥0, a point from every rectangle can lie on the line iff the largest ylo+s xlo is no larger than the smallest yhi+s xhi. This removes the free clock offset b. Intersecting these linear inequalities gives the entire feasible interval.

| Extra pixels on every edge | Multiplier on plotted vertical half-width | Feasible slope s |
|---|---|---|
| 0 | 1 | 1.0022–1.1230 |
| 1 | 1 | 0.9857–1.1301 |
| 2 | 1 | 0.9693–1.1372 |
| 2 | 2 | 0.8642–1.1758 |

A one-pixel choice reverses whether unity is included. An independent color selection gives 0.9670–1.1362 with two extra pixels. This sensitivity rules out interpreting the unpadded lower endpoint as evidence for an anomaly. A two-coefficient joint inference would require calibrated speed and RF response, stability across the height change and shared uncertainties for the two interventions. A drive-frequency scan at fixed ion species can supply an independent shape test when the electric and kinetic terms scale differently with frequency.

Run `python3 -m experiments.controlled_clocks` offline. To recheck against the source, extract the second page with `pdfimages -f 2 -l 2 -j 2447.pdf ion` and pass `--verify-jpeg ion-000.jpg`.

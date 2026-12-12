# 768 · A finite particle sum does not guarantee a small quartic

**LV2/P1.** [Protocol 89e8f3c](../predictions/clock-smooth-contact.md). Keep the calibrated radiation history and canonical field coordinate of [165](165-restricted-early-interactions.md). For the fixed-history scalar reconstruction see [Padmanabhan](https://arxiv.org/abs/hep-th/0204150v1). Test the transition of [766](766-clock-tension-smooth.md) from inside the rounded region. No change of late cosmology or fit enters.

## Differentiate along the selected branch

Put δ=(λ_c−λ₀)/(Q/W−λ₀), x=.178 a_m⁶, a_m=10⁻⁸, g=K_λ, j=1−δt and m=K/λ₀=1+xδ∫₀ᵗg(w)dw. From the stationary equation and kinetic charge,

    a=a_m [j/(mg)]^(1/6),    u²=xjg/(m+xjg),    T=2.72·10⁻¹¹ m/(1+x) eV⁴.
    d ln a/dt=−(δ/j+xδg/m+g′/g)/6,
    d/dq=[H/(√T u d ln a/dt)] d/dt,    H=1.38·10⁻³⁵ a⁻² eV.

Here t is the constitutive coordinate, decreasing as the field q increases. Taylor-expand the **derivative** g to cubic order about each sample and integrate to obtain m through fourth order. Apply the last differential operator four times by truncated multiplication, reducing the degree each time. Keeping j separate avoids subtracting nearly equal order-one numbers to recover the kinetic charge.

Run the [driver](../experiments/clock_smooth_contact.py) with `uv run --no-project --with mpmath==1.3.0 python -B -m experiments.clock_smooth_contact`. These are signed dimensionless contacts at the largest absolute sample for each width, t=1/n, 2≤n≤32.

| 1/δ | n | T⁽⁴⁾ | Relative movement, 45 to 70 places |
|---:|---:|---:|---:|
| 2 | 11 | −9.00550·10⁻¹⁰ | 2.10·10⁻⁴⁴ or less |
| 10 | 9 | 5.25579·10⁻⁷ | 6.91·10⁻⁴⁴ or less |
| 100 | 11 | .00399020 | 7.77·10⁻⁴³ or less |
| 1000 | 14 | 13.21789 | 6.69·10⁻⁴² or less |
| 10000 | 16 | 51530.46 | 2.44·10⁻⁴⁰ or less |
| 1000000 | 21 | 2.95208·10¹¹ | 3.41·10⁻³⁹ or less |

All maximizing indices agree. The last two examples exceed 8π, rejecting uniform passage for these widths. The other four are unresolved between samples and outside the grid. Working precision checks do not test the derivation or bound discretization error.

**Judgments.** Conditional draft pending review. This qualifies a proposed early repair and says nothing directly about a measured spectrum. It is a contact diagnostic, leaving exchange, gravity, nonlocal vertices, higher operators and finite-duration evolution open. A local scalar supplied the same profile gives the same answer. ΛCDM needs no profile, width or incoming scalar state. No predictive or explanatory superiority follows.

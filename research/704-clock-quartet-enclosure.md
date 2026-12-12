# 704 · Analytic control of the finite standing-wave readings

**LV2/P1.** [Protocol 856cd0f](../predictions/clock-quartet-enclosure.md). Use [701](701-clock-quartet-duration.md)'s variables, e=10⁻⁶ and N=50. The following inequalities do not use its numerical integration. They concern the same retrospectively selected duration.

## Oscillator estimates

Use conformal phase t=2z/(a+1). Then a=1+et, 0≤z−t≤.00125 and multiplying L_j y by a³ gives (a y)_{tt}+(j−6e²/a²)(a y). Write F=af here only. Duhamel at frequency one gives |F−sin t| and |F_t−cos t| below 4×10⁻¹⁰ since the integrated mass perturbation is at most 3×10⁻¹⁰. Thus |f−sin z|<.00131, |f|<1.00001, |f′|<1.001.

For j=2,1 compare ap,aq with the frozen functions

    P(t)=−1/4−cos(2t)/4+cos(√2t)/2,
    Q(t)=−1/2−cos(2t)/6+2cos(t)/3.

Both have zero data and forcing −sin²t. The actual driving term −a⁻⁸F² changes by less than .000401. Integrating for at most 50 with the mass perturbation as above bounds both position and conformal derivative errors below .0201, since the two frozen positions have magnitude below two. The frozen first and second derivatives have magnitudes below two and three respectively. Returning to z, position and derivative discrepancies from P(z),Q(z) are each below .025, using y′=(ay)_t/a²−e(ay)/a³. Hence |B|<4, |B′|<4 for B=p+2q by the displayed formulas. The rescaled cubic forcing a³L₁s has magnitude below 1.001. The same oscillator estimate gives |s|,|s′|<51.

## Endpoint cancellation

At N the [rational replay](../experiments/clock_quartet_enclosure.py) brackets 1000 times sin N, cos N, P+2Q and P′+2Q′ between successive integers with respective lower endpoints −263,964,−479,−948. Run python3 -m experiments.clock_quartet_enclosure. Taylor remainders through degrees 400 and 401 at arguments at most 100 are below 10⁻⁶⁰. Using the sine divided by its argument removes the only irrational frequency from the arithmetic. In particular −.554<B<−.403, −1.023<B′<−.872, −.265<f<−.260 and .963<f′<.967 at N. The last bound follows by converting F_t as above. The products f′B and fB′ oppose each other. Consequently

    |(∂−i)(f B)| ≤ √[(.967×.554−.260×.872)²+(.265×.554)²] < .35.

Using the product rule in 701 gives the exact identity

    J=a⁻⁹ f³−L₁(f B)−18e a³s′−216e² a s−18e² a⁻⁴ f B.

For the average with exp(iz), the deviation of the sin³z carrier from 3i/8 is at most .01125 by the three nonresonant frequencies of absolute values 2,2,4 and respective weights 3/8,1/8,1/8. Replacing sin³z by a⁻⁹ f³ costs below .0045. Replacing L₁ on the product by ∂²+1 costs below .0005 since |f B|<4.01, |(f B)′|<8.1 and |a⁻²−1|≤.0001. The remaining endpoint costs below .35/50=.007. The three explicit e terms together cost below .001. Thus the exact trace error from 3i/8 is below .02425.

For the scalar quadrature integrate (∂²+1)s. Replacing sin³z by a⁻¹⁴ f³ costs below .0047, pair forcing below 10⁻⁹ and the friction, mass and frequency terms below .0053 in total by the bounds on s,s′. Including the nonresonant .01125 gives error below .0213.

## From the integral to the compact benchmark

Use [703](703-clock-quartet-benchmark.md)'s analytic comparison, which costs below .000005 in the trace. For the field use the declared background q coordinate in 699 pulled back to the same radiation elements. Its dimensionless triple α derivative and elapsed z derivative differ from the radiation-limit values by less than 2×10⁻²⁷ each. Indeed the coordinate errors are below 10⁻²⁷ there. Spatial translation of Y,Y′ costs less than 10⁻⁵⁰ by their frequency bounds. The chain rule also adds the spatial gradient times the radiation velocity and a lapse of proper time quadratic in that velocity. Time translation costs at most the first time derivative times the degree-two time shift, using the Y″ bound for the velocity. All these event corrections are below 10⁻⁵⁰. Multiplying their combined field and derivative error allowance 4×10⁻²⁷ by h⁴/(216N) costs below .000001. Thus both exact compact readings clear .0375.

**Judgments.** Conditional proved-math supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-quartet-enclosure.md). The field response is a normalized derivative in a chosen reconstructed coordinate. The trace is an ordinary curvature reading for the specified incident data. Their agreement with the same carrier tests different vertices. This does not turn the outgoing derivative into a scattering matrix, a measurement of the early state or an exclusion of the action. No explanatory saving or predictive preference follows.

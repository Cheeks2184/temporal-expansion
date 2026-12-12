# 608 · A gravitating nonlinear continuation for the finite velocity repair

**LV2/P1–P2.** Use the [registered interval](../predictions/clock-boost-constraints.md), [606 compensation](606-clock-boost-constraints.md) and [607 equations](607-clock-boost-evolution.md). This is an existence estimate for a restricted analytic family. It adds no independent incoming ordinary modes. The scale and field variables are those of [605](605-clock-offset-boost.md), with all spatial contractions now using the evolving metric as in 607.

## Geometric and matter norms

Use s=−ln x∈[0,ln(10/3)] and λ=.05−.01s>.0379. Take the weighted sums in 605 with Frobenius tensor lengths. Subscript 1 denotes insertion of one factor |2πn_mode|/200. In particular ‖Df‖≤κ‖f‖₁ with κ=6.23×10⁻⁶. E denotes the sum of norms of m_s−I, B_l, C, δ, e−1 and J. Here B_l=m_s B is symmetric, and C=Dm_s. Write M=‖G‖+‖U‖. Bootstrap

    E≤10⁻¹⁸,      M≤200,      ‖Z‖≤.03.

The reference h lies between 1 and 1.000001 and 1.99≤η≤2. Use the symmetric lower form of the curvature equation, symmetrizing its right side on independent auxiliary data. Metric inverse contractions cost at most 1.001 per index by the Neumann series about I. All derivative estimates below are spatial, before differentiating the moving weight.

We give explicit generous bounds to track the derivative loss. For connection calculations use C for Dm_s and hence Dm_s⁻¹=−m_s⁻¹ C m_s⁻¹. Then

    ‖Γ‖≤2E,     ‖DΓ‖≤2κ E₁+3E²,
    ‖Ric_lower‖≤20κ E₁+100E².

Indeed Γ is one half the inverse applied to three permutations of C. Ricci uses two contractions of DΓ and two quadratic terms in Γ, with each internal trace costing at most √3. For radiation, expanding the square root of 606 about J=0 gives

    ‖p−1/3‖≤.34E,   ‖P−I/3‖≤.60E,
    ‖DP‖≤3κ E₁+10E².

For example p=e/3 plus terms quadratic in J with analytic denominator bounded away from zero, using ‖1/e‖≤1.001. The differentiated quadratic terms have a factor E multiplying DJ or a factor E² multiplying De or C. Metric compatibility cancels the connection on the identity. Thus the sum of the two radiation divergences costs at most 20κ E₁+100E², including raising J.

The 605 inversion remains valid. In 606's stress formula use |SG/x| in the spatial metric and the velocity SUF/x³. The pressure, energy and momentum deviations from the plateau stress have summed norm below 10⁻⁴³ρ⋆ by ‖t/d−1‖≤.035, S²<10⁻⁵⁵ and x≥.3. Relative to M_P² H_*² the sum is below 10⁻⁷⁷ (M_P is the reduced Planck mass denoted M in 607). There is no spatial derivative of the dark stress in the metric equation.

## Closing the estimates

The geometric and ordinary equations imply

    D⁺E ≤ (100κ−.01) E₁ + 60 E + 10⁻⁷⁵.

For clarity, m_s′ costs 2E, C′ costs 2κ E₁, δ′ costs 2E, and the two radiation rows apart from divergence together cost at most 4E. The lower expansion row apart from Ricci and stress costs below 6E from |η−3|≤1.01, |β|≤1.74 E and the quadratic term. Radiation is traceless in spacetime, so its stress contribution costs less than 2E. Normal dust adds at most 3E by its fractional density and zero spatial stress. These ceilings leave room for the displayed quadratic terms. With E(0)<10⁻⁸⁰, integration gives E<10⁻⁴⁴ on the interval.

For the scalar rows the convolution estimates of 605 apply with D acting also on the inverse metric. Use C for these derivatives. The divergence of G^i/F costs at most 4κ M₁+10⁴E including connection and inverse derivatives. The gradient of UF costs at most 2κ M₁+10⁴E since each derivative of the radicand contains S². The moving radius thus gives

    D⁺M ≤ (12κ−.01) M₁ + 10⁵ E + 6.24 x⁵.

Here x⁻¹≤10/3 multiplies the UF derivative, and x³≤1 multiplies the other flux. Consequently M<153 throughout. The change of Z is at most (b/d)⁴ 201(1/.3−1)<10⁻⁶. All bootstrap margins improve strictly.

## Existence and orientation

For a finite approximation, project the right sides and initial values to a growing Fourier ball. Use C′=2D B_l and m_s′=2 B_l, which preserve compatibility exactly. Use the same projected scalar gradient relation as in 605. The symmetric version of the lower evolution has the same estimates because symmetrization contracts the norm. The bounds are independent of the ball. At any smaller radius spatial derivatives cost finite factors and tails tend uniformly to zero. The finite solutions are equicontinuous there by the equations. Compactness and passage to the limit give a smooth solution with the unprojected analytic products. Projection need not preserve the Einstein constraints at finite order. The limit has the exact initial data and solves the spatial equations with separately conserved sources. The Bianchi constraint system has unique zero evolution from these analytic data, for instance by the same shrinking-radius estimate for a linear first-order system on successive short intervals.

For a pointwise bound at radius zero use ‖Df‖₀≤κ‖f‖_λ/(λ exp(1)). Thus |D(UF)|<.0123 and |∇_i(G^i/F)|<.022, the latter allowing a √3 trace and the small connection. Integrating the scalar rows gives |G|<1.83 and |U−1.2(1+x⁵)|<.06 using .001 launch error, .022/3 flux, and 1.2×.04001 potential and reference-rate error. Spatial contractions differ from the flat ones by less than one per mille. Since 1.2(x⁻²+x³)>2.35 and .06/1.2=.05, UF/x²>2.22. The gradient stays timelike. All radiation and metric variables are regular and the fractional spatial metric error is below the .0001 requirement.

**Judgments.** Conditional mathematical draft pending review. The same synthetic event as 605 suffices, with no extra stochastic factor. Gravity does not force loss of the repaired local clock on this finite interval with the compensating radiation. Independent ordinary fluctuations, changing species, evolution across the remainder of the observational era, and a dynamical source of the speed remain open. The local GR scalar uses the same inputs. No observational preference, explanatory saving or repair of the compact law follows.

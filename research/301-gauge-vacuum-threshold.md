# 301. How many flavor masses can give the same flat vacuum?

**LV1/D49.** The registered test varies a supersymmetric flavor mass at fixed ultraviolet gauge coupling, adjoint mass and gravitational matching. Can a choice among the vacua of the one-flavor theory give an isolated supersymmetric Minkowski solution throughout a mass interval? The equal-input baseline is ordinary four-dimensional supergravity with the same gauge material. A positive result would supply a vacuum-selection premise. Connecting it to the rolling lapse and its physical scales would still require a finite-density construction. [Decision program](../ROADMAP.md)

## A finite test allowing changes of branch

Use the Seiberg–Witten coordinate convention for SU(2) with one fundamental hypermultiplet, a nonzero holomorphic scale Λ₁ and an adjoint perturbation μ Tr Φ². Write L = Λ₁³. At a simple singularity the curve polynomial and its first derivative vanish at x. Here x and u have mass dimension two, m and μ dimension one. [Seiberg and Witten, Eq. 12.8](https://arxiv.org/pdf/hep-th/9408099#page=46)

    F = x³ − u x² + m L x/4 − L²/64 = 0,
    Fₓ = 3x² − 2u x + m L/4 = 0.

Since L ≠ 0, x cannot vanish. Eliminating m gives the following parametrization.

    u(x) = 2x + L²/(64x²),       m(x) = 4(2ux − 3x²)/L.

In a duality patch with one light charged pair M, M̃, take the local superpotential W = √2 a M M̃ + μ u(a,m) + C, where a is its vanishing central-charge coordinate and C is a fixed complex contact term. This formula uses the small-adjoint-mass rigid gauge superpotential as Wilsonian input to two-derivative supergravity. On the condensed branch, the ordinary critical equations set a = 0 and M M̃ = −μ ∂ₐu/√2. Assume zero Fayet–Iliopoulos source, a regular D-flat representative and a positive finite gauge kinetic coefficient. The D equation and gauge quotient remove the relative magnitude and gauge phase. At a simple singularity with finite nonzero ∂ₐu and a regular positive metric the local solution is isolated modulo gauge. Planck-suppressed deformations of W, additional moduli, and collisions of mutually nonlocal states are outside this test. [Gorsky, Vainshtein and Yung, Sec. 3](https://arxiv.org/pdf/hep-th/0004087v2)

Supersymmetric Minkowski space requires W = 0 and ∂W = 0 as well as vanishing gauge D terms. At W = 0 these conditions hold for any regular Kähler potential with positive kinetic metric. Thus the critical value must be u₀ = −C/μ. At this fixed value every candidate double root solves

    2x³ − u₀ x² + L²/64 = 0.

There are at most three distinct x over the complex numbers, each assigning a single m through the displayed m(x). Even allowing the state to switch freely among all three singularities, **at most three distinct holomorphic flavor masses** can meet this flatness condition. Four distinct mass settings falsify continuous protection for any one constant C. Some of the permitted algebraic roots may represent degenerate singularities outside the assumed effective theory. This is a necessary bound independent of such points. On each regular branch, differentiating F along its double root also gives du/dm = L/(4x) ≠ 0. The local test detects loss of flatness after an infinitesimal change on the prepared branch. [Supergravity vacuum conditions](https://arxiv.org/abs/math/0402326)

## A larger class of gravitational contacts

There is a stronger test for a common contact C(m) specified by a rational function of the mass. Hold μ and L nonzero and independent of m. Flatness on any open regular branch would require u = −C(m)/μ. Then u and du/dm would be rational in m. Since the derivative never vanishes there, x(m) = L/(4 du/dm) would also be rational. The exact mass map obtained above is

    m(x) = 4x²/L + L/(8x).

As a rational map of the complex projective line it has degree three. The numerator of its reduced fraction has a nonzero constant term and degree three, while the denominator has degree one. Substituting the putative x(m) would give the identity on an interval, hence identically as rational functions. Degrees multiply under composition of nonconstant rational maps. The identity has degree one, which cannot equal three times the degree of x(m). A constant x cannot cover the interval either. This excludes every fixed finite polynomial or rational contact, including ones chosen after inspecting the target. The result permits a locally holomorphic *algebraic* contact chosen on a sheet, and dynamical fields can generate such functions when eliminated. Their vacuum equations, state selection and gravitational matching then enter the comparison.

## Independent material description and physical interpretation

The condensate equations give a second way to check the polynomial argument. In the N=2 Yukawa normalization of Gorsky, Vainshtein and Yung, use the meson v with dimension two. Their holomorphic function including the chosen contact is W = m v − v²/(4μ) + μ²L/(4v) + C. Stationarity gives m = v/(2μ) + μ²L/(4v²). Substitution into W = 0 yields v³ + 4μ C v + 2μ³L = 0. Each nonzero root again specifies one mass. Setting v = μL/(4x) maps the two cubics exactly into one another. The stationary response dW/dm = v also reproduces μ du/dm. These equalities concern holomorphic vacuum values. The meson alone does not describe the propagating light degrees of freedom in the monopole region. [Gorsky, Vainshtein and Yung, Eqs. 3, 7 and 19](https://arxiv.org/pdf/hep-th/0004087v2)

The rigid wall central charge is proportional to μ times a difference of two singular values of u, so the common contact cancels. A wall tension saturates the bound only if the appropriate BPS wall exists. Gravity couples to the absolute superpotential through exp(K/Mₚ²)|W|². A change u → u + f(m) requires C → C − μ f(m) to preserve this theory. Specifying a contact function that cancels the selected branch for all m gives a different matching prescription unless independently derived. The obstruction concerns supersymmetric Minkowski vacua. It does not compute the curvature at the old field configuration or rule out nonsupersymmetric cancellations.

**Assumptions and judgments.** Both descriptions spend the gauge group and matter representation, supersymmetric Yukawa coupling, ultraviolet coupling and phase at a reference scale, μ, the flavor mass, the discrete state choice, regular kinetic terms, Planck mass, and the common gravitational contact. Converting the holomorphic mass settings to physical pole masses in ordinary matter units requires a calibrated matching map. No target data enter. Empirical viability of a cosmological state remains open. The two descriptions tie on the stated vacuum test, with no withheld observation. Explanatory protection across a flavor threshold is unsupported in the one-copy model with constant contact. The different R-symmetric material in [note 278](278-quantum-meson-threshold.md) already gives an isolated flat hidden vacuum on its specified branch. It spends extra fields and alignment couplings. Neither material yet derives the calibrated rolling stress or cancels a general ordinary-sector vacuum shift. A microscopic symmetry or dynamics fixing the absolute contact across independently varied thresholds, with an isolated state and a matched physical mass standard, would reopen this comparison.

The [independent derivation](../reviews/2026-12-09-transfer/seiberg-witten-vacuum-derivation.md) recovers the finite bound, checks the microscopic R transformations including flavor interchange, and extends the rational-contact obstruction to a globally single-valued holomorphic contact on the mass plane with the collision values removed. Continuation around the removed values permutes the sheets of the connected cover. A sheet-specific contact on a simply connected patch is still possible.

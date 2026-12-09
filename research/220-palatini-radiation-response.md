# 220. Which trace-only affine theories preserve the ordinary radiation response?

**LV1/D47.** A connection determined by the *trace* of ordinary stress would be insensitive to the amount of ideal radiation in its algebraic equation. This offers an independent way around the explicit radiation dependence of the determinant in note 218. Give the proposal an arbitrary Palatini function f, and ask what can still be generated if physical expansion responds to an independent radiation increment with the standard constant Newton normalization. A positive result would replace the rolling source on a family of histories. A necessary restriction on all such functions is more informative than fitting one reconstructed expansion. The primary Friedmann and trace equations are those of Fay, Tavakol and Tsujikawa. [Primary derivation, Eqs. (6)–(10)](https://arxiv.org/abs/astro-ph/0701479) · [Determinant test](218-affine-volume-clock.md)

### Fixing the coefficient of radiation

Use the action (M²/2)∫√−g f(ℛ) plus conserved dust and ideal radiation coupled only to g, with ℛ=g⁻¹·Ric(Γ), torsionless independent Γ and no direct matter coupling to it. Matter proper time and spatial volumes use g. On an open interval of dust density m>0 assume a differentiable trace branch ℛ=ℛ(m), F=f′(ℛ)>0, and spatially flat homogeneous expansion. The trace and connection equations are Fℛ−2f=−m/M² and q=Fg with Γ compatible with q. An algebraic integration branch or a normalization of f is part of the proposal. Radiation density r can vary independently at each m.

Write H=d ln a/dτ, and conserve dust m∝a⁻³. The auxiliary scale factor is √F a and its time increment is √F dτ. From the auxiliary Einstein constraint the physical rate is

    3H²=[(m+r)/M²+(ℛF−f)/2]/(F D²),
    D=1−(3/2)m F_m/F.

Take D≠0. This formula can also be checked directly from 6F(H+Ḟ/(2F))²=f+(m+2r)/M² using the trace. For an ordinary radiation response with the same constant normalization across histories, FD² must be constant. Allow an arbitrary calibration of M. With u=√F the condition is (u−3m u_m)²=C>0. On a connected branch put α=±√C. Integrating gives

    u=α+β m¹ᐟ³ >0.

In particular a positive finite vacuum F and bounded F_m all the way to m=0 would force β=0 on an interval stretching to that endpoint. A local argument on arbitrary finite intervals must also test β≠0. The sign of D was not fixed in deriving these possibilities.

### The dust dependence left by the trace

Differentiating the trace with respect to m gives (ℛ/F)_m=1/(M²F²). Put t=m¹ᐟ³. Since d[t³/(α(α+βt)³)]/dt=3t²/(α+βt)⁴, the general result on the branch is

    ℛ/F=K + m/[M² α u³],        ℛF=K u⁴ + m u/(M²α).

Here K has dimensions of curvature, β has units of inverse cube root of an energy density and α is dimensionless. Inserting f=(ℛF+m/M²)/2 gives

    3H² = r/(M²α²) + m/(M²α²) + β m⁴ᐟ³/(4M²α³)
           + K(α+β m¹ᐟ³)⁴/(4α²).

This is a necessary form. Whether a particular parametric branch defines a single-valued f over a larger curvature range is a further restriction. At β=0 it recovers Einstein dust, radiation and an arbitrary constant curvature term. As a nonconstant local check set K=0, α=1, β>0. Then ℛ=m/(M²u) increases strictly, and f=(ℛF+m/M²)/2 defines a local f with f′=F. This branch supplies a term proportional to m⁴ᐟ³ while leaving the response to independent r unchanged. Testing just one dust abundance would miss that freedom.

For the geometrically restricted clock, fix the ordinary dust mass mV in a comoving cell, the dark charge Q and winding W. Along this chosen common composition, the added energy per unit volume is R_* m/√(m²+d²), where R_*,d>0 follow from the two material normalizations and the chosen dust mass. Thus even after permitting a recalibration of dust, the target intercept contains t³/√(t⁶+d²). It cannot equal a polynomial of degree at most four in t on any open interval. For example both expressions have analytic continuations along positive real t to zero, and the target has a nonvanishing t⁹ coefficient for R_*>0, d>0. Adding an independent vacuum constant, dust, or a radiationlike t⁴ term cannot remove it. This algebraic comparison invokes no physical continuation of a branch or fit to m=0.

**Decision.** Trace blindness of the connection does make H² affine in r. Requiring the correct *coefficient* on an interval restricts the remaining expansion to a polynomial in inverse scale factor of degree at most four. None supplies the finite-transition κ=2 rolling source on the same interval even at one fixed dark-to-dust composition across the radiation changes. Empirical adequacy of Palatini models fitted on one observed trajectory is a separate question. No new data or predictive advantage enters. The input inventory includes M, arbitrary f, metric, auxiliary connection, stress conservation and minimal coupling, branch and ordinary abundances. The trace-conformal metric supplies no separately calibrated dark clock and the integration constant governing the vacuum is unrestricted by the radiation-response criterion. Equal-input affine and auxiliary descriptions agree, with standard GR recovered in the linear branch. A curvature invariant beyond the trace or an independent material variable requires fresh equations and a spectator test. No approximate exclusion at finite observational precision follows from this exact identity.

[Independent branch, normalization and polynomial checks](../reviews/2026-12-09-transfer/compact-curvature-and-trace-gravity.md).

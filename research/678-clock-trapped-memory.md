# 678 · No fixed finite set of continuous interior summaries suffices

**LV2/P3.** [Registration 2096902](../predictions/clock-trapped-memory.md). Ask for an exact short-time exterior prediction on all the following smooth data, conditional on smooth development on the regular branch. The data outside the excision, including a collar, are supplied in full. The extra information is d real numbers at launch, continuous on every smooth finite-parameter family. Time series, spatially varying boundary data and discontinuous encodings are outside this test. The [massive velocity hierarchy](https://arxiv.org/abs/2104.00703) and [Borsuk–Ulam theorem](https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2021/11/borsuk.pdf) are established inputs.

## A common geometry

Use [677](677-clock-trapped-excision.md) without its signed bump. Set U=HR in a neighborhood of the center before tapering where B=0. Here Γ=1. Retain the common volume adjustment. Introduce a small smooth isotropic massive collisionless population of uniform energy density everywhere by removing the same amount of positive comoving dust. Its pressure does not enter the constraints. Keep a positive dust reserve, the same two dark charges, constant initial lapse N₀ and the same extrinsic curvature everywhere for every member of the family.

Inside that flat core take a nonnegative nonzero smooth spatial bump b. In initial orthonormal momenta q put E=√(m²+|q|²), x=|q|²/E², m>0. For each j=2,...,d+2 project E x^j off the span of 1 and E x^i for 0≤i<j in the positive radial annulus weight w d³q of [629](629-clock-relic-support.md). Call the residual l_j. It has positive norm since 1/E=√(1−x)/m is no polynomial on the open interval. Add

    b w Σ_j c_j l_j

to a common radial population positive on the weight support. All c in a sufficiently small open ball give nonnegative data with identical particle current and stress. Distinct coefficient vectors first differing at j=n+1 have differences ΔM_i=∫E x^i Δf d³q zero for i≤n, and ΔM_(n+1)=b Δc_(n+1) ‖l_(n+1)‖². Units are absorbed in c. The spatial average of this last moment is nonzero.

## Why streaming cannot advance the difference

Use u=N₀(φ−φ₀), zero shift. First transport the distribution difference on a **common** metric. In the core use Cartesian covariant momenta. The relevant time derivatives up to first stress difference may be computed on a spatially flat FLRW patch. To see this, take as reference the common unperturbed population and supply its actual smooth K(φ) as an external scalar coefficient. The homogeneous core data solve the local equations there with this coefficient, by local uniqueness or simply by recursively evaluating the equations at launch. For comparing any two perturbed populations whose lower moments agree but differ from the reference, a more general degree argument below avoids assuming their common later jets are FLRW.

In normal orthonormal frames let v be the three-velocity. Moments have weight E times a polynomial in v. Along a geodesic parametrized by u, spatial transport is (N/N₀)v in the frame. The normal-frame energy obeys

    d ln E/du = −(N/N₀)(B_ab v^a v^b + a_b v^b),

where B is the expansion tensor of the normal and a its acceleration. This follows by contracting the covariant derivative of the normal with the momentum twice. The spatial momentum derivative divided by E is at most quadratic in v by the frame geodesic equation. Hence dv/du has degree at most three, with cubic part (N/N₀)v B_ab v^a v^b. To differentiate a spatial moment, test against a smooth spatial function with proper volume. The particle measure dV d³q is conserved under the slice map by Hamiltonian transport in covariant momenta. Derivatives of the test function add at most one velocity power. The change of proper volume on returning to pointwise moments costs none.

Thus each derivative raises degree by at most two. On a homogeneous polynomial of degree l the only term raising it by two is multiplication by (l−1)(N/N₀)B_ab v^a v^b, by Euler's identity. Derivatives hitting earlier geometric coefficients cannot attain the top degree. On the bump B_ab=H δ_ab at launch. Isotropy kills all odd polynomials and reduces every even one to the corresponding radial moment. Starting from density, momentum and spatial stress with degrees 0,1,2, all differences therefore vanish through order n−1. At order n only stress can differ, and

    Δ(tr S) = C_n ΔM_(n+1) u^n + O(u^(n+1)),    C_n=(2n−1)!! H^n/n!.

This holds pointwise by arbitrary test functions. The same argument for a finite Taylor jet of the actual pair uses common coefficients at each preceding step. Indeed stress agreement through order r−1 gives equal extrinsic curvature through r by the Einstein evolution, equal spatial metric through r+1 and equal lapse and ln|K| through r+1 by [178](178-compact-pressure-response.md). Dust evolution uses only the common geometry. The n-th transport derivative needs B and acceleration only through n−1. This closes the induction starting with the identical geometric data. No linearization in c is used.

## A triangular sequence of exterior derivatives

Raychaudhuri first differs through the pressure term. Writing h=A/N₀² and averaging with launch proper volume gives

    Δθ = −C_n ΔM_(n+1) u^(n+1)/[2M²(n+1)] + O(u^(n+2)),
    Δ ln|K| = h C_n ⟨ΔM_(n+1)⟩ u^(n+2)/[M²(n+1)(n+2)] + O(u^(n+3)).

Here M is the reduced Planck mass. In the multiplier ratio the volume and lapse differences start one order after Δθ. At the exterior dust observer the local Δθ coefficient displayed above vanishes. The outer homogeneous patch evolves with each supplied K separately, so the local scale, dust and gas differ only beyond order n+2. The lapse difference first enters elapsed proper time at order n+3. Conservation and p_d ρ_d=−K²/b_clock² now give

    Δℛ_ext(τ) = −6p₀ h C_n ⟨ΔM_(n+1)⟩ τ^(n+2)/[M⁴(n+1)(n+2)] + O(τ^(n+3)).

For n=1 this recovers 629 with the actual volume measure. Since p₀<0 the leading sign is that of the unmatched moment. Every pair of distinct parameters has a distinct exterior curvature germ, even though exterior initial data and charges coincide. Restrict the coefficients to a small sphere S^d. Any continuous d-number summary agrees on some antipodal pair. No decoder, even discontinuous, can give both correct exterior germs. The argument also applies to a fixed number of spatial integrals or smooth launch derivatives.

**Judgments.** Conditional draft pending review. This is a cost of exact exterior evolution in the compact model with unrestricted smooth massive preparations. Ordinary local GR with common prescribed scalar and identical exterior inputs gives zero difference before causal contact. The compact model still has the complete interior on a regular Cauchy surface. This test supplies no loss of full-data uniqueness, no singular continuation theorem and no lower bound on errors at finite precision. A specified finite-parameter gas preparation could remove the obstruction. Neither realistic collapse, empirical exclusion, predictive superiority nor reduction of an independent ΛCDM input follows.

# 490 · Is instantaneous gradient matching a preserved initial-state principle?

**LV2/P1–P3.** [471](471-curvature-and-entropy.md) allows distinct compact curvature profiles on a single slice. A possible stronger selection law is that radiation and the rolling material share enthalpy-normalized spatial density gradients throughout a time interval. Test its tangency at an initially untilted slice. A nonzero derivative at any point excludes persistence for that preparation. This is a local derivation with no parameter scan. [Langlois and Vernizzi](https://arxiv.org/abs/astro-ph/0601271) give a covariant framework for nonlinear fluid covectors. The object tested here is defined specifically on physical clock slices.

Use the notation of [187](187-plane-dark-compression.md) and 471. The normal n follows the dark clock, t is its calibrated value, shift vanishes in normal-transported coordinates and a dot denotes ∂t. Write s=1/X, N²=A+b²s², κλ=∂t ln|λ|. On each slice λ is spatially constant. Let σ be the radiation rest entropy density with ρᵣ=Cσ^(4/3). The spatial one-form

    Eᵢ = Dᵢρᵣ/(ρᵣ+pᵣ) − Dᵢρd/(ρd+pd) = ∂ᵢ ln(σ/X)

uses rest densities pulled back to the same clock slice. Its zero is invariant under spatial relabeling. It is neither the entropy per label nor a claim about all definitions of the growing adiabatic mode.

Assume smooth evolution, separate dark and radiation stress conservation, conserved perfect radiation entropy, and radiation initially equal to n everywhere. The spatial divergence of relative velocity then vanishes on this slice, and the derivative of its Lorentz factor is zero at coincidence. With θ=∇·n, radiation gives ∂t ln σ=−Nθ. The dark identity ρd+pd=ρd A/N² and energy conservation give

    ∂t ln X = −Nθ − (N²/A) κλ,
    κλ = −2A ∫sNθ dV / ∫sN² dV.

The second line follows by differentiating the winding ∫s dV using ∂t dV=Nθ dV. Thus, right on the matched slice,

    ∂t Eᵢ = (κλ/A) ∂ᵢN²
           = −2κλ (N²−A)/A ∂ᵢ ln X.

Because E vanishes initially the projected Lie derivative along n is this expression divided by N, with no transport correction. It has units of inverse proper time times inverse proper distance in an orthonormal frame. A change of the clock parameter cannot turn a nonzero result into zero. At θ=3H>0 the coefficient has definite sign for positive A,b,s. On a connected slice any nonconstant smooth X therefore violates the proposed persistence law immediately. A zero weighted expansion removes this particular inference. A tilted initial state adds a relative flux divergence and a derivative of the relative Lorentz factor. Neither case is tested by 471.

**Independent mechanical check.** At coincidence the Euler accelerations differ by (c_d²−1/3)D ln X for radiation minus dark, with c_d²=(N²−A)/N². Even if the homogeneous value is 1/3, it cannot equal 1/3 on an open set with nonvanishing D X. The tangent above is stronger at that crossing. Linearized around uniform expansion its proper coefficient on D ln X is 4θ c_d², nonzero there. Radiation velocity derivatives first affect later density evolution. The initial mismatch in E comes from the evolving λ in the density-to-X relation, without radiation entropy production.

**Judgments.** Conditional proved-math supporting corollary after [independent review](../reviews/2026-12-11-transfer/entropy-tangency.md). Exact gradient locking of the initially comoving family would remove these nonconstant data at the cost of a dynamically incompatible restriction. This leaves regular growing data with small nonzero relative gradients or tilt open. No instability, observational exclusion or predictive gain follows. GR with the same constrained material gives the same identity. No primordial law is derived. Next determine the leading gradient order in a regular radiation-era mode before applying any restriction to growing data.

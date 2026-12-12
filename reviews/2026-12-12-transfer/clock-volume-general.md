# Independent review of 564 · Nonuniform expansion and tilted dust

**LV2/P2 · Accept as a conditional proved-math supporting corollary.** GPT-6.3 Astra, high effort, reviewing [564](../../research/564-clock-volume-general.md) at `d66b7d8933d339b542587276857471bde9d8b18a` against the [protocol](../../predictions/clock-volume-general.md). A surviving second-order mean, a different tilt cost at fixed mass or a failed constrained example would overturn the reduction. I found none. I used the corrected pressure in 562–563. The numerical checks below are independent regressions, with no survey inputs.

## Differentiate the determinant before changing time

Write brackets for proper means throughout this review. Use a prime for the original clock coordinate derivative at zero shift, U=V′/V and J=√det γ. From J′=NθJ and trace evolution,

    V″/V = ⟨N′θ + N ΔN + N²(2θ²/3 − |Σ|² − R_nn)⟩,
    3 A_V = (V″/V − 2U²/3)/N̄² − U N̄′/N̄³,
    N̄′ = ⟨N′⟩ + ⟨N²θ⟩ − N̄ U.

The two lapse-rate contributions combine to ⟨θ α̇⟩. The Laplacian gives −⟨|∇α|²⟩ on the whole torus. The remaining expansion terms give 2 Var(αθ)/3. In the Ricci term, replacing just (α²−1)ℰ by the constraint changes the shear coefficient to −α²+(α²−1)/4 and leaves −(α²−1)(R/4+θ²/6). This reproduces both exact lines. Mean curvature can still affect the data needed to satisfy the constraints.

A useful independent variable is x=√[(N²−A)/(N₀²−A)]−1, the excess label density per proper volume. Then ⟨x⟩=0 exactly by fixed V,W. Put n=N/N₀=√(1+2gx+gx²), D=⟨n²/(1+x)⟩. Charge conservation and the local pressure give

    ⟨ρ⟩/ρ₀ = ⟨n/(1+x)⟩/D,
    ⟨α²p⟩/p₀ = ⟨n(1+x)⟩/(D⟨n⟩²).

Here D=1+h⟨x²⟩+O(ε³). The two ratios acquire gh/2 and g−h−gh/2 times ⟨x²⟩ respectively, with ℓ₁=gx₁. The latter numerator is essential. For dust normal energy E and flux j, the conserved mass integrand is √(E²−|j|²), and the stress trace is |j|²/E. Thus the mean energy increment and weighted trace together cost 3⟨|j₁|²⟩/(2d₀) in the source, giving −d₀⟨|v₁|²⟩/(4M_P²) in A_V. Holding ⟨E⟩ fixed instead would miss a third of this cost.

From dark conservation the spatially varying part of the logarithmic lapse rate is g t + (2h+g−4)θ₀ℓ. The −4 comes from varying N²/A against the background multiplier rate. Normalization gives ⟨θ α̇⟩=⟨t α̇⟩−⟨θ⟩Cov(α,αθ). Its quadratic coefficients on (t², θ₀ℓt, θ₀²ℓ²) are (g,−3−g,−1). Variance adds (2/3,4/3,2/3) and the constraint correction adds (0,−2/3,−1/6). Dividing by three gives exactly 564. Using the exact proper centering before expansion avoids a spurious second-order measure term.

## Constrained attempt to break the mixed terms

I used M_P²=N₀=ρ₀=V/W=1, h=.4, d₀=2, θ₀=3 and k=2. In a background proper coordinate X put c=cos(kX), γ=exp(2ζ)δ with ζ=εZc plus a constant restoring V. Set N=B(1+εLc), θ=m+εPc and the mixed expansion shear to diag(2,−1,−1)σ/3 with σ=εSc. Choose B from ⟨√(N²−A)⟩=√g. The positive label density integrates to the specified winding and is realized by its cumulative integral along X. Solve

    j_X = 2 ∂_X(θ−σ)/3 − 2σ ∂_Xζ,
    E = R/2 + θ²/3 − σ²/3 − ρ,
    ⟨√(E²−exp(−2ζ)j_X²)⟩ = d₀

for the expanding m near 3. The last derivative in m is 2 at zero amplitude. These are regular initial constraints for small ε with E>|j|. I evaluated V″ above with ΔN=exp(−2ζ)(N_XX+ζ_X N_X), F=√(N²−A), q=−2A⟨NθF⟩/⟨N²F⟩ and N′=F²(Nq/A+θ) from 178. I used 128 equispaced periodic nodes, proper weights and 60 bisections for each scalar root. Across five amplitudes (ε=.04 divided successively by two through .0025) and all rows, the exact split and determinant results differed by less than 10⁻¹⁴ in absolute units.

| (L,P,S,Z) | ΔA_V/ε² at .01 | at .0025 | quadratic limit from 564 |
| --- | ---: | ---: | ---: |
| (.3,.8,.2,.12) | −.43632806 | −.43633300 | −.43633333 |
| (.3,−.8,.2,.12) | .19653507 | .19655428 | .19655556 |
| (0,.8,0,0) | .06399905 | .06399994 | .06400000 |
| (.3,0,0,0) | −.12700064 | −.12700004 | −.12700000 |
| (−.3,0,0,.3) | −.00699886 | −.00699993 | −.00700000 |

The first two rows reverse the expansion fluctuation while recomputing the tilt. The third has uniform initial lapse yet nonzero lapse rate and dust momentum. The last two recover the flat and conformal controls. A half-period translation reverses ε here, explaining the particularly fast convergence. No claim of that symmetry for general data is needed.

## Prior art, relevance and judgments

[Buchert II](https://arxiv.org/abs/gr-qc/0102049) treats lapse backreaction. [Brown, Behrend and Malik, Eqs. 30–31](https://arxiv.org/pdf/0903.3264) give general multifluid averaged equations and perturbative applications. [Buchert, Mourier and Roy, §3 and Eq. 4.8](https://arxiv.org/pdf/1912.04213) distinguish the slice measure with Lorentz-weighted rest mass from the intrinsic fluid measure. The former applies here on the complete periodic leaf. The specific contribution worth retaining is the elimination of second-order means with this rolling pressure, global sector and time normalization. I found no basis for claiming novelty for the general averaging equations.

**Empirical.** No absolute comparison to observed expansion or growth follows from an initial spatial average. **Predictive.** GR gives the same diagnostic when supplied the same constrained material, clock, charges, dust mass and initial fields. Flat ΛCDM lacks this material clock and no common light-cone test was scored. **Explanatory.** The reduction removes a computational unknown while retaining the laws, scales and initial preparation. No saving over the equal-input description is demonstrated. P2 remains open. A growing family with controlled wavelengths and an observable transfer would change the relevance. The calculation assumes smooth developments, fixed volume at comparison, positive background dust and an interior rolling branch. It gives no uniform bound as g tends to zero, at crossing or on a moving cutoff.

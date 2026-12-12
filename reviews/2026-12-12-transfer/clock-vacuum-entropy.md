# Independent review of 753 · Entropy and the compact switch

**LV2/P1 · Accept as a conditional proved-math supporting corollary.** GPT-6.3 Astra, high effort. I reviewed [753](../../research/753-clock-vacuum-entropy.md) at `29d85173db66ba2ff0900ec0e5fac9d6bfb624c3` against [registration 92e4444](../../predictions/clock-vacuum-entropy.md). A zero in the incident relative velocity coefficient, a compensating change of the volume element at fixed total volume, or a singular temperature derivative could defeat the argument. I found none for the specified ideal bath and each allowed nonzero reset harmonic. I used analytic estimates and scalar arithmetic, with no sky access. This review takes [751's corner relation](../../research/751-clock-vacuum-corner.md) as a premise.

## Which velocity enters the entropy flux?

For [744's tightly locked baryons](../../research/744-clock-pair-matter.md) with uniform number per bath entropy and negligible baryon heat capacity, the coupled rest density is strictly increasing in T. In Newtonian gauge the displacement to uniform T is therefore ℋδη = δρ_γ/[3(ρ_γ+p_γ)] = h+d_γ/3. The future normal covector is proportional to −d(η−η_m−δη). Its coordinate velocity is +∇δη, with divergence −k²δη. Subtracting its w from the bath w gives (v_γ−h)+(h+d_γ/3)=U. For a real cosine density harmonic the first-order relative three-velocity is along the wavevector with sine amplitude xU up to orientation. The background relative velocity vanishes, so its linear perturbation is gauge invariant. The derivative here is of the velocity vector. Its norm at coincidence can have a cusp.

I rechecked the incoming bounds of [750](../../research/750-clock-pair-surface.md) for [752's vacuum phase](../../research/752-clock-vacuum-transfer.md). At each earlier a the constant density equals the rolling density at conversion and is at most the earlier rolling density. The vacuum has zero enthalpy. The ordinary weights still obey 1.49<q≤2, f<.725 and q_γ>.3 at reset for both calibrations. The common later history gives x_m≤.07/100^.994<.000720 and x increases up to conversion. At X=.00073, the constraint costs at most (10+4)x²/3 for |M|. The outward derivatives at the h and G₂ faces are below −2.55 and −.162, respectively, and higher moments cost at most 1.8(−.98+X). After division by x² the density derivative is below 3.001 against 4.9 and the velocity derivative below −7.13 against 29.4. Thus |v_i|≤30x² is available without any dark rows or angular truncation.

From [743's conservation equations](../../research/743-clock-pair-band.md) I obtain

    U′ + (q−3c_γ²)U = q d_γ/3 + M − x²(v_γ−h)/3.

Substitution of 3M=x²(1−h)−Σq_i d_i cancels h. Each d_γ−d_i starts nonnegative. Its subsequent loss is at most 60∫x⁴ d ln a ≤ (60/1.96)x⁴, using x′/x>.49. An independent comparison for Y=U/x² gives

    Y′ + (q−3c_γ²+2r)Y ≥ [1−(30+120/1.96)X²]/3 > .33.

The damping coefficient is at most four and Y starts at 1/(3q_γ)≥1/6. At Y=.33/4 the derivative is strictly positive, proving Y>.0825>1/13 throughout. This excludes cancellation even as the leading common adiabatic velocity drops out. It gives no positive k-independent floor for the speed xU as x tends to zero.

## Can the zero mode undo the obstruction?

On the compact homologous leaves use the conserved current σu_γ and induced volume dV. Set g=⟨Γ−1⟩ with that volume normalized by its actual integral. The exact relation is

    ln(V/V_m) = −ln[σ(T)/σ(T_m)] − ln(1+g).

In particular V(T_m)=V_m/(1+g). Any nonzero continuous tilt on an open set forces a strict deficit. A second-order metric zero mode changing V would violate the corner if used to cancel that deficit at T_m. Redistributing dV at fixed integral leaves the positivity argument intact. A second conserved baryon number adds no independent equation when n_b/σ is fixed uniformly.

Let y=ln(T/T_m) and α=(d ln σ/d ln T)_m. The zero-chemical-potential bath gives α=C/σ>0 with C the thermal heat capacity per volume. On FLRW g=0 for every nearby y. Thus ∂_y ln V=−α at the reference point. A jointly C¹ volume on a common two-sided neighborhood in (y,ε) suffices for the implicit function theorem. Smooth incident fields on a compact slab with timelike nonvanishing temperature gradient as assumed in 753 suffice. This requires an incident continuation to candidate leaves slightly cooler than T_m. One-sided traces alone would not guarantee it.

For the coefficient, joint C¹ dependence of the pulled-back relative velocity into continuous fields and continuous volume elements suffice. Along the selected branch the background y derivative of the velocity is zero, so the same incident tangent applies. Compactness permits integration of the uniform remainder. Then Γ−1 is half the squared speed to leading order and the background torus mean of sin² is 1/2. This gives g=ε²x_m²U_m²/4+o(ε²), hence y=−ε²x_m²U_m²/(4α)+o(ε²). No second derivative of an unknown nonlinear solution is needed. The adjustment is strictly cooler, locally unique within this foliation and invisible at first order. Mere pointwise differentiability of an arbitrary family would not by itself justify the integrated expansion or local uniqueness. The small-amplitude neighborhood is per fixed mode and family.

## Prior art, relevance and judgments

I searched for tilted conserved currents in cosmological volume averaging, sharp transitions on uniform-density surfaces and fixed-volume isothermal matching. [Buchert, Mourier and Roy, §4.1.1, Eq. (4.1)](https://arxiv.org/pdf/1912.04213#page=34) give the Lorentz-weighted conserved mass integral. Replacing mass by advected entropy gives the flux step directly. [Deruelle and Mukhanov, §III](https://arxiv.org/pdf/gr-qc/9503050) treat perturbative matching on a physical scalar surface. I found no direct treatment of the additional compact charge condition with this reset. The combination is worth recording because it rules out extending the linear prescription at an exactly fixed temperature. It does not construct a smooth incident family, an outgoing nonlinear solution, or a local trigger. A homogeneous mode or a preparation with zero tilt on the target leaf evades the strict inequality. Allowing entropy to vary by the factor 1+g at fixed V_m and T_m would remove this flux obstruction, subject to consistent baryon data.

- **Empirical viability remains open.** This is an internal failure of the fixed-temperature two-phase prescription for the specified conserved inputs. Neither the original rolling theory nor flat ΛCDM is tested against an observation here.
- **Predictive superiority is unsupported.** GR with identical incoming matter, entropy, geometry and imposed volume gives the same temperature shift. There is no withheld measurement or likelihood comparison.
- **Explanatory superiority is unsupported.** Both sides use the same ordinary thermodynamics, gravity and incident data. The two-phase model supplies the reference fields, A, b, Q, W, vacuum density, relative boundary term and uniform-temperature foliation. These fix the target volume and hence a conditional temperature adjustment. Flat ΛCDM needs no conversion law. Giving GR the same target volume recovers the adjustment without deriving any dark scale or mechanism.

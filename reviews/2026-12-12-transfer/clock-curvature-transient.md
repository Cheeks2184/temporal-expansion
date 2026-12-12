# Independent review of 728 · Finite curvature launch

**LV2/P1 and P2 · Accept as a conditional proved-math supporting corollary.** I reviewed [728](../../research/728-clock-curvature-transient.md) at `92c687cc805b85f0b4885cfc8a2bad9ed02ee967` against the [protocol](../../predictions/clock-curvature-transient.md) at `0c3aaf1`. Assignment to GPT-6.3 Astra at high effort for independent challenge of the launch conversion, mode projection, error bounds and physical comparison. A residual time displacement, a surviving large growing mode or a resonant relative response could defeat the transfer test. All four endpoint bounds hold for the specified long-wave normalization. Uniform accuracy from launch fails. I used analytic checks and single-thread rational arithmetic, with no sky data or trajectory runs.

## From the graph to longitudinal gauge

For a nonzero Fourier mode at zero clock noise, [725](../../research/725-clock-curvature-constraint.md) gives γᵢⱼ=−6ζ(k̂ᵢk̂ⱼ−δᵢⱼ/3). In Ma and Bertschinger's synchronous notation this means h_MB=0 and η_MB=−ζ. Both conformal-time derivatives vanish because L=0. Hence α=(ḣ_MB+6η̇_MB)/(2k²)=0, Φ=η_MB−ℋα=−ζ, and the species velocities and density perturbations require no time shift at launch. Setting the lapse perturbation to zero in longitudinal gauge would be incorrect. The derivative of α remains available to give Ψ=Φ.

The untilted reset gives j=0 and δᵣ=−4Δζ/6 in launch units after dropping dark gravity. The exact [721](../../research/721-clock-quartet-geometry.md) winding inversion gives p=1 at B=Y=J=1 and m=0. The clock rate and charge multiplier are spatially uniform there, so v=I=0 already on the rolling branch. This order of limits matters because an exact vacuum has no enthalpy-normalized clock reading. With ζ=1 the momentum constraint gives Φ′(u)=1, and the energy constraint gives δᵣ(u)=2u²/3 as required. The density is a consistency check once Φ and w are fixed. The cancellation below depends on the chosen zero momentum as well as the spatial seed. The constraints alone allow other preparations.

## Independent radiation projection

Set R=−Φ−w, the comoving curvature in this sign convention. The momentum constraint and radiation Euler equation w′=−w+δᵣ/4+Φ give R′=x²Φ/6. With y=x/√3 the function Q=yR obeys d²Q/dy²+Q=0. At h=u/√3 its data are Q(h)=h and dQ/dy(h)=1−h²/2. Consequently

    Q = h cos(y−h) + (1−h²/2) sin(y−h)
      = −(3A/2) sin y − (B_d/2) cos y.

The second line follows by applying R=−(3Φ+Φ′)/2 to the proposed basis. This gives both coefficients in 728, including the negative leading B_d=−h³/3+O(h⁵). The log-time Wronskian scales as y⁻³ by the equation and its leading coefficient is −3. The sine coefficient has ordinary derivative h² sin h/2, giving a fractional growing error ≤u⁴/72≤3.335×10⁻²³.

**Normalization qualification.** The regular comparison has R(0)=1 and R(u)=sin h/h. Imposing R(u)=1 on that branch instead rescales it by h/sin h. The launch solution's surviving fractional difference from that alternative is −h²/6+O(h⁴). Thus the quartic result is specific to matching the primordial long-wave seed, as stated in 728. It is worth retaining that wording wherever the result is cited.

Since F+F′=3∫₀¹r² cos(yr) dr, the regular launch errors satisfy |ΔΦ|≥1/3 and |Δw|≥(1−3h²/10)/3. These are transfer coefficients per seed in Newtonian gauge. The dimensional velocity or a local observable need not have a one-third discrepancy. For y≤1/√3 the singular contributions to |ΔΦ| and |Δw| are bounded respectively by (4/9)(u/x)³ and (1/2)(u/x)³ using the bounds on G and G+G′. The growing contribution is ≤u⁴/108 in either row. This leaves ample room in 2(u/x)³.

## Relative clock response and endpoints

Writing Y₄=d+4v in [450](../../research/450-collisionless-clock-margin.md) gives v′=−2v+I+Φ and I′=Y₄′−v′=−9I−(6+x²)v+6w. Subtracting w′ recovers both rows in 728. The common gravitational acceleration cancels. In particular the x⁻³ potential cannot force an unsuppressed x⁻³ resonance in V. The homogeneous indicial exponents are −3 and −8, while the surviving difference sources are bounded by Z/3 and 2Z with Z=u³/x.

I checked the regular start independently of [443](../../research/443-adiabatic-clock-margin.md). The regular series begins V=−4x²/225+O(x⁴), I=x²/25+O(x⁴). On the boundaries |V|,|I|≤x² the respective outward slopes divided by x² are at most −2+1+1/9 and −9+7+1/3 using |Φ|≤2/3, |w|≤1/3. Both are below 2. Thus the reset differences start within u². On the proposed difference barriers the outward slopes less the moving boundary slopes, divided by Z, are at most −1/6 and −2. This remains strict at simultaneous contact and for complex amplitudes by radial projection.

For 0<u≤7×10⁻⁶ the absolute bounds per unit seed are

| Epoch | Each of Φ, w | Each of V, I |
| --- | ---: | ---: |
| x=10000u | 2×10⁻¹² | 3.92×10⁻¹⁴ |
| x=1 | 6.86×10⁻¹⁶ | 2.744×10⁻¹⁵ |

The envelopes decrease on this interval. Neither monotonicity of the actual errors nor a nonlinear extension of [726](../../research/726-clock-curvature-development.md) is needed.

## Prior art, relevance and judgments

[Ma and Bertschinger, Eqs. 18, 23 and 27](https://arxiv.org/pdf/astro-ph/9506072) give the gauge and constraint machinery. [Weinberg](https://arxiv.org/abs/astro-ph/0302326) distinguishes the two large-wavelength adiabatic modes. [Kodwani et al., Eqs. 3–5](https://arxiv.org/pdf/1903.05042) give the ideal-radiation Bessel and Neumann solutions and the singular early behavior. The useful result here is the projection of this particular constrained reset and the uniform relative-clock bound. This merits recording because it separates a large initial transient from a small endpoint error in one direction of the preparation. Neither gate closes.

- **Empirical viability remains open.** Agreement with the regular ideal-radiation transfer at two epochs tests an approximation. It supplies no absolute comparison with measured plasma, lensing or structure data.
- **Predictive superiority is a tie on the shared domain.** GR with the same radiation, geometry and initial momentum gives identical radiation evolution. Adding the same rolling test material and state reproduces V and I. The registered 10⁻⁸ budget is a theory tolerance. No observation was fitted or withheld.
- **Explanatory superiority is unsupported here.** Both descriptions use Einstein gravity, minimal coupling, ideal radiation, a fixed scalar seed and a zero-shear reset. The clock comparison additionally supplies the scalar law, rolling normalization and homogeneous clock data to both. Flat ΛCDM needs no such clock. Neither the initial state nor its scale follows from the transient calculation. A discriminating next check would retain free-streaming stress and specify its initial multipoles before testing the same transfer budget.

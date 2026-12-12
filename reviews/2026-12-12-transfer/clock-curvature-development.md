# Independent review of 726 · Curvature and clock development

GPT-6.3 Astra, high effort. I examined [726](../../research/726-clock-curvature-development.md) at `b0c47dcebfef8af81625f9de9cb26cdfcc335c68` against the [registration](../../predictions/clock-quartet-curvature.md) at `f5d03bf`, [725](../../research/725-clock-curvature-constraint.md), [721](../../research/721-clock-quartet-geometry.md) and the estimates in [717](../../research/717-clock-quartet-graph.md), [720](../../research/720-clock-quartet-finite-roll.md) and [722](../../research/722-clock-quartet-coupled.md). The assignment was to challenge the algebra, bounds and compatibility. I used hand derivations, single-thread scalar arithmetic and a literature search. No sky access or formal proof.

**Accept as a conditional proved-math supporting corollary for LV2/P1 and P2.** A source linear in κs, a missed derivative of the clock or a nonzero compatibility defect could defeat the registered continuation. I find none for this launch. The finite interval with independent spatial curvature is worth recording. Zero initial shear, correlated radiation and the finite classical band still limit its relevance to the observed growing solution. Both gates remain open.

## Curvature subtraction and geometry

At fixed t the spatial seed is static, but C★ scales as t. Subtracting its evolution cancels the entire term C★ in the algebraic C equation. The remaining seed derivative is t²∂ᵢ∂ⱼG★/2. Differentiating the pulled-back C★ as though s were fixed would produce a spurious term proportional to vᵢC★. The specified order of operations avoids it. Linearizing Ricci on 2ζI gives −∂ᵢ∂ⱼζ−δᵢⱼΔζ. The longitudinal Hessian in γ is a linear spatial diffeomorphism and contributes zero. The scalar bound is 4·.000672·1.02 q² = .00274176 q², where q=κs.

I used the maximum over components and derivative strings **at each order** before summation. At order n a principal product costs at most Σ binom(n,k) aₖ zₙ₋ₖ₊₁, where aₖ maximizes the absolute coefficient row sum over all input columns and directions and z is the component maximum. Thus the analytic product costs one radius derivative. Separate variations of different row groups can be added even if different rows maximize at different orders.

* On E=E_g≤.00006, the inverse entry deviation is at most .00201/(1−3·.00201)<.002023. The determinant estimate gives exp(3·1.007 E + 1.5[−ln(1−6.042 E)−6.042 E])−1 < .000182 for both signs. This uses det G★=1. Bounding the determinant from G−I alone would waste this margin. The seed derivative costs ≤1.008·.00190 q/2, giving total C below .00008132.
* The differentiated exponential remainder is below .00002108 κ². The two replacements together cost .000205945 q² or less. For each differentiated inverse one can sum the two exterior inverse indices with their respective row or column bounds, leaving nine pairs. The connection and inverse terms then cost (18·9+2·6·9)1.007² < 274 times the squared C norm. The scalar trace correction costs a factor ≤1+3·1.007·1.003/6. Using 280 and 1.51 gives coefficients .004860 and .014943 rounded upward on q² and E, respectively. The cross term uses (|C|+|C★|)E/4.25.
* The trace replacement in L costs ≤(.0061+1.007·.00201)E. The L products cost at most [6·1.007+3.021+1.003(3.021²+9·1.007²)/6]E² < 12.12 E². The stress numerator costs ≤16(1+1.003·1.007)E². For the enthalpy inverse, factor E_rad=1+δ out of the square root in 721. The residual root argument differs from one by ≤(3/4)·3·1.007(.00024/.99976)². This gives inverse enthalpy below .751 and the sum of its absolute j,δ partials below four. Consequently the Π derivative row is below .001 even using one for the inverse. Covariant differentiation costs no separate derivative of G in Π. The j connection correction in the energy row costs below .00228 E, the δθ term below .00097 E, and the other fluid products and connection corrections together below .001 E. Including the trace replacement .0061 E, the author's larger grouped allowances sum to [.016+.009+(14+99)·.00006+.007+.01]E < .049 E. The dark prefactor starts below 8.1·10⁻³⁷ s⁴Y⁴. Including the trace and finite-speed factors fits 10⁻³⁴ s⁴, far below .0001 q².

The origin has logarithmic row bound one. For example the diagonal L row has signed diagonal −4/3 and off-diagonal sum 2/3. The absolute bound two is needed for the tilt correction. The Ricci principal variation is below .03749, the energy variation ≤9·.00203=.01827 and the Π divergence variation below .007. Adding to 4.25 suffices. The tilt has norm ≤4.4·.038/3<.056. At zero X, p/Y differs from one by at most 1.038·1.00019/.962−1<.07921, with ample reserve for X. With K=1.081/.944 the spatial cost is ≤4.4Ks<5.039s, the algebraic coefficient ≤1+2(K−1)+.08K<1.382 and the forcing coefficient ≤.0052K<.005955. The radius left is 4148.15 or more. Integrating the relaxed inequality in ln s gives

    E ≤ κ²[.012 s² + (.00275−.012)s^(3/2)] ≤ .0000588.

The negative second coefficient follows from the weighted radiation reset and zero initial geometric deviations. This establishes the strict bootstrap improvement even at the endpoint.

## Clock calculation

At X=0, p=B/(JY⁴), J_N/J=(p/Y)θ and the coordinate flux is JY²l. With r,g,h as in 726 I get

    −m_N = 8(p/Y)m − 2(p/B)l·r + 2p l·g + 2(p/Y)l·L l,
    s div(JY²l)/P = p[Σhᵢ + Σ(s∂ᵢGⁱʲ)vⱼ + l·g + 2m/Y]/(1−m).

Combining the m terms with 6p/Y gives (6+4m)p/[Y(1−m)]. The g terms add to 3p l·g/(1−m). Subtracting 6R is in the kernel of the projection, giving all three displayed groups with the stated signs. No symmetry of ∂ᵢvⱼ is needed to relabel the summed indices. Both spatial metric substitutions use Cᵢ+vᵢL.

I find m≤3·1.007(.038/3)²<.00049. The absolute series majorants for W and R are 1.12949 and 1.17263 rounded up, including J⁻¹ once and twice respectively. For the projection 1+1.174/.826<2.422. With V=.038/3 and l₀=1.007V, the metric gradient costs ≤2(.000083+V E)/.962^.2 < .000169. The trace and inverse rules give .000257 and .000173 as upper bounds for g and s∂G⁻¹. In particular the projected metric group costs at most

    2.43·1.038·1.081 [2·3.021 E
       +(18 l₀² E+9·1.008 l₀·.00026+9·1.008·.00018 V)/.99951] < .001128.

The first group's remainder evaluates to ≤1.90998 b₀+.025148. The mean correction is necessary because winding fixes ⟨b⟩ alone. The D forcing ≤.0009861 before the finite-X correction gives |⟨D⟩|≤.0002 by damping and costs <.000342 in the projection. The extra gradient source costs <.000844. Even using .026+.002+.000342+.000844 leaves room in .031. The derivative coefficients for b₀ and 3v₀ are bounded respectively by

    3·1.00019/.962^.8 + 2.43·2·1.081·3 l₀/.99951 < 3.297,
    2.43·1.038·1.081·1.007/.99951 < 2.748.

For complex X the two root factors come from (1+XP/B)^(1/2)(1+X)^(−1/2). Absolute series give |P−1|<.090 and |P⁻¹|<1.089. On |X|≤.01 the denominator magnitude is ≥1−.174−.01038. The product rule gives the stated partial bound 50 with room, since each G partial of J is JGⁱʲ/2 in full matrix notation and each G partial of m is −lⁱlʲ. Thus s∂p costs ≤50(V+9·.00017+s M_radius). Differentiating J²Y⁶p l/B in three directions costs below 5000(1+s M_radius), including the inverse metric derivative in l. The factors B/P, the m_N terms and projection fit the 10⁶ budget. Cauchy summation gives at most 10⁶·1.78·10⁻³⁵/(1−1.78·10⁻³⁵) times the same derivative factor. The D equation has no spatial derivative. These estimates compare vector fields at identical arguments.

The remaining damping rates are at least 6−1.92 and 4−.324. Initially M<.035804 including the gradient. At M=.036 the relaxed upper derivative is −.05552 or less, and at d₀=.038 it is ≤−.009 given M≤.036. This closes both clock estimates jointly with the geometry.

## Compatibility, coverage and attempted counterexample

Centered translation differences act only on explicit derivatives of unknown deviations and b,v after expansion. They obey the same radius inequality by averaging translations. At fixed step the operators are bounded, and uniform denominator margins allow restart at each reduced radius. Positive remaining radius bounds spatial derivatives of every order and the equations bound one time derivative at every spatial order. Compactness on the torus passes the integral equations and means to the limit. On a smaller radius coefficient differences multiply bounded derivatives of the second solution. Derivatives of differences are absorbed by further radius decrease on successive short intervals, giving analytic uniqueness as in 722.

For the **true** fixed-t derivative, [∂₀,∂̄ᵢ]=∂̄ᵢ. The difference from the substituted operator is accounted for by e_v=v−∇T. Recombining C★ using ∂₀C★=C★ gives

    ∂₀e_C,i = e_C,i − e_v,i ∂₀L,
    ∂_N e_v,i = p_Y e_v,i + (2/Y)p_G:(e_C,i+e_v,i L).

Both vanish initially since L=0 and C=T∂G★/2. These homogeneous equations restore the gradients. Averaging the recovered flux gives λ(1+X⟨P⟩)=6⟨P⟩+⟨P⟩_N, the charge derivative. Conservation now permits Bianchi propagation. The added constraint makes residual stress εG/3, so the initial graph equations give ε(1−m/3)=0 and zero momentum. After rescaling residual momentum by √3 the subsidiary graph time matrix has eigenvalues proportional to 1±√(m/3),1,1. Thus zero persists. This establishes neither general smooth well-posedness of the main gauge system nor exact constraints on the discrete approximants.

The curvature and clock grid failure bounds sum to less than .00007827+.000003073. No extra probability is spent in evolution. The resulting component bounds meet .001, with |G−G★|≤.0001176, |G⁻¹L|<.000060 and |δ|,|j|≤.0002352. The static seed is separate. The guaranteed full constant-t slices run from 1.038^.2 through 10000·.962^.2. Displacement ≤.038/.962 and the tension ratio ≤|⟨P⟩−1|/(1+X⟨P⟩) meet their tests.

As a check on interpretation, take the untilted linear radiation limit with negligible dark stress and a scalar mode with nonzero trace-free seed Ricci tensor Q. To leading order in two spatial gradients, ∂₀L_TF+L_TF=−t²Q. Zero launch shear at t=1 gives L_TF=−Q(t²−t⁻¹)/3. The regular growing solution alone would have L_TF(1)=−Q/3. Thus the prescribed spectrum and small absolute deviations permit a decaying contribution. This challenges a pure growing-mode interpretation and leaves the actual enclosure intact.

## Prior art and judgments

I searched for fluid developments from free spatial geometry, cosmological gradient expansions, analytic evolution, ADM constraint propagation and scalar reconstruction. [Anguige and Tod](https://arxiv.org/abs/gr-qc/9903008) obtain perfect-fluid developments from metric data at an isotropic singularity. [Harada et al.](https://arxiv.org/abs/1503.03934) compare cosmological long-wavelength initial conditions. [Nirenberg](https://doi.org/10.4310/jdg/1214430643) provides the analytic existence background and [Frittelli](https://www.andrew.cmu.edu/user/rgomez/preprints/prd55.5992.1997.pdf) treats constraint-dependent subsidiary systems. [Barvinsky, Kolganov and Vikman](https://arxiv.org/abs/2011.06521) and [Nesterov](https://arxiv.org/abs/2505.13548) address the related scalar and multiplier descriptions. I found no corresponding explicit interval and probability bound for this joint tilted preparation in those sources.

* **Empirical viability remains open** against flat ΛCDM. The solution passes a registered mathematical test in ideal radiation. No observed growing transfer, plasma, collisionless hierarchy or quantum preparation is validated.
* **Predictive superiority is unsupported.** The probability is internal to the supplied classical law. GR with the same scalar level function and data ties for this trajectory. There is no withheld comparison to ΛCDM.
* **Explanatory superiority is unsupported here.** Both rolling descriptions use GR, radiation, the torus, scales, square-root kinetic law, classical clock data, independent curvature spectrum, nonlinear metric completion, zero initial shear and the radiation reset. The compact law supplies winding, label measure and charge to determine the level function. A scalar given those same integral conditions recovers the same projection. Supplying only the reconstructed function reproduces one history. Flat ΛCDM can use the same scalar curvature seed and supplies a vacuum density without a rolling ensemble. No mechanism here selects the preparation or removes a baseline scale. A physically derived joint growing-mode prescription with controlled matter transfer would change the scope.

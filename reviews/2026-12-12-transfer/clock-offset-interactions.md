# Independent review of note 590 at 3fb5051f7a703e8445fcc35392eb448c5cfd07da

GPT-6.3 Astra, high effort. **LV2/P1 · Accept as a conditional proved-math supporting corollary, with computed arithmetic.** I checked [590](../../research/590-clock-offset-interactions.md) against the [registration at af58442](../../predictions/clock-offset-interactions.md). A closer complex obstruction, a failure of uniformity in the initial displacement, or a large sum despite small individual terms could invalidate the proposed window. All four registered diagnostics pass for the specified local action and rounded inputs. P1 remains open. I recommend calling the negative quantity the *potential curvature* to avoid identifying it with a physical pole mass.

## Analytic domain

I used the [local action](../../research/576-clock-local-tracker.md) with the same constant dust and radiation coefficients in the reconstructed and dynamical histories. The [589 envelope](../../research/589-clock-local-offset.md) gives t≥d and a/t≤1 below d. Above d, |ln(t/a)|≤.36 gives both required bounds. Here d ranges from 10⁻⁸ to 2×10⁻⁸, m/R≤5000, ρ⋆/R≤50000 and r=.178. The numerical conclusions do not extend uniformly to r approaching zero. From Y_t=√r t⁴√g/(Hᵣ W), multiplying by √V gives precisely Bt⁴g/W. The W argument is the field label. The physical rate instead obeys (Ha²/Hᵣ)²=1+(m/R)a+(ρ/R)a⁴ with ρ≤ρ⋆, which justifies both 1.003 and the tighter 1.001 below d.

Choose all roots positive on the real branch. For |u|≤.999 the fifth root is analytic and |z|≤Z=2^(1/5)t. Put x=rZ⁶ and δ=5000Z+50000Z⁴/√(1−x). Then δ<.008271 and the absolute series majorant for |g/W−1| is 1/[(1−x)√(1−δ)]−1<.004162. With F the normalized increment in 590, |F−u|≤.005|u| by radial integration. For any target |p|≤.99, on the circle |u−p|≥.009>.005×.999. Rouché applied to F−p and u−p gives one zero counting multiplicity. It is simple, and local holomorphic inverses agree by uniqueness. Hence even the closed .198Bt⁵ disk is covered. The potential bound follows from 2^(6/5)/(1−x)<2.298. Subtracting ρ⋆ before Cauchy estimation is essential.

As an independent check on the upper limit, q increases on the positive real axis, q(t)≤Bt⁵/5 and V(q)−ρ⋆∼−ρ⋆r(5q/B)^(6/5) at zero. Analytic continuation along that real segment rules out a larger radius than q(t). The .198 estimate is at least .99 times that upper bound.

One can also test for a nearer nonreal obstruction directly. Write w=(z/t)⁵ and Q(w)=5q(tw^(1/5))/(Bt⁵) in the sector |arg w|≤2π/3, 0<|w|≤3. With Z=3^(1/5)t the same majorant is below .004516, so |Q(w)−w|≤.005|w| by integration from zero. For |p−Q(1)|<Q(1) we have Re p>0 and |p|<2. On the sector rays |w−p|≥|w|/2, on the outer arc it exceeds 1, and on a small inner arc of radius ε<|p|/2 it exceeds ε. Rouché on this truncated sector again gives one simple root, consistently as ε decreases. Thus the inverse covers the open disk up to the real cusp itself. This cross-check does not use the larger sector to bound the potential coefficients in the replay.

## Size, sign and endpoints

Differentiating with W²=1+At+Dt⁴√g gives 2tW′/W=[At+(4−3h)Dt⁴√g]/W², where A=m/R, D=ρ⋆/R and h=1−g. Thus 0≤tW′/W<.004. Applying W/(Bt⁴g) times d/dt twice gives −6Hᵣ²W²(1−6h+tW′/W)/t⁴, negative with prefactor magnitude below 6.2. Also v²≤1−g²<3.18×10⁻³⁶. The time and spatial kinetic factors in q are (1−v²)^(−3/2) and (1−v²)^(−1/2). This checks the zero-gradient convention without bounding metric mixing or the evolution of a long wave.

For each j≥3 the dimensionless term is bounded by 3ρ⋆rt⁶ E⁻⁴(E/L_t)ʲ. Summing uses the largest E/L_t, while the leading cubic prefactor uses the *lower* bound E≥30Hᵣ/a² and a²/t⁹≤exp(.72)/d⁷. These opposite extrema are both valid upper estimates. I ran `python3 -m experiments.clock_offset_interactions` and `python3 -m unittest discover -s tests -p test_clock_offset_interactions.py` with one numerical thread. The one regression passed. Recomputing separately with 70-digit decimal arithmetic gave

    min L_t bound      3.15704343515 × 10⁻¹² eV
    L_t/E lower bound  76.0290008031
    tail upper bound   2.32118788898 × 10⁻⁷
    |V_qq|/E² bound    0.02907590452
    E⁴/V bound         1.09305127583 × 10⁻⁴³   (using V≥.99999ρ⋆)

The sufficient 10E boundary is √(300×1.001 Hᵣ/L_min)=3.62307171708×10⁻¹¹. Rounding up is correct. This is a radius guarantee only. For d=10⁻⁸ and a=10⁻¹¹, integrating the 589 inequality gives the coefficient 5×2.41/(4×.998)<3.02, hence q(t)/E≤Bd⁵[1+3.02(a/d)⁴]a²/(150Hᵣ)<.771. For the matched t=a at 10⁻¹⁰ the corresponding upper bound is 7.703×10⁻⁹. More generally the ratio vanishes like a² at fixed positive d and like a⁷ on the matched trajectory. The regression checks numerical bounds only. The inverse, endpoint failures and physical interpretation require separate arguments.

## Prior art, relevance and judgments

[Padmanabhan](https://arxiv.org/pdf/hep-th/0204150) reconstructs tachyon potentials from expansion histories. [De la Macorra, Filobello and German, equations (15)–(16)](https://arxiv.org/pdf/hep-th/0601052#page=3) give the small-gradient field transformation and the background-dependent kinetic coefficient. [Baumann et al., §3.3](https://arxiv.org/pdf/1502.07304#page=13) test partial-wave unitarity using scattering amplitudes. The [earlier project calculation](../../research/165-restricted-early-interactions.md) already identifies the matched cusp and its canonical quintessence analogue. I found no corresponding uniform displaced-field estimate in these sources. Retain this application of standard complex analysis because it isolates how much a specified preparation can change the local interaction diagnostic. It provides no scattering, loop, thermal matching or compact winding result.

**Empirical viability.** Open relative to flat ΛCDM. No measured fluctuation distribution, coupled transfer through the thermal era or likelihood enters. A useful next test would propagate specified initial excursions and momenta through the coupled equations and check whether they stay inside the moving analytic domain.

**Predictive superiority.** Undemonstrated. The displacement changes the outcome of a preregistered mathematical test against the matched orbit. Neither orbit predicts a withheld observation here. A reconstructed scalar with the identical action and data gives the same bounds.

**Explanatory superiority.** Unsupported. Both cosmologies use Einstein gravity, minimally coupled dust and radiation and a fixed scale-factor convention. Flat ΛCDM supplies one vacuum density and needs no rolling mode. The local model supplies a scalar, the square-root law, density and transition calibration, a potential tied to the spectator history, bounded past energy density and a free positive displacement. A scalar baseline granted those inputs reproduces the window by the same change of variable. The displacement and the dark scales remain independent inputs.

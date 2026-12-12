# Independent review of the thermal collision output

**LV2/P1 · Momentum redistribution** · GPT-6.3 Astra, high effort · revision `ab657e2cbaf37d92a355393f4b8ae9c70eceb762`. I tested [739](../../research/739-clock-kinetic-rate.md) against the [registered convention at fe992d6](../../predictions/clock-kinetic-rate.md). A thermal angular profile outside the operator domain, an uncontrolled nonthermal output or a missing factor in the rate conversion could defeat the application to [738](../../research/738-clock-kinetic-tail.md).

**Pass as a conditional proved-math, supporting corollary.** The full output bound holds even for arbitrary angular L² profiles. The elementary moment bounds already give a norm ratio below 21, so the stated 22 and the registered 25 both work. I recommend making the integrability argument below explicit before splitting the form. I checked the hypotheses supplied to 738, without regrading its subsequent evolution estimates. Analytic review only, with no numerical jobs or sky access.

## Marginal and operator domain

Keep the labelled legs, measure and factor 1/4 of [734](../../research/734-clock-kinetic-balance.md). Write dW=dμ₁ K₁ with dμ=m d³p and K₁ a positive measure on the other legs of total mass ν₁. For timelike incoming total momentum the outgoing integral without blocking is ∫dΩ dp δ(√s−2p)/4=π/2. The parallel set is null. Dividing s² by 4y₁y₂ leaves y₁y₂(1−cos θ)². Thus for nonnegative radial ψ,

    ∫ ψ(y₂) K₁ ≤ (π/2)(16π/3) y₁ (f₁/m₁) ∫ ψ(y)y³f(y) dy.

Here 2π∫₋₁¹(1−t)²dt=16π/3 and f/m=1+exp(−y)≤2. Taking ψ=1 and ψ=y gives ν₁≤Cy₁ and ∫y₂ K₁≤Cy₁ I₄/I₃ with C=16π²I₃/3. Dropping blocking only bounds these moments. All relabelings below use the original reversible W.

The potential gap is that h in D(T) controls Th, while splitting into individual legs would ordinarily require additional integrability. First take g in L²(μ) with ∫y(y+I₄/I₃)|g|²dμ finite. The first marginal and symmetries put every gᵢ in L²(W), hence g in D(T). Using nonnegative integrands throughout gives

    J = ∫ν₁ |Tg|²dW ≤ 4C Σᵢ ∫y₁ |gᵢ|²dW
      = 4C ∫(y₁+y₂+y₃+y₄)|g₁|²dW
      = 8C ∫(y₁+y₂)|g₁|²dW
      ≤ 8C² ∫y(y+I₄/I₃)|g|²dμ.

Pair exchange and reversal give the sum, then energy conservation gives the factor two. Conditional Cauchy–Schwarz yields ∫(∫|Tg| K₁)²dμ₁≤J. Consequently ∫|h₁ Tg|dW≤‖h‖√J for every h in L²(μ). The same holds for the other legs since |Tg| is invariant. This justifies splitting even for form tests with no a priori individual leg bound. Reversal changes the sign of Tg, so the four signed terms coincide and cancel the 1/4. Thus for all h in D(T),

    𝔞(h,g) = ⟨h,b⟩,    b(p₁)=∫Tg K₁,    ‖b‖²≤J.

By the definition of the operator associated with this closed form, g belongs to D(B) and Bg=b. This controls the entire image, including radial distortions. It uses no division by ν₁ and assumes no gap.

## Thermal data and rate

For g=yF(n) with nonzero F in L²(S²), ∫yⁿm dy=n Iₙ₋₁ for n=4,5,6. The angular norm cancels and the denominator is 4I₃ times that norm squared. Hence

    ‖Bg‖²/(C²‖g‖²) ≤ 12 I₅/I₃ + 10 (I₄/I₃)²
                        ≤ 256 + 10(64/15)² = 19712/45 < 21².

I used exp(−y)−exp(−2y)≤f≤exp(−y), giving I₃≥45/8, I₄≤24 and I₅≤120. Angular concentration and arbitrarily high multipoles leave the bound unchanged. Replacing y by e=y/4 has no effect on the ratio. The scalar sector reduces B by rotation symmetry and the removed energy and longitudinal momentum vectors lie in its kernel. Restriction to Q therefore preserves self-adjointness. Thermal input need not give thermal output.

With one species, [733](../../research/733-clock-kinetic-projection.md)'s inner product is the μ pairing divided by πI₃ after angular averaging. If one keeps the form fixed under this change, both its operator and first marginal density acquire the same factor πI₃. The ratio B/C is invariant. In 739's convention write the generator per log expansion as

    −α B = −β (B/C) = −λ A,    β=Cα,    A=B/(22C),    λ=22β.

Thus 0≤β(x)≤(u/x)³/25 implies λ≤(22/25)(u/x)³. The launch limit on the raw coefficient α is 1/(25C). A launch value alone would give no later envelope. The collisionless reference stays in the thermal higher multipoles under projected streaming and thermal forcing. The bound on that subspace suffices for its source even if earlier admissible dissipation left a nonthermal difference. No global bound on B follows.

## Prior art, relevance and judgments

I searched for relativistic quantum collision forms, loss-frequency estimates and momentum-dependent neutrino hierarchies. [Bae, Jang and Yun, Lemma 2.2](https://arxiv.org/pdf/2012.14213#page=16) give the symmetric four-leg pairing and invariants in a massive quantum model. [Gavassino, equations 12–13](https://arxiv.org/pdf/2404.12327#page=3) distinguishes the time-evolution pairing from the invariant momentum measure. [Oldengott, Rampf and Wong](https://arxiv.org/pdf/1409.1577#page=11) treat momentum redistribution with quantum statistical factors omitted in their kernel reduction. I found no matching normalized full-output estimate in these sources. Retain 739 with 738 because a finite dissipation form alone leaves the reference source uncontrolled. The method is a weighted moment estimate with standard kinetic ingredients.

- **Empirical viability remains open.** The massless single-species example meets the mathematical source condition. Neither a physical weak rate through thermal evolution nor absolute agreement with BBN or CMB measurements was tested.
- **Predictive superiority is unsupported.** At equal radiation history and initial data the radiation-era GR limit of flat ΛCDM gives the same metric transfer. Identical passive matter yields the same clock readings. Pure Λ supplies no such readings. There is no withheld observation here.
- **Explanatory superiority is unsupported.** Both descriptions supply Einstein gravity, fixed equilibrium, scattering kernel and scale, cubic rate envelope, curvature seed and incoming prescription. Detailed balance and energy conservation give GR the same bound. The restricted theory also supplies the rolling mode, charge and volume calibration. This calculation determines none of those inputs. A physical application needs an independently normalized collision law and control of changes in the thermal weight and projection.

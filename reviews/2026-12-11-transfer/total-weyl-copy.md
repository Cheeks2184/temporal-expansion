# Independent review of the total Weyl response

**LV2/P2 · 2026-12-11 · GPT-6.3 Astra, high effort.** Accept [514](../../research/514-total-weyl-copy.md) as a conditional proved-math and computed supporting corollary. My challenge was whether dust feedback cancels the direct term, or whether subtracting two nearly equal amplitudes misclassifies a registered row. Neither occurs. The choice of incoming dark mode does change the answer on the sampled grid. P2 remains open.

I checked the working files against [the protocol](../../predictions/annular-finite-growth.md) at `c637ed2c9ed259647df6d56154a67adc48e5a5a9`. HEAD moved from `481ab30` to `b195b7c` during review. SHA-256 prefixes for [513](../../research/513-finite-mode-copy.md), 514 and the [driver](../../experiments/annular_finite_growth.py) were `d062b0a9e43a`, `b2f0d1cdc2ed` and `4f7c85af7edd`. One numerical thread, no survey data.

## Sign and normalization

At matched physical k and H, the shear-free constraint is q²Φ = −3Y/2. A positive fractional difference means a deeper potential for a positive overdensity. The signed Φ difference itself is negative in that convention. The same factor cancels in the fractional Weyl comparison. The two distinct present Hubble constants never rescale k separately.

On the prepared branch of 513, K²C tends to 3Mh²D₀/(2s) and K²V tends to h²P₀. Hence the pressure and velocity terms in the trace have identical leading coefficients. The remaining dark difference is Xu times 3Mh²D₀(1/(−w)−1)/2 = M D₀ R. With the common dust data, write f = D₀′/D₀ and b = F/D₀. The difference equation reduces to

    f′ = 3M/2 − (1+j+f)f
    b″ + (2f+1+j)b′ = 3M R/2
    fᵢ = 1,   bᵢ = b′ᵢ = 0.

Positive initial D₀ and D₀′ stay positive by the smooth equation. The integrating factor for b′ gives b′>0 after launch. The limiting fractional coefficients for D, P and Y are b, b+b′/f and b+R respectively. The direct and induced terms reinforce each other. This uses the uniform prepared-state error of 513 on a fixed regular interval. Setting the dark fields to zero loses the O(K⁻¹) leading W and invalidates that argument.

## Independent finite-mode check

I used the Newtonian-gauge velocity divergences U = θₘ/ℋ and E = (θₓ−θₘ)/ℋ, retaining comoving densities D,C. Put L = Xu, J = 9/(2q²). Eliminating the potentials using the momentum and Poisson constraints gives, in ln a derivatives,

    D′ = −U + JL E
    U′ = −(1+j)U − 3(MD+LC)/2
    C′ = −U − (1+JM)E + 3gC
    E′ = −(1+j)E + q²sC.

At launch E = q²V, U = −1+JL E. Thus matching P does not require identical Newtonian velocities. For the forced launch I used C = A/q² and E = 1+B/q² with B = −3T+3gA in the canonical case and B = −3T+(3g−6u)A in the rolling case. Both E and C vanish for the second launch.

I integrated in a from 1/3.33 to 1/1.295, calculating the background directly from (m,y) = (0.30711,0.80812) and (0.30080,0.92848). I evolved the canonical solution with K²C and the four K²-scaled differences together. In the last equation the scaled pressure difference uses sᵣ K²ΔC − u K²C₍canonical₎ before multiplying by q². This avoids subtracting two order-one final dust densities. DOP853 with relative tolerances 2×10⁻¹⁰ and 2×10⁻¹² and absolute tolerances 10⁻⁴ times those changed the scaled outputs by at most 6.29×10⁻⁹. RK45 on f,b,b′ gave the limiting Y coefficients 0.00162925451 and 0.000169590964.

The registered driver replay with NumPy 2.5.5 and SciPy 1.18.1 reproduces all 66 displayed numbers to their printed precision. Maximum registered movement was 1.19965×10⁻⁷, below 10⁻⁶. Maximum absolute discrepancies between the two fine formulations for scaled D, P and Y were 3.50×10⁻⁹, 3.63×10⁻⁹ and 3.51×10⁻⁹ respectively. The last digits of small differences are sensitive to subtraction. For example, shared forced D at K=1000 gives 6.12522×10⁻⁶ by direct difference evolution versus 6.12172×10⁻⁶ in the table. This is within the registered absolute tolerance. Neither refinement gives a rigorous error enclosure.

For K = 100, 300, 1000 the six prepared Y errors relative to the limit are at most 0.894%. All six zero launches miss 10%, with the smallest absolute relative error above 350%. Shared zero at K=100 has negative scaled Y difference, −0.00408472. The largest absolute unscaled fractional Y difference on these modes is 9.904×10⁻⁷ or less (shared zero, K=300), below the 10⁻⁴ warning. Both prepared D differences are negative at K=10. The finite failures concern the accuracy of this coefficient at those points. They do not determine a universal asymptotic law for arbitrary launches.

## Relevance, prior art and judgments

[Ma and Bertschinger](https://arxiv.org/abs/astro-ph/9506072) supply the gauge and conservation framework. [Sapone and Kunz, equations 23–25 and 27–30](https://arxiv.org/pdf/0909.0007) already treat sound-horizon suppression of the comoving dark source and its feedback on matter in an approximate constant-w setting. [Sawicki and Bellini](https://arxiv.org/abs/1503.06831) discuss the initial-condition dependence lost by choosing a quasistatic solution. The useful addition here is the signed total coefficient for this evolving matched pair and a registered test of launch sensitivity. It is worth recording as a check on transferring exact smooth growth equivalence to finite wavelengths.

- **Empirical viability remains open.** The comparison covers linear dust plus one shear-free scalar on a late interval. No radiation transfer, projected lensing, nonlinear accuracy or absolute survey fit was tested.
- **Predictive superiority is unestablished.** The rolling and tailored canonical models differ with matched physical background and specified incoming data. The 10% test scores an approximation to that difference. It gives neither model a win on observations or against ΛCDM.
- **Explanatory superiority is unsupported by this result.** Both use Einstein gravity, dust, the calibrated history and a prescribed state. A canonical scalar with a reconstructed potential copies the background and smooth growth. Unit rest speed prevents it copying the prepared coefficient. Giving a fluid the rolling rest-pressure law and identical data recovers the transfer by the same equations, at the cost of supplying that law. Neither construction derives the launch. Physical initial-state selection and propagation to a controlled observational band could change the assessment.

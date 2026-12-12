# Independent review of notes 641 and 642

**LV2/P1 and P4 · Accept both as conditional proved-math supporting corollaries with computed margins.** GPT-6.3 Astra, high effort, independent falsification at `87fa3e140477d91e054af3e2ec8369a5e89cd436` against [registration](../../predictions/clock-resolution-repair.md) `a22ffc71a77f71f2fb1ab58b68215a6371a4d49c`. I checked which premise of the [fixed-mean obstruction](../../research/640-clock-resolution-global.md) changes and tried to refute the proposed repair through the early field excursion, inherited momentum, negative mass term or mode counting. The repair passes the registered finite-start tests. It fails the earlier homogeneous production condition by a wide margin. No change to the fixed-mean result or the compact law follows.

I ran `python3 -B -m experiments.clock_resolution_repair` with one numerical thread and independently recomputed the constants using 85-digit decimal arithmetic, including the potential and kinetic corrections to unity. No sky data. The numerical checks support the inequalities below and do not constitute a formal proof.

## Nonlinear homogeneous solution

In [641](../../research/641-clock-resolution-speed.md) write i for the launch scale factor. In natural units Y has dimension inverse energy, v is dimensionless, V and P have dimension energy to the fourth, and √V v has dimension energy squared. I get H_ref = 3.8333333×10⁻¹⁵ eV, v_i = 2.8175311×10⁻²² and J = 9,275,262.76. The kinetic excess over V_i is 3.96924×10⁻⁴⁴ and ρ_i/ρ⋆−1 is **positive**, about 3.96810×10⁻⁴⁴. Thus an uncorrected plateau ceiling would be false. The stated correction suffices by dρ/d ln a = −3ρv².

Use [589](../../research/589-clock-local-offset.md) with the physical rate in Y_a and P_a and the ideal rate in Y_t and the force. In the initial box P_a/(C d a⁴) lies between 6(.99999)³/[1.001(1+10⁻⁴²)] and 12×1.001/.9. This encloses the force within [5.98,13.36]. Positivity ensures t increases. Dividing the integrated upper momentum by a⁴ρH costs at most 1/(.9×.99999) on the incoming term and 2.672/(.9×.99999) on the generated term in units Ld. Integrating a⁻² contributes at most 1/i. With Y_t≥.998Lt⁴ I get upper ratios t/d of 1.00084216 at 1.5×10⁻¹⁰ and 1.366322 at d, both rounded up. This closes the bootstrap. The residual incoming term at d in units C d⁶ is 2.25389×10⁻⁶. Including the factor 1/g(d) in P/P_b still gives 1.19<P/P_b<2.673.

The comparison in [624](../../research/624-clock-thermal-recovery.md) is applicable from d because both log coordinates enter its .45 box and the spectator mismatch is unchanged. Its physical rate enters the log equations algebraically. No derivative of the bath factor or memory of the earlier momentum is needed. Through .1 the potential floor gives a log H error below .000003 even with the extra density ceiling. Using the late .5 bound gives c(1)≤.000487147 and the uniform late log H bound (6×.29+3×.30)×.00049/2=.0006468. The comparison is to the rolling solution with identical physical spectators.

## Earlier production

I recomputed [614](../../research/614-clock-boost-origin.md) at the new endpoint. Write S_i=√r d i² for the displaced early speed unit. It differs from the matched rolling speed √r i³√g(i). The required v_i/S_i is about 9.27526×10⁶. For the prescribed mode of comoving wave number K, the earlier start ratio obeys x₀≤Ki/(fHᵣ). The first doubling and the field range give ε≤8.276×10⁻¹⁸. A sign change eliminates the incoming positive contribution. Otherwise it is bounded by (2x₀)³ε/(S_i√(1−ε²)). Adding the force impulse and dividing by .99999 gives the following outward ceilings.

| H floor / H_ref | x₀ | Incoming term | Final v/S_i |
| --- | ---: | ---: | ---: |
| .9 | 1.0430×10⁻⁶ | 2.473×10⁻⁶ | 2.222365 |
| .324 | 2.8971×10⁻⁶ | 5.300×10⁻⁵ | 6.173282 |

The second row keeps the old absolute floor. At fixed new endpoint the incoming term grows by (.9/.324)³ and the impulse by .9/.324. Neither permits the proposed launch. This conclusion uses the earlier subhorizon condition, expansion ceiling, positive chart and source-free homogeneous dynamics. The different launch distribution precludes simply importing an inhomogeneous probability result from [617](../../research/617-clock-boost-energy.md).

## Linear equation, covariance and units

For [642](../../research/642-clock-resolution-evolution.md) vary the scalar at fixed metric. In the constant chart q=√V_i δY the kinetic and spatial coefficients are A=V/(V_i F³) and B=V/(V_i F). The mixed rate term contributes a momentum shear. Linearizing the homogeneous acceleration and adding B/A times k²q gives

    u̇ + D u + F²(k²+U_Y)q = 0,
    D = 3H + d ln A/dτ = 3H−9Hv²−2vU.

Here τ is proper time. This agrees with the stated friction. The factor V/V_i in A at later times is essential. The conjugate momentum per real mode is ℓ³[A u + (V_Y v/(V_i F))q]. Thus [q,u]=iℏ/(ℓ³A), also obtained by evolving the Wronskian. At launch A=Z_i. The supplied symmetric covariance has determinant 1/(4ℓ_i⁶ Z_i²) at ℏ=1, hence canonical determinant 1/4 even after the shear. Zero symmetric q,u covariance does not require zero q,canonical-momentum covariance. The widths have dimensions eV² and eV⁴ respectively. The classical zero mode remains external. The specified widths replace the [637](../../research/637-clock-thermal-uncertainty.md) large-scale spectrum.

Differentiating ln V using Y_t gives U_Y=−6Hᵣ² W² t⁻⁴(1−3h+tW′/W), with dimension eV². The factor 3 differs from the 6 in the curvature of the variable canonical chart of [590](../../research/590-clock-offset-interactions.md). Since P increases and ρ decreases, μ≥100H_ref²(i/a)³. The early upper momentum gives v≤√r d[J i⁵/a³+2.672a²]/.99999<10⁻²⁰. Thus D>2.99H. The lowest physical k is 1.79909×10⁻²² eV at the last endpoint. Even allowing |U_Y|≤7Hᵣ²/d⁴ gives |U_Y|/(kH)≤.083897 there and smaller bounds earlier.

In particular the longest wavelength can have **negative** k²+U_Y. A positive oscillator Hamiltonian would be an invalid shortcut. For the auxiliary E the exact mixed term is 2(v²k²−F²U_Y)qu, beside −2Du²−2Hk²q². The absolute mixed term costs less than .086HE, so the weaker exponent 1.8 holds over the entire interval from launch. This estimate applies to the symmetric covariance by linear propagation, including phases developed after launch. It supplies no long-time stability claim.

## Counting and probabilities

For either window the largest contributing launch wave number is bounded by 4.004H_ref i/a≤1.922H_ref on the test interval. The whole support lies inside 5H_ref. The filters act on the instantaneous derivatives as in [638](../../research/638-clock-resolution.md). Differentiating a time-dependent smoothed field would define another test. Changing the common normalization from √V at observation to √V_i preserves the sign conditions.

Each real mode starts with mean E=k_i/(ℓ_i³ Z_i). Independent sine and cosine coordinates of equal variance stay so under homogeneous evolution. Their point weights sum to two for either the rate or a given gradient after factoring out its wave number. Hence the signed lattice count contains the whole multiplicity. For K_max=4.04H_ref i/a the density of centers per launch volume is bounded by (K_max+√3π/ℓ_i)³/(6π²). The physical cell half-diagonal divided by H stays below 2.823×10⁻⁷. Multiplication by the maximum mode energy and (i/a)^1.8 gives the stated variance ceiling in eV⁴ with ample room in 1.001.

I obtain μ/σ≥42.5683 using the conservative 99 coefficient and a grid side below 2.059×10⁸. The commuting rates need no spatial independence. Using 42 and 2.1×10⁸ gives log failure ≤−824.5121. The local four quadratures commute by the opposite sine and cosine derivatives at coincidence. A two-sided half-mean rate cut and three two-sided component cuts at μ/(2√3) cost at most 7.203×10⁻³² in total. Both probabilities clear .99 for each window at every specified epoch. No simultaneous event over epochs, incompatible settings or continuum timelikeness has been derived.

## Prior art, relevance and judgments

[Shiu and Wasserman](https://arxiv.org/abs/hep-th/0205003v5) study the sensitivity of rolling tachyon abundance to initial conditions. [Garriga and Mukhanov](https://arxiv.org/abs/hep-th/9904176v1) give the general kinetic sound speed. [Creminelli et al., §1.4](https://arxiv.org/pdf/0802.1067v2) discuss smoothing and the timelike gradient criterion in inflation. [Weedbrook et al.](https://arxiv.org/abs/1110.3234v1) review Gaussian covariance and symplectic evolution, with a different quadrature convention. I found no matching finite-torus bound with this potential and thermal envelope in these sources. The methods are familiar. The supporting contribution worth recording is the separation between finite-start sufficiency and earlier production.

* **Empirical viability remains open.** The comparison with the same-bath rolling background passes the prescribed tolerance. The idealized linear readings test a state prescription. Neither establishes absolute agreement with measured expansion or structure.
* **Predictive superiority is unsupported.** The identically prepared GR scalar ties on both tests. No withheld observation or predicted advantage over flat ΛCDM enters. The resting-state obstruction survives on its original domain.
* **Explanatory superiority is unsupported.** Both local descriptions use Einstein gravity, the same spectator coupling and history, the reconstructed scalar potential and scales, field offset, launch surface, coherent velocity, torus, fixed mean, finite-band covariance and reading prescription. Giving GR those inputs reproduces the argument exactly. Flat ΛCDM supplies a vacuum density and requires no such scalar state. An independently motivated production law that yields the required mean and covariance within its energy and expansion budgets would reopen this comparison. Coupled perturbations and nonlinear survival remain separate questions.

# Independent review of the two finite standing-wave enclosures

**LV2/P1 · GPT-6.3 Astra, high.** I reviewed [704](../../research/704-clock-quartet-enclosure.md) at `4d91e1094af55509cc521e0829973c2059e8d25e` against the [protocol](../../predictions/clock-quartet-enclosure.md) at `856cd0f`. An incorrect transient sign, lost scale factor or unsuppressed derivative of the event map could invalidate the claimed precision. **Accept as a conditional proved-math supporting corollary.** Both radiation-limit errors are below .03. Taking [703](../../research/703-clock-quartet-benchmark.md) as an input under separate review, the compact errors are below .024255 for the trace and .021301 for the field, both within .0375. These are absolute complex errors about 3i/8. The choice of h and N is retrospective.

## Transform and uniform estimates

Use [701](../../research/701-clock-quartet-duration.md)'s equations. With z=t+et²/2, dz/dt=a and u=ay, the second derivative of u is a³y″+3ea y′. Thus the transformed mass term is −6e²u/a² and the pair source is −a⁻⁸(af)². Both pair solutions displayed in 704 have zero initial data and satisfy the respective frozen equations with forcing (cos 2t−1)/2. Dropping their homogeneous transients changes the endpoint test.

I used exact rational inequalities with e=10⁻⁶, d=50e, m=300e² and r=4×10⁻¹⁰. The sine kernel divided by frequency and its derivative each have magnitude at most one for both frequencies. Moving the integrated perturbation to the left gives m/(1−m)<r for the linear solution and its derivative errors in conformal variables. The difference of pair sources is at most 8d+r(2+r)<.000401. The two errors for each transformed pair are bounded by

    (50 × .000401 + 2m)/(1−m) < .020051.

Allowing .0201, the return to z costs at most 2 × .00125 + 2d extra in position, and 3 × .00125 + 4d + 2.0201 × 10⁻⁶ in velocity. Both totals are below .025. The frozen B coefficients have absolute sum 11/3 and the derivative sum is 7/6+1/√2+4/3. Adding .075 gives both bounds below four. For the cubic, a³ times the source is bounded by 1.00001³+(8/3)e² × 1.00001 × 4 < 1.001. Even the derivative after conversion is bounded by (1+e)50.05/(1−m)<51.

## Independent endpoint check

I ran the [rational replay](../../experiments/clock_quartet_enclosure.py) from the reviewed revision with assertions enabled on one thread. All four brackets passed. The degree-400 cosine remainder is bounded by 100⁴⁰¹/401! < 4×10⁻⁷⁰. The degree-401 sine bound is smaller. The derivative of cos(√2 t)/2 at 50 is −50 sinc(50√2), with sinc(x)=sin(x)/x. The argument factors in the replay therefore preserve the stated margin.

I also used independent rational intervals. For squared arguments 2500, 5000 and 10000 divide by 128², bracket cos and sinc by alternating sums ending at indices 17 and 16 starting at index zero, then double seven times using (2cos²−1, sinc × cos). I rounded interval endpoints outwards to multiples of 10⁻³⁶ after each operation. At scale 10¹⁰ the four quantities sin N, cos N, P+2Q and P′+2Q′ lie between consecutive integers starting at

    −2623748538, 9649660284, −4788183996, −9478153574.

One detail worth making explicit in 704 is that a crude unit Lipschitz bound on cos with only the printed .964 lower endpoint loses too much. On [t(N),N], |sin| < .263+.00125 < .265. Thus |f′(N)−cos N| ≤ .265 × .00125 + 2d + r + e(1+r) < .000433. The claimed brackets follow. In the real part of the boundary expression, .963 × .403 > .265 × 1.023 fixes the sign throughout. The upper bound on the squared modulus is .117032940104 < .35². This checks the cancellation without correlating any interval endpoints.

## Integral and normalization

The product rule gives

    L₁(fB) = 2f′B′ − 3a⁻⁹f³ − 2a⁻²f(p+q) + 6e²a⁻⁴fB.

In particular the final explicit coefficient of e²a⁻⁴fB in J is −18. For either u=fB or u=s, the derivative of exp(iz)(u′−iu) is exp(iz)(u″+u), and the launch endpoint vanishes. Demodulating sin³ leaves 3i/8 plus frequencies 2,4,−2. Using 2/(N|ω|) on each remainder gives .01125. For each power n=9,14 the carrier replacement costs at most nd+3(1.00001)² × .00131, respectively below .004381 and .004631. The product operator replacement costs at most (2d+6e²)4.01+3e × 8.1 < .000426. The three remaining trace terms cost below .000919 using a≤1+d. Together with .35/50 these suffice for .02425. The scalar pair forcing costs below 1.1×10⁻¹¹ and its operator correction at most 51(2d+3e+6e²)<.005254, sufficient for .0213.

With [700](../../research/700-clock-quartet-trace.md)'s launch enthalpy F, each amplitude derivative supplies E/√F. The curvature conversion is F(E/√F)³/g=h³/24. For the field the selected dimensionless third derivative is 216e⁴s, so the endpoint functional multiplies its velocity minus i times its position by exp(iN)h⁴/(216N). Distinct derivatives of the three independently varied cosines, with one selected spatial sign each, need neither a factorial nor another factor of two. The derivative is with respect to elapsed phase, with the same fixed E on both sides.

## Radiation events and scope

Use [699](../../research/699-clock-quartet-launch.md)'s background q coordinate in Y, fixed initial labels and initial measure. In the synchronous chart let v=dX/dz and λ be elapsed fluid proper time multiplied by E. The pulled-back derivative is

    dY/dλ = (Y′+v·∇Y) / √(1−a² vᵀGv)

evaluated at the moving event. Using 703, the displacement is below 10⁻⁵⁴, the velocity before translation below 10⁻⁵⁷ and the time displacement below 10⁻¹¹⁰. Spatial translation on the selected coefficients costs at most exp(2‖ΔX‖)−1 times the corresponding norm. Through degree three the time shift enters only linearly since it starts at degree two. In particular translating Y′ needs Y″, and translating the advection term in time gives degree at least four since the background has no spatial gradient or velocity. The lapse correction starts at degree two and multiplies the full velocity including the background. Even allowing 200 for derivative norms, the event costs are below 10⁻⁵⁰ each. This avoids differentiating an unspecified small error in time. The field and velocity errors inherited from 703 are separately below 10⁻²⁷ before pullback. The combined allowance after normalization is 4×10⁻²⁷ h⁴/(216N)<3.704×10⁻⁷. The trace uses 703's already pulled-back bound below .000005.

## Prior art, relevance and judgments

I searched for radiation-era rescaled oscillators, relational cosmological observables and mixed standing-wave Ricci responses in k-essence. [Equations 4–7 of hep-ph/0410247](https://arxiv.org/pdf/hep-ph/0410247#page=3) give the conformal rescaling precedent. [Fröb and Lima](https://arxiv.org/abs/2108.11960) use field-dependent coordinates for relational observables, with a different event construction. [Barvinsky, Kolganov and Vikman](https://arxiv.org/abs/2011.06521) give the local k-essence context. I found no matching two-reading bound at this preparation. The methods are standard. The result is worth retaining because it removes numerical evolution error as an objection at one fixed benchmark. It is neither a formal replay of the whole proof nor a finite-amplitude estimate.

- **Empirical viability remains open** against flat ΛCDM. No measured incident state, radiation microphysics or survey observation enters this classical comparison.
- **Predictive superiority is absent** on the selected derivatives against the matched square-root scalar by 699. The canonical comparison here uses the common limiting equations. The bounds do not establish exact finite canonical equality. Flat ΛCDM has no corresponding incident dark mode.
- **Explanatory superiority is unsupported** by this test. Both sides use Einstein gravity, minimal matter coupling, ideal radiation, the same torus, compensated launch, calibrated history and marked receiver. The compact construction supplies its volume law, winding and charge. The local single scalar takes the reconstructed tension function and matching data. Given these inputs the local comparator recovers the readings. The enclosure derives neither the dark scales nor the preparation, and the outgoing field depends on the chosen q coordinate. Quantum control and physical production remain open.

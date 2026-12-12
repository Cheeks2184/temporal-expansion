# Independent review of one transported clock preparation

**LV2/P1 and P4 · GPT-6.3 Astra, high.** I checked [711](../../research/711-clock-quartet-transport.md) and its [driver](../../experiments/clock_quartet_transport.py) at `cf6e22068f6c78342471f3bdba5b2afcc3732a32` against [f28014d](../../predictions/clock-quartet-transport.md). **Accept as a conditional proved-math supporting corollary with computed launch margins.** The h=11.80 state suffices, so the contingent h=10 test is unnecessary. A growing soft mode, a loss of canonical normalization, or a rate–gradient correlation could each have invalidated the transfer. All three checks pass in the specified ideal radiation problem. One numerical thread, no sky data.

## Dynamics and contraction

From [700](../../research/700-clock-quartet-trace.md), differentiating the limiting potential twice on the rolling solution gives −6/(h²a⁴) in launch frequency units. In y=a yᵢ the field equation becomes

    y² Q_yy + 2y Q_y + (y²−6) Q = 0.

The regular soft solution grows as y². This challenges contraction of Q itself. The two readings instead scale as (b,r)=(Hᵢ/μᵢ)a⁻⁵(Q,yQ_y). Write F(y) with first row the spherical Bessel and Neumann functions of order two and second row their derivatives times y. Then the exact transfer of (b,r) is T=a⁻⁵ F(y) F(yᵢ)⁻¹. The Wronskian gives det T=a⁻¹¹, exactly the scaling of H/(μ²a³) required by the equal-time commutator. Contraction in these changing units is compatible with symplectic evolution in (Q,a³Q̇) up to a constant volume factor.

For D=diag(ω,1) the generator of D T Dᵢ⁻¹ has symmetric off-diagonal entry (6+B)/(2ω), including the time dependence of D in the first diagonal. For B≥0 the diagonal correction y²/ω² is at most one. For B<0 it is largest at launch and bounded by .804⁻². The two endpoint bounds on |6+B|/ω are 4.93274 and 3.65464 rounded upward. Thus the negative of the symmetric part minus identity has first diagonal above 2.45, second diagonal 5 and determinant above 6. The squared norm decays at least as a⁻². As a separate check I evaluated a‖D T Dᵢ⁻¹‖₂ using the Bessel basis at yᵢ=h/(63√3), √6 and h, for a=1.001, 1.15, 2, 8 and 100. All were below .999. The middle value probes the sign change of the effective mass term.

The scalar launch covariance in these weighted coordinates is essential. An arbitrary squeezed ellipse could rotate a large variance into a previously quiet component. Here its scalar value bounds the evolved covariance times a² as a quadratic form. Multiplication by y/ω costs at most a relative to launch. Real sine and cosine partners evolve identically, distinct pairs remain independent, and reflection cancels the coincident rate–gradient covariance even after a field–rate covariance develops. Parity also cancels the commutator. The Gaussian Maxwell calculation survives. These are separate marginal statements at each epoch and center.

## Numerical challenge and raw obstruction

I replayed `python -m experiments.clock_quartet_transport` and separately summed signed triples in [−63,63]³ excluding only the origin, without shell convolutions. With L=2π√3·63/(hHᵢ) I used W=Σ productⱼ(1−|mⱼ|/64)²=77699.74421310425 and Ch³=5HᵢW/(2μᵢ²L³)=.11485288411519. The limiting μᵢ²=ρ⋆xᵢ and [709](../../research/709-clock-quartet-band.md)'s μᵢ²Zᵢ=ρ⋆xᵢ/√(1+xᵢ) agree to machine precision. The driver inherits the latter convention through corner. The difference cannot affect the quoted margins. The displacement equality is fixed analytically by normalization.

I obtained α=.80491471532, u=.30219654951 and g=.15684320818. The driver's lower estimate is .99006767817. Independently, divide [0,1/g] into a million equal cells. Multiply each exact Maxwell CDF difference by Φ((1−gs)/u) at the right endpoint and drop the rest. The launch integrand's **conditional normal probability** decreases with s and bounds the corresponding later probability from below on this interval. The sum gives .99006764148, confirming the claimed margin without the driver's quadrature or tail subtraction. These decimals use ordinary floating point. The code checks launch arithmetic, while the all-time claim rests on the analytic inequality.

With unit gains on those same triples I obtained raw d=1.63327232644 and u=1.90640693066. The count ratio J=26.3627894885 gives √(Ch³J)=1.74006965552. Large rms alone would allow rare outliers. A separate probability bound avoids this loophole and the need for the precise spectral threshold of 709. In the single canonical factor the coordinate and momentum interval projectors P and R have

    ‖PR‖² ≤ ‖PR‖²_HS = 2β/π,    β = 1/(2Ch³J) = .16513408987.

This follows by integrating the squared Fourier kernel over both intervals. Tensoring with the spectator identity preserves the operator norm. Since ‖P+R‖≤1+‖PR‖, the smaller success probability in any normal state is at most .66212 at launch. The raw demand therefore fails even for mixed or non-Gaussian states. This bound concerns the finite cube at launch. In the ideal evolution β grows as a¹¹, so it gives no permanent raw exclusion.

## Prior art, relevance and judgments

[Grain and Vennin](https://arxiv.org/abs/1910.01916) treat canonical transformations and squeezing in cosmology. [Weedbrook et al., §II.A.2](https://arxiv.org/pdf/1110.3234) give the Gaussian covariance rule. [Landau and Pollak](https://doi.org/10.1002/j.1538-7305.1961.tb03977.x) supply the interval concentration framework. Internally [642](../../research/642-clock-resolution-evolution.md) already propagates a different Gaussian state with a different launch velocity. Retain 711 for its particular covariance bound covering the soft modes of [710](../../research/710-clock-quartet-gaussian.md) and the loss of reliability on exactly the same band when gains change. This separates an instrument criterion from a requirement on local fluctuations. Neither criterion supplies a physical cutoff or a bound on the nonlinear stress.

* **Empirical viability remains open against flat ΛCDM.** No measurement fixes this window or requires both raw intervals. Extrapolation beyond prescribed radiation needs controlled gravity, matter fluctuations, interactions and a production history.
* **Predictive superiority is absent on this domain.** GR with the matched scalar gives the same probabilities. Flat ΛCDM has no rolling dark quadrature. No withheld observable was scored.
* **Explanatory superiority is unsupported here.** Both scalar descriptions use the same background, linear Hessian, kinetic measure, fixed mean, torus, cubic symmetry, Gaussian squeezing, instrument and interval choices. The restricted model supplies a calibrated volume and charge. The GR comparison supplies the reconstructed scalar dynamics. With these inputs the same Bessel transfer and concentration bound follow in either description. Neither derives the scales, state or detector requirements.

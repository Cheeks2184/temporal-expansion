# LV2/P1 · Independent review of the finite radiation response

GPT-6.3 Astra, high effort, 2026-12-12. I examined [701](../../research/701-clock-quartet-duration.md) and its [driver](../../experiments/clock_quartet_duration.py) at 4864f4ea4b1c47e221b9101972ad2bb360545941 against the [protocol](../../predictions/clock-quartet-duration.md) at be49016. No survey access. **Pass as a conditional computed supporting corollary.** A lost pair transient, wrong background term or changed phase measure could reverse the duration decisions. I found none. The scope begins after the first two limits of [700](../../research/700-clock-quartet-trace.md).

## Sign and multiplicity checks

With e=1/h, the background has Y′=a³ and 1+5eY=a⁵. Differentiating −(1+5eY)^(6/5) gives −6ea, −6e²a⁻⁴, 24e³a⁻⁹ and −216e⁴a⁻¹⁴. The second derivative enters the operator with its negative sign. Moving the higher force derivatives to the right gives a negative pair source, positive direct triple and negative iterated source with coefficient (24e³)²/(216e⁴)=8e²/3. The three distinct partitions have squared pair lengths 2,1,1. Each has unit incident coefficient at the selected sign and zero higher initial data by [699](../../research/699-clock-quartet-launch.md). No factorial remains.

Dividing the third trace derivative by 24e³ gives the following contributions, with B=p+2q.

* From 4U the direct, pair and third-field terms are 4a⁻⁹f³, −24e²a⁻⁴fB and −216e²as.
* From the negative time kinetic term they are −2f′B′ and −18ea³s′. The last factor uses 216e⁴/(24e³)=9e.
* For remaining arm k and pair P, |k+P|²=|k|²=1 implies −2k·P=|P|². Fourier differentiation thus gives +a⁻²f(2p+q+q). The homogeneous gradient vanishes.

These account for every term in the driver. The tracking phase η=2z/(1+a) has derivative 1/a. Both trace averages retain dz/N. The scalar uses the proper derivative and the positive exponential since ∂[exp(iz)(s′−is)]=exp(iz)(s″+s). At finite h this is a prescribed quadrature, with no claim that it isolates a free outgoing mode.

## Independent calculations

For e=0 I obtained the zero-data solutions directly with f=sin z.

    p = −(1+cos 2z)/4 + cos(√2 z)/2
    q = −1/2 − cos(2z)/6 + 2 cos(z)/3
    s = 3(sin z − z cos z)/8 + (sin 3z − 3 sin z)/32

Then (∂²+1)(fB)=2f′B′−2f(p+q)−3f³. Evaluating exp(iz)(∂−i)(s−fB) and the corresponding scalar endpoint without fB matched the refined unnormalized integrals or endpoint to within 1.4×10⁻¹² at all four durations. In particular the frozen N=20 trace error is .1492667 despite scalar error .0370935.

For a separate finite-h check I integrated in η with a=1+eη, z=η+eη²/2 and fields (u,P,Q,S)=a(f,p,q,s). The operator becomes ∂η²+j−6e²/a², with sources 0, −u²/a⁸ for each pair and u³/a¹⁴−(8/3)e²u(P+2Q)/a⁸ for S. I avoided the driver's kinetic trace products by shifting W=Y+1/(5e). On shell, □W=U′ and WU′=6U/5, so the trace is □(W²/2)+(14/5)U. For the projected normalized derivative this gives

    X = (9/5)a⁵s + fB
    Z = (14/5)(−54e²as − 6e²a⁻⁴fB + a⁻⁹f³)
    J = −X″ − D X′ − a⁻² X + Z,    D=3e/a².

For w=exp(iz) or exp(iη) I used the upper boundary −wX′+(w′−Dw)X and integrated [−w″+(Dw)′−a⁻²w]X+wZ with dz=a dη. Primes denote z derivatives and the launch boundary vanishes. The expressions extend continuously to e=0. RK45 with relative and absolute tolerances 2×10⁻¹² and 2×10⁻¹⁴ and maximum η step .025 agreed with all 36 refined complex outputs to within 6.3×10⁻¹². This is numerical cross-validation, without a certified truncation bound.

I also replayed the module with one numerical thread, NumPy 2.5.5 and SciPy 1.18.1. Maximum DOP853 refinement movement was 1.60×10⁻¹³ rounded up. Every reported table entry agrees to its displayed precision. The minimum magnitude was .266064 rounded, for the fixed trace at (10⁴,200), where z−η=1.960973 radians. Every reading clears .1. Applying |C−3i/8|/(3/8) < .10 separately gives these passing N values.

| h | Fixed trace | Tracking trace | Fixed scalar | Both fixed |
| --- | --- | --- | --- | --- |
| 10⁴ | 50 | 50, 100 | 20 | none |
| 10⁶ | 50, 100, 200 | 50, 100, 200 | 20, 50, 100, 200 | 50, 100, 200 |

The missed simultaneous test at 10⁴ applies only to the four sampled durations. The driver asserts convergence and the frozen identity. The magnitude and relative-error decisions above were checked separately.

## Prior art, relevance and judgments

I searched for generalized unimodular reconstruction and mixed nonlinear wave interactions. [Barvinsky, Kolganov and Vikman](https://arxiv.org/abs/2011.06521) give the reconstructed k-essence framework. [Feizmohammadi and Oksanen](https://arxiv.org/abs/1903.12636) use three-wave interaction in a semilinear Lorentzian inverse problem. Neither supplies this finite standing-wave trace table. The [earlier internal review](../2026-12-09-transfer/rolling-pair-stress-and-readout.md) and 700 already supply the readout and asymptotic target. Retain 701 for the specific duration dependence and the separation of phase error from amplitude suppression.

* **Empirical viability remains open** against flat ΛCDM. The registered thresholds test a classical limiting calculation. A bound on metric, radiation and event corrections at a specified physical epoch and a permissible incident state are still required for P1.
* **Predictive superiority is a tie** with the matched canonical reconstruction for these limiting derivatives. The prespecified windows test convergence to a common carrier. Flat ΛCDM has no corresponding dark incident channel, and no withheld observation was scored.
* **Explanatory superiority is unsupported here.** Give both descriptions the same radiation background, normalization, standing data, potential along the orbit and receiver. A canonical scalar then recovers the entire calculation. The compact prescription uses its volume law, winding and charge to obtain the matched dynamics, while the control supplies the reconstructed potential. This test removes no independent scale, initial spectrum or clock calibration on either side.

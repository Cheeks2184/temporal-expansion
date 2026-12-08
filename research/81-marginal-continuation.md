# A computable error bound at the logarithmic energy threshold

At 93c65ec the named question is whether the marginal total-energy prior from [note 79](79-quantitative-continuation.md) supplies an explicit noisy-data guarantee. A common budget ensures a modulus exists, while the fixed-spin construction defeats every power of the early error. Before numerical evaluation, compare two approaches: a Remez bound on real derivatives and a low-energy truncation followed by continuation on a narrowing complex-time strip. A bound failing to tend to zero at fixed delay would not resolve the question. Use the same fixed receiver, two states, autonomous dynamics and dimensionless time τ=E*t/ℏ. [Nazarov, Sodin and Volberg, Theorem B](https://arxiv.org/abs/math/0208233v2) · [Exact strip weight](79-quantitative-continuation.md)

## A finite recurrence using a measured energy budget

Suppose Tr ρ exp(aφ(X))≤M for each state, with φ(x)=x/log(e+x), a>0 and M>1. Let W(ε;L,T) be the supremum of the later absolute probability difference at T given |f|≤ε on [−L,0], for the same fixed effect in each comparison. The supremum ranges over admissible comparisons. Hold a,M,L,T fixed with L,T>0. Then

    lim as ε↓0 of log log(1/W) / log log(1/ε) = exp(−πT/a).

This is a sharp index of the modulus, not a finite-error equality or a matched multiplicative constant. The construction below uses one Hamiltonian and one detector for all its preparations.

For a computable upper bound at any finite error, compress both purified states with the spectral projector X≤R without normalizing. Work with the centered effect A−I/2. Replacing a vector by its projection changes its centered expectation by at most the norm of its discarded part. Thus the difference between the real contrasts is at most h=2√M exp(−aφ(R)/2) everywhere in time. For the retained vectors the strip argument of note 79 applies with effective tail coefficient a_R=a/log(e+R): on [0,R], exp(a_R x)≤exp(aφ(x)). The centered strip contrast bound remains B=√M. Choose R so h≤ε. With w the slit weight from note 79 evaluated at (L,d,a_R), a uniform upper bound throughout the earlier interval and up to a further delay d is

    min(1, ε + B [min(B,2ε)/B]^w).

The weight decreases with the delay, and the expression before capping dominates ε. One can iterate with a longer known interval and its new, weaker bound. This gives a direct numerical prescription without asymptotic constants. If the cap reaches 1, the guarantee is trivial for that set of inputs. M=1 is the stationary zero-energy case.

For ε→0 put U=log(1/ε). The smallest cutoff with h=ε grows as (2/a)U log U, so log(e+R)/log U→1. For fixed L,d>0, the elliptic parameter exp(−2πL/a_R) tends to zero and w is asymptotic to (2/π) exp(−πd/a_R). Consequently w=U^(−πd/a+o(1)). For d<a/π the new log accuracy is at least U^(1−πd/a+o(1)). Iterating n fixed equal steps, with πT/(an)<1, gives every positive index less than (1−πT/(an))ⁿ. Sending n to infinity *after* this fixed-n estimate gives the lower limit exp(−πT/a) for the ratio of log accuracies. No exchange of a growing number of numerical steps with a finite-error guarantee is required.

## An independent real-variable bound

Nazarov–Sodin–Volberg Theorem B on [0,1] gives sup_I |v| ≤ [Γ |I|/|E|]^(2n_v) sup_E |v|. For a log-convex derivative envelope with successive ratios A(j), the Bang degree n_v is the largest integer N with Σ_{log(1/‖v‖)<j≤N}1/A(j)<e. Here normalize by B and rescale [−L,T] to unit length. We may take A(j)=D j log(e+j), D=8e²(L+T) max(1,(8/(ae))²). Indeed write x=2n log(e+2n)v. For v≥1, log(e+x)≤2 log(e+2n)(1+log v) and φ(x)≥n√v/2. Maximizing √v exp(−a√v/8) bounds the 2n-th energy moment. The binomial derivative expansion in note 74 and the centered effect yield the bound B [4n log(e+2n) max(1,(8/(ae))²)]ⁿ before time rescaling. Use n!≥(n/e)ⁿ and log(e+j)≥(j/n)log(e+n) for 1≤j≤n to get the stated product envelope.

In the source convention Γ=4 exp(4+sup sA′(s)/A(s))≤4 exp(6). With m=log(B/‖f‖), integrating 1/[(e+x)log(e+x)] bounds n_v above by (e+1+m)^exp(eD). Thus an independently valid finite bound on m is obtained by inverting

    log(B/ε) ≤ m + 2(e+1+m)^exp(eD) log[4 exp(6)(L+T)/L].

When the right-hand side at m=0 already exceeds the left, this test supplies no improvement. Its exponent depends on the full interval size and the crude derivative majorant. The truncation argument retains the separate physical delay and gives the sharper index. [Original normalization and Theorem B](https://arxiv.org/abs/math/0208233v2)

## A fixed-detector lower family

Put c=π/a and D₀=a/2. For a constant A₀>e³D₀ use the real positive integrable profile

    G(t)=exp[−t²−A₀ exp(exp(−ct))].

Its Fourier transform obeys |Ĝ(k)|≤C exp[−D₀ |k|/(log|k|−1)] for sufficiently large |k|. Here is a contour proof with enough margin to put the states inside the required energy class. By reality it suffices to take k>0 and kernel exp(ikt). Put r=log k, exp(−ct₀)=r−2 and w=D₀/(r−1). On the unshifted real tail t≤t₀ the integral is at most √π exp(−A₀ e⁻²k). Shift the remaining half-line up by iw. On the resulting half-strip the magnitude of the argument of exp(exp(−cz)) before taking its real part is controlled by exp(−ct) sin(cy) ≤ (π/2)(r−2)/(r−1), for 0≤y≤w. Therefore Re exp(exp(−cz))≥0 and the horizontal integral is O(exp(−kw)). On the vertical connector at t₀ the cosine of that argument is at least 1/(r−1), and exp((r−2)cos(cy))≥exp(r−3) for large r. Its contribution is O(exp(−A₀e⁻³k/(r−1))). The Gaussian bounds the far vertical edge. These estimates establish the claimed tail with extra decay of order k/log²k in the exponent relative to the marginal weight.

To realize the translated profile as a contrast, take a vacuum state and a positive-energy continuum, with X acting by multiplication by k≥0 on the continuum. Choose a normalized detector vector d(k) proportional to (1+k)⁻¹ and one fixed projector onto (vacuum+d)/√2. On the continuum choose a normalized v(k) proportional to Ĝ(k)/d(k) using the forward transform with kernel exp(ikt). Then G(t) is proportional to twice the real part of its positive-frequency inverse transform with kernel exp(−ikt). A phase exp(iks) translates the readout to t−s. Compare the plus/minus superpositions of vacuum and this translated vector with equal branch probabilities. Their probability difference is a fixed positive multiple of G(t−s) because the opposite signs isolate twice the real part of the positive-frequency interference. With the displayed Fourier decay, ∫exp(aφ(k)) |v(k)|² dk is finite, including the polynomial detector factor. Mixing with the same vacuum in both preparations enforces any specified M>1 and multiplies their contrast by a positive constant independent of s. The Hamiltonian is semibounded; the construction imposes no spatial locality.

For s≫T the supremum on [−L,0] is its right endpoint. Up to a fixed amplitude the earlier and later probabilities differ by G(−s) and G(T−s). Their log accuracies obey U_later ∼ A₀^(1−p) U_early^p with p=exp(−cT). The earlier error varies continuously and monotonically through every sufficiently small value. This supplies the matching upper limit p for log log(1/W)/log log(1/ε). The sharpness concerns all admissible preparations and detectors, even though this particular family requires only one detector. Realistic receiver constraints or separately measured preparation controls can strengthen a bound.

## Finite replay

The [offline calculation](../experiments/marginal_continuation.py) inverts the tail mass cutoff and evaluates the slit weight in log units at every step. For a=1, M=4, L=1 and T=0.2, optimizing over 1–16 equal steps guarantees 0.349 later decimal digits from 100 early digits, and 4.477 digits from 10,000. Six early digits yield only the probability cap. The index 0.53349 concerns the asymptote at fixed delay and does not predict comparable precision at moderate input.

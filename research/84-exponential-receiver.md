# Sharp continuation for a detector with an exponential energy budget

At 0f58b18 the question is how much later probability contrast two preparations can hide on a finite early interval. [Note 79](79-quantitative-continuation.md) upper-bounded this by the harmonic measure power for all bounded analytic functions in an energy strip. A mathematical extremizer would settle the physical question only if normalized states and a bounded effect can realize it under the same budget. We fixed this criterion before constructing the example. Earlier work solves related analytic continuation problems for annuli and focal intervals in ellipses. The calculation here imposes the quantum energy measurement and keeps track of the logarithmic factor. No priority claim is made. [Grabovsky and Hovsepyan](https://arxiv.org/abs/1907.13325v2) · [Trefethen](https://doi.org/10.1007/s10543-020-00802-7)

## Experiment and result

Use dimensionless energy X=(H−inf σ(H))/E* and time t in units ℏ/E*. The isolated system evolves unitarily with a time-independent semibounded Hamiltonian. Each state obeys Tr ρ exp(aX)≤M. One time-independent effect 0≤A≤1 measures both preparations. Write f for the difference in click probabilities. Let W(ε) be the supremum of |f(T)| over these systems and states with |f|≤ε at every time in [−L,0]. Fix finite a,L,T>0 and M>1. With η the harmonic measure from note 79 and constants depending only on these four parameters,

    W(ε) ≍ ε^η / [1+log(1/ε)]^((1−η)/2),       0<ε≤1.

The upper bound applies to any effect and spectral type. One fixed generator and projector attain the lower order for all sufficiently small ε by changing preparations. The symbol ≍ gives two positive finite factors independent of ε. The explicit finite-error ceiling in note 79 remains useful because the constants here are unspecified. At ε=0 analytic uniqueness gives zero. At M=1 both states have support at zero energy, giving W(ε)=ε in the inclusive class (a degenerate ground space suffices). The evolution conserves the energy distribution. No spatial locality, clock or gravitational dynamics enter the derivation.

## Rectangle and integer multipliers

Put b=a/2, u=exp(−πL/b), w=exp(πz/b) on 0<Im z<b, and let K use the elliptic **parameter** convention. Define the analytic coordinate

    F(z) = ∫_w^∞ ds / [2K(u) √s √(s−u) √(s−1)].

Use the upper half-plane branches positive for s>1. This maps the four corners w=∞,1,u,0 to 0,1,1−ih,−ih, with h=K(1−u)/K(u). For example, substituting s=1−(1−u)sin²θ on the slit gives its imaginary side length h. The upper boundary of the time strip has Re F=0, the early slit has Re F=1, and F(T)=η is real. Put V=π/h. For every positive integer n the multiplier U=exp(nVF) is real on both centerline gaps, including the left one where its phase is −nπ. Schwarz reflection therefore defines a single analytic U throughout the slit strip. The two slit traces have modulus exp(nV). The outer edges have modulus one. [Rectangle map and corner values](https://dlmf.nist.gov/19.32) · [Real integral for η](79-quantitative-continuation.md)

## Why bounded quantum readouts give the additional factor

Center the marked slit at x₀=−L/2 and put P(z)=(z−x₀)²+b². Apply Cauchy's formula to f(z)U(z)P(z)exp(−z²)/(z−T) on the slit strip. The energy prior gives continuity up to the two edges and |f|≤√M as in note 79, by purification. One can approach the edges from inside, taking the limit for each fixed n. The endpoint arcs vanish by boundedness and the Gaussian kills the vertical ends. The residue is f(T)exp(nVη)P(T)exp(−T²). Both slit integrals together cost at most C ε exp(nV).

On an outer edge write U=exp(inφ(t)). Up to orientation, r=exp(πt/b) gives

    |φ′| = [π²/(2bK(1−u))] √r / √((r+u)(r+1)),
    φ″/φ′ = [π/(2b)] (u−r²)/((r+u)(r+1)).

There is one simple curvature zero at x₀. Split the Gaussian using χ(t)=exp(−t²/2) and write κ(t)=P(z)exp(−z²)/[(z−T)χ(t)], z=t±ib. The multiplier P makes κ vanish at x₀. Uniformly in every real frequency ξ,

    |∫ κ(t) exp(inφ(t)−iξt) dt| ≤ C n⁻¹ᐟ².

Indeed on either side at distance between δ and 2δ from x₀, minimum |φ″| is comparable to δ and the supremum plus total variation of κ is O(δ). The weighted second-derivative van der Corput estimate costs C n⁻¹ᐟ²√δ, summable over dyadic δ. The linear frequency term drops out of the derivative test. On far unit intervals |φ″| decreases like exp(−π|t|/(2b)), while κ and its derivative decay faster than every exponential. The remaining compact pieces have curvature bounded away from zero. [Carbery, Christ and Wright, Lemma 1.1](https://math.berkeley.edu/~mchrist/Papers/ccw.pdf)

To use this scalar estimate for an arbitrary quantum readout, purify one state to ψ and extend X and A by the ancilla identity. The upper-edge expectation is an inner product of a damped vector acted on by A and an amplified vector (with the bra conjugated). Set v(t)=χ(t) A exp(−itX)exp(−bX)ψ. It has uniformly bounded Hilbert-valued H¹ norm since both exp(−bX) and X exp(−bX) are bounded. By Plancherel and Cauchy–Schwarz with weight (1+ξ²)⁻¹ its Fourier transform is integrable in Hilbert norm. The other vector is exp(−itX)exp(bX)ψ, with norm at most √M at every t. Fourier-invert v. For each frequency ξ its pairing after integration in t involves a spectral multiplier on X, a translate of the scalar Fourier transform just bounded. Functional calculus bounds the pairing by C n⁻¹ᐟ² √M times the norm of that Fourier component. Integrating in ξ proves an O(n⁻¹ᐟ²) edge bound. The lower edge follows by complex conjugation. This argument needs no density of the spectral measure and no time-integrability of the amplified vector. Subtract the two expectations to get

    |f(T)| ≤ C exp(−nVη) [ε exp(nV) + n⁻¹ᐟ²].

Choose n with exp(−nV)/√n comparable to ε. Such an integer exists for every small ε because adjacent terms have bounded ratio. Then n is comparable to log(1/ε), giving the claimed upper order.

## A single detector attaining the lower order

Set Hₙ(z)=cosh[nV(1−F(z))]/cosh(nV). Its boundary values are real on the slit (a cosine) and on both gaps (imaginary part of nVF equals 0 or −nπ). Reflection and removal of bounded endpoint singularities extend Hₙ throughout the strip. It has modulus at most one there. Its early supremum is at most 2exp(−nV) and Hₙ(T)≥exp(−nVη)/2. Put Gₙ(z)=exp(−z²)Hₙ(z). On the upper boundary F′ is bounded by the formula for |φ′|, so the L² norms of Gₙ and its derivative on that edge are O(1) and O(n+1), respectively.

Use the forward Fourier transform ĝ(k)=(2π)⁻¹∫g(t)exp(ikt)dt. Contour translation gives the transform of Gₙ(t+ib) as exp(bk)Ĝₙ(k). Write N=n+1. In block n take a zero-energy vacuum and an L² continuum at energies k>0. The unit detector vector on the continuum is dₙ(k)=N⁻¹ᐟ²/(1+k/N). The edge bounds and Plancherel imply

    ∫₀^∞ exp(ak) |Ĝₙ(k)/dₙ(k)|² dk ≤ C N,

since 1/dₙ²=N(1+k/N)²≤2N+2k²/N. Set vₙ=c Ĝₙ/(√N dₙ) on k>0, and use the normalized preparations (vac ± vₙ)/√(1+‖vₙ‖²). Small fixed c>0 makes their exponential moments at most M for every n. Measure the projector onto (vac+dₙ)/√2. Opposite signs isolate the real part of the vacuum–continuum interference. The reality of Gₙ(t) restores the negative-frequency half, giving exactly c Gₙ(t)/[√N (1+‖vₙ‖²)] as the probability difference. The direct sum of these blocks and projectors gives a single Hamiltonian and effect independent of ε.

Choose the first n for which C exp(−nV)/√N≤ε using the early envelope. Then exp(−nV)/√N is comparable to ε and the later contrast is at least c′exp(−nVη)/√N. This gives the same logarithmic power as the upper bound. Monotonicity and the probability cap extend the comparison over the rest of 0<ε≤1 by changing constants. The lower example uses a continuum and arbitrarily large blocks indexed by the preparation. Determining what a specified finite or spatially local instrument can realize is a separate physical question.

The [offline quadrature](../experiments/exponential_receiver.py) checks the rectangle phase height against π, both contour normalizations and the scalar oscillatory step on a finite frequency grid with doubled time resolution. At a=L=1,T=0.4 it gives η=0.18365 and logarithmic power 0.40818. These retrospective checks use synthetic inputs. The two-sided inequality is written mathematics.

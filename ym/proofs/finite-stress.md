# How much can a finite panel of stress data exclude?

**Obstruction in four-dimensional field theory.** Fix any finite panel of separated Euclidean point correlations of the total stress, including connected or full functions, any finite orders, tensor entries and position derivatives. Fix any physical scale \(g>0\) and open mass interval \(I\subset(g,\infty)\) with nonempty interior. There are two positive-metric local theories with the same number of real free scalar species and **exactly identical answers**. One has physical lower edge zero, the other \(g\). Each uses the sum of the canonical normal-ordered stress tensors, with no adjustable coefficients. The light species have masses \(0,g\), respectively. All others lie in \(I\).

A second conclusion concerns the [bounded-window criterion](window.md). Fix any finite bound on its matrix size, a compact range of time shifts \([0,b]\), positive initial height \(t_0\), step \(\tau>0\) and target \(0<m<2g\). The two theories can also be chosen to **pass every one of these energy-density matrices at once**, even for arbitrarily nearly coincident shifts. The unrestricted criterion still distinguishes them. These are counterexamples to general inference from the prescribed data. They do not implement Yang–Mills field content or dynamics.

## Exact matching

Take the usual product Fock spaces, the scalar fields in the cyclic algebra and measurements of the sum of the stresses. The normalizations, domain and local generation of translations are checked in the [independent derivation](../reviews/finite-stress-data.md#scope-and-physical-witnesses). A one-particle wave packet approaches the smallest mass in energy and no excited state lies below that mass. The stress has a *visible* two-particle edge at twice that value. Both theories have unique vacuum. Separated data at all orders have the same leading ultraviolet scaling limit at fixed equal species count, by sending every mass to zero under a common short-distance rescaling.

Here is a direct proof for the finite panel. Take all connected subcorrelations needed to expand the panel in cumulants, including any derivatives produced by the product rule. List their real and imaginary parts for a single mass \(s\) in \(f(s)\in\mathbb R^d\). This works also for product tests with mutually separated compact slot supports and arbitrary joint compact tests of *connected* functions off all partial diagonals. Independence makes the vector additive over species. The separated scalar contraction is
\[
 D_s(x)=\int_0^\infty (4\pi u)^{-2}e^{-s^2u-|x|^2/(4u)}\,du .
\]
All required position derivatives on compact separated sets are continuous to \(s=0\) and analytic in \(s>0\), by small-\(u\) exponential decay and the integrable \(u^{-2}\) tail, with exponential damping for \(\Re s^2>0\). Wick expansion preserves these properties.

Let \(V=\operatorname{span}\{f'(s):s\in I\}\). Every linear functional annihilating \(V\) is constant on the curve, first on \(I\), then everywhere by analyticity and continuity. Thus every difference of curve values lies in \(V\). Choose \(b_1,\ldots,b_r\in I\) giving a derivative basis. The map
\[
     y\longmapsto\sum_{i=1}^r [f(b_i+y_i)-f(b_i)]
\]
has invertible derivative onto \(V\) at zero, so covers a relative neighborhood of zero with \(b_i+y_i\in I\). For large integer \(K\), prescribe \((f(g)-f(0))/K\) in this neighborhood. The shifted masses with multiplicity \(K\) and one massless species match the original masses with multiplicity \(K\) and one mass \(g\). Rank zero requires no spectators. This construction uses integer multiplicities even for the stress that implements the translations.

**Stronger version.** The [statement-first review](../reviews/finite-stress-data.md#exact-matching-for-general-kernels) gives a separate rank proof allowing compact joint tests of full disconnected moments, for every sufficiently large species count and a continuous range of light masses, with all masses distinct. Factoring an arbitrary joint test into finitely many slot tests would be invalid. The proof matches nonlinear averages of Wick graph kernels directly. A [second independent analysis](../reviews/finite-stress-rank.md) checks that argument and the simultaneous matrix bounds, including a small fixed fraction of light masses.

## A uniform obstruction for bounded matrix sizes

Write \(d\nu_s(E)\) for the energy-density measure with the \(e^{-2t_0 E}\) height included, and
\[
 w(E)=(1-e^{-\tau E})(e^{-\tau m}-e^{-\tau E}).
\]
The criterion asks for nonnegativity of the Gram form of \(e^{-h_iE}\) against \(w\,d\nu\). The measure is additive because the fields are centered and independent. For any heavy mass \(s\in I\), this form is strictly positive on nonzero exponential polynomials. Indeed \(w>0\) above \(2s\), and the two-creation coefficient is nonzero on open sets at energies arbitrarily near and above that threshold.

To make this uniform through collisions, sort \(n\) nodes and replace the row functions by their successive Newton divided differences in \(h\), beginning at the first node. For distinct nodes the change of basis is invertible. The \(j\)-th new function is the integral of \((-E)^{j-1}\exp(-E\sum_{i=1}^j u_i h_i)\) against simplex volume of total mass \(1/(j-1)!\). This extends continuously through every collision and is bounded by \(E^{j-1}/(j-1)!\). The simplex formula follows by integrating the fundamental theorem of calculus along the last barycentric coordinate, giving the divided-difference recursion. At \(E=0\) the successive leading powers are \(1,-E,\ldots,(-E)^{n-1}/(n-1)!\), so the extended family remains independent. Any nonzero linear combination is entire and cannot vanish on an interval of support. The height factor makes all Gram entries continuous on the compact ordered simplex by polynomial domination.

The transformed heavy Gram matrix therefore has a strictly positive minimum eigenvalue uniformly on the simplex. The massless matrix has a finite uniform lower bound there. Take a common minimum over the finitely many allowed sizes. Appending enough copies of **the same** heavy field to both theories makes every matrix positive semidefinite, with the equalities of the finite panel preserved by cumulant matching. At exactly repeated nodes merge identical original rows. Equivalently the extra masses can be chosen distinct in a compact subinterval of \(I\) by the same joint continuity in mass. For arbitrary joint tests of full moments, first include all additional cumulant requirements when these factor, or use the stronger construction with all its heavy masses in one fixed compact interval. Appending copies to a matched pair alone need not preserve an arbitrary jointly smeared disconnected moment.

The number of fields may depend on the panel and size cap. This rules out the implication even with a continuum of shifts per fixed size. It does not say all possible panels of answers admit a gapless realization or that increasing the size without bound fails.

## An explicit five-species certificate

Set \(g=1\) in a fixed mass unit and take four time separations \(t=1/8,1/4,1/2,1\) in the reciprocal unit at zero spatial displacement. The massive theory has masses \(1,1.02,3.06,9.18,27.54\). The gapless theory has mass zero and four masses near \(1.93131625,2.58629381,9.41917675,26.55025073\). The exact masses are defined by the unique root in the box below. These are exploratory choices to illustrate the theorem.

In the scalar convention \(T^E_{44}=\frac12:\![(\partial_t\phi)^2-|\nabla\phi|^2-s^2\phi^2]\!:\), with \(D=D_s(t)\), Wick's rule gives
\[
 C_s(t)=\tfrac12[(D'')^2+3(D'/t)^2+s^4D^2-2s^2(D')^2].
\]
An overall sign in the continuation of this component cancels. Write \(z=st,\ h=zK_1(z),\ a=z^2K_2(z)\). Since \(D=h/(4\pi^2 t^2)\), \(h'=-zK_0(z),\ a'=-zh\), the dimensionless profile is
\[
 f(z)=(4\pi^2)^2 t^8 C_s(t)=z^4h^2+3z^2ha+(6-z^2)a^2,\qquad f(0)=24 .
\]
For \(x\in\mathbb R^4\) take \(F_t(x)=24+\sum_i f(tx_i)-\sum_{b\in\text{massive}} f(tb)\).
The [certificate](../experiments/stress_pair.py) specifies \(x_0\) by exact dyadic midpoints at 300 bits and \(r=2^{-132}\). Use \(A\) equal to the fixed dyadic midpoint of an enclosure of \(DF(x_0)^{-1}\). Arb balls enclose every entry on the closed sup-norm box \(B=x_0+[-r,r]^4\). For positive arguments \(K_\nu(z)\) decreases by the integral of \(e^{-z\cosh u}\cosh(\nu u)\) on the positive half-line, so endpoint hulls suffice. The tests give
\[
 \sup_{x\in B}\|I-A DF(x)\|_\infty<10^{-30},
 \qquad \|AF(x_0)\|_\infty<10^{-50}.
\]
In particular \(A\) is invertible. The map \(x\mapsto x-AF(x)\) contracts \(B\) into its interior since \(10^{-50}+r10^{-30}<r\). Its unique fixed point gives exact equality at the four times. At \(t=10\) the massive normalized value is below \(0.000057\) and the gapless one exceeds \(24\). No extrapolation from rounded roots is used.

To reproduce with a Python 3.11+ environment and python-flint 0.9.0, run

```bash
python ym/experiments/stress_pair.py
```

This is a computer-assisted enclosure relying on Arb and the stated Wick calculation. It has no Lean verification. The general matching result above is independent of the numerical enclosure.

## Literature and boundary

For related equal-weight quadrature see [Kane](https://arxiv.org/abs/1112.4900). Model-free [Euclidean spectral inversion](https://arxiv.org/abs/2408.11766) studies positivity under finite data. The constraint here is that both measures come from local translation-generating stress tensors, with the same leading ultraviolet count. No claim of priority is made. A genuinely dynamical control on the infrared spectral distribution could still convert a finite test into a certificate within a restricted class.

**Numerical cross-check.** A read-only Luna replay of the script at effb370 obtained defect below \(1.06\times10^{-37}\) and step below \(3.20\times10^{-56}\). Changing the first center by \(10^{-10},10^{-20}\) or \(10^{-40}\) failed the residual test. A separate high-precision computation from differentiated propagators agreed with the profile and its derivative within \(3.6\times10^{-80}\) in 32 comparisons. These checks supplement the ball enclosure.

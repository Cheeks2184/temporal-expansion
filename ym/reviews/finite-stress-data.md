# Exact ambiguity of finite stress measurements

**Independent statement review, 16 December 2026.** GPT-6.3 Astra, checkout
`9cc059cde1c14ec3ff32164abb8882c435a77a73` on `research/yang-mills`.
I worked from the proposed statement without consulting a draft proof. This is
a mathematical argument. I have neither formalized it nor tested a Wilson
trajectory.

**Verdict.** The claimed pair exists. Even a compact test coupling all the
arguments of a *disconnected* moment is allowed. This case needs an extra
argument beyond additivity of connected functions. For every sufficiently
large integer \(N\) there is a common set of answers realized continuously
with **every physical gap in \([0,g]\)** by \(N\) scalars. All the masses
within each theory can be distinct. The common answers can depend on \(N\).

## Scope and physical witnesses

Fix \(g>0\), a nonempty open interval \(I\subset(g,\infty)\) and a finite
list of real- or complex-valued probes specified in advance.
These are values or finite spacetime derivatives of vacuum Schwinger
functions of the **total** stress tensor, or pairings with compact tests
supported off every partial diagonal. Allow arbitrary finite orders, components,
full or connected functions and joint tests of finite distributional order.
Real and imaginary parts count separately. There is no prescription of the
answers, upper bound on species count, species-resolved insertion, contact
term or measurement of an entire function on an open set.

Use natural units, infinite Minkowski four-space, metric \(+---\),
\(U(t)=e^{itH}\), and the product Fock vacuum of independent real Klein–Gordon
fields of masses \(m_a\ge0\). No gauge quotient, regulator, interaction or
thermodynamic limit enters. The cyclic algebra contains every scalar. Take
the sum over species of
\[
 T_{\mu\nu}^{(m)}
 =:\partial_\mu\phi\,\partial_\nu\phi
 -\tfrac12\eta_{\mu\nu}(\partial^\lambda\phi\,\partial_\lambda\phi-m^2\phi^2): .
\]
Normal ordering uses each field's vacuum. These local Wick fields are symmetric,
conserved by the field equation and have zero vacuum expectation. The usual
positive free-field construction applies also at \(m=0\) in this dimension,
where \(d^3p/(2|\mathbf p|)\) is locally finite. For example, in Fourier
space Wick contractions between ordered vertices carry forward mass-shell
measures. At bounded external momenta the sum of energies crossing each
successive cut is bounded by the external partial sum. Thus all internal
energies are bounded, with polynomial volume growth as the bound increases.
Derivatives add only polynomials. This gives tempered Wick distributions
even at zero mass. Positivity follows from the Fock inner product, locality
from the causal commutator, and scalar vacuum words span a dense subspace.

The spatial integral of \(T_{0\nu}\) as a form on smooth finite-particle
wave packets gives
\(d\Gamma(p_\nu)\), summed over species. Inserting the mode expansion forces
opposite spatial momenta in the two-creation and two-annihilation terms,
whose coefficients then vanish on shell. The mixed terms give the indicated
one-body multiplier. For a compactly smeared word \(A\), take a smooth
compact time test \(f\) of integral one and a compact spatial cutoff equal
to one near every \(\mathbf x\) for which some \((t,\mathbf x)\), with
\(t\in\operatorname{supp}f\), is causally related to \(\operatorname{supp}A\).
Locality makes the commutator independent of further cutoff enlargement.
In the commutator with a single scalar, the canonical equal-time relations
give the infinitesimal translation and its time derivative on that Cauchy
slice. Both sides solve the Klein–Gordon equation in the scalar argument,
so the identity propagates throughout the cutoff's domain of dependence.
Integrating over the slices and applying the derivation rule gives
\(i[P_\nu,A]=\partial_\nu A\) for translations of the word. The same
identity passes to the differentiated Wick products by point splitting
since the subtracted contractions are translation invariant. This is
local charge implementation. No strong convergence of partial charges on
the vacuum is required.

The energy is the sum of \(\omega_a(\mathbf p)=\sqrt{|\mathbf p|^2+m_a^2}\)
over particles. Its zero projection is \(|\Omega\rangle\langle\Omega|\)
since even a massless one-particle measure has no atom at the origin.
One-particle wave packets near zero spatial momentum give the exact lower
edge \(\min_a m_a\) on \(\Omega^\perp\). A threshold need not be an eigenvalue.

## How the data depend on masses

Continue \(t=-i\tau\) with Euclidean tensor
\(:\partial_i\phi\,\partial_j\phi-\delta_{ij}((\partial\phi)^2+m^2\phi^2)/2:\).
In particular \(T^E_{44}=-T_{00}\) under continuation. Reflection reverses
\(\tau\), conjugates coefficients and contributes a minus sign per time
index. Away from coincidences the basic contraction is
\[
 D_m(x)=\int_0^\infty (4\pi s)^{-2}
     \exp[-m^2s-|x|^2/(4s)]\,ds .
\]
On compact separated configurations the small-\(s\) exponential dominates
every fixed derivative in positions. At infinity the \(s^{-2}\) bound
suffices uniformly down to \(m=0\). Near each positive mass one can take a
complex neighborhood with \(\operatorname{Re}m^2>0\). These bounds give
continuity to zero and real analyticity at positive masses, also after
testing and differentiating in any masses confined to positive compact
intervals, with other masses allowed to tend to zero. No analyticity at
zero is used.

**Simpler case.** For points and product tests, collect the required
single-species connected data for all blocks of all partitions, including
the differentiated terms, into \(f(m)\). Independence makes these data
additive. If \(V=\operatorname{span}\{f'(h):h\in I\}\), any functional
annihilating \(V\) is constant on the curve after composition with \(f\),
first on \(I\), then by analyticity on \((0,\infty)\), then at zero by
continuity. Hence \(f(g)-f(0)\in V\). Choose \(r=\dim V\) heavy masses
whose derivatives form a basis. Their sum map covers a relative neighborhood
of its value in the affine translate of \(V\) by the inverse function theorem.
Shift the sum by \((f(g)-f(0))/k\) for a sufficiently large integer \(k\)
and take \(k\) copies of each tuple. Adding the zero mass to the shifted
side and \(g\) to the other gives exact equality with unit multiplicities
per field. Rank zero needs no shift.

**Objection for joint tests.** A joint integral of a product of connected
blocks need not factor into finitely many products of tested blocks.
Approximating a test by finite sums of tensors would only give approximate
matching with potentially changing theories. The following argument treats
joint tests directly.

For a Wick graph with \(k\) connected components all vertices in one
component must have the same species. Different components choose species
independently, including possible repetitions. Perform the joint test,
derivatives and tensor contractions with one mass variable per component
to obtain a kernel \(K\). For
\(\mu_{\mathbf m}=N^{-1}\sum_{a=1}^N\delta_{m_a}\), the graph contributes
\[
 N^k P_K(\mu_{\mathbf m}),\qquad
 P_K(\mu)=\int K(z_1,\dots,z_k)\,d\mu(z_1)\cdots d\mu(z_k).
\]
This also follows by expanding the moment in connected blocks. Match
separately the finite vector \(F(\mu)\) of all these real kernel integrals,
so its dimension and definition are independent of \(N\). The factors
\(N^k\) then agree automatically. In particular, no stress normalization
or continuous species weight is adjustable in the resulting theories.

## Exact matching for general kernels

Write \(F_n(\mathbf x)=F(n^{-1}\sum_i\delta_{x_i})\). Choose \(b\in I\) and
an open subinterval \(J\) compactly contained in \(I\cap(b,\infty)\).
Let \(r\) be the largest Jacobian rank of \(F_n\) for **all** \(n\ge1\)
and \(\mathbf x\in J^n\). It is attained since the possible ranks form a
nonempty bounded set of integers. For each \(n\), every minor of size
\(r+1\) vanishes identically on \((0,\infty)^n\) by real analyticity and
connectedness. Thus the same rank bound holds even after one mass leaves
\(J\). For \(r=0\), each \(F_n\) is constant at fixed \(n\), including
the endpoint by continuity, so choose any distinct heavy masses.

For \(r>0\), take a witness \(L,\mathbf h\in J^L\) and an invertible
\(r\)-minor. Perturb within \(J^L\) if needed so the \(h_i\) are distinct.
Let \(\pi\) select the minor's output rows and \(u\in\mathbb R^r\) shift
its input coordinates, leaving the others fixed. Write \(h_i(u)\) for
the shifted centers, \(G(u)=F_L(\mathbf h(u))\), \(B=D(\pi G)(0)\).
Work on a small closed ball around zero where the centers stay in disjoint
subintervals of \(J\).

For each large \(N\), split \(N-1\) slots as evenly as possible among the
\(L\) centers, with counts \(n_i\). Put their masses at
\(h_i(u)+j/N^2,\ 1\le j\le n_i\), and put the remaining mass at
\(s\in[0,b]\). Call \(F_N\) of this tuple \(G_N(u,s)\). The offsets
ensure distinctness. Uniformly on the ball and this entire \(s\)-interval,
\[
 G_N(u,s)\longrightarrow G(u),\qquad
 D_uG_N(u,s)\longrightarrow DG(u).
\]
Indeed in a degree-\(k\) kernel at most a fraction \(k/N\) of the ordered
choices include the distinguished slot. Their values and heavy derivatives
are uniformly bounded. On the rest, offsets vanish uniformly, the group
fractions tend to \(1/L\) and the kernels and their heavy derivatives are
uniformly continuous. This use of large \(N\) only finds a finite witness.

Set \(y_N=\pi G_N(0,b)\). Shrink the ball and take \(N\) large enough
that \(u\mapsto u-B^{-1}(\pi G_N(u,s)-y_N)\) has derivative norm at most
\(1/2\) throughout and moves zero by less than half the radius, uniformly
in \(s\). It is a contraction into the ball. Its fixed point \(u_N(s)\)
is continuous up to zero and smooth for positive \(s\) by the implicit
function theorem. It fixes the projected answers exactly, with \(u_N(b)=0\).

For \(s>0\), \(D_{(u,s)}G_N\) has rank at most \(r\) by composition with
\(F_N\). The \(r\) selected rows are independent because the projected
\(u\)-derivative stays invertible. They span the row space. The tangent
\((u_N'(s),1)\) kills the selected rows, hence every row. The entire vector
\(G_N(u_N(s),s)\) is therefore constant, first for \(0<s\le b\), then at
zero by continuity. Taking \(s=0,g\) proves the claim. Even \(s=b\), where
*all* masses belong to \(I\), has the same answers. Each equality is exact
at fixed \(N\).

## Checks against hidden sectors and overinterpretation

* The stress sees the light mode. On the vacuum \(T_{00}\) creates pairs
  with coefficient proportional to
  \(m^2-\omega(\mathbf p)\omega(\mathbf q)-\mathbf p\cdot\mathbf q\).
  At \(\mathbf q=\mathbf p\ne0\) it is \(-2|\mathbf p|^2\) before the
  positive normalization factors. Open sets around such pairs have positive
  measure at energies arbitrarily close to \(2m\). Contributions from
  different species are orthogonal. Thus the local energy-density threshold
  is exactly \(2s\), including zero. Spatial integration at exactly zero
  momentum would erase this signal.
* In fact the stress-only cyclic subspace also has edge \(2s\). Each stress
  word is even in every species, and the two-particle calculation attains
  the infimum. Restricting to this subspace and taking \(s=0,g/2\) gives
  an analogous pair with gaps zero and \(g\) even for the stress-generated
  theory. The original full scalar theory uses \(s=0,g\).
* An explicit late-time distinction is the massless contribution
  \(3/(2\pi^4\tau^8)\) to the connected \(T^E_{44}(\tau,\mathbf0)
  T^E_{44}(0)\) correlation. The derivative contractions from
  \(D_0=1/(4\pi^2|x|^2)\) have diagonal entries \((-6,2,2,2)/(4\pi^2\tau^4)\)
  in time-first order, and Wick pairing gives half their squared sum.
  Positive masses have exponentially decaying contributions by the pair
  spectrum. Conversely the entire leading separated ultraviolet scaling
  limit agrees at equal \(N\), since rescaling positions by \(\lambda\)
  and multiplying by \(\lambda^4\) per stress replaces \(m\) by \(\lambda m\).
* The quantifiers matter. Each fixed finite list admits ambiguous answers.
  This does not make every set of answers ambiguous, rule out sufficient
  tests on restricted classes, or give one pair agreeing on all lists.
  In particular, a finite panel of stress matrices can agree exactly
  while the unrestricted family detects different thresholds.

## Prior art and Yang–Mills relevance

The construction uses standard free Wick fields. See [Brunetti, Fredenhagen
and Köhler, Theorem 5.7 and Corollary 5.9](https://arxiv.org/pdf/gr-qc/9510056v1)
for the Wightman construction and the explicitly massive stress statement.
The massless flat-space checks above avoid extending that corollary by
assumption. For equal-weight designs of finitely many **linear** moments
see [Kane, Theorem 4](https://arxiv.org/pdf/1112.4900v3). For bounds from
Euclidean spectral data under positivity see [Lawrence](https://arxiv.org/abs/2408.11766v1).
These results give context. I did not find the joint-kernel construction
with prescribed light mass and canonical translation charges in those
references. I make no priority claim. The linked versions carry arXiv's
assumed distribution license for the 1995 paper and nonexclusive distribution
license for the latter two. No source material was imported.

This obstructs a universal determination of the gap from such a finite
list plus positivity, locality, conservation and the translation Ward
identity. It is consistent with the [stress threshold implication](../proofs/stress.md)
and the [unbounded family of window tests](../proofs/window.md). It supplies
neither a counterexample nor a gap estimate for pure Yang–Mills. The scalars
lack the gauge-invariant field identification and asymptotically free
short-distance behavior specified in the
[Jaffe–Witten problem, §4](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf).
They also have no connection to the particular Wilson trajectory under study.
A Yang–Mills-specific dynamical inequality, or a uniform estimate reaching
arbitrarily low energies, remains a viable source of the missing input.

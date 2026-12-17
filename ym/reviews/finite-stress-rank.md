# Joint stress data and the limits of bounded matrix size

**Adversarial review, 16 December 2026, GPT-6.3 Astra.** I reviewed the
[finite-data argument](finite-stress-data.md), especially lines 111–182,
on `research/yang-mills` at `c3a4ebedc3ff5d6259bd3c7b6b75ddbb35685de8`.
The draft was untracked, SHA-256
`8f76fde6f41add88fd5d40ace77a8724f28945ddae473e9d87f165718640e54b`.
I read the argument before checking it. The charge calculation and the
uniform matrix estimate below give separate derivations. No Lean or numerical
certification is claimed.

**Verdict.** The assertion survives. Fix \(g>0\), a nonempty open mass
interval \(I\subset(g,\infty)\), and any finite list of the stated
separated total-stress probes. Pick \(b\in I\) and an open interval
\(J\) with compact closure in \(I\cap(b,\infty)\). For every sufficiently
large integer \(N\), one vector of answers is attained for every
\(s\in[0,b]\) with masses \(s,m_2(s),\ldots,m_N(s)\) distinct within each
theory, the last \(N-1\) in \(J\) and continuous in \(s\). Thus \(s=b\)
is an all-heavy reference. The physical gap is \(s\) and the local
energy-density edge is \(2s\).

For any fixed row cap \(M\ge1\), compact shift interval, positive initial
height and positive step, the **same family** passes every admissible
[window score (1)](../proofs/window.md) for the single energy-density point
at a common proposed stress threshold \(\Delta\in(0,2b)\), after increasing
the lower bound on \(N\). One can even take \(2g<\Delta<2b\), so the proposed
threshold is too high for **every** \(s\in[0,g]\). The prescribed probes
have equal values. The continuum of additional matrices shares a sign
condition only.

## Can a coupled test or a rank jump distinguish the light slot?

**A joint test need not factor.** Take its compact support inside the
configuration space of distinct points, thicken it slightly there, and
insert a smooth cutoff identically one near the support. An order-\(d\)
distribution then costs at most a fixed \(C^d\) seminorm on this compact
set. Point derivatives are included. In the heat integral for \(D_m\),
the small heat times \(v\) cost powers of \(1/v\) times
\(\exp[-c/v]\) for some \(c>0\) from separation. At \(v\ge1\) the bound
is \(C v^{-2}\) through any fixed number of position derivatives, uniformly
for bounded nonnegative masses. Derivatives in an argument bounded away
from zero only add powers of \(v\) against an exponential with
\(\operatorname{Re}m^2>c'>0\) in a complex neighborhood. These estimates
survive products and the stress mass factors. Consequently each tested
kernel is real analytic jointly on the positive orthant, including
coincident *masses*, and continuous to the closed orthant. Its first and
second heavy derivatives are uniformly bounded on the relevant compact
sets even when several other arguments vanish. No derivative at zero in a
light argument is required.

In a Wick pairing of the canonical normal-ordered tensors each vertex has
one species and each edge forces equality. Two disconnected components
can use the **same** species. Thus with \(k\) components and the empirical
probability \(\mu\), the tested contribution is exactly
\(N^k\int K\,d\mu^{\otimes k}\). Omitting repeated choices would give the
wrong formula. Connected functions retain connected graphs by the
moment-cumulant identity. Keep all the kernel integrals separately, split
into real and imaginary parts, in a finite real vector \(F\). This does
not require finite tensor rank of \(K\). Matching this stronger list at
fixed \(N\) fixes every requested answer with unit weight per field.

**Why the rank bound transfers.** Write \(F_n(x)=F(n^{-1}\sum_i\delta_{x_i})\).
The ranks on all \(J^n\) have an attained maximum \(r\) because they are
integers bounded by the output dimension. For each \(n\) separately the
\((r+1)\)-minors, when present, vanish on the open box \(J^n\). Analytic
continuation on \((0,\infty)^n\) gives the bound everywhere there. A
single witness at one value of \(n\) without this maximum over all \(n\)
would not justify that step. For \(r=0\) connectedness gives constancy for
each \(n\), extending by continuity, and arbitrary distinct masses in \(J\)
suffice. Otherwise perturb a witnessing \(L\)-tuple slightly to distinct
centers while retaining a nonzero minor. Move the selected \(r\) centers
by \(u\) in a small closed ball, call the resulting map \(G(u)\), and
write \(B=\pi DG(0)\) for the invertible projected derivative. Keep the
centers in disjoint compact subintervals of \(J\) with room for offsets.

**Why every large integer works.** Allocate \(N-1\) slots with counts
\(n_i\) differing by at most one. Translate each group with its center
and add distinct offsets \(j/N^2\), \(1\le j\le n_i\). The last slot is
\(s\in[0,b]\). For this map \(G_N(u,s)\), uniformly on the whole ball,
\[
 \sup_s\|G_N(\cdot,s)-G\|_{C^1_u}=O(N^{-1}).
\]
Indeed at most \(k/N\) of ordered choices use the last slot, with bounded
values and heavy derivatives. On all remaining choices the displacement
is at most \(1/N\), each weight \(n_i/N=1/L+O(1/N)\), and first and
second heavy derivatives bound the changes. Differentiating moves an
entire group, costing at most \(k\) terms per choice. These bounds apply
to normalized graph integrals before restoring the \(N^k\) factors.

First shrink the ball of radius \(R\) to make
\(\|1-B^{-1}\pi DG(u)\|\le1/4\). Then for all large \(N\) the map
\[
 \Phi_s(u)=u-B^{-1}\pi\big(G_N(u,s)-G_N(0,b)\big)
\]
has derivative norm at most \(1/2\) and \(\|\Phi_s(0)\|=O(N^{-1})<R/2\).
Its unique fixed point satisfies \(\|u_N(s)\|\le2\|\Phi_s(0)\|\).
Comparison of the two fixed point equations bounds the displacement
between parameters \(s,t\) by \(2\sup_u\|\Phi_s(u)-\Phi_t(u)\|\).
This proves continuity through zero and keeps all offsets in their
disjoint intervals. Invertibility gives smooth dependence for \(s>0\).

**Could the omitted outputs drift?** For positive \(s\), the derivative
of \(G_N\) in **all** \((u,s)\) factors through \(DF_N\), of rank at most
\(r\). The selected rows are independent already in the \(u\) columns.
Thus the tangent \((u_N'(s),1)\) to the projected level set annihilates
every row. The full vector is constant on \(0<s<b\) and at both endpoints
by continuity. This uses one continuous path and avoids any global
injectivity assumption about a projection. The common values can depend
on \(N\). The proof chooses them and cannot fit arbitrary supplied values.

## Physical charge check without a sharp-time operator

Take independent real scalar fields on infinite Minkowski four-space,
metric \(+---\), \(\hbar=c=1\), \(U(a)=e^{iP_\nu a^\nu}\), and the product
Fock vacuum. Use the canonical tensor in the reviewed note and shell
measure \(d\Pi_m(p)=d^3\mathbf p/((2\pi)^3 2\omega_p)\) with
\(\omega_p=\sqrt{|\mathbf p|^2+m^2}\). The annihilation wave is \(e^{-ipx}\).
The equation of motion gives conservation. With \(t=-i\tau\) the
Euclidean \(44\) insertion is the negative of the continued \(00\)
insertion, is even under time reflection, and gives the same positive
reflected two-point weight. Vacuum means vanish.

**Potential domain objection.** A spatially cut off sharp-time quadratic
field need not take the vacuum to a Hilbert vector. Instead use
\(Q_{\nu,R}=T_{0\nu}(f\otimes c(\cdot/R))\) with real compact smooth
tests, \(\int f=1\) and \(c=1\) near zero. Work on finite particle
vectors with continuous rapidly decreasing momentum wave functions in
shell normalization. This dense domain is invariant under translations,
\(P_\nu\), and spacetime-smeared scalars and Wick quadratics. Indeed
creation of a pair has rapid decay from the sum of the two positive
energies, a mixed kernel has rapid decay in the momentum difference
times a polynomial and acts on a rapidly decreasing input, and
annihilation integrates against that input. The massless shell measure
is locally finite. These bounds also give continuity by dominated
convergence and apply to the adjoints.

Between two such vectors the spatial transform tends to
\((2\pi)^3\delta^3(\mathbf k)\) in the sum or difference of the paired
momenta. To check this at \(m=0\), after integrating the spectators the
remaining integrand in \(\mathbf k\) is a bounded continuous function
near zero. Indeed the two shell densities are bounded by multiples of
\(1/|\mathbf p|\) and \(1/|\mathbf k\pm\mathbf p|\). Each is locally
\(L^2\), so cutting out a ball of radius \(\epsilon\) around either pole
costs \(O(\sqrt{\epsilon})\) uniformly for bounded \(\mathbf k\) by
Cauchy–Schwarz. Away from the poles use continuity and rapid packet
decay. The same estimates with polynomial weights give at most
polynomial growth in \(\mathbf k\), enough for the scaled Schwartz
approximate identity.

The symmetrized pair coefficient
\[
 \tfrac12\big[-p_0q_\nu-q_0p_\nu+\eta_{0\nu}(p\cdot q+m^2)\big]
\]
vanishes at \(\mathbf q=-\mathbf p\). The mixed coefficient
\(p_0q_\nu+q_0p_\nu-\eta_{0\nu}(p\cdot q-m^2)\) at \(\mathbf q=\mathbf p\)
is \(2\omega_p p_\nu\), canceling the extra shell denominator, with
\(\widehat f(0)=1\). Hence \(Q_{\nu,R}\to P_\nu=\sum_a d\Gamma_a(p_\nu)\)
as forms on this domain.

For a compactly smeared word \(A\) locality makes the commutator constant
for all large \(R\), including any other cutoff equal to one near the
causal footprint of the word on \(\operatorname{supp} f\). Take the form
limit against domain vectors, moving \(A\) to the bra in the second term.
Density now gives \([Q_{\nu,R},A]=[P_\nu,A]\) on the domain for those
cutoffs. Thus \(i[Q_{\nu,R},A]\) differentiates the translated word and
\([Q_{0,R},A]\Omega=HA\Omega\), exactly [the required identity (8)](../proofs/stress.md).
No strong charge limit or coincident-time multiplication is involved.
Scalar vacuum words are total by density of on-shell test restrictions
and their symmetric products. Only the vacuum has zero energy since the
shell has no zero atom. One-particle packets near zero momentum show
that the lower edge off the vacuum is the minimum mass.

## A uniform bound for every matrix of at most \(M\) rows

For one species write the separated energy-density covariance at the
spatial origin as \(C_m(t)=\int_0^\infty e^{-tE}w_m(E)\,dE\), \(t>0\).
The pair amplitude above and the two Bose contractions give the pushforward
of
\[
 \tfrac12(m^2-\omega_p\omega_q-\mathbf p\cdot\mathbf q)^2
 d\Pi_m(p)d\Pi_m(q)
\]
under \(E=\omega_p+\omega_q\). For \(E>2m\), put \(v=E-u\),
\(P=\sqrt{u^2-m^2}\), \(Q=\sqrt{v^2-m^2}\). Angular averaging gives
\[
 w_m(E)=\frac1{32\pi^4}\int_m^{E-m}
 PQ\left((uv-m^2)^2+\frac{P^2Q^2}{3}\right)\,du .
\]
It vanishes below and at threshold, is jointly continuous for \(m,E\ge0\),
and is strictly positive above threshold. Each factor is bounded by its
massless counterpart, so \(w_m(E)\le w_0(E)=E^7/(3360\pi^4)\).
This also recovers \(C_0(t)=3/(2\pi^4t^8)\). Different species contribute
orthogonally. The threshold is \(2s\) even when \(s=0\). The cyclic
stress sector has this same edge by even parity in every species and
the nonzero pair weight. None of these arguments fixes total spatial
momentum to zero.

Fix \(t_0,\tau>0\), \(q=e^{-\tau\Delta}\), and compact real shift interval
\(K\). Use \(h_j\in K\) with \(t_0+h_j>0\) so the point tests are defined.
Let \(C=\sum_a C_{m_a}\). The matrix entry at \(t=2t_0+h_i+h_j\) is
\(qC(t)-(1+q)C(t+\tau)+C(t+2\tau)\). Its quadratic form is
\[
 \mathcal A=\int_0^\infty D(E)|p(E)|^2\sum_a w_{m_a}(E)\,dE,\qquad
 D(E)=e^{-2t_0E}(1-e^{-\tau E})(q-e^{-\tau E}),\qquad
 p(E)=\sum_{j=1}^n c_j e^{-h_jE},\quad n\le M .
\]
The weight is negative only on \(0<E<\Delta\), where only the distinguished
species can contribute. Choose a finite interval \([A,B]\) of positive length
with \(A>2\sup J\). Compactness gives constants
\[
 a=\min_{\overline J\times[A,B]}D(E)w_m(E)>0,\qquad
 d=\int_0^\Delta |D(E)|w_0(E)\,dE<\infty .
\]
Consequently
\[
 \mathcal A\ \ge\ (N-1)a\int_A^B|p(E)|^2dE
                  -d\sup_{[0,\Delta]}|p|^2 .
\]

**Coalescence objection.** A lower bound in terms of \(\sum|c_j|^2\)
fails for approaching nodes. Instead pad the list to \(M\) with zero
coefficients and use the differential equation
\(\prod_{j=1}^M(\partial_E+h_j)p=0\). Normalize the initial derivative
vector \((p(0),\ldots,p^{(M-1)}(0))\) to unit norm in fixed energy units.
A zero vector gives the identically zero solution. The companion matrix
has entries polynomial in the nodes. Its matrix exponential depends
continuously on \(K^M\), the complex unit sphere of initial vectors and
\(0\le E\le B\), including repeated roots. Over this compact family the
low supremum is bounded and the high integral has **positive minimum**.
A zero integral would force a solution to vanish on an interval and hence
have zero initial vector. Rescaling gives a finite constant \(L\) with
\[
 \sup_{[0,\Delta]}|p|^2\le L\int_A^B|p(E)|^2\,dE.
\]
This also covers the polynomial times exponential solutions arising in
confluent limits. Taking \((N-1)a>dL\) gives strict positivity unless
\(p\equiv0\), including semidefiniteness for duplicated rows. The bound
is simultaneous in \(s\), coefficients and nodes, and requires no changes
to the matching construction. In fact one can run the estimate at
\(\Delta=2b<2\inf J\) and cover every smaller positive threshold at once,
since decreasing \(\Delta\) increases \(q\) and hence the score. There is
no uniformity claim as \(M\) or the shift range grows without bound.

**Further consequence.** Even a small fixed *fraction* of light slots
works. Prescribe \(k_N=\lfloor\epsilon N\rfloor\) distinct masses anywhere
in \([0,b]\) and distribute the remaining slots as before. The matching
error in \(C^1_u\) is \(O(\epsilon+1/N)\) since a degree-\(k\) term hits a
prescribed slot with probability at most \(k\epsilon\). Fix one reference
tuple of distinct masses in \(I\cap(\Delta/2,b)\) for \(\Delta<2b\).
For sufficiently small fixed
\(\epsilon>0\) the same contraction works on the whole parameter cube
with this reference, allowing repetitions during the argument. Every
partial tangent annihilates all outputs on the connected positive interior,
then continuity includes its boundary. Pairwise distinct entries of the
prescribed tuple ensure distinct masses within each theory. The score
lower bound now uses
\((N-k_N)a-k_N dL>0\), obtained by further decreasing \(\epsilon\).
Thus the obstruction need not rely on a vanishing fraction of species.

## Prior art and scope

* [Kane, v3, Theorem 4](https://arxiv.org/pdf/1112.4900v3#page=5)
  treats equal-weight designs for a finite space of linear moments under
  its path-connectedness and size hypotheses. A joint kernel integral is
  polynomial in the empirical measure. The rank and path argument above
  handles that distinction directly.
* [Brunetti, Fredenhagen and Köhler, v1, §5](https://arxiv.org/pdf/gr-qc/9510056v1#page=18)
  construct Wick fields and state the stress corollary for positive mass.
  Compare [Much, Passegger and Verch, v1, Appendix A, (A.70)–(A.71)](https://arxiv.org/pdf/2210.01145v1#page=30)
  for localized energy identities for Weyl observables. The form argument
  above checks the massless case and the polynomial domain directly.
* The exponential-sum estimate is related to [Nazarov's local estimates](https://www.mathnet.ru/eng/aa397),
  stated in [Friedland and Yomdin, v1, Theorem 1.1](https://arxiv.org/pdf/1107.0039v1#page=1).
  Applying that inequality on \([0,B]\) to the half or more of \([A,B]\)
  where \(|p|^2\) is at most twice its interval average gives another proof.
  The [earlier scalar control](bounded-window.md#adversarial-controls-and-limitations)
  used discrete high atoms. Here the continuous high weight and low tail
  are both fixed by the canonical tensor.

The arXiv versions use the assumed distribution license for the 1995
preprint and the nonexclusive distribution license for the others. The
journal record is cited only. No source material was imported and no
priority claim is made.

These free fields have neither a gauge group nor a Wilson tuning. The
example rules out a universal inference from these data and capped scores.
Equality of the whole time curve on an open interval would instead fix
the Laplace transform by analyticity and hence the spectral measure.
This leaves the unrestricted window criterion intact. A dynamical
Yang–Mills bound remains to be proved.

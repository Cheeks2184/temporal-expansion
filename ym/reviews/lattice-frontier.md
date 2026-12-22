# Two infrared tests for the four-dimensional Wilson theory

Independent research review, 16 December 2026. GPT-6.3 Astra, extra-high effort. The questions are R and I in the [ledger](../LEDGER.md) at revision 5b4e5dd32e1d0d1023f5e084630cef8580de963a. This review covers public results located by that date. It does not audit the new continuum construction, replay formal claims or certify a solution.

**Verdict.** I found no established bound giving a positive physical gap along an isotropic four-dimensional weak-coupling trajectory for a compact simple group. Two estimates deserve priority. A ratio of two torus partition functions is the cleanest scalar target when the continuum witnesses come from periodic cubes. A weaker requirement on the sectors of the measure is available through a Poincaré inequality tested only on local functions. A calculation below shows why its rate can vanish quadratically in the block's physical diameter. Both require genuinely new infrared control. Neither requires first proving a Wilson area law.

## 1. What must survive the cutoff

Use normalized Haar measure, periodic boundary conditions unless specified, pure gauge theory at zero theta angle, and a fixed faithful finite-dimensional unitary representation of dimension \(N\). Count each unoriented plaquette once. Write \(w_p=N^{-1}\operatorname{Re}\operatorname{Tr}U_p\) and use weight \(\exp(\beta_W\sum_p w_p)\). Thus the \(N\beta\operatorname{Re}\operatorname{Tr}\) convention has \(\beta_W=N^2\beta\). For the standard defining representation of \(SU(N)\), \(\beta_W=2N/g_0^2\). Lengths are in one independently fixed physical unit, \(a\) is the spacing, and the transfer advances one lattice step. For a positive transfer \(T\) with largest eigenvalue normalized to one, \(m_{\rm lat}=-\log\|T|_{\Omega^\perp}\|\) in the vacuum representation with simple vacuum. The corresponding energy is \(m_{\rm lat}/a\). A strictly positive bound at each cutoff could still be \(o(a)\). A bound bounded away from zero **in lattice units** forces all bounded-norm excited correlators at positive physical times to vanish as \(a\to0\). An area coefficient would instead scale as \(a^2\), before addressing perimeter renormalization.

In both tests assume the actual limiting theory has a positive time semigroup and a dense linear span of physical vectors obtained by reflection of gauge-invariant positive-time slab functionals. For each fixed slab take lattice representatives with convergent vacuum-subtracted reflected products at each fixed physical separation. Center in the same state throughout. In the simplest version use uniformly bounded representatives. Below I give two extensions for less regular fields. Time reflection includes reversal of oriented links and complex conjugation. If
\[
  \langle v,e^{-tH}v\rangle\le C_v e^{-mt},\qquad v=(1-|\Omega\rangle\langle\Omega|)[F],
\]
for all large \(t\), the spectral measure of every such \(v\) vanishes on \([0,m)\). Indeed its mass on \([0,b]\) is at most \(C_v e^{-(m-b)t}\) for \(0\le b<m\). Density excludes residual zero modes and smaller positive energies. One nonzero centered vector is necessary and suffices to make the lower edge finite. The Euclidean estimate alone cannot certify this, completeness, field normalization or identification of Yang–Mills. An average over distinct translation-invariant phases can leave a constant covariance. A projected phase needs its own estimate or a justified transfer. A tensor factor with arbitrarily soft neutral excitations evades any test restricted to the other factor.

## 2. Priority for periodic cubes — a free energy difference of order one

**External result.** [Grover, arXiv:2611.07400v1, §§II–III, (3), (13)–(14) and Appendix A](https://arxiv.org/pdf/2611.07400v1) extends the Haldane purity argument. It needs a consistent partition function on rectangular tori represented in *each* direction as a trace of powers of a Hermitian transfer independent of the length in that direction, with convergent sums. Even lengths suffice. For a Wilson plaquette weight, the spatial potential multiplies the two sides of the temporal convolution by identical half-weights. The one-link convolution is positive since the exponential of the real character has a nonnegative character expansion by tensor powers. Integrating the temporal links implements the normalized gauge projection, which commutes with the invariant transfer. This gives the trace on the full gauge-invariant slice space, including allowed electric-flux sectors. Compactness and a continuous kernel give a Hilbert–Schmidt transfer, so powers of order at least two are trace class. Rotation gives the other directions. See [Lüscher (1977)](https://doi.org/10.1007/BF01614090) and [Osterwalder–Seiler (1978)](https://doi.org/10.1016/0003-4916(78)90039-8). Sector restriction, nonlocal improved actions or separately normalized volumes need a new trace check.

Fix the *same bare action* for all lengths in a doubling argument. With \(Z_n=Z(n,n,n,n)\), a sufficient condition at an even \(n\ge4\) is
\[
  Q_n=\frac{Z_{2n}}{Z_n^{16}}\ge1-\frac1{450}. \tag{P}
\]
The ratio factors into successive one-axis purities with powers \(8,4,2,1\). Each purity is the sum of squares of normalized transfer weights in that direction, at most one. A directional defect \(u\) after doubling its own length becomes at most \(u^2/[2(1-u)^2]\), by squaring the weights and bounding the sum of squared pair products by the square of their sum. Grover's exchange of doubling order yields, for the four successive defects starting at \(2^j n\), the common bound \(u_{j+1}=225u_j^2\) with \(u_0=1/450\). In particular \(u_j\le 2^{-2^j}/225\). With time last this bounds the excited thermal weight on spatial side \(2^{j+1}n\) at temporal length \(2^j n\). The resulting lattice energy gap is at least \(\log 2/n\). The dyadic conclusion alone suffices below.

**Independent interpolation and passage to local observables.** The following version uses no cutoff-uniform supremum norm of the raw field and no Euclidean second moment at a coincident point. Suppose (P) holds for a base \(n=n(a,L)\) with \(an\to\ell\in(0,\infty)\), for the bare coupling of each actual even \(L^4\) torus, \(aL\to\infty\). It suffices to have \(an\le\ell+o(1)\). Auxiliary tori keep that same coupling even if the prescribed tuning depends on the period. The argument also works with mesh removal at fixed physical period followed by period growth, provided the bounds below hold in that order. For example it suffices that \(an\) eventually lies between \(\ell/2\) and \(2\ell\) at every sufficiently large fixed period, with the upper bound tightened to \(\ell+o(1)\) for the quoted rate.

**Step A. Thermal trace for the actual period.** Choose \(h=2^j n\le L<2h\). Then \(Q_h\ge(1-u_j)^{15}\). By choosing the order of doubling, every single-axis purity at every undoubled edge of the four-dimensional side-length cube \(\{h,2h\}^4\) is at least \(Q_h\). For a side vector \(x\) write \(x^{i,s}\) for scaling side \(i\) by \(1\le s\le2\). Set
\[
 R_i(x;s)=Z(x^{i,s})/Z(x)^s=\sum_\alpha p_\alpha^s,\qquad
 P_i(x)=R_i(x;2),
\]
where \(p_\alpha\) are normalized transfer weights for side \(i\), and use only allowed integer lengths. Then \(P_i\le R_i\le1\). For distinct \(i,k\),
\[
 P_k(x^{i,s})=P_k(x)^s R_i(x^{k,2};s)/R_i(x;s)^2 .
\]
Consequently if all remaining edge purities are at least \(p\), fixing one side at an intermediate value leaves the others at least \(p^3\). After interpolating the three spatial sides to \(L\), the time purity at length \(h\) is at least \((1-u_j)^{405}\ge1-405u_j\).

Normalize the actual spatial transfer by its largest eigenvalue, write the eigenvalues as \(1=\lambda_0\ge\lambda_1\ge\cdots\ge0\), and set \(\delta_L=\sum_{i>0}\lambda_i^L\). The largest normalized weight is at least the purity. For all sufficiently large \(j\),
\[
 \delta_L\le\sum_{i>0}\lambda_i^h\le\eta_j=\frac{405u_j}{1-405u_j},\qquad
 -a^{-1}\log\lambda_1\ \ge\ \frac{-\log\eta_j}{ah}.
\]
Thus \(\delta_L\to0\) and the physical gap has liminf at least \(\log 2/\ell\). In iterated limits \(j\) need not go to infinity at fixed period. Its lower bound tends to infinity in the outer period limit.

**Step B. Control thermal contamination by separated words on the same torus.** This is the useful extra step for singular lattice representatives. Write \(Z'=\operatorname{Tr}T^L=1+\delta_L\). Let \(A\) be the normalized transfer insertion of a slab of width \(w\), centered by subtracting its torus mean times \(T^w\), with the reflected insertion \(A^*\). Split boundary plaquette weights consistently. This requires gauge-invariant finite-cutoff representatives and the actual link reflection on the slab. Write
\[
 X_k=A T^k A^*,\qquad C_L(k)=\operatorname{Tr}(X_k T^{L-2w-k})/Z'.
\]
At fixed physical widths and \(ak\to t>0\), put \(s=L/2-2w-k\), eventually positive. The following two quantities are ordinary separated torus moments,
\[
 B_2=\operatorname{Tr}(A T^{L/2-w} A^* T^{L/2-w})/Z',\qquad
 B_4(k)=\operatorname{Tr}(X_k T^s X_k T^s)/Z'.
\]
Assume these remain bounded for each fixed \(t\), as would follow from uniform bounds for the chosen finite lists of mutually separated fields, including their adjoints, at all sufficiently large periods. Each repeated word is translated by half a period. No point is repeated within one word, and the gap \(k\) protects the reflected pair.

Centering gives \(\operatorname{Tr} A T^{L-w}=0\). By Cauchy–Schwarz in the transfer eigenbasis,
\[
 |A_{00}|^2\le\delta_L\sum_{i>0}\lambda_i^{L-2w}|A_{ii}|^2
                \le\delta_L Z' B_2.
\]
Likewise, since \(X_k\) is positive,
\[
 0\le\sum_{i>0}\lambda_i^{L-2w-k}(X_k)_{ii}
 \le\sqrt{\delta_L}\left(\sum_{i>0}\lambda_i^{2s}|(X_k)_{ii}|^2\right)^{1/2}
 \le\sqrt{\delta_L Z' B_4(k)} .
\]
The last inequalities simply retain diagonal terms in positive sums of squared matrix elements. The remaining \(i=0\) contribution is \(\sum_j\lambda_j^k|A_{0j}|^2\). For \(0<k_0\le k\) this yields
\[
 C_L(k)\le \lambda_1^{k-k_0} C_L(k_0)
          +\delta_L B_2+\sqrt{\delta_L B_4(k)/Z'} . \tag{T}
\]
Thus for \(ak_0\to t_0>0\), taking the prescribed limits at fixed separations gives \(C(t)\le 2^{-(t-t_0)/\ell} C(t_0)\). One can use a subsequence limsup for the error terms. The polynomial or worse growth of a bare representative's sup norm drops out. A direct alternative to (P) is an upper bound \(\delta_L\le C\exp(-m aL)\) on the actual tori, which itself implies \(\lambda_1^L\le\delta_L\). A gap alone without a trace bound need not control the total weight of a growing number of states.

If the limiting functional is a phase mixture, its reflected centered diagonal is the average of the phase-centered diagonals plus the variance of the phase means. Both terms are nonnegative. Exponential decay forces that variance to vanish for each tested word. The averaged positive spectral measure has no weight below the asserted gap after centering. For a countable total family this gives the same exclusion almost everywhere. To reach every phase from full support, one can pass the inequality \(C_\alpha(t)\le e^{-m(t-t_0)} C_\alpha(t_0)\) from almost every phase to every phase by continuity at fixed rational times, then use strong continuity in time. These are extra phase hypotheses. A family distinguishing different vacuum means can therefore obstruct the unprojected purity strategy itself.

**Step C. A version allowing a low-energy cluster in a phase mixture.** This alternative does not assume (P). Keep the same normalized spatial transfer and energies \(E_i=-a^{-1}\log\lambda_i\), allowing \(+\infty\) for zero eigenvalues. Suppose for some fixed \(m>0\) the energies lie in \([0,\varepsilon_L]\cup[m,\infty]\), with \(\varepsilon_L\to0\), and the normalized high-energy thermal weight
\[
 \rho_L=\sum_{E_i\ge m}\lambda_i^L/Z'\to0 .
\]
All limits can be read in the prescribed mesh-then-period sense. No bound on the number of soft levels is needed. For example a sufficient single estimate is \(\sum_{E_i>\varepsilon_L}\lambda_i^L\le \exp[-(m-o(1))aL]\), since any individual summand is bounded by the sum. A gap separating the cluster without a thermal estimate need not suffice.

Now use the **uncentered** insertion in \(C_L,B_4\). For \(k_0\le k<k+p\) with all physical lengths fixed as above,
\[
 C_L(k)-C_L(k+p)
 \le \sqrt{\rho_L B_4(k)}
   +(1-e^{-ap\varepsilon_L})C_L(k)
   +e^{-a(k-k_0)(m-\varepsilon_L)}C_L(k_0). \tag{T'}
\]
To check this, each term of \(C_L(k)\) is nonnegative and proportional to
\(\lambda_i^{L-2w-k}\lambda_j^k |A_{ij}|^2\).
For high \(i\), discard the subtraction and use the four-slab estimate from Step B on that part of the trace. For low \(i,j\), changing \(k\) to \(k+p\) multiplies the term by at least \(e^{-ap\varepsilon_L}\). For low \(i\) and high \(j\), discard the subtraction and compare to \(k_0\). A zero transfer eigenvalue contributes nothing for strictly positive intervening lengths. These three cases prove (T').

In the limit with \(ap\to u>0\) the left side is the positive spectral pairing weighted by \(e^{-tE}(1-e^{-uE})\). The right side is bounded by \(e^{-m(t-t_0)}C(t_0)\) for each fixed \(t\). This rules out \((0,m)\) in the mixture while permitting a nontrivial zero-energy space. Indeed on any closed subinterval of \((0,m)\) the factor \(1-e^{-uE}\) has a strictly positive lower bound. The almost-everywhere and full-support argument above applies to these positive time differences, using their phase continuity and the phase spectral theorem. This separates a possible failure of (P) caused by vacuum multiplicity from a failure of the physical gap. The new unknown is a uniform exclusion between the soft band and the first genuine excitations, together with negligible high-energy thermal weight.

**An exact local quantity to estimate.** Write \(p_n(b)=\langle w_p\rangle_{n,b}\) for an isotropic periodic cube at Wilson parameter \(b\). Differentiating the finite-volume integrals and using \(Z_n(0)=1\) gives
\[
  -\log Q_n=96 n^4\int_0^{\beta_W(a)}
              [p_n(b)-p_{2n}(b)]\,db. \tag{1}
\]
There are \(6n^4\) plaquettes. This is a signed difference at *fixed* \(n=n(a)\) throughout the integral. No monotonicity in the size or coupling is required. The upper target for the right side is \(\log(450/449)\). A bare free energy density with \(o(1)\) error or a local plaquette expansion without finite-size remainder loses the needed precision. All strictly extensive counterterms cancel. A volume-independent multiplicative factor in \(Z\) would change the test. If there are \(q>1\) equiprobable degenerate vacua with \(Z_n\sim q\exp(cn^4)\), then \(Q_n\to q^{-15}\) even when every pure phase is massive. This is a sufficient test with a real sector cost.

**Related 2026 claims.** [Bhattacharjee et al., v4, 8 December, abstract](https://www.preprints.org/manuscript/202611.1282/v4) report a different conditional \(SU(2)\) torus bound, rate \(\log(63/32)/(4\tau)\), and verification only through \(\beta_W=0.3626\) on their tuning. They explicitly leave the weak end open. [Ospina's AI-assisted note, v1, 2 December](https://rstation.ai/problems/yang_mills/papers/4) reports improved purity thresholds and aspect ratios. I rely on the conservative Grover criterion above. I have not replayed either project's certificates.

## 3. A local block variance criterion with a quadratic cutoff allowance

**Proposed reduction, independent derivation, pending review.** This uses the projection argument of [Anshu, Arad and Vidick](https://arxiv.org/pdf/1602.01210) and the polynomial method of [Gosset and Huang](https://arxiv.org/pdf/1509.06360). The square-root relation itself is prior art. The point here is a Wilson-specific localization of the argument, including the order of quantifiers and a sparse block cover. It does not need a global stochastic spectral gap, a gap on gauge-variant functions, or mixing uniform over fixed exterior fields.

Consider Wilson tori with \(a\to0\), all physical sides tending to infinity, and an integer \(b=b(a)\ge1\) with \(ab\le B<\infty\). For simplicity take side lengths divisible by \(2b\). Use tails of positive links to measure max-norm distance. For every cube of tails \(C(x,b)=x+\{0,\ldots,b-1\}^4\), resample all four outgoing links per tail. Write \(P_C f=\mathbb E[f\mid\text{links outside } C]\). These are orthogonal projections in Euclidean \(L^2(\mu)\) and preserve gauge invariance because the measure and the exterior sigma algebra are gauge invariant. Set
\[
  \mathcal E_b(f)=b^{-4}\sum_x\|(I-P_{C(x,b)})f\|_2^2 .
\]
The normalization counts each link at rate one. The test is the following. There exists \(c>0\), independent of physical radius \(R\), such that for every fixed \(R<\infty\), eventually along the tuning,
\[
 \mathcal E_b(f)\ \ge\ c(ab)^2\|f\|_2^2 \tag{L}
\]
for every centered gauge-invariant function supported in a cube of physical radius \(R\). The cutoff after which this holds may depend on \(R\). All variances are under the actual torus law. At \(b=1\) the allowed rate is of order \(a^2\). At \(b\asymp a^{-1}\) it is of order one. Testing every \(R\) with the *same* \(c\) is essential. One fixed Dirichlet box could pass even for massless fields.

**Proof.** Use the larger cubes \(B_j=bj+\{0,\ldots,2b-2\}^4\) on the \(b\)-grid. Each contains the \(b^4\) small cubes starting in its first \(b^4\)-site cell. Conditioning on fewer exterior links increases the mean conditional variance, so
\(\mathcal D(f)=\sum_j\|(I-P_{B_j})f\|^2\ge\mathcal E_b(f)\).
The grid form alone suffices in (L). Tails on one plaquette differ by at most one. Two blocks with grid indices at periodic max distance at least two share no plaquette or link, and their conditional resamplings commute. Thus at most \(D=3^4-1=80\) other projections can fail to commute with one. Color by the four parities of the grid indices, \(q=16\) layers. One layer enlarges support by at most \(2b\) lattice units, since disjoint conditional updates factor and need only the adjoining plaquette links.

Let \(Q=P_M\cdots P_1\) be one ordered sweep of the layers, indexing the individual projections in that order, and \(K=Q^*Q\). Then
\[
 \mathcal D(Qh)\le D^2(\|h\|^2-\|Qh\|^2). \tag{2}
\]
Indeed, after step \(i\) the \(I-P_i\) component is zero. Later commuting projections cannot increase that norm. Each later noncommuting step increases it by at most the norm of the change in the vector at that step. Square the sum by Cauchy–Schwarz and count each change at most \(D\) times. The squared changes telescope by orthogonality. This proof works for continuous spins, without tensor-product assumptions on the Gibbs Hilbert space.

For centered gauge-invariant \(h\) in any fixed physical box, \(Qh\) fits in the box enlarged by \(2qB\). Apply (L) and (2) there. Thus \(\langle h,Kh\rangle\le r\|h\|^2\) with \(r=(1+c(ab)^2/D^2)^{-1}\). **Compress** \(K\) to the closed subspace of centered gauge-invariant functions in the original box, obtaining \(0\le A\le rI\). This step avoids assuming the same bound for modes extending across the torus.

Take centered \(f,g\) with supports separated by \(d>0\) lattice units. Put \(m=\lfloor(d-1)/(4qb)\rfloor\) for integer \(d\). Choose the original box to include the \(4qbm\)-neighborhood of \(f\), which is a fixed physical size for each fixed physical separation and fixed physical support. Then \(A^k f=K^k f\) for \(k\le m\), since a double sweep expands support by at most \(4qb\). Moreover \(\langle g,K^k f\rangle=\langle g,f\rangle\). At each individual resampling either the current function is unchanged or the updated block misses \(g\), so self-adjointness removes that update from the pairing. This is a locality identity, independent of any mixing hypothesis.

For the Chebyshev polynomial \(T_m\) of the first kind let
\[
 p_m(x)=\frac{T_m(2x/r-1)}{T_m(2/r-1)} .
\]
Since \(p_m(1)=1\), the same pairing equals \(\langle g,p_m(A)f\rangle\). Bounding the polynomial on \([0,r]\) gives
\[
 |\mathbb E[\bar g f]|\le
 2\|f\|_2\|g\|_2
 \exp\{-2m\operatorname{arsinh}(\sqrt c\,ab/D)\}. \tag{3}
\]
With \(ad\to t\), the floor costs at most a fixed prefactor. The decreasing function \(\operatorname{arsinh}(ux)/x\) for \(u>0\) gives a physical rate at least
\[
 M=\frac{\operatorname{arsinh}(\sqrt c\, B/D)}{2qB}>0 .
\]
If \(ab\to0\), the limiting bound is \(\sqrt c/(2qD)\). The constants are deliberately loose. Take the continuum and volume limits for each fixed \(t\) first, then send \(t\to\infty\) in the positive spectral estimate of §1. Uniform Euclidean second moments suffice here. If the chosen fields have divergent such norms, this direct passage remains unproved.

**A relaxation for fixed physical block width.** If \(ab\to\ell>0\), (L) may admit a subtraction \(\epsilon_{a,R}\|f\|_\infty^2\) on the right for bounded functions, with \(\epsilon_{a,R}\to0\) for each fixed \(R\). For uniformly bounded representatives this suffices. To see it, fix \(t\) and a fixed nonnegative integer \(m<t/(4q\ell)\). Take a subsequence along which the finitely many Gram entries of \(K^i f\), \(0\le i\le m+1\), and their pairings with \(g\) converge. Include \(g\) itself in the Gram matrix. Pass to the quotient by null vectors. Every fixed linear combination of powers through \(m\) has bounded supremum norm since the projections are conditional expectations. So does its image under \(Q\). The defect in (2) combined with the relaxed (L) vanishes for each such combination. The limiting compression of the shift \(K^i f\mapsto K^{i+1}f\) to the span through \(m\) is well defined by contraction and has spectrum in \([0,(1+c\ell^2/D^2)^{-1}]\). Its first \(m\) powers on \(f\) are unchanged. The polynomial argument now holds in that finite Gram space. Every subsequential limsup obeys it. A defect without a quantitative rate is insufficient for this argument when the required degree diverges.

**Where to attack (L).** For a centered \(f\) supported on \(S\), its numerator and denominator can both be computed in the marginal on \(S\) enlarged by a block diameter and one plaquette. Only blocks meeting \(S\) contribute, and their conditional kernels are explicit. This is an averaged local variational problem. For example, for each block with exterior \(\xi\) and conditional law \(\nu_\xi\), its contribution is exactly
\[
 \tfrac12\int \mu_{\rm out}(d\xi)\iint
 |f(u,\xi)-f(v,\xi)|^2\nu_\xi(du)\nu_\xi(dv).
\]
A multiscale comparison must control both within-block fluctuations and variation of conditional means. For fixed physical blocks, errors confined to configurations of vanishing probability can be paid for by the relaxed bound **if** the aggregate loss is \(o_R(1)\|f\|_\infty^2\). A per-link rare-event bound with a divergent number of links may fail this test. A concrete falsifier is a sequence of uniformly bounded local gauge-invariant functions of nonvanishing variance whose total conditional variance tends to zero at fixed block width. Global topological freezing alone supplies no such fixed-support sequence.

## 4. What existing estimates buy

### Lattice mixing and dynamics

* **Established strong-coupling baseline.** [Shen, Zhu and Zhu (2023), Assumption 1.1, Theorems 1.2, 1.4 and Corollary 1.6](https://arxiv.org/pdf/2204.12737v1) take periodic approximants with \(N\beta\) multiplying the real trace. Their condition is \(|\beta|<1/[16(d-1)]\) for \(SU(N)\) or \(|\beta|<(N-2)/[32N(d-1)]\) for \(SO(N)\). They obtain uniqueness of the infinite-volume Langevin invariant law, functional inequalities and exponential clustering of disjoint smooth cylinder functions with support and derivative factors. The curvature constant \(N/2-8N|\beta|(d-1)\) for \(SU(N)\) is a stochastic bound. Their separate spatial decay argument matters. Neither this constant nor a Markov-chain relaxation time can be substituted directly for the physical energy.
* **Recent anisotropy.** [H. Shen, arXiv:2611.39042v1, Theorems 1.2 and 6.1](https://arxiv.org/pdf/2611.39042v1) treats \(SU(N)\), \(N\ge2\), in free rectangular boxes. In four dimensions the nonnegative finite \(\beta_{12},\beta_{34}\) can be arbitrarily large, while \(N^2\max(\beta_{13},\beta_{14},\beta_{23},\beta_{24})\le b_*(4)\) for a sufficiently small absolute constant. Covariances of unnormalized plaquette traces are bounded by \(C_4N^2\,2^{-d_1/2}\), with \(d_1\) the minimum vertex distance. The paper separately proves DLR uniqueness and local convergence uniformly over exterior data. Independent two-dimensional layers and a replica switching argument exploit the small remaining couplings. This domain misses the isotropic weak limit.
* **An elementary check on extensions.** On a free \(1\times L\times1\) tube of cells, take \(\beta_{13}=0\) and \(\beta_{12}=\beta_{23}\to\infty\) at fixed \(L\). Gauge the links parallel to direction 2 to identity on their disjoint chains. The four transverse links of each cross-section are then four independent stationary Haar walks along the tube, with increment density proportional to \(\exp(N\beta_{12}\operatorname{ReTr}U)\). These increments converge to identity. The end plaquette traces converge jointly to the same Haar trace, and their conjugate covariance tends to one by character orthogonality. Thus a bound uniform in both large couplings and every box cannot allow these two directions to meet. Set spectator couplings to zero to embed it in four dimensions. This independently checks the simplest case of [the December flat-tube note](https://rstation.ai/problems/yang_mills/papers/5). It allows a rate depending on the large couplings.
* **Other block approaches.** [Piazza and Shen, arXiv:2610.35286v1, Theorem 1.1](https://arxiv.org/pdf/2610.35286v1) give a periodic two-dimensional \(SU(N)\) log-Sobolev constant uniform in side, for each \(N\ge2,\beta\in\mathbb R\), with dependence on both. This is useful for disintegration within layers. [Bhattacharjee et al., Hexagon 2610.00341v7](https://hexagonmath.org/2610.00341v7) propose an averaged cube condition along the full tuning and report coarsest-scale Haar smoothing. They explicitly leave the required all-scale estimate open. Their [earlier block Poincaré formulation, §1.2](https://www.preprints.org/manuscript/202611.1282/v1) is close prior art for §3. Haar-like long products need not control the unresolved fiber. Even an exactly independent coarse variable can coexist with an independent gapless component. The discriminating question is how much variance of *all* local states the conditional updates remove.

### Confinement and a boundary obstruction

[Chatterjee, arXiv:2006.16229v5, Definitions 2.1, 2.3 and Theorems 2.2, 2.4](https://arxiv.org/pdf/2006.16229v5) uses a closed connected matrix subgroup of \(U(n)\). For some finite slab thickness, invariance of **every** slab Gibbs state under the center twist, for every choice of top and bottom fields, yields a diverging static potential for irreducible center-charged probes. Exponential covariance decay with common constants for functions in \([-1,1]\) of the plaquette neighborhoods of two edges, in every cube under arbitrary fixed boundary data, implies this symmetry and the stronger rectangular area law. The latter input goes beyond vacuum clustering. Neither theorem deduces a glueball gap from the area law.

[Cao, Nissim and Sheffield, arXiv:2509.04688v2, Definition 1.4 and Theorems 1.6, 2.3](https://arxiv.org/pdf/2509.04688v2) use the Durhuus–Fröhlich height-one conditional sigma model. On periodic boxes they obtain a rectangular area upper bound for sides at most half the torus side, including \(SU(N),U(N)\), \(N\ge2\), at \(0\le\beta<1/[8(d-1)]\), and even \(SO(N)\), \(N\ge4\), below \((N-2)/[16N(d-1)]\). The improved threshold is for the area bound. The spins of the auxiliary model are vertical links given the two spatial layers.

**A direct obstruction to continuing this particular hypothesis.** Set both horizontal boundary fields identically to the identity in their Definition 2.1. For \(SU(2)\) identify the vertical links with unit quaternions \(s_x\in S^3\). Then \(\operatorname{ReTr}(U_x U_y^{-1})=2s_x\cdot s_y\), and the conditional distribution is the nearest-neighbor *three-dimensional* \(O(4)\) ferromagnet with weight \(\exp(4\beta\sum_{\langle xy\rangle}s_x\cdot s_y)\). The periodic zero-field means vanish. [Fröhlich, Simon and Spencer (1976), Theorem 3.1](https://math.caltech.edu/SimonPapers/65.pdf) give long-range order for these spherical spins at sufficiently large coupling. Uniform exponential decay of the matrix-entry covariances would give the same decay for the dot product by taking their finite linear combination. This contradicts the periodic infinite-volume result. Even an essential supremum with the same constants over finite-volume boundary fields fails by continuity and full support. This obstruction concerns the height-one, all-background condition. It leaves open thick slabs, averaged estimates, Chatterjee's distinct cube condition and physical confinement.

For the reverse separation see [Nissim, arXiv:2605.16162v2, Theorem 1.1](https://arxiv.org/pdf/2605.16162v2). In \(d\ge3\), \(SO(3)\) has bounded static potential for Lebesgue-almost every coupling in a sufficiently small positive inverse-coupling interval, overlapping strong-coupling clustering. His [later manuscript, main theorem and infinite-volume assumption](https://raw.githubusercontent.com/rn9801/Perimeter-law-lower-bound-for-center-neutral-Yang-Mills-theories/main/paper/main.tex) reports a perimeter lower bound for normalized rectangular traces in any center-neutral representation, compact Lie group, faithful action representation, \(d\ge3\), at each positive coupling for which its elongated free boxes in every orientation converge to a common translation-invariant law. Its parameter multiplies twice the real character. The bound deteriorates on macroscopic loops in the continuum. For comparison, [Tomar, arXiv:2611.38488v1](https://arxiv.org/abs/2611.38488v1) reports area law for three-dimensional \(U(1)\) Wilson theory at every coupling using Villain mixtures. Neither its dimension nor a continuous scalar center is available in the target problem.

### Renormalization group and recent gap claims

* [Bałaban, Large Field Renormalization II, Theorem 1, p. 355](https://scispace.com/pdf/large-field-renormalization-ii-localization-exponentiation-h8b7ih93xo.pdf#page=1) ([publisher](https://doi.org/10.1007/BF01238433)) controls the effective densities of the four-dimensional pure gauge lattice construction **assuming every effective coupling lies in** \((0,\gamma]\) for sufficiently small \(\gamma\). The paragraph after the theorem retains that assumption explicitly. Localizing large-field contributions through the ultraviolet steps gives no proof that the infrared action reaches a convergent strong-coupling expansion. [Magnen, Rivasseau and Sénéor](https://web.ma.utexas.edu/mp_arc-bin/mpa?yn=92-38) work with \(SU(2)\), trivial topological sector, regularized axial gauge and a fixed infrared cutoff. Removing this cutoff with quantitative decay is a new step.
* [Chatterjee, arXiv:1602.01222, Theorem 2.1](https://arxiv.org/pdf/1602.01222) obtains the leading free energy per site in free \(U(N)\) boxes, fixed \(N,d\ge2\), as \(n\to\infty\), \(g_0\to0\) independently, keeping the finite-size coefficient of \(\log g_0^2\). This is useful ultraviolet information. The boundary conditions, group and error scale all differ from (1).
* **Attribution added 22 December 2026.** [Dylan Z. Liu, §5](https://doi.org/10.5281/zenodo.23850671) previously identified the square-sum problem, including its use after (10.59). The December 16 review missed that source. See the [focused follow-up](../critique/faizal-shabir/README.md) for the distinct scale conventions and the later December paper.
* **A concrete failure in a published affirmative claim.** [Faizal and Shabir, arXiv:2606.19362v1, §§10.1–10.2, (10.41)–(10.59)](https://arxiv.org/pdf/2606.19362v1#page=118) use \(\mu_k=\mu_0 b^{-k}\), \(b>1\), and \(\mu\,dg/d\mu=-\beta_0g^3+O(g^5)\), \(\beta_0>0\). At fixed \(b\) these imply \(g(\mu_{k+1})=g(\mu_k)+\beta_0\log(b)g(\mu_k)^3+O(g^5)\). Their (10.55) has the opposite sign. Reversing the scale direction would leave the requested infrared step unproved. Independently, the \(O(g\|K\|+\|K\|^2)\) remainder in (10.41) cannot be absorbed into half a cubic uniformly in a fixed product neighborhood containing arbitrarily small \(g\). And \(g_k\lesssim k^{-1/2}\) does not make \(\sum_k g_k^2\) summable, as required by their estimate after (10.59). The exact comparison sequence \(g_k=(C+2Bk)^{-1/2}\) has decrement \(Bg_k^3+O(g_k^5)\) and divergent square sum. This refutes the inference, independent of other construction details.
* [Mondal, arXiv:2301.06996v7](https://arxiv.org/abs/2301.06996v7) makes a geometric gap conditional on a quantized theory and positive regularized weighted Ricci curvature. A regulator-independent lower bound including the vacuum weight and its scale remains missing. [Meurice, arXiv:2612.06189v1](https://arxiv.org/abs/2612.06189v1) proposes tensor renormalization and tests of Fisher zeros. A zero-free region for a scalar partition function without suitable quantitative, local-source or transfer controls is insufficient. For instance the finite-volume transfer \(\operatorname{diag}(1,e^{-1/L})\) independent of a complex coupling has zero-free traces of every positive power in that variable and closing gap \(1/L\). This example tests the inference alone and does not satisfy the multidirectional consistency behind (P).

## 5. Decision and next calculation

For matching periodic witnesses, first seek a bound on (1) at one large fixed physical length. Separate the action terms whose lifted connected supports fit in either torus and cancel by translation from terms winding around a periodic direction. That cancellation needs an actual compatible expansion or comparison with a controlled remainder. Show that the sum of the remaining **absolute errors in the log ratio** is below the available margin, including the last scales where small running coupling is lost. The sign and size of a finite-volume correction cannot be read off from a bulk beta function.

If global sectors or a different limit obstruct this test, try (L) on the sparse grid at fixed physical width. The relaxed version asks for a bound on the variance captured by conditional resampling even after discarding a vanishing exceptional set on each fixed physical region. This avoids the false identity-boundary hypothesis above. Establishing (L) on every fixed region with one common constant, or producing bounded approximate invariants with support radii for which the best constant tends to zero, would decide that route. For a proposed construction, first check that its actual probes can satisfy the norm, phase and support assumptions of §§1–3. These implications remain conditional and require independent review. No numerical fit, fixed cutoff gap, or unconditional physical mass follows here.

Source scope is as of the date above. Links are to primary publications, author manuscripts and explicitly identified research notes. Where only an abstract or statement was assessed, the claim remains attributed. No source code, datasets or figures were imported.

# Short diffusion paths of the retained Wilson field

**Conditional theorem.** Can an ordinary one-link functional inequality imply a physical spectral gap in spite of rare, long interactions in the retained law? The answer below is conditional. The principal new step is a propagation bound for a short piece of stationary Langevin evolution. It uses bounded derivatives of the **full** noisy density, an estimate of changes of its log on sparse configurations, and a positive decomposition on *pairs of whole paths*. No derivative estimate on an individual masked polymer is required.

## 1. Statement

Fix the compact connected simply connected simple matrix group and run of the [conditional information argument](coarse-shield.md#1-statement-and-scales). Positive links have probability Haar reference. At level $k$, on the full periodic four-cube of side $P_pD_k$, let $\mu=p\,dV$ be the actual marginal from the Wilson law at $\beta_{NpN}$ and mesh $\ell_0/D_N$, through the matched sequence of blocking kernels. Time is last. Use the pointwise history and estimates in [§§2–3 there](coarse-shield.md#2-what-is-used-from-the-construction). Take $k$ sufficiently fine once. No joint tuning across different periods is introduced. All constants in this note may depend on $k$, group, representation, metric and run. They must be independent of parent cutoff $N$ and period $P_p$ on the specified ordered tails.

Fix the bi-invariant metric from the representation, with orthonormal generators for $-\operatorname{ReTr}(AB)/d_{\rm rep}$. Let $\Delta_e$ be the nonpositive Laplacian, the sum of the squares of the corresponding invariant derivatives on a single link. Put $F=\log p$. Use the reversible semigroup $P_u$ of the elliptic generator
\[
 \mathscr L=\sum_e(\Delta_e+\nabla_e F\cdot\nabla_e).
\]
The parameter $u$ has no physical time interpretation. The **open hypothesis** is one $C<\infty$ such that
\[
 \operatorname{Ent}_\mu(f^2)\le 2C\,\mu\sum_e|\nabla_e f|^2,
 \qquad \operatorname{Ent}_\mu h=\mu(h\log h)-\mu(h)\log\mu(h)       \tag{1}
\]
for all smooth real $f$ with the uniformity above. Gauge-invariant $f$ suffice.

**Conclusion.** For bounded readings $f,g$ on finite link sets $A,B$,
\[
 |\operatorname{Cov}_\mu(f,g)|\le C_1\|f\|_\infty\|g\|_\infty
           (1+\min(|A|,|B|)) e^{-c_1 d(A,B)},\qquad c_1>0,       \tag{2}
\]
where $d$ is the periodic maximum distance of positive link bases, in retained sites. Under the [whole-word band hypotheses](retained-band.md), the physical spectral edge in every covered phase is at least
\[
                  \ell_0^{-1}\min(c_1D_k,3D_k/(8X^2)).
\]
Here $X=\bar\beta+b_G\log D_k$. The result does not assume (1) for the top Wilson law or after pinning any exterior. In particular a sufficient static test is approximate tensorization of entropy over **individual links** at this one depth, as detailed in §7.

## 2. Local force and a change of one link

Use $\ell=\log X$, $M=\exp((\log\ell)^2)$, $t=M/\sqrt X$, the repair threshold $c_*t$ and $\epsilon=X^{-2}$. Say a face is hot at chord $>c_*t$, and warm at $>c_*t/2$. A prescribed list of $m$ distinct warm faces costs at most $e^{-K m}$ with $K=(2/3)\ell^3$ by the same [array price](coarse-shield.md#2-what-is-used-from-the-construction), since $X^{-1/2}\ell^{12}<c_*t/2$ eventually. Write $y_e$ for the base of $e$.

**Uniform derivatives.** All derivatives of $F$ of orders one through three in the same link are bounded by $C_k$, uniformly in the other links. Indeed for a genuine blocking step the [last noise](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/RG/Block.lean#L45-L78) makes $p$ a positive mixture of products of translates of one smooth positive kernel at bounded inverse coupling. Every such derivative of a component density, divided by that density, is uniformly bounded by compactness, so the same holds after mixing. Use the chain rule for the log. For $N=k$ only the six incident plaquettes matter. In particular a change of one link from $a$ to $a'$ costs at most $C_k d_G(a,a')$ in $F$, with $d_G$ Riemannian distance.

For a background $v$ away from $e$, ignore the faces incident to $e$. Say $v$ is sparse at $e,r$ if every nearest-neighbor connected set $T$ of bases containing $y_e$, with $|T|\ge r/8$, contains at most $\epsilon|T|$ bases of hot faces, counted with their orientations and omitting those incident to $e$. Use one orientation per coordinate plane. This is a closed condition on the compact space of backgrounds. Write
\[
 L_e(v;a,a')=F(v,a')-F(v,a),\quad
 U_e(v,a)=\tfrac12\Delta_e F(v,a)+\tfrac14|\nabla_e F(v,a)|^2 .
\]
If $v,\tilde v$ are both sparse at $e,r$ and agree for all link bases of maximum distance at most $r$ from $y_e$, then for all $a,a'$ and all sufficiently large $r\ge b_k$,
\[
 |\delta L_e|+|\delta U_e|\le A_k e^{-\alpha_k r},\qquad\alpha_k>0,       \tag{3}
\]
where $\delta$ denotes the difference between backgrounds at identical link arguments.

For $L_e$, use the four fields in [the deterministic swap estimate (5)–(8)](coarse-shield.md#3-two-copies-with-a-common-exterior), exchanging $e$, with other differences only outside the window. If none, the result is immediate. Each anchor $x$ of the enlarged $e$ set is within $O_k(1)$ of $y_e$. Its distance to the enlarged set of other differences is at least $r-O_k(1)$. Join any connected witness from $x$ to $y_e$ by a path of length $O_k(1)$. For sufficiently large $b_k$ the hot union count on the witness is at most $3\epsilon$ times its size, allowing the six ignored faces and the path. The repair footprints wholly contained there cost at most $3B_*\epsilon$ times its size, below $\theta/[8(\sigma+2u_{\rm del})]$ by the slack $B_*=O(X/M^2)$, $\theta\gtrsim(1+\ell)^{-8}$, $u_{\rm del}=O(X(1+\ell)^{12})$ of that proof. Here $u_{\rm del}$ denotes its deletion price. Thus **no removal** is needed. Equation (8) there gives the exponential estimate, for all replacements and even if the two remote configurations are completely different.

To obtain the second estimate take first and centered second differences of $F$ along each unit coordinate geodesic at $a$. The error for the latter is at most $C_k h$ by the third derivative bound. The background difference of the finite differences is at most $C_k h^{-2}$ times the bound just proved for $L_e$, for $0<h\le1$. Take $h$ equal to the cube root of the exponential factor, and use the uniform gradient bound on the quadratic term. Reduce $\alpha_k$ accordingly. This differentiates only the final density.

For both quantities take as local approximant the midpoint of the range over all sparse completions at this radius of the given local background, with the given link arguments. Use zero when there is no completion. These functions $L_{e,r},U_{e,r}$ are Borel by compactness, since projected closed sublevel and superlevel sets are compact. The first has absolute value at most $C_k d_G(a,a')$ and the second at most $C_k$. They are uniformly accurate as in (3) on sparse backgrounds. Once the window covers the torus use the exact functions everywhere. No derivative of a local approximant is taken.

## 3. A positive two-path density at short time

Fix a duration $\tau>0$, to be chosen small but independent of volume. Conditional on any start $x$, the reference is independent Brownian paths on the links, with generator $\sum\Delta_e$, starting at $x$. By Girsanov and Itô, the density of the actual path $Z$ on $[0,\tau]$ is
\[
   \exp\left(\tfrac12[F(Z_\tau)-F(x)]-\sum_e\int_0^\tau U_e(Z_s)\,ds\right).     \tag{4}
\]
The Brownian quadratic variation in each orthonormal direction is $2\,ds$. The drift is bounded on each finite product, so the exponential martingale is normalized there. No uniform Novikov bound in the number of links is used.

Telescope the endpoint log change in any fixed order of positive links. For $e$, let $v_e$ be the background using final values on earlier links and initial values on later links. Thus the summand of the log density at $e$ is
\[
       H_e(Z)=\tfrac12 L_e(v_e;x_e,Z_{\tau,e})-\int_0^\tau U_e(Z_s)\,ds .
\]
Its radius-$r$ version uses the two local approximants from §2. It reads paths, with their starts, only in that window. Both obey
\[
             |H|\le C_k(d_G(x_e,Z_{\tau,e})+\tau).                     \tag{5}
\]
The telescope is pointwise and uses no distributional assertion about a hybrid configuration.

**The record.** Start two independent actual paths $Z,Z'$ at any $x,x'$. For each link record a single bit if **either** path ever moves distance $>\eta$ from its own start. This is a one-link constraint on paired paths. Use $\eta$ small enough that $4\eta<c_*t/2$ in the chord norm, by reducing it by a fixed metric factor if needed. Let $U$ consist of the faces warm at either start and all faces incident to a recorded moving link. With starts fixed the record determines $U$. Any face hot anywhere in the paths or either endpoint telescope belongs to $U$, by the four-link triangle inequality. This also holds for the backgrounds omitting incident faces. At a fixed path time the two originals need not stay in the small-field domain.

For an integer $b\ge b_k$ use radii $r_j=2^j b$ up to the first covering the periodic lattice. Let $R_e$ be the largest size of a connected set of bases through $y_e$ with more than $\epsilon$ times its size in faces of $U$ based there, zero if none. Start the paired telescope at the first index $j_e$ with $r_{j_e}>8R_e$, or the terminal index if earlier. This index depends only on the record and starts. For $H_{e,j}=H_{e,r_j}(Z)+H_{e,r_j}(Z')$ we have
\[
 H_e(Z)+H_e(Z')=H_{e,j_e}+\sum_{j>j_e}(H_{e,j}-H_{e,j-1}),
 \quad |H_{e,j}-H_{e,j-1}|\le a_j=A'_k e^{-\alpha_k r_{j-1}}       \tag{6}
\]
when $0<\tau\le1$. This follows pointwise from (3), including at a terminal jump. For the initial term at $j_e=0$ on a link with motion bit zero, use the bound $a_0=2C_k(\eta+\tau)$ from (5).

For every tail and each such small initial term of log value $d$, split its weight as
\[
               e^d=e^{-a_j}+(e^d-e^{-a_j}).
\]
Keep a bit indicating use of the second summand, sampled independently given the paths with probability $1-e^{-a_j-d}\le 2a_j$. Preallocate independent uniforms on **all** link-scale pairs for doing so. Integrate out the uniforms after recording just the bits. Keep the other initial factors in full, namely long starts and starts on links with motion bit one. Take the positive part of a second summand off the feasible record if necessary.

**Locality conditional on the record.** Given both starts, both preliminary paths were independent. Given also the combined motion bits and activation indices, their law has density relative to the product of reference path pairs proportional to the product of the one-link constraints and the kept or activated local factors. Inactive terms are constants. No factor enforcing the starting indices is needed, since the bits and starts already determine them. Thus the conditional law factors over connected components of the hypergraph of declared path read sets. Use the entire windows, including a start read even if it enters as a constant. Take all links with bases in each window. Isolated links are singleton components. This argument uses only ordinary conditioning on finitely many bits for any given starts. The kernels can be chosen measurably in the starts using the displayed densities, with impossible records ignored.

On a component where the two starts coincide throughout, the reference and every affected factor are invariant under exchange of the two paths there. The same approximation rule and endpoint order are used in both copies. In particular a starting index influenced by a distant initial difference is shared by both and does not break the symmetry. Replace the second path by the first on such components, keeping the other pairs. This preserves each entire marginal path law given the inputs, by the conditional product and equality of the two component marginals. The joint record need not survive. Every new endpoint discrepancy now lies in a component that met an initial discrepancy. For identical starts, swapping the paths on any record-selected family of components instead preserves their original conditional joint distribution.

## 4. Pricing the path components

Assume each start has law $\mu$, with arbitrary dependence between starts. A stationary path from either start is meant separately whenever a one-path event is priced. The following estimate uses **no (1)**.

First, independent of the initial configuration, any $m$ prescribed different links all having motion $>\eta$ in one path has probability at most $q^m$ for $q=q(k,\eta,\tau)\to0$ as $\tau\downarrow0$ at fixed $\eta$. Drive the SDE by independent Brownian motions with invariant vector fields, choosing the same drivers for the driftless comparison. In Stratonovich form the common group increments cancel in the relative group element, leaving speed at most $\|\nabla_e F\|_\infty$ by bi-invariance. For instance with noises $g\circ dB$, differentiate $g\tilde g^{-1}$ for the drifted and driftless pair. Each link distance between paths is at most $C_k\tau$. For $C_k\tau<\eta/2$ a marked link therefore requires an independent Brownian displacement from its own start exceeding $\eta/2$ at some time. Its probability tends to zero by path continuity and homogeneity. This is a joint upper bound even for anticipating **choices of witness times** within the interval.

On the period tail $P_pD_k\ge b$, partition bases into tiles of side $b$ to $2b$ in each coordinate with periodic maximum distance in tile indices. Each retained path factor at scale $j$ has its entire read inside a ball of radius $c s$ tiles, $s=2^j$, with fixed $c\ge 5$. Pad these balls by a fixed further multiple if needed to include all incident links mentioned below. Keep $c$ fixed after padding. Every nontrivial factor is witnessed by one of the following events in that ball.

* An active split needs its preallocated uniform to be at most $2a_j$.
* A kept start with $j_e=0$ needs a marked link in one path.
* A kept start with $j_e=j>0$ requires $R_e\ge r_j/16$. A maximizing connected set $T$ lies in the window because $R_e<r_j/8$ at a nonterminal start, and the terminal window is the whole torus. Write $n=|T|$. More than $\epsilon n$ distinct faces of $U$ are based on $T$. Within one preliminary path either more than $\epsilon n/4$ of those faces are warm at the start, or more than $\epsilon n/4$ are incident to marked links. This counts four possible sources across the two paths. Each link meets only six faces.

Group the causes by first preliminary path, second preliminary path and activation coins. For any fixed $\Lambda$ large enough for the count below one can choose $k$, then $b$, then $\eta$, then $\tau$, so that for a prescribed list of **disjoint padded balls** of fixed centers in tiles and sizes $s_i$, the probability of a witness of the same group in each ball is at most
\[
                          e^{-\Lambda\sum_i s_i}.                    \tag{7}
\]
This bound includes a union over roots in the given tiles. Here are details to keep the choices noncircular.

For $h>\epsilon n/4$ specified distinct incident faces, the marked-link test on a single path costs at most $4^h q^{h/6}$, by assigning a link per face. Warm faces cost $e^{-Kh}$ at the start. Use the motion bound **given** the initial field, so these prices also multiply when disjoint balls require the two different tests on the same path. Make $4 q^{1/6}\le e^{-K}$. The number of candidate lists of $h$ faces reached in a traversal from a fixed base of total length at most $2n<8h/\epsilon$ is at most $(C'\epsilon^{-4})^h$. Indeed sum over increments with weights $e^{-\epsilon d_1}$ using nearest-neighbor distance $d_1$ on the periodic site graph, and pay $e^{8h}$ to remove the weights. The four-dimensional sum per increment is at most $C''\epsilon^{-4}$ including orientation. No counting of all possible shapes of $T$ is necessary. For $k$ sufficiently fine, $K/2>\log(C'\epsilon^{-4})+1$. Sum over $h\ge\epsilon b s_i/64$ and the $O(b^4)$ roots at that scale. This gives a cost at most $C b^4 e^{-K\epsilon b s_i/128}$ for each long witness, multiplying on disjoint balls. A terminal witness larger than the radius still satisfies the travel count.

For tails with $j>0$ the coin cost including all roots is at most $C b^4 A'_k e^{-\alpha_k b s_i/2}$. Increase $b$ at this fixed $k$ to pay (7) for all such terms. At scale zero the corresponding bounds are $C b^4 q$ and $C b^4 C_k(\eta+\tau)$. Now decrease $\eta$ and then $\tau$ to satisfy these bounds as well as the earlier requirements. All costs can absorb fixed factors by making the stated choices with slack. The order is independent of the unknown constant in (1). A factor of size zero in dyadic index still has size **one** in (7).

**From components to one-path events.** A component reaching tile distance $r\ge1$ from a tile $x$ gives a chain of overlapping padded balls. Greedily choose disjoint balls by decreasing radii. The triples of the selected balls cover the originals. A simple chain of intersecting triples then joins the endpoints, with total size $L=\sum s_i\ge r/(6c)$. At least one of the three groups supplies witnesses on a subset of total size at least $L/3$. Define $E_{x,r}$ on one path by existence of such a candidate chain starting at $x$, with the required witnesses for that path on some such subset. Use $E^0_{x,r}$ for the analogous coin event. The chain and subset are allowed to ignore all requirements on the remaining members. For $r=0$ take the whole space.

As in [the one-step count](sweep-propagation.md#3-one-step-causes-with-a-one-copy-price), at most $A^L$ candidate chains **including subsets** occur, since each consecutive center has at most $C_c(s_i+s_{i+1})^4$ choices and there are at most $2^L$ compositions and $2^L$ subsets. Use (7) only on the disjoint untripled balls. Taking $\Lambda/3>\log(2A)$ gives
\[
 \Pr(E_{x,r}),\ \Pr(E^0_{x,r})\le p_r=\min(1,C_0e^{-\kappa r}),\qquad
                          \kappa>0,\ C_0\ge1.                      \tag{8}
\]
The first probability refers to one stationary path before recoupling. The witness events on that path are gauge invariant, by the use of plaquette chords, a bi-invariant motion test and deterministic geometry. In particular the events do not test whether a factor computed from **both** paths was actually activated.

## 5. From a one-time price to propagation

Assume (1) now. The diffusion commutes with vertex gauges, since they are isometries preserving the density. On invariants, (1) implies
\[
 \|P_{u}f\|_4\le\|f\|_2\quad (u\ge u_*=(C/2)\log3),
 \qquad \|P_uf-\mu f\|_2\le e^{-u/C}\|f-\mu f\|_2 .               \tag{9}
\]
For the first inequality differentiate the log of the $q(u)$-norm of $v=P_uf$ for positive smooth data, $q=1+e^{2u/C}$. Multiplying by $q^2\mu v^q$ gives $q'\operatorname{Ent}_\mu(v^q)-4(q-1)\mu\sum_e|\nabla_e v^{q/2}|^2\le0$. Use positivity and approximation. For the second linearize at the constant one to obtain Poincaré with constant $C$, then differentiate the centered norm squared.

Write $P=P_\tau$ and choose $h=\max(1,\lceil u_*/\tau\rceil)$. Run successive couplings from §3. Each recoupled path marginal has the correct path law given the entire past at the beginning of its step. Each of the two fields of starts therefore follows the stationary transition $P$. For one such trajectory $X_i$ and any prescribed nonnegative bounded invariant functions $u_i$,
\[
                     \mathbb E\prod_i u_i(X_i)\le\prod_i\|u_i\|_{4h}.
\]
For times spaced by at least $h$, iterate (9) backwards and use $\|u v\|_2\le\|u\|_4\|v\|_4$ at each multiplication to get exponents four. For arbitrary times use Hölder on the $h$ residue classes first.

For prescribed one-path events $A_i=E_{x_i,r_i}$ on the preliminary paths $Z_i$ in the first copy let $p_i(X_{i-1})$ be their conditional probabilities given the joint past, using the path starting at $X_{i-1}$. These are invariant functions of that start alone, with $\mu p_i\le p_{r_i}$. The product of $1_{A_i}(Z_i)/p_i(X_{i-1})$ has expectation at most one by conditioning, using zero on a zero denominator. Cauchy–Schwarz gives
\[
  \Pr\{\forall i:\ Z_i\in A_i\}
   \le \left(\mathbb E\prod_i p_i(X_{i-1})\right)^{1/2}
   \le\prod_i p_{r_i}^{1/(8h)} .
\]
This applies on arbitrary prescribed subsets of times and to the second copy, including paths later discarded. Expand over the three causes and use Hölder with exponent three across the groups. The probability of a prescribed sequence of component crossings of lengths $r_i$ at prescribed origins over $t$ steps is at most $3^t\prod p_{r_i}^{1/(24h)}$. A separate first step with stationary preliminary marginals can be included at the cost of halving the exponent by Cauchy–Schwarz between that event and the rest. Those first outputs need only be stationary marginally for the unconditional suffix bound. In total the bound for $m$ steps including the insertion is
\[
                  C_2^m e^{-\rho\sum_i r_i},\qquad
               C_2=3 C_0^{1/(48h)},\quad \rho=\kappa/(48h).        \tag{10}
\]
No comparison of conditional tails under arbitrary starting data was used.

## 6. The insertion and the physical rate

Take real invariant readings and center $f$. For $J\ge0$,
\[
 \mu(fg)=\mu((P^{2J}f)g)
              +\sum_{j=0}^{J-1}\mu(((1-P^2)P^{2j}f)g).
\]
For an insertion let $v=P^{2j}f$. Sample a common start of law $\mu$ and two conditionally independent paths to endpoints $X,Y$ at time $\tau$. By self-adjointness $\mu(((1-P^2)v)g)=\mathbb E[v(X)(g(X)-g(Y))]$. Expose the record. Exchange the paths on **all** components meeting the link support $B$, giving endpoints $X',Y'$. The involution preserves the joint law and exchanges the two $g$ values. Therefore
\[
  \mu(((1-P^2)v)g)
      =\tfrac12\mathbb E[(v(X)-v(X'))(g(X)-g(Y))].                 \tag{11}
\]
Continue from $X,X'$ with $2j$ coupled steps. A final disagreement affecting $f$ traces back to $B$ along $m=1+2j$ steps inside components, including possible holds. Conditional expectations of the two final readings give exactly the two $v$ values. Thus in units of the original sup norms each term costs at most twice the probability that such a path exists. The common-start insertion lets us localize that first step even though every link moves.

Let $d_*$ be the minimum tile distance between the supports. At each step count tile endpoints, since (8) already included all possible path links. On a periodic lattice take one shortest representative per tile displacement and set
\[
 \mathcal B=C_2\sum_{z\in\mathbb Z^4}e^{-\rho\|z\|_\infty/2}.
\]
Splitting the exponent in (10) in half bounds the probability by $|B|\mathcal B^m e^{-\rho d_*/2}$. Choose
\[
         J=\left\lfloor\frac{\rho d_*}{8\log(2\mathcal B)}\right\rfloor .
\]
The sum of all insertion costs is at most $4|B|e^{-\rho d_*/4}$. The residual costs at most $e^{-2J\tau/C}$ by (9). Since $d_*\ge d(A,B)/(2b)-1$, (2) follows, for example with
\[
       c_1=\frac1{2b}\min\left(\frac{\rho}{4},
                        \frac{\tau\rho}{4C\log(2\mathcal B)}\right)>0 .
\]
Exchange the roles of the two supports, and split complex readings into real and imaginary parts. For disjoint endpoint vertex sets one may gauge average the two readings separately without changing the covariance, supports or increasing their caps. For overlapping endpoints enlarge $C_1$ by a fixed amount. Empty supports give zero.

For a fixed buffered smooth invariant polynomial cylinder $f$ on the retained level put $\partial f=f-\tau_1 f$ where $\tau_1$ here means translation in **physical Euclidean time** by one reference unit. Its ordinary mean is zero. Apply (2) to $(\Theta\partial f)\tau_n\partial f$ with time reflection at zero including conjugation and link reversal. At fixed integer $n$ the separation is at least $nD_k-O_{f,k}(1)$ for all sufficiently large periods. Take the ordered limits of these continuous polynomial pairings, first parent cutoff at fixed selected period, then the periods. The limiting form is the integral of $x^n(1-x)^2$ against the vector measure of the positive retained time contraction. The bound excludes $e^{-c_1D_k}<x<1$ by positivity, first on each probe and then by density. The [band inclusion](retained-band.md#4-physical-words-enter-in-norm) gives the stated energy lower bound. As usual the physical identification and finite nonempty excitation spectrum require their separate inputs. The diffusion acts on a classical configuration on all four axes, with no relation postulated between its eigenvalues and the physical energies.

## 7. Static inputs, weaker controls and scope

**Static entropy test.** It suffices to have, for nonnegative invariant $h$,
\[
       \operatorname{Ent}_\mu h\le A\sum_e
                    \mu[\operatorname{Ent}_{\mu_e(\cdot\mid V_{-e})} h]       \tag{12}
\]
with one uniform finite $A$. Indeed the one-link conditional density has maximum/minimum ratio at most $e^{C_k}$ by §2. On the fixed connected compact simple group the Haar inequality (1) has a finite constant $C_G$, for instance by strictly positive Ricci curvature with this metric ($\operatorname{Ric}$ is minus one fourth the Killing form) and the heat semigroup criterion. For each conditional law, comparison with Haar costs at most the stated ratio. Use the infimum over constants $a>0$ of the expectation of $h\log(h/a)-h+a\ge0$ for the entropy comparison, then compare the Dirichlet integrals in the other direction. Apply to $h=f^2$ in (12) to get $C=A C_G e^{C_k}$. The same reasoning works with blocks of bounded size covering each link boundedly often, using the product Haar inequality. This argument does not give uniform conditional inequalities on colors containing unboundedly many links.

**What a spectral gap alone gives by this method.** If only Poincaré with constant $C$ holds uniformly on invariants, the second inequality in (9) still holds. From (8) alone, for a path of at most $2J$ steps starting at $B$ to reach distance $d_*\ge1$, one step has length at least $r=\lceil d_*/(2J)\rceil$. Before its first such step its origin lies within $2Jr$ of some tile of $B$. Union bound over the possible origins and times, using both stationary preliminary marginals and the coin bound. Each insertion therefore costs at most $12J |B|(4Jr+1)^4 p_r$ in sup norm units. Take $J=\lceil\sqrt{d_*}\rceil$ and sum. This gives stretched exponential decay $C'(1+|B|)e^{-c'\sqrt{d_*}}$. That rate does not exclude weight arbitrarily close to zero. For example a measure $1_{0<E<1}e^{-1/E}dE$ has transform at most $e^{-2\sqrt n}$ by arithmetic-geometric mean and support down to zero. This is a spectral control without a Yang–Mills interpretation.

**Nonvacuity and limits.** Product Haar has (12) with one by the entropy chain rule. Each finite torus admits (1) even uniformly in $N$ for fixed $k,p$ by comparing with product Haar using the oscillation $C_k$ times the total link count. This deteriorates exponentially in the retained volume. The argument needs one successful fixed depth with a bound **uniform also in period**. No assertion that the constant stays bounded as $k\to\infty$ is intended. A discrete update chain with holding probabilities need not satisfy (9) on a diffuse space. The proof uses actual elliptic diffusion and does not obtain a whole-color scan inequality.

**Review.** The [statement-first derivation](../reviews/diffusion-independent.md) independently obtains the short-path argument and the [integrated review](../reviews/diffusion-audit.md) accepts the conditional implication. The reviewed text now specifies positive derivative orders, the minimum torus size for tiling and the initial polynomial probe class.

**Prior work and verification status.** The norm implication in (9) is the classical Gross argument. Compare [Redig, Rœlly and Ruszel](https://arxiv.org/abs/0909.4640) on short-time path expansions for interacting diffusions and [Yoshida](https://numdam.org/item/AIHPB_2001__37_2_223_0.pdf) on the relation between mixing and logarithmic Sobolev inequalities. [Piazza and Shen, Theorem 1.1](https://arxiv.org/pdf/2610.35286#page=1) concerns the two-dimensional Wilson law at each fixed coupling. The challenge here is the unbounded reach of the induced interactions after marginalization in four dimensions. The one-step construction uses the deterministic price in the [shell calculation](coarse-shield.md) and develops the [bit decomposition](../reviews/shield-bootstrap.md) and [preliminary path argument](sweep-propagation.md) for a different process. No priority claim or kernel verification. Neither (1) nor (12) is established on the required sequence.

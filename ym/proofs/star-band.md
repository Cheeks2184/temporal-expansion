# Low stochastic modes invisible at every fixed stop

**Question.** The [center barrier](../reviews/lsi-claim.md#4-an-unconditional-estimate-and-a-slow-local-test-on-the-actual-parent) can slow an actual Wilson gradient dynamics below its nominal diffusive scale. Can one observe this slowdown after the noisy blocking used in the reconstruction? A small covariance with each of a few readings would give little information about a whole growing field.

**Conditional theorem, independently audited.** There are many directions in the low stochastic spectral projection on which even the *best nonlinear predictor from all retained links* loses asymptotically all the variance. The construction works uniformly in the period. It uses compensated local functions in place of the bare star indicators. It does not assert loss on the entire low projection, or on every sum of uncompensated indicators.

## 1. Law, rates and dimension

Take defining $SU(n)$ with fixed $n\ge5$ on the untwisted periodic four-cube with $L=P_pD_N$ sites per side, physical mesh $\ell_0/D_N$, at the actual $\beta=\beta_{NpN}$. Use independent probability Haar on positive links weighted by $\exp(-\beta\sum_p s(U_p))$, where $s(Y)=1-\operatorname{ReTr}(Y)/n$. Use one face per base and unordered coordinate pair. Write $\mu$ for the normalized law. On the real gauge-invariant subspace let $\mathcal A$ be the nonnegative self-adjoint operator with form
\[
          \mathcal E(f)=\mu\sum_i|\nabla_i f|^2
\]
in the product metric from $-\operatorname{ReTr}(XY)/n$. This is minus the parent Langevin generator. At finite volume it is elliptic on the compact product before invariant restriction and has only the constants in its kernel by connectedness and strict positivity. Write $V$ for the entire retained field at fixed sufficiently fine $k<N$ and $\mathcal R f=\mathbb E[f(U)\mid V]$ for the contraction under the actual joint law. We use two properties of the pinned history.

* In the [matched convention](../reviews/lsi-claim-audit.md#3-the-star-the-four-cubes-and-the-threshold),
$\beta/\log D_N\to b=11n^2/(12\pi^2)$ uniformly in $p$.
* In the [common-seed realization](../reviews/bare-star-information.md#1-checking-the-channel-and-the-shift), conditional on the input and all seeds **except** the last independent link noises, retained links are independent. Each conditional density has bounded log oscillation, uniformly at fixed $k$. Its predictor uses parent links in a bounded physical neighborhood, of radius $O_k(1)$ in retained sites. The seeds are independent of the parent. This is a pathwise statement about the chosen realization, stronger than a bound on separate unconditional marginals.

Put $D=D_N$. For some $c,c',a>0$ and all large $N$ there is a subspace
\[
 \mathcal H_{N,p}\subset 1_{(0,D^{-a}]}(\mathcal A)L^2_{\rm inv}(\mu),
 \qquad
 \dim\mathcal H_{N,p}\ \ge\
 \sum_{j=1}^{\lfloor c\log D\rfloor}
       \binom{\lfloor c' L^4\rfloor}{j},\qquad
 \|\mathcal R|_{\mathcal H_{N,p}}\|_{2\to2}=o(1).                    \tag{1}
\]
The constants and convergence are uniform in the allowed periods. For $n\ge10$ one can take $a=2.0005$. The subspace lies in a spectral projection. It need not itself be invariant under $\mathcal A$. The exponent concerns **stochastic** time only.

## 2. A centered modification on one link

Use the [verified angular and cube inequalities](../reviews/lsi-claim.md#4-an-unconditional-estimate-and-a-slow-local-test-on-the-actual-parent). Write
\[
 \alpha=2\pi/n,\quad z=e^{i\alpha}I,\quad r=\pi-\pi/(n-2),
 \quad A=6s(z),\quad \xi=bA=11(\sin(\pi/n)/(\pi/n))^2,\quad w=e^{-\beta A}.
\]
Here $\xi>9.6$ at all the indicated ranks and $\xi>10.64$ at $n\ge10$, by monotonicity of the sinc on this interval. The open region $B$ requires principal angles of absolute value below $r$ and sum $2\pi$. Let $R_e$ multiply the positive link $e$ by $z$. Orient its six incident plaquettes to traverse $e$ forwards and write $S_e$ for the sum of their actions. Let $f_e$ be the product on these six faces of $\min(1,\beta\,d_G(U_p,B^c))$. There is $\eta\in(0,1)$ such that
\[
             s(Y)-s(z)\ge\eta\,s(z^{-1}Y)\quad(Y\in\overline B).    \tag{2}
\]
Strictness off $z$ and the positive quadratic ratio $\cos\alpha$ at $z$ give this by compactness.

For $n\ge10$ use $\eta=1/4$. Indeed put $u_i=\theta_i-\alpha$ for the angles of $Y$, so $\sum u_i=0$. The negative $u_i$ give nonnegative contributions to $\sum(\sin u_i-u_i)$, and the positive ones are at most $r-\alpha$. The ratio
$F(u)=(u-\sin u)/(1-\cos u)$ increases on $(0,\pi]$ since $2(1-\cos u)\ge u\sin u$. The lower ratio in (2) is at least $\cos\alpha-\sin\alpha\,F(r-\alpha)$. For $n=10,11$ use $r-\alpha<2.23$, $F(2.23)<.90$, $\cos\alpha>.809$, $\sin\alpha<.588$. For $12\le n\le14$ use $r-\alpha<2.45$, $F(2.45)<1.04$, $\cos\alpha>.866$, $\sin\alpha\le.5$. For $n\ge15$ use $F(\pi)=\pi/2$, $\cos\alpha>.913$ and $\sin\alpha<.407$. All decimal inequalities here use rational endpoints and follow, for example, by the alternating sine and cosine expansions through degrees 15 and 16 with the next term as remainder.

Choose $0<l<h$ with $\xi-(1-\eta)h>4$ and $h<\xi$. For $n\ge10$ take $l=8.2,h=8.4$. Otherwise $l=1,h=2$ suffice. Let $\chi$ be one on $[0,l]$, zero on $[h,\infty)$ and linear in between. Set
\[
 \begin{split}
 v_e(U)&= f_e(U)\chi(b S_e(R_e^{-1}U)),\\
 g_e(U)&=v_e(R_eU)\exp\{\beta[A+S_e(U)-S_e(R_eU)]\},\\
 d_e(U)&=v_e(U)-w g_e(U),\qquad
 \rho=\exp[-\beta(A-(1-\eta)h/b)].
 \end{split}                                                        \tag{3}
\]
These are invariant Lipschitz cylinders at each finite coupling. Substitution of $R_eU$ into the conditional integral over $U_e$ gives $\mathbb E_e d_e=0$ **at every environment** of the other links. The positive part requires $S_e\ge A$, while the subtracted part has $S_e\le h/b<A$. By the same substitution for the indicator of the positive part and (2),
\[
  \Pr_e(v_e>0)\le\rho,\qquad
  \mathbb E_e |d_e|=2\mathbb E_e v_e
      \le 2\sqrt{\rho}\,(\mathbb E_e d_e^2)^{1/2},
  \qquad D^4\rho\longrightarrow0.                                   \tag{4}
\]
The shift in (3) is essential. Rarity in the unconditional law alone would not imply (4).

Choose a collection $\mathcal I$ of at least $c'L^4$ centers with disjoint enlarged stars. For instance take one orientation and greedily exclude all bases within periodic max distance ten of each choice. This separates even the four cubes touching an exiting face. Given the noncenter links, the center links are independent, since no face uses two. Each $d_e$ now depends on just its own independent variable. Write $d_F=\prod_{e\in F}d_e$ for a nonempty subset $F\subset\mathcal I$. These functions are centered and mutually orthogonal, even conditionally, and are also orthogonal for the gradient form. For the latter assertion a common derivative link must belong to the support of the same center in both products. Any center in their symmetric difference survives untouched and integrates to zero. Disjoint derivative supports give zero directly.

## 3. Visibility of the full product span

There is a bound independent of the number of products and of their degrees,
\[
  \|\mathcal R f\|_2^2\le C_k D^4\rho\,\|f\|_2^2
     \qquad(f\in\operatorname{span}\{d_F:\varnothing\ne F\subset\mathcal I\}).
                                                                         \tag{5}
\]
To prove it, group the centers by the retained cells containing their bases. Each cell has at most $B_0=O_k(D^4)$ centers. A change anywhere in one cell can affect only a set of $O_k(1)$ last-noise outputs. Color the cells so that these output sets are disjoint within each color. A bounded number $K_k$ of colors suffices by bounded degree on the retained periodic grid, even with wrapping. Split $f$ orthogonally into $K_k$ groups by the first color met by each nonempty product.

For a given group reveal, in addition to $V$, all links other than the centers of that color, and the common seeds of §1. This can only increase the projected $L^2$ norm. Conditional on this extra information alone, the cells of the color have independent inputs. The last observations are a product of independent cell channels and irrelevant outputs. On a cell, all conditional output likelihoods at a given observation differ by ratios bounded by $L_k<\infty$, since only boundedly many last-noise factors vary. The input law here is the conditional parent law before revealing any last observations.

For a linear combination $u$ of nonempty products within the cell, (4), conditional independence, orthogonality and Cauchy–Schwarz give
\[
  \mathbb E|u|\le
   \Big[\sum_{j\ge1}\binom{B_0}{j}(4\rho)^j\Big]^{1/2}\|u\|_2.
\]
Any posterior mean of $u$ is bounded by $L_k\mathbb E|u|$. The cell operator thus has norm at most
$L_k[(1+4\rho)^{B_0}-1]^{1/2}=O_k((D^4\rho)^{1/2})$ on this centered space, and is a contraction on the whole cell.

Every term of the chosen group uses at least one cell. Decompose by the **set of occupied cells**. Different sets give orthogonal tensors also after projection, since centered inputs have centered outputs and constants remain constant. Each nonempty tensor subspace has projected norm at most the stated single-cell factor by tensorization. This remains true if some local products vanish at the revealed exterior. Integrate, forget the extra information, then sum the groups using Cauchy–Schwarz with the bounded number of colors. This proves (5). Revealing a different exterior for each group is legitimate because the comparison was made separately before summing.

## 4. Gradient cost of products

We use the [mixed-mark estimate](../reviews/lsi-claim-audit.md#2-mixed-marks-and-the-pressure-ratio-12) with distinct tilts, writing $d_0=2n^2$ for the real matrix dimension. For arbitrary $0\le u_p<1$ on distinct faces,
\[
 \mu\exp\Big(\sum_p u_p\beta s(U_p)\Big)
      \le \prod_p(1-u_p)^{-d_0/2}.                                    \tag{6}
\]
Indeed the Gaussian Fourier comparison for a temporal mark costs its own $(1-u_p)^{-d_0/2}$. The spatial marks on a given slice are replicated over the whole transfer direction, then the Schatten exponent cancels the replication. Induct on the number of directions used by the marks exactly as in the common-tilt proof. This distinction matters here to avoid a growing power of $\beta$ for each factor.

For $j=|F|=O(\log D)$, uniformly in $F$,
\[
                     \mu d_F^2\ge \tfrac12 w^j.                      \tag{7}
\]
Shift all the centers in $F$ simultaneously, restricting the unshifted integral to the event that all $6j$ faces are in a sufficiently small fixed neighborhood of identity. The shifted $v_e$ are exactly one there for large $\beta$ and the shifted $g_e$ vanish. The ratio of shifted to unshifted densities is at least $w^j$ there. In fact
$s(z)+s(Y)-s(zY)=s(z)s(Y)-\sin\alpha\,\operatorname{ImTr}(Y)/n\ge0$
near identity, by tracelessness of the local logarithm and quadratic versus cubic order. This neighborhood has probability at least $1/2$ simultaneously by a union bound and (6) at $u=1/2$.

For the upper estimate, write $\Gamma f=\sum_i|\nabla_i f|^2$. The distinguished factor in a derivative is one $e\in F$. Eliminate all undifferentiated squares by a change of variables. For each other center $i$ expand $d_i^2=v_i^2+w^2g_i^2$. In the first term shift $U$ to $R_iU$, paying at most $w\exp((1-\eta)\beta S_i(U))$ on the support by (2). In the second term the bound without shifting is at most $\rho$ times the same expression by (3). These changes leave all other local factors and the distinguished cubes untouched. Thus
\[
 \mu\big[(\Gamma d_e)d_{F\setminus\{e\}}^2\big]\le
  (2w)^{j-1}\mu\left[(\Gamma d_e)
  \exp\Big((1-\eta)\beta\sum_{i\in F\setminus\{e\}} S_i\Big)\right].      \tag{8}
\]
Use the empty product one. To bound the distinguished factor there are three contributions, all with squared derivative prefactor at most $C_n\beta^2$ before any exponential.

1. The derivative of $f_e$ needs an exit collar on one of six faces. The [four-cube bound](../reviews/lsi-claim.md#4-an-unconditional-estimate-and-a-slow-local-test-on-the-actual-parent) gives total action at least $A+(m_n+4J_n)/n-O_n(1/\beta)$ on its 22 faces, with the positive constants defined there.
2. Differentiating $\chi$ in $v_e$ needs $S_e\ge A+\eta l/b$ by (2).
3. The gradient of the subtracted term satisfies $\Gamma(wg_e)\le C_n\beta^2\rho w\exp((1-\eta)\beta S_e)$ by differentiation on its support and (2). This includes derivatives of the shifted cutoff, which are bounded before the exponential.

For the first two events use (6) with $u=1-1/\beta$ on the distinguished faces and $1-\eta$ on all the other marked faces. For the third use $1-\eta$ everywhere. Combining (7)–(8), with a constant $K_n>1$ independent of the degree, gives
\[
 \frac{\mathcal E(d_F)}{\mu d_F^2}
 \le jK_n^j\beta^{11d_0+2}
       \left[e^{-\beta(m_n+4J_n)/n}+e^{-\beta\eta l/b}+\rho\right].
                                                                         \tag{9}
\]
The two orthogonalities extend the maximum of this bound to the corresponding span. No gradient of a conditional probability or of the output channel is taken.

## 5. Passing to an actual spectral subspace

Put $a_*=\min\{b(m_n+4J_n)/n,\eta l,\xi-(1-\eta)h\}>0$. For $n\ge10$ the [audited elementary bounds](../reviews/lsi-claim-audit.md#3-the-star-the-four-cubes-and-the-threshold) give
\[
 b(m_n+4J_n)/n>237.05/(12\pi^2)>2.0014,\quad
 \eta l=2.05,\quad \xi-(1-\eta)h>4.34.
\]
Take any $0<a<a_*$ and choose $c>0$ so $a+c\log K_n<a_*$. On the trial span of degrees $1$ through $\lfloor c\log D\rfloor$, (9) is at most $D^{-a-\sigma}$ for some $\sigma>0$ at all large $N$. Put $P=1_{(0,D^{-a}]}(\mathcal A)$. The form spectral theorem and exact centering imply
\[
                 \|(1-P)f\|_2\le D^{-\sigma/2}\|f\|_2 .
\]
Thus $P$ is injective on the trial span, and on its image
\[
 \|\mathcal R Pf\|_2\le
   \frac{C_k^{1/2}(D^4\rho)^{1/2}+D^{-\sigma/2}}
        {(1-D^{-\sigma})^{1/2}}\|Pf\|_2 .
\]
This proves (1), including the rank from (7). At fixed physical volume this lower bound on dimension grows faster than every fixed power of $D$. All conclusions hold along the stated ordered limits without extracting a special subsequence of periods.

**Scope and comparison.** [Eriksson, Theorem 1.3 and §5](https://airr.science/papers/ARR-2026-1EK8XY3VEJ9J78K0/versions/v1/) motivates the single-link barrier. The [earlier independent analysis](../reviews/bare-star-information.md#4-additional-result-for-all-periods--a-residual-variance-bound) uses a truncated shift to control residual variance. Here the test itself is compensated, which permits the conditional tensor estimate for *every degree* and the uniform spectral conclusion for logarithmic degrees. The result gives neither a uniform gradient bound for the retained law nor a comparison between $\mathcal A$ and the physical Hamiltonian. The retained [entropy test](entropy-volume.md) is still open. No claim of formal verification or priority.

**Review and replay.** The [statement-first investigation](../reviews/star-band-independent.md) gives an independent spectral calculation and a proposed sharper rate. The [integrated audit](../reviews/star-band-audit.md) accepts (1)–(9) here and illustrates why this inference does not identify individual eigenvectors. The [finite regression](../experiments/star_tensor.py) checks the centered-product Gram matrix in a two-cell model with nonseparable observations within cells. Run `python3 ym/experiments/star_tensor.py` from the repository root. The script bounds the posterior density ratio against its input law directly, which is the consequence of the channel oscillation bound used in §3. Its exact rational checks concern that probability example alone.

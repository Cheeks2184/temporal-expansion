# Growing spatial interaction range and Wilson slice affinity

**Independent challenge, 16 December 2026.** The claim holds assuming (1) in [the local Maxwell comparison](../proofs/maxwell-local.md). I was given the proposed conclusion and the transverse symbol, without a proof. The input reviewed here is the statement in the draft with SHA-256 `631a088d593afda5a78a807c87f83c268cec9af53ac0feb9a4b8af9277c6ab8e`. I assume its growing-box TV estimate. This is an analytic argument for review, with no independent certification of that input or claim of priority.

Use the same fixed faithful compact matrix group of positive Lie dimension, product probability Haar (one orientation), plaquette cost $1-\operatorname{ReTr}U/d$, coupling $\beta$, and four periodic lengths at least $M$, $2\le M\le\beta^{1/32}$. Use the whole three-dimensional link marginal $W$ at time zero. Write $Q$ for any trial probability with strictly positive a.e. Haar density and whose conditional law of each single link given **all** the others is measurable in the others within radius $R\ge0$. Use lattice units, e.g. periodic graph distance between initial vertices. Using endpoint, midpoint or line-graph distances changes only harmless packing constants. All constants below are independent of the trial, lengths and range.

Put $T=(M/\log\beta)^{1/4}$ and $L=\max(L_0,\lceil R+1\rceil)$ with a fixed large integer $L_0$. For integers $C_0 L\le k\le M/4$ and large $\beta$, we obtain
\[
 \mathcal A(W,Q)=\int\sqrt{dW\,dQ}
 \ \le\ \exp[-c(k/L)^3]+ C_G k/T.                              \tag{1}
\]
If $(R+1)^4\log\beta=o(M)$, equivalently $L/T\to0$, then $\sup_Q\mathcal A(W,Q)\to0$ as $\beta\to\infty$. Take $k=\lfloor\sqrt{LT}\rfloor$, or take $k$ of order $L(1+\log(T/L))^{1/3}$ with a sufficiently large constant for an upper bound of order $(L/T)(1+\log(T/L))^{1/3}$. Both choices eventually fit, even for arbitrarily slow divergence of $T/L$.

The key is to vary a whole planar curl in each block. Two such variations a distance comparable to their size apart have a precision coupling bounded away from zero at **every** large block size. Testing isolated links could lose powers of the range.

## 1. The actual precision on an open patch

Take a spatial $k$-cube $D$ and a spanning tree consisting of all direction-3 links and a tree in the bottom plane. All horizontal links above that plane are chords. Extend to one tree of the four-dimensional box with the same root in $D$. Work first in a single orthonormal Lie color. On $\mathbb Z^3$, write $S$ for the positive nearest-neighbor Laplacian acting on the basepoint of each component, with symbol $s=\sum_{i=1}^3|e^{ip_i}-1|^2$. Set $f(s)=\sqrt{s(s+4)}$, $K=f(S)$, and $C=1/f(S)$ as a Fourier quadratic form.

A finite spatial cycle current $j$ on $D$, extended by zero, has variance $\langle j,Cj\rangle$ under the comparison law. Indeed write $j=d_1^*b$ with a finite face filling on the time slice. In four-dimensional Fourier space the projection onto exact two-forms is $d_1 d_1^*/|\xi|^2$ a.e., by the exterior product identity, with $\xi_i=e^{ip_i}-1$. Pairing against $b$ and integrating out the time frequency gives
\[
 \int_{-\pi}^{\pi}\frac{dq}{2\pi(s+2-2\cos q)}
   =\frac1{\sqrt{s(s+4)}} .
\]
The equality follows by the tangent half-angle substitution and the singularity at spatial zero is integrable. Fundamental cycles form a basis of the cycle space and the covariance in that basis is strictly positive.

Write $H_D$ for the **inverse of the marginal chord covariance**. Identify a chord direction $u$ with its zero extension on the tree and outside $D$. If $B$ has the fundamental cycles as columns, $B^*u$ is exactly the chord vector of $u$. The quadratic variational formula for $(B^*CB)^{-1}$ therefore gives
\[
 \langle u,H_Du\rangle
 =\sup_{j\ \mathrm{cycle\ on}\ D}
     (2\langle u,j\rangle-\langle j,Cj\rangle)
 \le \langle u,Ku\rangle.                                            \tag{2}
\]
Here and below $K$ on chord vectors denotes compression by zero extension. The upper bound is completion of the square frequency by frequency. Replacing the left side by the right side without a lower estimate would ignore the exterior.

For divergence-free $u$ supported at distance at least $n+2$ from the boundary,
\[
 0\le \langle u,(K-H_D)u\rangle\le C_* n^{-2}\langle u,Cu\rangle.     \tag{3}
\]
In fact, $f$ on $[0,12]$ admits a real polynomial $p_n$ of degree $n$ with uniform error $O(1/n)$. The even periodic function $f(6(1-\cos\theta))$ is smooth on $[0,\pi]$ with one-sided derivatives at zero. Integrating its cosine coefficients twice by parts gives $O(m^{-2})$, and truncation gives the claimed polynomial. Use $j=p_n(S)u$ in (2). This is a cycle in $D$ because differences commute with $S$ and propagation is at most $n$. Its loss from the upper bound is exactly $\langle(K-p_n(S))u,C(K-p_n(S))u\rangle$, proving (3). The test current may use tree links.

## 2. A scale-independent cross term

Fix a smooth nonnegative nonzero $b$ compactly supported in $(0,1)$. Let $b_L(m)=b(m/L)$, $\psi(x)=\prod_{i=1}^3 b_L(x_i)$, and $D_i$ be forward differences. Use
\[
 u=(D_2^*\psi,-D_1^*\psi,0),\qquad v=\tau_{4L e_3}u.
\]
These are divergence-free, and their translates away from the bottom plane vanish on the tree. First and second difference estimates give
\[
 \|u\|^2\le C_* L,\quad \langle u,Su\rangle\le C_*/L,\quad
 \langle u,Cu\rangle\le C_* L^2.                                    \tag{4}
\]
For the last bound, $|\widehat u|^2=s_\perp |\widehat\psi|^2$, where $s_\perp$ is the first two terms of $s$, and $s_\perp/f(s)\le\sqrt{s}/2$. Apply Cauchy–Schwarz to $\|\psi\|=O(L^{3/2})$ and $\|S^{1/2}\psi\|=O(L^{1/2})$.

I claim $\langle u,Kv\rangle\le-c_0<0$ uniformly in $L\ge L_0$. Use
\[
 f(s)=s+2-\frac1\pi\int_0^4\frac{\sqrt{t(4-t)}}{s+t}\,dt,
\]
obtained by setting $t=2-2\cos\theta$ and using the preceding one-dimensional integral. The local part has zero cross term. Fourier transform horizontally with $p=(p_1,p_2)$ and put $a_L(p)=\widehat b_L(p_1)\widehat b_L(p_2)$ using unnormalized sums. The resolvent pairing equals
\[
 \int_{[-\pi,\pi]^2} s_\perp |a_L(p)|^2
 \sum_{z,w} b_L(z)b_L(w)
 \frac{e^{-\kappa |4L+w-z|}}{2\sinh\kappa}\,\frac{d^2p}{(2\pi)^2},
 \qquad 2\cosh\kappa=2+s_\perp+t .
\]
The kernel solves the one-dimensional difference equation with unit source. The entire integrand is nonnegative, which prevents cancellation from untested frequencies. Restrict $t\in[L^{-2},2L^{-2}]$ and both $p_i\in[1/(4L),1/(2L)]$. There $s_\perp\gtrsim L^{-2}$, $|a_L|^2\gtrsim L^4$ by taking real parts of each factor, $\sum b_L\gtrsim L$, and $\kappa\asymp L^{-1}$ so the kernel is at least $cL$. The horizontal integration area is of order $L^{-2}$ and the weighted $t$ interval has mass of order $L^{-3}$. Multiplying gives a positive constant, proving the claim.

Set $n=\lceil A L\rceil$ for a fixed sufficiently large $A$. Place both supports at least $n+2$ inside the patch. By positivity of $K-H_D$ in (2), its cross term is bounded by the geometric mean of the two losses in (3), hence by $C_*/A^2$ using (4). Thus
\[
                      |\langle u,H_D v\rangle|\ge c_0/2.             \tag{5}
\]

## 3. Many pairs with no independence assumption on Maxwell

Pack $N\ge c(k/L)^3$ such pairs in the patch, for example one per disjoint cube of side $(2\lceil A\rceil+20)L$ with the pair centered inside, increasing $C_0$ if needed. The first supports form a set of links $X$ and the second supports a set $Y$. Their mutual distance exceeds $R$, all their $R$-neighborhoods are internal, and distinct individual supports are separated by more than one lattice step. The torus cannot shorten any relevant distance across this interior patch.

Use $u_i$ and $v_i$ in one common color as coordinate directions, completing bases separately in the chord variables of $X$ and $Y$. The directions need not be unit vectors. Condition on every other coordinate, including the remaining coordinates of those two bases. The $2N$ free coefficients have Gaussian conditional precision
\[
 J=\begin{pmatrix}P & B_1\\B_1^* & Q_1\end{pmatrix}>0,
\]
the restriction of the full precision by congruence to these columns. It is independent of the conditioning values. By (5), $\|B_1\|_F^2\ge N c_0^2/4$. Also $J\preceq C_* I$ uniformly. Indeed for a combination $w$ with coefficients $a$, disjointness and (4) give $\|w\|^2\le C_*L\|a\|^2$ and $\langle w,Sw\rangle\le C_* L^{-1}\|a\|^2$. Now apply (2), $f(s)\le4\sqrt{s}$ and Cauchy–Schwarz. Consequently $D_0=P^{-1/2}B_1 Q_1^{-1/2}$ has singular values below one by the Schur complement, with
\[
 \|D_0\|_F^2\ge \|B_1\|_F^2/(\|P\|\,\|Q_1\|)\ge c N .
\]

For any mean and any product density across the two sets of coefficients, the Gaussian affinity is at most
\[
 \det(I-D_0^*D_0)^{1/8}\le \exp(-\|D_0\|_F^2/8).                   \tag{6}
\]
To verify this, center and whiten the two diagonal precision blocks separately. Regard the square root $g(x,y)$ of the resulting Gaussian density as a Hilbert–Schmidt kernel. Its overlap with a pair of unit vectors is at most the operator norm, whose fourth power is bounded by
\[
 \operatorname{tr}((gg^*)^2)
 =\int g(x,y)g(x',y)g(x',y')g(x,y')\,dx\,dx'\,dy\,dy'
 =\det(I-D_0^*D_0)^{1/2}.
\]
In the integral change both duplicate pairs to orthonormal sums and differences. The sums have precision with diagonal $I$ and cross block $D_0$, the differences have identity precision, and the four prefactors together contribute the determinant to power one besides the powers of $2\pi$. This proves (6). Multiplying presumed independent pair penalties would have no justification.

## 4. Transfer to arbitrary positive trials

First marginalize to the **raw** spatial patch. For each link of $X$ its full conditional still applies by the tower property, since all neighbors are retained. Let $Z$ be the other patch links outside $X\cup Y$. Then $X$ and $Y$ are conditionally independent under the trial given $Z$. Indeed for the positive a.e. patch density $q$, the ratio
\[
                  q(x,y,z)/q(x,y',z)
\]
is a.e. unchanged by resampling any one coordinate of $x$ from Haar. Factor each density into its one-link conditional density (independent of $y$) and its other-link marginal, and cancel the equal factors. Positivity makes all these a.e. statements valid for product Haar. Finitely many replacements and Fubini give equality for almost every pair $x,x'$, the cross-product identity. Integration in $x',y'$ gives the asserted factorization.

Keep the raw tree variables. Conditional on them, passing to tree-gauged chords is a separate left and right translation of each original chord. The tree belongs to $Z$, so the conditional independence survives. Under Wilson the raw tree links are independent product Haar, independent of the tree-gauged chords. In fact root-fixed vertex gauges preserve the patch marginal, leave gauged chords unchanged and act transitively on tree values. Averaging with independent Haar vertex gauges gives product Haar on tree values by recursion from the root. This argument uses only Wilson symmetry. Discarding tree values in the trial could mix product laws and spoil the proof.

Map chords to the scaled logarithms of the Maxwell statement, sending failures to a cemetery point. The successful part of the trial is a subprobability with density in tree Haar times Euclidean coordinates. On that part, conditional independence given the remaining links survives because chart restrictions and changes of variables act separately on $X,Y,Z$ with the tree held fixed. After the two separate linear basis changes in §3, conditioning also on the additional coordinates within each side leaves a product law of the free coefficients. No smoothness of the trial interaction is used.

Denote the two pushed-forward measures by $W',Q'$ and the product of tree Haar with the full comparison Gaussian by $\Gamma$. By the assumed estimate,
\[
                  \operatorname{TV}(W',\Gamma)\le C_G(k/T)^2 .
\]
Even if a four-dimensional failure mark discards more than the spatial readout, a maximal coupling agrees on the entire successful matched output and therefore on its spatial chords. The tree variables can then be attached independently. There is no need to approximate Wilson conditionals at individual boundary data.

The affinity increases under projection by Cauchy–Schwarz. The $L^2$ distance of square roots is at most $\sqrt{2\operatorname{TV}}$ with the supremum-over-events convention. Thus
\[
 \mathcal A(W,Q)\le \mathcal A(W',Q')
 \le \mathcal A(\Gamma,Q')+ C_G k/T
 \le e^{-cN}+C_G k/T .
\]
In the last step the cemetery point contributes zero. Disintegrate the successful part over every conditioned coordinate in §3 and the raw tree, use (6) uniformly in the Gaussian mean, then bound the affinity of the conditioning marginals by one. This proves (1).

## Endpoints, objections and scope

* The conclusion is uniform over trials, including inhomogeneous and gauge-breaking ones. The proof also gives $\operatorname{TV}(W,Q)\to1$ since $\int\min(dW,dQ)\le\mathcal A(W,Q)$. Fixed range including zero is covered. When $R+1$ is comparable to $T$, this input and argument no longer provide both a diverging packing and vanishing TV error. I do not claim a sharp transition there. At a radius covering the slice the strictly positive Wilson marginal itself is admissible and has affinity one.
* If zeros are allowed, one-link locality alone need not give the conditional block factorization. Two far-apart adjacent pairs can be constrained to have the same common fair bit on all four links, using a Haar half-set for the bit and conditional independent draws within each half. Each link can read the bit from its partner while the two pairs are dependent given an independent exterior. This only refutes that proof step. Also, a mixture of local densities or the marginal of auxiliary fields need not retain one-link locality.
* This is a weak-coupling ultraviolet obstruction for a single periodic time slice. It bounds overlap with normalized amplitudes whose squared moduli are admissible trials, even with arbitrary phases, by the triangle inequality against $\sqrt{dW/d\mathrm{Haar}}$. It does not identify that square root with a vacuum eigenfunction. The massless Gaussian comparison itself has the obstruction. A decoupled sector cannot be ruled out by these tests, and no phase selection, reflection reconstruction, excited spectral bound, physical time gap or control of opposite-slice information follows. On logarithmic inverse-spacing tuning the tested lengths in physical units shrink to zero.

**Prior art and dependence.** [Besag (1974)](https://doi.org/10.1111/j.2517-6161.1974.tb00999.x) gives background on one-site specifications and spatial Markov models. [Lodhia, Sheffield, Sun and Watson, Theorem 7.1](https://arxiv.org/pdf/1407.5598#page=37) treats the related continuum fractional Gaussian trace. [Adesso and Illuminati, Eq. (46)](https://arxiv.org/pdf/quant-ph/0701221#page=13) gives the Gaussian purity determinant in covariance conventions. These are context. The a.e. factorization, lattice precision, finite-patch error and square-root kernel calculation above are derived directly. No result about the optimal Wilson range is imported.

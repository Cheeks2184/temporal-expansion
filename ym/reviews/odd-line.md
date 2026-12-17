# Odd cell observables on a periodic line

16 December 2026. Independent statement-first research review. I received the proposed Schatten inequality and the even-circle assertion before a proof. I read the active charter, state, roadmap, ledger and the [spatial information argument](log-period-independent.md#2-a-spatial-reflection-estimate-without-spatial-mixing) on a tree initially at `1fdabd311097925e550e5f8eafec725a5e4f9efe`. I also checked the [conditional-slice objection](conditional-slices.md). The arguments below are analytic. No Lean replay or empirical Wilson estimate is claimed.

**Verdict.** Both assertions hold for real sources and an ordinary transfer with the gluing law below. In fact all real source sizes are allowed. An elementary proof gives $C=5/2$ for even cell count and $C=15/2$ for arbitrary count. A known sharp operator theorem improves these to $3/2$ and $9/2$. The odd-count extension uses a weighted **even** moment. The direct odd Schatten domination fails even with a positive semidefinite majorant and real skew insertion. These are finite-line results, with no claim of novelty for the operator theorem or of a physical gap.

## 1. Independent singular-vector proof

For $2\le p<\infty$ take $S,A$ in Schatten class $p$ with $S\ge0$, $A^*=-A$ and $t\in\mathbb R$. The proposed bound for $S\ne0$ is
\[
 \|S+tA\|_p\le\|S\|_p+2t^2\|A\|_p^2/\|S\|_p.
\]
Write $B=S+tA$. Take any finite list of positive singular values $b_i$ with orthonormal left and right systems $u_i,v_i$. Put $w_i=(u_i+v_i)/2$, $z_i=(u_i-v_i)/2$. The map $W:e_i\mapsto w_i$ is an average of two isometries and $\|w_i\|^2+\|z_i\|^2=1$. Taking real parts,
\[
 b_i=\langle w_i,S w_i\rangle-\langle z_i,S z_i\rangle
            +2t\operatorname{Re}\langle z_i,A w_i\rangle
 \le \|w_i\|\,\|S w_i\|+2|t|\,\|z_i\|\,\|A w_i\|.
\]
Thus $b_i^2\le\|S w_i\|^2+4t^2\|A w_i\|^2$. For $D=S,A$, scalar Jensen on $W^*D^*DW$ gives
\[
 \sum_i\|D w_i\|^p\le \operatorname{Tr}(W^*D^*DW)^{p/2}
      =\|DW\|_p^p\le\|D\|_p^p.
\]
Minkowski in $\ell^{p/2}$ and exhaustion give
\[
 \|S+tA\|_p^2\le\|S\|_p^2+4t^2\|A\|_p^2.                         \tag{1}
\]
The tangent bound for the square root at $\|S\|_p^2>0$ proves the requested estimate. No invertibility or common eigenbasis is used.

**Established stronger result.** Bhatia and Zhan, [*Norm inequalities for operators with positive real part*, J. Operator Theory 50 (2003), Theorem 1.1, Eq. (1.8)](https://www.theta.ro/jot/archive/2003-050-001/2003-050-001-003.pdf#page=2), give (1) with $2^{1-2/p}$ in place of $4$. Their Hermitian imaginary part here is $-itA$. Their introduction also records Fack's earlier coefficient $2$. I use $K=4$ for the independent proof or $K=2$ with the published result. The latter is optimal uniformly as $p\to\infty$. Indeed take $S=\operatorname{diag}(1,0)$ and $A_{12}=-A_{21}=1$ with zero diagonal. The singular values are $(\sqrt{1+4t^2}\pm1)/2$, so the squared norm is $1+2t^2+o(t^2)$ while $\|A\|_p^2=2^{2/p}$.

The range and sign matter. For $1\le p<2$, $S=\operatorname{diag}(1,0)$, $A=\operatorname{diag}(0,i)$ give an increment of order $|t|^p$. For indefinite $S=\operatorname{diag}(1,-1)$ and the real skew matrix above the singular values are $|1\pm t|$. The relative increment near zero is $(p-1)t^2/2+o(t^2)$, defeating the proposed coefficient for $p>5$.

## 2. Transfer law and even count

Use a common slice space with reference measure $dx$. Let $M(x,y;d\omega)$ be a nonnegative open-cell weight including any boundary half weights, with mass $S(x,y)$. Reversal sends the weight to $M(y,x;d\omega)$, including inversion of reversed links. The ordinary circle law is proportional to
\[
 \prod_{j=1}^n dx_j\,M(x_j,x_{j+1};d\omega_j),\qquad x_{n+1}=x_1,
 \qquad Z=\operatorname{Tr} S^n\in(0,\infty).
\]
Require $S\ge0$ **as an operator** as well. The proof first takes square-integrable kernels and $n\ge2$, which include finite matrices and fixed finite Wilson lattices. Cyclic integration equals the trace by splitting into two Hilbert–Schmidt chains. An extension beyond square integrability is given below. The cells may share their endpoints. All further dependence must be represented in the gluing. There is no twist or signed sector projector at the closing cut.

Let $F_j$ be real, measurable, bounded by one in modulus and odd under its own cell reversal, with endpoints included in its arguments. Define $A_j(x,y)=\int F_j\,dM(x,y)$. Then $A_j^*=-A_j$ and $|A_j(x,y)|\le S(x,y)$. No relation among the different functions is needed. For any real $s$, convexity on $[-1,1]$ gives the nonnegative majorant
\[
 e^{sF}\le\cosh s+F\sinh s.
\]
Thus the exponential moment is at most $Z^{-1}\operatorname{Tr}\prod_j B_j$ in cyclic order, with
$B_j=\cosh(s_j) S+\sinh(s_j) A_j$.
This comparison is inside the path integral. No order comparison of non-self-adjoint operators is intended.

When $n$ is even, opening $\operatorname{Tr}(A_j^*A_j)^{n/2}$ around the cycle and taking absolute values gives $\|A_j\|_n^n\le Z=\|S\|_n^n$. By (1) with coefficient $K$,
\[
 \|B_j\|_n\le Z^{1/n}\cosh s_j\sqrt{1+K\tanh^2 s_j}
        \le Z^{1/n} e^{C_0s_j^2},\qquad C_0=(1+K)/2.              \tag{2}
\]
Here $\log\cosh s\le s^2/2$ and $|\tanh s|\le|s|$. Schatten Hölder with $n$ equal exponents cancels $Z$ exactly. This proves
\[
 \log\mathbb E\exp\!\left(\sum_j s_j F_j\right)
             \le C_0\sum_j s_j^2.                                 \tag{3}
\]
The alternating adjoint trace is the transfer version of reflected dissemination in a [chessboard estimate, Biskup, §5.3, Theorem 5.8](https://www.math.ucla.edu/~biskup/PDFs/private/2008-2010/Biskup-LNM08.pdf#page=50). The quadratic single-factor estimate uses the extra skew symmetry and operator sign.

## 3. Arbitrary count and a remainder in lattice steps

Take an $m$-step circle, $m\ge2$, with a nonnegative symmetric Hilbert–Schmidt one-step kernel $T\ge0$ and $Z=\operatorname{Tr}T^m>0$. Take disjoint interiors of cells of a common width $u\ge1$ in steps, with $S=T^u$ and the open-cell reversal law above. Gaps need not be equal. For the original odd count use $T=S$, $u=1$, $m=n$. One cell alone is handled directly by reversal, which gives mean zero and hence a bound $\log\cosh s\le s^2/2$. This also applies to a separately defined reversible one-cell loop with finite positive mass.

For two or more cells put
\[
 r=2\lfloor m/(2u)\rfloor\ge2,\qquad d=m-ru\in[0,2u),\qquad
 D=T^{d/(2r)} .
\]
Take $T^0=I$ even on null modes. For each skew insertion $A$,
\[
 \|DAD\|_r^r\le \operatorname{Tr}(T^d |A|^r)\le Z,
 \qquad \|DSD\|_r^r=Z.                                           \tag{4}
\]
For the second inequality $|A|^r=(A^*A)^{r/2}$. Its cyclic integral against $T^d$ is dominated by the one with $r$ ordinary $u$-step cells and $d$ ordinary spare steps. Only **integer** powers require nonnegative kernels.

For the first inequality, normality gives $A=|A|^{1/2}U|A|^{1/2}$ with $U$ a contraction. Schatten Hölder gives $\|DAD\|_r\le\|D|A|^{1/2}\|_{2r}^2$. The remaining estimate is the trace case of [Araki–Lieb–Thirring](https://doi.org/10.1007/BF01045887). Here is a short verification. In finite dimensions interpolate $H(z)=T^{dz/2}|A|^{rz/2}$ on $0\le\Re z\le1$. On the left the operator norm is at most one. On the right the Hilbert–Schmidt norm is $\|T^{d/2}|A|^{r/2}\|_2$. Zero eigenvalues may be omitted on the corresponding supports. At $\theta=1/r$ the $2r$ norm is bounded by this last norm to power $1/r$. Indeed for left and right singular vectors $a_i,b_i$ of $H(\theta)$ apply scalar three-lines to
\[
 \sum_i c_i^{1-z/2}\langle a_i,H(z)b_i\rangle,\qquad
 c_i>0,\quad\sum_i c_i=1,
\]
using the inner product linear in its second slot. The boundary estimates are the triangle inequality and Cauchy–Schwarz. Maximize at $\theta$ by taking $c_i$ proportional to the $2r$ powers of the nonzero singular values. Raising to $2r$ proves (4). For $d>0$ truncate the spectra of $T$ and $|A|$ separately. Their positive powers converge in operator norm, $|A|^{r/2}$ converges in Hilbert–Schmidt norm, and finite singular-value sums pass to the limit. For $d=0$ the first inequality in (4) is equality.

Color the cells in cyclic order with at most three colors so neighbors differ. In one color with $k$ marked cells, successive free gaps $g_i$ in steps satisfy $g_i\ge u>d/r$, including across the seam. For a singleton there is at least one other unmarked cell. Set all sources outside that color to zero. In the numerator regroup the factors as
\[
 \operatorname{Tr}\prod_{i=1}^k B_i T^{g_i}
       =\operatorname{Tr}\prod_{i=1}^k (D B_i D)T^{g_i-d/r}.
\]
This is cyclicity and the spectral power law. By (4), (2) applies to the padded factor with exponent $r$ and cost $Z^{1/r}e^{C_0s_i^2}$. The free powers have Schatten exponents $m/(g_i-d/r)$ and norms $Z^{(g_i-d/r)/m}$. Since
\[
 k/r+\sum_i(g_i-d/r)/m=1,
\]
Hölder proves (3) for one color. Ordinary probability Hölder over $q\le3$ colors with sources $qs_j$ proves (3) for the whole line with $C=qC_0$. There is no ratio of traces at different periods. In particular, for odd $n\ge3$ the padded moment uses $r=n-1$, $d=1$. This symmetric padding is related to the [single free interval in the logarithmic-period proof](../proofs/log-period.md#3-packing-a-line-of-differences-and-repeating-a-correlation). The exponent accounting here is per marked cell.

**Kernel regularity.** For the homogeneous $n$-cell question it suffices that the nonnegative kernel on a standard probability space define a bounded positive operator and that the cyclic mass be finite and positive. For even $n=2h$ the mass is $\|S^h\|_2^2$ by Tonelli. For odd $n=2h+1\ge3$, truncate the nonnegative kernel of $S^h$ from above at height $l$, writing $Q_l$. Then $Q_l\to S^h$ strongly by domination on absolute values. The squared Hilbert–Schmidt norm of $S^{1/2}Q_l$ is the three-kernel integral $Q_l S Q_l$ around the circle, by integrating the quadratic form column by column. It increases to the cyclic mass. The same formula for differences and dominated convergence make these products Cauchy in Hilbert–Schmidt norm. Their limit is $S^{h+1/2}$, proving $Z=\operatorname{Tr}S^n$. Now compress $S,A_j$ onto increasing finite partitions generating the slice sigma field. The compressed kernels are rectangle averages, with the same signs, skew symmetry and domination. They converge almost everywhere by conditional expectation convergence since the kernels are integrable. The compressed denominators converge by Schatten-$n$ convergence of the compressions of $S$. Fatou on the **nonnegative chord** numerator, whose adjacent endpoints are distinct variables, gives the asserted upper bound on the original circle. This argument needs no odd Schatten norm convergence of $A_j$.

## 4. Adversarial checks

* **Direct odd domination fails even in the restricted class.** Fix any odd $p\ge3$ and an odd cycle of length $l>p$ with adjacency matrix $H$. Put $a=2\cos(\pi/l)$, $P=aI+H$, $Q=aI-H$. The Fourier eigenvalues of $H$ are $2\cos(2\pi j/l)$, so $P\ge0$ and $Q$ has a negative eigenvalue. Odd closed walks of length at most $p$ do not occur. Hence $\operatorname{Tr} Q^p=\operatorname{Tr} P^p$ by binomial expansion, whereas $\|Q\|_p^p>\|P\|_p^p$. With $J$ the two-by-two real skew matrix from §1 and $E$ the two-by-two all-ones matrix, use $A=J\otimes Q^{\otimes k}$, $S=E\otimes P^{\otimes k}$. Then $S\ge0$, $|A_{xy}|\le S_{xy}$, $A^*=-A$, and the norm ratio $2^{1/p-1}(\|Q\|_p/\|P\|_p)^k$ diverges. The endpoint function $A_{xy}/S_{xy}$, zero on vanishing entries, realizes the insertion. Adding $\epsilon(I+\mathbf 1\mathbf 1^*)$ to $S$ gives strict positivity, with arbitrarily small change in the ratio at each fixed $k$. Inequality (3) still holds by §3. For the unrestricted classical problem see [pointwise domination and the Simon–Peller results](https://www.cambridge.org/core/journals/canadian-mathematical-bulletin/article/lorentzschatten-classes-and-pointwise-domination-of-matrices/7D70D3625DAACA29081F1B140F7F10B0).
* **Entrywise positivity alone fails.** On signs $x=\pm1$ take the deterministic flip and even $n$. For $F_j=(x_j-x_{j+1})/2$ and alternating sources of modulus $t$, the moment is $\cosh(nt)$. Its log has curvature $n^2$ at zero. Mixing in independent refresh with probability $n^{-2}$ gives a strictly positive reversible kernel. The no-refresh paths still have total probability at least $(1-n^{-2})^n$ since the normalizing trace is at most two. The negative eigenvalue persists. Conversely, dropping oddness while retaining centering fails by using the identity transfer, $F_j=(x_j+x_{j+1})/2$ and constant sources. The same refresh perturbation now preserves the operator sign.
* **Reversal without gluing fails.** Give every cell the same fair sign as an internal orientation, changing sign on reversal. The joint law is reversal invariant with scalar unmarked endpoint mass one, yet the sum has moment $\cosh(nt)$. The independent cell product law is absent.
* **Conditioning can defeat the bound even with exact centering.** Start with the genuine scalar product transfer and independent fair odd signs $F_i$. Reveal $V_i=F_i F_1$. All $F_i$ still have conditional mean zero, but sources $tV_i$ give conditional log moment $\log\cosh(nt)$ for every reveal. Thus even averaging the conditional log cannot justify the [conditional proposal](conditional-slices.md#2-a-physical-conclusion-when-the-difference-decays-as-a-power). Weights independent of the first line under a product reference are allowed. Arbitrary shared information is a separate issue.

## 5. Scope for a one-level gap test

On a fixed periodic Wilson lattice use the given faithful compact group representation, probability Haar and plaquette price $\beta(1-\operatorname{ReTr}U/\dim\rho)$ at the actual nonnegative coupling. Cut along a **spatial** axis, split boundary actions and integrate connecting links as in the [finite transfer audit](log-period-audit.md#finite-transfer-and-placement). The full ordinary slice transfer has both signs required above. Retain every sector in this trace, with no vacuum projection. Its scalar normalization cancels. Local bounded probes of a coarse graining may be pulled back to this law if the pullbacks stay in their cells and obey the exact reflection, including auxiliary randomness in the gluing if needed. A nominal resolution label alone gives neither property. No positivity assertion for a truncated effective action follows. Multiple transverse lines can be correlated, so multiplying their separate estimates would need a further argument.

For instance let $P$ be the joint law of two arrays and $Q$ the product of their true marginals. If the first marginal has these line probes and real $|V_j|\le1$ in the second, conditioning under $Q$ and using relative entropy gives, for deterministic real $a_j$,
\[
 \sum_j a_j\mathbb E_P F_jV_j\le D(P\Vert Q)+C\sum_j a_j^2,
 \qquad
 \sum_j |\mathbb E_P F_jV_j|^2\le4C I_P(\text{first}:\text{second}).
\]
The second inequality uses the optimizing coefficients. Equivalently one may apply the first inequality to a fixed test and a different reference with the required exponential moment. This removes the spare log trace in [the earlier line estimate](log-period-independent.md#2-a-spatial-reflection-estimate-without-spatial-mixing). It supplies no small information bound.

At mesh $a$ in units of $\ell_0$, an independent tensor factor with transfer eigenvalues $1,e^{-a\epsilon}$ on the constant and sign modes of two states preserves every line bound as $\epsilon\downarrow0$, and a frozen label gives multiple top states. Thus concentration alone detects neither a gap nor phase uniqueness. Applying it to physical time still requires an estimate on the same witnesses, bounded access to the full ordered words, and the [fixed-time passage](../proofs/log-period.md#5-a-fixed-time-passage-with-no-moving-time-continuum-assumption) with mesh first, then period, in the common unit $\ell_0$. No new Wilson dynamics or Yang–Mills identification is proved here.

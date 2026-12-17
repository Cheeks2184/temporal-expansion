# Interior relative entropy for the bare Wilson box

**Independent research and adversarial test, 16 December 2026.** GPT-6.3 Astra, statement-first investigation at `fc9e6c0637a00dfded0b6d8edf00577cbe70fa00`. I used the assigned [central moment bound](../proofs/wilson-moments.md) (working file, SHA-256 `35693241ebe845dc0c2985e88062650c9c86e9cf2c12e2011acad979575b137e`) and [filling bound](../proofs/wilson-filling.md) (SHA-256 `59017b98d7a688d146ea1615a27a0ccdbed3aee1c50b31cb65568459160136b9`) as given. I rechecked the moment statement at concurrent commit `f166708e3733efa2b56e39a4b32bf1ab41c602ae`. Its $p=2$ conclusion used here is unchanged. I did not consult a new entropy draft. This is an original analytic argument for review. It does not independently certify those two inputs.

**Conclusion.** The proposed average goes to zero uniformly. There is a power estimate in the two parameters, and a power of the inverse coupling alone is impossible for arbitrarily slow collar growth. This latter obstruction holds even for power-sized observation boxes.

## 1. Conventions and estimate

Use one fixed compact simply connected simple group in a faithful unitary representation of dimension $d$, $g=\dim G$, with norm $|Y|^2=\operatorname{Tr}(Y^*Y)/d$. Write $r(U)=|1-U|$, $s(U)=r(U)^2/2$. Count each positive edge and each coordinate plaquette once. Work at unit lattice spacing in $B_n=[-n,n]^4\cap\mathbb Z^4$ with arbitrary tangential links fixed and density proportional to $e^{-\beta E}$ against probability Haar on the free links, $E=\sum_p s(U_p)$ including the boundary. All links have the inverse on reversal. The reference $\nu_b$ on a cube of $b$ vertices per axis has all links free with just the internal plaquettes and the same $\beta$. Write
\[
 T=\beta^{1/4},\qquad Q_{x,b}=x+[0,b-1]^4,\qquad
 d_b(x)=b^{-4}D(\mu_{Q_{x,b}}\Vert\nu_b),\qquad
 F_b(R)=\beta^{-1}\sum_{x\in B_R}d_b(x).
\]
Here the marginal reads every internal link. Only cubes strictly inside the ambient box are used for this divergence. Put
\[
 m=\lceil\log^2\beta\rceil\quad\text{or more generally}\quad
 \lceil\log^2\beta\rceil\le m\le T,\qquad
 k=\begin{cases}m&m\le\beta^{1/32},\\
 \lfloor\beta^{1/64}\rfloor&m>\beta^{1/32},\end{cases}
 \qquad \epsilon=\frac{\log\beta}{k}.
\]
For all large $\beta$, fixed $A>0$ and $n\ge C_A T$, I obtain, with $\theta>0$ depending only on the represented group,
\[
 \boxed{\displaystyle
 F_m(\lfloor AT\rfloor)\le C_A\left[(T/n)^\theta+\epsilon^{\theta/4}\right].} \tag{1}
\]
The upper bound for $A=0$ follows by monotonicity from any positive $A$. In particular $m=\lfloor\beta^a\rfloor$, $0<a\le 1/4$, gives a power error in $\beta$ in the second term. Section 6 gives boundary data with $F_m(\lfloor AT\rfloor)\ge c_A(T/n)^4$ at $n=\lceil T\log\log\beta\rceil$. Constants throughout can depend on the fixed representation. No optimization of (1) is intended.

## 2. Inserting small boxes about an arbitrary background

Let $P$ be a cube of side $L$ in **edges** with tangential data, $L\ge\max(4m,k^2)$. For any extension $V$ of the data, the conditional Wilson law $\pi$ in $P$ satisfies
\[
 \sum_{x:\ Q_{x,m}\subset P^\circ} m^{-4}D(\pi_{Q_{x,m}}\Vert\nu_m)
 \le C\beta E_P(V)+C\epsilon L^4.                                   \tag{2}
\]
The same estimate holds with $m$ replaced by $k$. In particular one can take the minimum over extensions. The argument uses the Gaussian normalization in the [microscopic comparison, §1](../proofs/maxwell-local.md). Details follow because the field about which we integrate can be rough.

On an open $k$-box $D$, fix a rooted tree of diameter $O(k)$ and write $h$ for its number of nontree edges. The tree is fixed to identity by vertex gauges, with the root held fixed. In linear coordinates zero on that tree write $H$ for the scalar matrix of $\|du\|^2$, where $d$ here denotes the edge-to-face coboundary. Then
\[
 c k^{-8}I\le H\le CI,\qquad
 J_k=(j(0)\beta^{-g/2})^h(2\pi)^{gh/2}(\det H)^{-g/2},
 \qquad |\log Z_k-\log J_k|\le C k^4/k.                            \tag{3}
\]
Here $j$ is the exponential-coordinate Haar density and $Z_k$ the exact open integral. Each chord cycle fills with $O(k^2)$ plaquettes by rearranging a path of length $O(k)$ in a box. This gives the lower matrix bound by bounding every coordinate and summing their squares. The upper bound is bounded incidence. On $\max r(U_p)\le\beta^{-5/12}$ every chord log is $O(k^2\beta^{-5/12})$. The Taylor error per face in the scaled action is $O(k^6\beta^{-1/4})\le C/k$, and the log Haar correction has the same bound. The omitted Wilson integral is at most $\exp(-\beta^{1/6}/2)$, negligible against $J_k\ge\exp(-Ck^4\log\beta)$. For the lower bound restrict the scaled logs to $\max |u_e|\le c_0\beta^{1/12}$ for small $c_0$. This implies the plaquette cutoff. Under the Gaussian of energy $\|du\|^2/2$, each color coordinate has variance $O(k^4)$ by the same fillings, since the curl has projection covariance. Thus the restriction costs at most $\log 2$ in log normalization by a union bound. These arguments also apply to each Gaussian coordinate after conditioning some other coordinates to zero.

Pack disjoint vertex $k$-boxes in $P^\circ$, leaving $b$ free links outside their internal edge sets. Gauge fix the separate trees both for integration and for $V$. For each fixed choice of tree variables the gauges act by Haar-preserving left and right translations on all other free links, including those joining boxes. They act trivially on prescribed links. Thus tree integration costs exactly one. Denote the gauge-fixed background again by $V$. On each box use
\[
 U_e=\exp(u_e/\sqrt\beta)V_e
\]
on nontree links. For nontree edges in the boundary complex use independent uniform unit balls for $u_e$. For the other chords use the Gaussian with the boundary chords pinned to zero, conditioned on the preceding symmetric cutoff. These two sets of variables are independent. The normalizing volume including the Gaussian integral on the latter coordinates and the factor $j(0)\beta^{-g/2}$ on each chord is at least $J_k\exp(-C k^3\log k)$. Indeed the ratio of determinants is the determinant of the boundary Schur complement to the power $g/2$, whose eigenvalues before taking that power are bounded below by $ck^{-8}$ by minimization. There are $O(k^3)$ boundary chords. On the $b$ leftover links use the same unit-ball perturbations about their own $V_e$, at log volume cost $O(b\log\beta)$. Set $u=0$ on fixed links and trees.

For an internal face put $M_p=\max_{e\in p}|u_e|$ and $v_p=\max_{e\in p} r(V_e)$. Taylor expansion in the four perturbations gives
\[
 \beta s(U_p)\le \beta s(V_p)+\sqrt\beta\,\mathcal L_{p,V}(u)
 +\tfrac12 |(du)_p|^2+C v_p M_p^2+C\beta^{-1/2}M_p^3.              \tag{4}
\]
The linear functional has mean zero by symmetry. The Hessian at identity gives the displayed curl, and its variation with the four background links is bounded by $Cv_p$ by smoothness near identity and compactness away from it. The third derivatives are uniformly bounded. On $D$, $v_p\le Ck^2\sqrt{E_D(V)}$ by the tree fillings. We have $\|M_p\|_3\le C k^2$ by the variance estimate and the cutoff probability. Consequently the mean of the penultimate error summed on $D$ is at most
\[
 C k^{10}\sqrt{E_D(V)}\le C\beta E_D(V)+C k^{20}/\beta .
\]
The latter remainder and $Ck^4 k^6/\sqrt\beta$ from the cubic are $O(k^4/k)$. The expected absolute log Haar correction per chord is $O(k^2/\sqrt\beta)$. In the quadratic term the pinned interior energy cancels the Gaussian exponent in the comparison integral. The boundary contribution costs $O(k^3)$ in expectation by bounded incidence, with mean-zero cross term. On a face outside the internal face sets every varying link is a leftover link or a box boundary edge, since an edge of a box incident to a face leaving it lies in its boundary. A bounded Hessian and symmetry therefore cost only $O(1)$ per such face beyond $\beta s(V_p)$. Faces with only prescribed links cost exactly their background action. The number of outside faces is $O(b+L^3+\sum_D k^3)$ by incidence and boundary counting. Jensen's inequality for the comparison integral and (3) now give
\[
 \log Z_P\ge\sum_D\log Z_k-C\beta E_P(V)
       - C\big[(b+L^3)\log\beta+\textstyle\sum_D k^3\log\beta\big].   \tag{5}
\]
The proof also works for an open outer box, integrating its outer links and allowing packed boxes to touch its walls since all vertex gauges there are free. No first variation of a minimizer or gauge fixing of an outer boundary is needed.

To prove (2), fix one residue of the $m$-box origins modulo $m$ in each coordinate and take every such full box in $P^\circ$. Partition the remaining space as well by the same coordinate grid, allowing short intervals at the ends. Within each resulting rectangular piece take full $k$-boxes by cutting each interval into runs of $k$ vertices and a remainder. The uncovered vertices number $O(L^4 k/m)$ if $m>k$, and $O(L^3 k)$ if $m=k$ because then only end pieces have remainders. In either case $b=O(L^4/k+L^3 k)$ since $m\ge k^2$ when $m>k$. The size condition $L\ge k^2$ absorbs $L^3 k$ into $O(L^4/k)$. The same count works when testing size $k$ alone.

Use as reference the product of the open $m$-box laws on the selected full boxes, open $k$-box laws on the packed boxes outside those, and Haar elsewhere on free links. Its sum of log partition functions is at most $\sum_D\log Z_k$ by dropping nonnegative faces within each $m$-box across the finer cuts and on remainders. The divergence from $\pi$ to this product is at most that sum of reference log partition functions minus $\log Z_P$, since the omitted action has negative sign in the log density ratio. Relative entropy against a product dominates the sum of the marginal divergences. Use (5), then average over the $m^4$ residues. This proves (2) under the stated size condition. For an embedded $P$, convexity of divergence on the first argument gives the same left side for the unconditioned marginals with $C\beta\,\mathbb E\min E_P$ on the right. The minimum is a continuous function of the prescribed boundary by compactness.

## 3. The entropy price of many square loops

Let $\ell$ be the largest dyadic integer at most $k/4$. Fix a coordinate plane, and let $W_z$ be its positive side-$\ell$ square loop at $z$. For any law $P'$ of the links of a $k$-box $D$,
\[
 \frac{\beta}{\ell^4}\sum_{z:\ W_z\subset D}\mathbb E_{P'}s(W_z)
 \le C D(P'\Vert\nu_k)+C k^4(\ell^{-2}+k^{-1}).                     \tag{6}
\]
The sum over all translates is essential. Applying a one-loop estimate to each translate separately can lose the entire $k^4$ gain.

Indeed let $Y$ be the random variable on the left before expectation. By the product inequality on the tiled square, $s(W_z)\le\ell^2\sum_{p\subset W_z}s(U_p)$, summing its planar filling. Each face occurs at most $\ell^2$ times, whence $Y\le\beta E_D$. In the exponential moment at any $0<t\le1/2$ the bad part from the cutoff in (3) thus has unnormalized integral at most $\exp(-\beta^{1/6}/4)$. On the good part use the tree chart there. Let $S$ sum a face array over each of the indicated planar squares and divide each sum by $\ell^2$. The sum of the norms of the unscaled link logarithms around one loop is $O(\ell k^2\beta^{-5/12})=o(1)$. The matrix product differs from identity plus its linear sum by at most a constant times the square of that bound. Linear Stokes then gives
\[
 Y\le C\|Sdu\|^2+Ck^4 k^8\beta^{-2/3}.
\]
Here $u$ denotes the scaled chord logs and $du$ is exact linear curvature. The row and column absolute sums of $S$ are at most one, so $\|S\|\le1$. Its squared Hilbert–Schmidt norm including colors is at most $g k^4/\ell^2$. The Gaussian curl covariance is a projection. Diagonalizing the covariance of $Sdu$ therefore gives $\log\mathbb E_{\rm Gauss}e^{Ct\|Sdu\|^2}\le C' k^4/\ell^2$ for a fixed small $t>0$, by $-\log(1-x)\le 2x$ for $0\le x\le 1/2$. With (3) and the same chart error this proves $\log\mathbb E_{\nu_k}e^{tY}\le Ck^4(\ell^{-2}+k^{-1})$. Applying the entropy inequality proves (6).

For a set $H$ of starts, let $H^+$ be all $k$-box origins within sup distance $k$ of $H$. Assume all these boxes are strictly interior. Each loop has at least $(k-\ell)^2 k^2$ containing boxes. Summing (6) over $H^+$, discarding extra loops, yields
\[
 \ell^{-4}\sum_{z\in H}\mathbb E_\mu s(W_z)
 \le \frac C\beta\sum_{x\in H^+}\big(d_k(x)+k^{-1}\big).             \tag{7}
\]
The estimate does not require independence of overlapping loops or translation invariance of $\mu$. The multiplicity is the product of $k-\ell$ choices per tangential coordinate and $k$ per normal coordinate.

## 4. A translated filling recurrence

Take dyadic $R\ge 4T$, $16R\le n$. Use the cube $P$ of side $8R$ in edges whose four lower endpoints are independent and uniform in $[-5R,-3R]\cap\mathbb Z$. It contains $B_{3R}$ and lies in $B_{5R}$. Every boundary square at pitch $h=1,2,4,\ldots,8R$ is in $B_{5R}$ with at least one normal coordinate of absolute value $\ge3R$. Write $S_h$ for the boundary sum of square actions as in the [filling proof, §2](../proofs/wilson-filling.md). We average over the original field and the independent translate. Define
\[
 X_R=F_k(8R)-F_k(R)+\epsilon R^4/\beta,\qquad e_R=\epsilon R^4/\beta .
\]
For $h\ge\ell$ each square tiles exactly by $(h/\ell)^2$ subsquares of side $\ell$. Its action is at most $(h/\ell)^2$ times the sum of their actions by cancellation with conjugations and Cauchy–Schwarz. Each fixed subtile start in this enumeration has probability at most $C/R^4$ at any given site, because the four translations are independent. The union of the possible starts has its $k$-enlargement in $B_{8R}\setminus B_R$. There are $O((R/h)^3)$ boundary squares. By (7), summing over the six orientations,
\[
 \mathbb E S_h\le C(R/h)^3(h/\ell)^4 R^{-4}\ell^4 X_R
            = C(h/R)X_R,\qquad
 \mathbb E S_h\le C(R/h)^3.                                          \tag{8}
\]
The second bound uses $s\le2$. For $h<\ell$ the assigned moment estimate at $p=2$ on conditional subboxes of radius at least $T$ gives $\mathbb E s(U_p)\le C/\beta$ at every participating face. Unit tiling now gives $\mathbb E S_h\le C R^3 h/\beta$. Summing the small pitches costs $C R^3 k/\beta\le C e_R$. For the others sum the minimum in (8), splitting at $h/R=X_R^{-1/4}$ when $X_R\ge1$. This gives
\[
 \mathbb E\min E_P\le C e_R+C\min(X_R,X_R^{3/4})
\]
by the dyadic boundary estimate in the filling proof. The minimum here holds every tangential link of the sampled $P$ fixed. There is no conditioning on a translate chosen by looking at the field.

All starts in $B_R$ give strict interior $m$-boxes in every such $P$. Applying (2) first for each fixed translate and then averaging proves for $b=k,m$,
\[
 F_b(R)\le C e_R+C\min(X_R,X_R^{3/4}).                               \tag{9}
\]
The annular difference in $X_R$ has the correct sign because $F_k$ sums a nonnegative quantity on starts. This point matters for the linear contraction.

## 5. Controlling the outermost scale and iterating

Choose the least dyadic $R_0\ge\max(4,A)T$. Put $R_j=8^jR_0$ and take $J$ maximal with
\[
 R_J\le\min(n/16,T\epsilon^{-1/4}).
\]
For (1) we may take $\beta$ and $n/T$ large enough in terms of $A$ for $J\ge2$. Throughout $e_{R_j}\le1$. By (2) on $B_{3R_J}$ with the sampled field as competitor and the assumed moment bound as above,
\[
 F_k(R_J)\le C R_J^4/\beta\le C_A 8^{4J}.
\]
This terminal cost is polynomial in the ratio of radii. Paying even a logarithm of $\beta$ here without controlling its relation to $J$ would be unsafe.

Write $f_j=F_k(R_j)$. By (9),
\[
 \log(1+f_j)\le C+\tfrac34\log(1+f_{j+1}),\qquad
 f_j\le q f_{j+1}+C e_{R_j},\qquad 1/2\le q<1 .                     \tag{10}
\]
For the second inequality bring the term $-C f_j$ from the annular difference to the left, increasing $q$ if necessary. For $i=\lfloor J/2\rfloor$ the first inequality gives $f_i\le C_A$ since $(3/4)^{J-i}(1+J)$ is bounded. Going inward from $i$ by the second inequality gives
\[
 f_1\le C_A q^{i-1}+C\sum_{j=1}^{i-1}q^{j-1} e_{R_j}
      \le C_A q^{i-1},
\]
as $8^4q>1$ and $e_{R_i}\le1$. The linear part of (9) at $R_0$ bounds $F_m(R_0)\le C(f_1+e_{R_0})$, also when $m>k$. Since $8^J$ is comparable up to $A$-dependent constants to $\min(n/T,\epsilon^{-1/4})$, this proves (1) with $\theta=-\log q/(2\log 8)$. All estimates are uniform in the fixed boundary. No thermodynamic limit has been exchanged with the weak-coupling limit.

## 6. A flux obstruction to any uniform power of the inverse coupling alone

Here is a counterexample to the stronger rate. Take $n=\lceil T\log\log\beta\rceil$. First work in an auxiliary $B_N$, $N=\lceil D n\rceil$ with $D$ a large fixed constant chosen below. Prescribe the tangential links of
\[
 V_2(x)=\exp\big(x_1 X/(2N)^2\big),\qquad V_i(x)=1\quad(i\ne2),
\]
where $X$ is a fixed Lie algebra element with $r(\exp X)=\rho>0$. This extends the [constant-flux test](../proofs/wilson-boundary.md#4-necessity-of-the-collar-scale) to a different regime. Each full $12$ plane has perimeter chord $\rho$ for **every** configuration in the conditional law, and $E(V)\le C$ by counting $O(N^4)$ faces of chord $O(N^{-2})$. We do not require $V$ to minimize or the law to concentrate on any minimizer.

Denote the auxiliary law again by $\mu$ and use its marginals until the final conditioning step. By (2) with box size $k$,
\[
 \beta^{-1}\sum_{x:\ Q_{x,k}\subset B_N^\circ}d_k(x)
 \le C+C\epsilon N^4/\beta\le C_0.                                    \tag{11}
\]
The constant $C_0$ is independent of fixed $D$ once $\beta$ is sufficiently large depending on $D$, since $\epsilon(\log\log\beta)^4\to0$. Also $\mathbb E E(B_N)\le C+C N^4\log\beta/\beta$ by (5) using $\log Z_k\ge-C k^4\log\beta$, and nonnegativity of the relative entropy with respect to Haar. In particular if $H=B_{N-2k}$ then (7) and (11) give
\[
               \ell^{-4}\sum_{z\in H}\mathbb E s(W_z)\le C_1          \tag{12}
\]
for the $12$ orientation, with the same independence of $D$.

For each $12$ plane with $|x_3|,|x_4|\le N/2$ take the central square $[-N+2k,N-2k]^2$. Tile as much as possible of it with the complete $\ell$-squares of a grid with a uniformly random offset modulo $\ell$ in both directions. Use unit plaquettes for the rest of the full plane. The remaining units are all in strips of total width $O(k)$ by the four edges of the full plane. A rectangular grid with unit subdivisions of the boundaries of the large tiles gives the perimeter as a product of conjugates of the tile holonomies. This follows by adjoining rows and cancelling shared edge paths, including one unit edge at a time along the strips. The chord triangle inequality therefore bounds $\rho$ above by the sum of tile chords. Sum over the $\gtrsim N^2$ planes and average over offsets and fields. Any particular large tile has selection probability at most $\ell^{-2}$. The unit terms over all planes are bounded using Cauchy–Schwarz and the preceding crude energy estimate. This gives
\[
 c N^2\le \ell^{-2}\sum_{z\in H}\mathbb E r(W_z)
          + C(kN^3)^{1/2}(1+N^4\log\beta/\beta)^{1/2}.               \tag{13}
\]
The last term is $o(N^2)$, since $k\le\beta^{1/32}$ and $N\asymp_D T\log\log\beta$. The estimate includes faces on the prescribed boundary. Relying there on an interior moment estimate would fail.

The contribution to the first term from outside $B_{\lfloor(1-\alpha)N\rfloor}$ is at most $C\sqrt\alpha N^2$ by (12), for fixed $0<\alpha<1/4$ and large $N$. Choose $\alpha$ small independently of $D$ so this costs at most $cN^2/4$. Cauchy–Schwarz on the remaining starts in (13) yields
\[
 \ell^{-4}\sum_{z\in B_{\lfloor(1-\alpha)N\rfloor}}\mathbb E s(W_z)\ge c'>0.
\]
Thus (7), $k^{-1}N^4/\beta=o(1)$, and $k=o(N)$ imply
\[
                     F_k(\lfloor(1-\alpha/2)N\rfloor)\ge c''>0.       \tag{14}
\]
The role of the global entropy upper bound (11) is to keep the boundary flux from being carried entirely by a thin outer layer at bounded cost.

For $m>k$ this lower bound transfers to $m$ up to enlarging the region by $m$. To see it, fix a full $m$-box and one residue of $k$-box starts inside it. With $V=1$ and open outer links, (5) gives $\log Z_m\ge\sum_D\log Z_k-C\epsilon m^4$ for the packing of all complete $k$-boxes of that residue. Indeed $O(k m^3+m^4/k)$ links are left over, and $m\ge k^2$. For any law on the $m$-box, its divergence to $\nu_m$ equals its divergence to the product of the $\nu_k$ and leftover Haar, **plus** the expected crossing and remainder action times $\beta$, **plus** $\log Z_m-\sum_D\log Z_k$. Discard that nonnegative expected action and average over residues. Thus
\[
             m^4 d_m(x)\ge \sum_{y:\ Q_{y,k}\subset Q_{x,m}} d_k(y)
                                    -C\epsilon m^4.                   \tag{15}
\]
Each start in (14) belongs to $(m-k+1)^4\gtrsim m^4$ such containing boxes with starts in $B_{\lfloor(1-\alpha/4)N\rfloor}$ for large $\beta$, as $m\le T=o(N)$. The summed normalized error is $O(\epsilon N^4/\beta)=o(1)$. It follows that $F_m(\lfloor(1-\alpha/4)N\rfloor)\ge c_2>0$, also immediate for $m=k$.

Finally choose $D>16/\alpha$. Cover that last cube of starts by at most $C_A(N/T)^4$ translates $y+B_{\lfloor AT\rfloor}$ with centers inside it. At least one has normalized sum $\ge c_A(T/N)^4$. Its concentric cube $y+B_n$ lies inside $B_N$, and every tested $m$-box is strictly interior to $y+B_n$ for large $\beta$. Condition on the complement of the free links of this latter cube. The conditional law is exactly Wilson with its inherited tangential data. Convexity of divergence gives
\[
 \mathbb E\left[\beta^{-1}\sum_{x\in y+B_{\lfloor AT\rfloor}}
              d_m^{\rm conditional}(x)\right]
 \ \ge\ \beta^{-1}\sum_{x\in y+B_{\lfloor AT\rfloor}} d_m(x).
\]
Consequently some fixed boundary data after recentering the $n$-cube give $F_m(\lfloor AT\rfloor)\ge c'_A(T/n)^4$. The constant absorbs $D$. This rules out every uniform $O(\beta^{-p})$, $p>0$, under just the slow-divergence hypothesis. It is an existence argument for the final boundary data. It does not assert that the original homogeneous flux forces the same lower bound at its exact center.

## 7. Prior work, objections and scope

* The small-box gauge and Gaussian comparison follows the method of [Chatterjee, arXiv:1602.01222v6](https://arxiv.org/abs/1602.01222v6) ([arXiv distribution license](https://arxiv.org/licenses/nonexclusive-distrib/1.0/)) and the local [open-box estimates](../proofs/maxwell-local.md), [pinned Gaussian argument](../proofs/maxwell-scale.md). [Brennecke, arXiv:2511.07297v2](https://arxiv.org/abs/2511.07297v2) ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)) treats the Maxwell free-energy coefficient. No external free-energy asymptotic is taken as a uniform boundary comparison. No source text or code is imported.
* A neighborhood with independent perturbations on all links can lose a constant per site or worse. The pinned Gaussian integral in (5) preserves the bulk normalization. Rough background errors are charged to its action through the Hessian in (4). Paying a constant factor on that action is harmless here.
* Integrated square readings in (6) keep the entropy term at its correct density. A deterministic bound by unit plaquettes at every pitch leaves an order-one error at radius $T$. For the obstruction, the crude total action alone would allow all flux in a shrinking collar. Inequality (12) is needed to remove a fixed fractional collar.
* No positivity under translations of a nonuniform boundary, no selection of a phase, no conditional independence of the box marginals, and no assertion on a single distinguished origin are used. These are finite-volume estimates of relative entropy **per site**. Vanishing of the specific entropy does not imply vanishing total variation on the entire growing box. The result supplies no decay in physical time, no statement about a retained marginal after elimination of finer links, and no mass gap. The exponents of the two collar bounds do not match. I have not formalized the argument or independently audited its new steps.

**Finite checks.** A single-thread inline enumeration for $4\le k\le32$ and $N=3k,4k+1,5k+3$ checked the one-dimensional factors in (7) and the random grid used in (13). For each offset, list starts congruent to it in $[-N+2k,N-2k-\ell]$. The lists partition that interval and leave less than $2k+\ell$ at each end after including tile lengths. For each $|z|\le N-2k$ the interval $[z-k,z+k]$ gives strictly interior boxes and exactly $k-\ell$ contain $[z,z+\ell]$, while $k$ contain $z$. All 87 cases passed. This tests finite indexing only.

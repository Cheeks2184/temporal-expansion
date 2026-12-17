# Packing independently in three spatial directions

**Conditional analytic theorem.** The [separate derivation](../reviews/log-period-packing.md) and [audit](../reviews/log-packing-audit.md) both recover the rate. Keep all the hypotheses, units, sequence and notation of [the logarithmic-period criterion](log-period.md). In particular $b=\lceil c a^{-1}\log L\rceil$, $n=L/a$ and $X_b$ is the log of the ordinary thermal trace divided by the top eigenvalue to power $b$. Suppose
\[
                   X_b=O(L^\alpha),\qquad 0\le\alpha<1.              \tag{1}
\]
Then the physical gap is at least
\[
                        \boxed{\frac{3(1-\alpha)}{c\,\ell_0}} .     \tag{2}
\]
In particular any fixed power of $L$ as an upper bound on the **trace** gives $3/(c\ell_0)$ by using every $\alpha>0$ and taking the supremum. No small coefficient of $\log L$ in its logarithm is needed. More generally, if the physical edge in any covered phase is $d/\ell_0$, then along the prescribed run
\[
 \liminf_{p}\liminf_N
   \frac{\log(1+X_b)}{\log L}
                         \ \ge\ 1-\frac{c d}{3}.                    \tag{3}
\]
Here $p$ runs through the selected periods. Indeed a strictly smaller iterated lower limit gives (1) with an exponent strictly below the right side on a further refinement. This one-sided obstruction says nothing when $cd\ge 3$. The Wilson upper bound (1) is open.

## 1. Families and exceptional positions

Take a bounded local family $F$ as in [§3](log-period.md#3-packing-a-line-of-differences-and-repeating-a-correlation). Apply the finite difference
\[
 A=\prod_{j=1}^3 (1-\tau_j)^6 F,
\]
where $\tau_j$ shifts by one physical unit. Let $M\ge1$ bound the sup norm after taking absolute coefficients in these differences. All diameters are uniformly bounded in physical units. Put $k$ equal to the first even integer at least $\max(2,L^\alpha)$ and $D=L/k$. Then $D\to\infty$, $ba=o(D)$, $X_b/k=O(1)$.

Use the same alternating cells and first-coordinate positions as in the proof of (4) there. For each cell independently also translate the probe by an integer chosen uniformly from $[0,L/4]$ in **each** of the two transverse spatial directions. Reflect the probe in even cells in the first axis, including conjugation. Each of the $J$ configurations $\gamma$ has probability $1/J$ before deletion, where $J=(j_0(\lfloor L/4\rfloor+1)^2)^k$ and $j_0\asymp D$. The repeated-correlation inequality still gives, for every admissible gap $u$ in time steps,
\[
                        C_A(u)^k\le J^{-1}\sum_\gamma C_\gamma(u).
                                                                         \tag{4}
\]
Indeed spatial translations of an entire paired insertion leave its single-cell trace invariant. The averaged operators in the first direction still alternate between $B$ and $B^*$ for a common $B$.

Set $H=D\exp[-\sqrt{\log D}]$ and $\epsilon=(\log D)^{-1/4}$. In each transverse coordinate separately, mark a cell if its coordinate is within $H$ of the coordinate of **any** other cell. Retain configurations with at most $\epsilon k$ marks in each coordinate. Let $\pi$ be the deleted fraction. Then
\[
                               \pi^{1/k}\longrightarrow0 .           \tag{5}
\]
For a single coordinate join pairs within $H$. If there are more than $\epsilon k$ nonisolated vertices, a spanning forest on those vertices has more than $\epsilon k/2$ edges. With $l=\lceil\epsilon k/2\rceil$, some forest of $l$ edges occurs. Choose at most $\binom{k}{l} k^l$ forests by designating the children of directed edges toward roots and specifying parents. For each forest, expose parents before children. The probability of its distance restrictions is at most $(C H/L)^l$, also for discrete positions since $H\ge1$ eventually. Hence $\pi\le 2^{k+1}(C H/D)^l$, proving (5), including bounded $k$. This argument deletes configurations before the Gram estimate. It would be insufficient to delete them in a lower bound at moving time $b$.

## 2. A row bound using only isolated sites of the column

Take the Gram matrix $G$ at temporal gap zero on the retained configurations. For a fixed row $\gamma$ and a retained column $\eta$, treat one spatial transfer direction $j$ at a time. Let $I_j(\eta)$ be the unmarked indices for that coordinate, all indices for the first coordinate. Use the reference position of the entire probe, with an arbitrary fixed centering inside it. Put
\[
 d_{ij}=\min\{H,\ \operatorname{dist}_{L}(\eta_{ij},
                            \{\gamma_{1j},\ldots,\gamma_{kj}\})\}
 \quad(i\in I_j(\eta)).
\]
The spatial distance is periodic, and the positions include the cell offsets. For large $D$, unmarked column positions are mutually separated from **all** other column positions by at least $H$, also on the first axis by the choice of cells. Their distance to the row positions can be small. We claim
\[
 |G_{\gamma\eta}|\le (Z_b/Z_n) C^k
                       \prod_{i\in I_j(\eta)}(1+d_{ij})^{-6}.         \tag{6}
\]
For $d_{ij}$ larger than a fixed multiple of the support diameter plus the shifts, isolate the column insertion in the chosen direction with free padding at least $d_{ij}/16$ on each side, reducing to $d_{ij}/32$ to allow rounding. These intervals are disjoint from all other insertions and one another. Apply the padded sixth difference, expanding the sixth power of the difference of left and right multiplication by $1-T^{1/a}$. For $l\ge d_{ij}/(32a)$,
\[
 \|T^l(1-T^{1/a})^v\|\le(v/(ela))^v
 \qquad(1\le v\le 6).
\]
Here $e$ is Euler's number. The bound follows by maximizing $x^v e^{-lx}$ and using $1-e^{-x/a}\le x/a$. Hence the isolated slab costs $C(1+d_{ij})^{-6}$. A reversed shift from a reflection can be translated into the same estimate. The unisolated insertions in each remaining interval can be bounded **together** by the product of their sup norms. The full spatial length has room for the reserved $b$ free steps on each transverse axis outside the quarter interval, and in the first direction between cells. Taking the trace proves (6). There is no demand to isolate a transverse row point or to separate two marked column points.

Multiply the three bounds and take a cube root. To sum over columns, choose the two possible mark sets first, at a cost at most $4^k$. For fixed mark sets relax all restrictions on the sampled positions after applying (6). This is an upper bound because the new summands are nonnegative and only the indicated distance factors remain. In each unmarked coordinate the independent position average satisfies
\[
        \mathbb E_{\eta_{ij}}(1+d_{ij})^{-2}
                \le C(D^{-1}+H^{-2})\le C'/D .                        \tag{7}
\]
In a transverse coordinate use the sum over $k$ row positions of a summable one-dimensional kernel on a grid of order $L$, plus the cap error. In the first direction only the row point in the same cell can come within $H$ and there are order $D$ positions. There are at least $(3-2\epsilon)k$ unmarked coordinates. The row bound and Hermiticity give
\[
           \|G\|\le (Z_b/Z_n) C^k J D^{-(3-2\epsilon)k}.             \tag{8}
\]

## 3. Taking the fixed-time lower bound before deleting the error

Write $Q(u)=J^{-1}\sum_{\gamma\ {\rm retained}} C_\gamma(u)$, without renormalizing. It is log-convex by the positive spectral sum and $Q(0)\le M^{2k}$. Apply [the trace interpolation (3)](log-period.md#2-a-finite-cube-bound-from-the-gram-matrix) with zeros in the deleted columns, then (8). With $\delta=2b/(n-2w)\to0$,
\[
  Q(b)^{1/k}\le C\, \exp(3 X_b/k)\,
                      D^{-(3-2\epsilon)(1-\delta)}
       \le \exp\{-[3(1-\alpha)/c-o(1)]ba\}.                         \tag{9}
\]
Fix a physical integer $s>0$. By (4), boundedness of the deleted insertions in the probability law, and interpolation of the retained sum alone,
\[
 \begin{split}
 C_A(s/a)&\le Q(s/a)^{1/k}+M^2\pi^{1/k}\\
         &\le M^{2(1-s/(ab))} Q(b)^{s/(abk)}+M^2\pi^{1/k}.
 \end{split}
\]
Thus the ordered upper limit of the bounded-probe correlator is at most $M^2 e^{-3(1-\alpha)s/c}$. To eliminate $M$, hold $t$ fixed, interpolate $C_A(t/a)$ directly between $C_A(0)$ and $C_A(s/a)$ for any fixed $s>t$, take the ordered upper limit and **then** send $s$ to infinity. This bounds it by the ordered upper limit of $C_A(0)$ times $e^{-3(1-\alpha)t/c}$, with the same conclusion if that upper limit is zero. At each stage the approximating family and its bound $M$ stay fixed.

Every upper limit involving a bounded substitute here is along the refinement satisfying (1). Only the literal word pairings use the full ordered convergence. The final tolerance limit, continuous phase test and spectral support argument are exactly [§5 of the criterion](log-period.md#5-a-fixed-time-passage-with-no-moving-time-continuum-assumption). The higher powers in the spatial differences do not change their zero sets. This gives (2). In particular the proof uses neither a quantitative convergence rate of singular words nor a spacelike commuting bounded operator net in the reconstructed theory.

# A heat-bath gap and averaged conditional information

Independent research note for adversarial review, 16 December 2026 (Chicago). I examined [the shell estimate](../proofs/coarse-shield.md) and [the retained test](../proofs/retained-gap.md) at SHA-256 prefixes `8ce1f31de88d` and `dab8aaa2ce45`, initial HEAD `c0c3c4aecdd4c1314e0d4a1e89ce4b984730e2f7`. The construction and sufficient condition below are analytic arguments. No kernel replay or priority claim.

**Verdict.** The proposed implication fails for positive quasilocal Gibbs fields, even with full single-site updates, uniform periodic gaps and one fixed bounded continuous one-site observable. The example has a compact metrizable spin space with product Haar reference. It uses infinitely many bits at each site. I do not obtain a finite-alphabet, reflection-positive or Wilson counterexample. Section 6 gives a sufficient extra estimate on stationary heat-bath histories. It asks for joint probabilities and allows arbitrary errors on exceptional histories. The matched Wilson field supplies its one-event version. The joint estimate and the heat-bath gap there remain open.

Take site graph distance on $\mathbb Z^4$ or its periodic cubes, natural logarithms and conditional variances averaged over the conditioning data. At rate one per entire site put
\[
 D_x(f)=\mathbb E\operatorname{Var}(f\mid X_{x^c}),\qquad
 \lambda\operatorname{Var}(f)\le\sum_x D_x(f).                       \tag{1}
\]
The example has one $\lambda>0$ for every local $L^2$ function and all periods. For all disjoint finite sets it satisfies the stronger two-sided version of
\[
 I(X_A:X_B\mid X_{(A\cup B)^c})\le
 C\sum_{x\in A}e^{-c d(x,B)}.                                       \tag{2}
\]
One may exchange $A,B$ and include the averaged reverse KL divergence. Nevertheless for some one-site $f$,
$\limsup_{d\to\infty}|\operatorname{Cov}(f,\tau_{d e_1} f)|^{1/d}=1$.

**Mechanism.** A rare run has consecutive readings spaced $r$ apart. Continuing one step costs $O(\sqrt r+\log r)$ in negative log probability. Confusing a continuing run with a stopped one on an intervening reading costs order $r$. Thus screening given the intervening data can be far stronger than unconditional decay. A graded last reading lets a run retreat under single-site updates without a bottleneck. The remaining details enforce translation invariance and finite energy even on atypical configurations.

## 1. Independent scales and the local choices

Write a site as $(t,u)\in\mathbb Z\times\mathbb Z^3$. Here $t$ is just a coordinate. Use independent scales $r=r_s=2^{8s}$ starting at a sufficiently large fixed $s_0$. At one scale put
\[
 n=r^{1/8},\quad M=r^{5/4},\quad b=\sqrt r,\quad
 \eta=b/\sqrt M=r^{-1/8},\quad p=e^{-r},\quad a=e^{-2b}.
\]
At **each** $z$ put a possible run of $n$ slots, with slot $i$ centered at $w=z+(i-1)r e_1$. Equivalently each $(w,i)$ belongs to exactly one run. All offsets below are transverse, at the same $t$. Let $U=\{0,\ldots,r-1\}^3$ and fix $V\subset U$ of cardinality $M$ containing zero. At site $w+(0,v)$ store

* a mark bit labeled $(i,v)$ for every $v\in U$,
* a separate data bit labeled $(i,v)$ for every $v\in V$.

The scale is also part of each label. The convention means that, given a physical site and label, one recovers the unique $w$, hence the run. Different slots have distinct **coordinates**, even where their physical footprints overlap. Spins are vectors of signs in the compact product $\{\pm1\}^{\mathbb N}$ with fair product reference. Resampling a site always includes all its coordinates.

The marks are iid fair. Score $(w,i)$ by the sum of its $r^3$ marks. Subtract the largest score of any competitor at the same $t$ with transverse max distance at most $4r$, over **all** slot labels, omitting only the identical center and label. Call this difference $h$. Define
\[
 g(w,i)=\mathbf 1_{h>0}\exp[-\eta(T-h)_+],\qquad T=r^{23/16}.         \tag{3}
\]
For periodic cubes use the same offsets before reducing modulo the period. If the side is at most $4r$, a nonzero competitor displacement reproduces the same score, so all gates vanish. Otherwise every individual mark or data patch embeds. Competitor repetitions are harmless. The centers of positive gates at one $t$ are more than $4r$ apart in transverse max distance.

In infinite volume a specified gate equals one with probability at least $r^{-C}$. Indeed the scores are independent. With $N=r^3$, take the competitor threshold $H=5\sqrt{N\log r}$. The sign tail $\Pr(S>H)\le e^{-H^2/(2N)}$ and a union bound over $O(nr^3)$ competitors give probability at least $1/2$ that all lie below it. The single binomial mass at the first admissible integer above $H+T$ is at least $r^{-C}$ by Stirling, since $T=o(\sqrt N)$ and the log loss is $O(\log N+(H+T)^2/N)$. Gates of successive slots of a given run are independent in infinite volume because their $t$ coordinates differ.

## 2. The law of a run and finite energy

Given all marks, runs are independent. In one run write $g_i=g(w,i)$ and first sample a length $J\in\{0,\ldots,n\}$. Start with probability $p g_1$, then, conditional on having reached $i-1$, continue to $i$ with probability $a g_i$ for $2\le i\le n$. Stop at the first failure or at $n$. Thus for $q_1=p g_1$, $q_i=a g_i$ for $2\le i\le n$ and $q_{n+1}=0$,
\[
 \pi_j=\Pr(J=j\mid\text{marks})=\left(\prod_{i\le j}q_i\right)(1-q_{j+1}).
\]
Given $J=j$, sample the data independently over slots. Denote by $P_u$ the law of $M$ independent signs each of mean $u/\sqrt M$, $0\le u\le b$. Use the three slot laws
\[
 L=P_0,\qquad H=P_b,\qquad
 T_* =\tfrac12 P_0+\tfrac12\left(\int_0^b e^{-u}P_u\,du+e^{-b}P_b\right).
\]
For $j=0$ use $L$ everywhere. For $j\ge1$ use $H$ at $i<j$, $T_*$ at $i=j$, and $L$ at $i>j$. Denote this product by $P^{(j)}$. The **visible** field consists of marks and data. $J$ and the mixing parameters are integrated out. The density factor for run $z$ relative to fair data is
\[
 Z_z=\sum_{j=0}^n \pi_j\,dP^{(j)}/dL^{\otimes n},\qquad
 1-p\le Z_z\le e^{C nM\eta}=e^{C r^{5/4}}.                          \tag{4}
\]
Each factor integrates to one for every mark configuration. This yields an exactly normalized product of factors on each torus and the indicated sampling law in infinite volume. The sampling rules commute with every lattice translation. There is no shared random choice of a translated partition.

**Uniform site comparison.** For fields differing at one entire site $x$, at this scale,
\[
 \sum_z|\log Z_z(X)-\log Z_z(X')|\le C\eta .                        \tag{5}
\]
First change the data alone. A slot with zero gate necessarily has law $L$. Among slots whose data are touched, at most a constant number have positive gate by separation. Each changed sign in such a slot costs $O(\eta)$ in log ratio, also after taking positive mixtures.

Now change the marks at $x$. Each affected score changes by at most two, each gap by at most four. All potentially changed gates have centers in the same slice within $5r$ of $x$. By packing, only a bounded number can be positive in either configuration. For gates positive on both sides the log change is at most $4\eta$, and the factors $1-q_i$ have the same comparison since $q_i\le1/2$. A gate crossing zero has positive value at most $e^{-\eta(T-4)}$. Turn these gates off on both sides before comparing the others. For one such change the total variation of the length law is at most this small value by using the same continuation coins. Its effect on $Z_z$ is at most $2e^{C r^{5/4}-\eta(T-4)}$ by the same bound on each emission density in (4). Here $\eta T=r^{21/16}$ dominates $r^{5/4}$. The lower bound in (4) gives (5). The argument allows different slots of the same run to share a physical slice on a torus.

Consequently normalized single-site densities lie between $e^{-K}$ and $e^K$ relative to fair product, with $K=C\sum_s\eta_s<\infty$, uniformly in the exterior. The relative finite-region energies are uniformly convergent by telescoping site changes. They specify the conditional densities of the sampling law, first for finitely many scales by the product calculation and then by uniform convergence and independence. The specification is strictly positive and continuous. Local weak convergence of the periodic cubes follows first on finitely many bit coordinates, whose sampling uses finite neighborhoods, then by compactness and density.

For an explicit translation-invariant **variation-summable** interaction, group the $-\log Z_z$ by cubes of starting points of side $R=10nr$ at each scale, then average the grouping over the $R^4$ offsets. Equivalently use every translate of one cube sum divided by $R^4$, supported in its $O(R)$ enlargement. At any given site $O(R^4)$ translates can contribute, each with one-site oscillation at most $C\eta/R^4$ by (5). Thus the sum of the one-site oscillations converges. This proves the Gibbs assertion directly. I do not claim translation-invariant summability of the **sup norms** of the interaction. For the distinction see [Barbieri, Gómez, Marcus, Meyerovitch and Taati, v2](https://arxiv.org/abs/2001.03880v2) on symbolic systems.

## 3. The full site heat-bath gap

Here and below $C$ is independent of the scale, the number of coordinates and the torus. Three steps avoid paying for the number of overlapping readings at a site.

**Products with simultaneous updates.** Suppose independent components have a common lower bound in (1) with their own coordinates at each physical site, possibly empty. Then their product has the same bound with all components at each site updated simultaneously. Decompose orthogonally by the subset of components on which a tensor is centered, taking constants on the rest. The site conditional projection is the tensor of the component projections and preserves each such subspace. On a nonempty subset choose any one of its components. The product projection is dominated in projection order by the projection updating just that component. Sum over sites and apply (1) in the chosen component with the other coordinates fixed. Sum over the orthogonal subspaces. This also works for countably many components by $L^2$ approximation on every fixed finite set of sites. In particular it avoids summing separate one-bit energies at the same site.

**One run given the marks.** First $T_*$ has a uniform heat-bath gap on its $M$ signs. The variance within $P_u$ is bounded by the sum of its one-sign energies by independence. For $F(u)=P_u f$ the score has mean zero and variance $1/(1-u^2/M)\le2$ by differentiating the product. Thus $|F'(u)|^2\le 2\operatorname{Var}_{P_u} f$. For the mixing law of $T_*$,
\[
 \operatorname{Var}F\le\mathbb E|F(u)-F(0)|^2
       \le C\int_0^b |F'(v)|^2e^{-v}dv .
\]
Indeed apply Cauchy–Schwarz with weights $e^{\pm v/2}$ on $[0,u]$, then integrate over $e^{-u}du$ and include the mass $e^{-b}$ at the cap. Averaging the conditional sign energies costs at most the actual energies since conditioning also on $u$ can only reduce averaged conditional variance. Thus each $P^{(j)}$ has a uniform gap by the product argument, including when distinct slots revisit the same physical sites. In the small periods with all gates zero only fair data are used.

Set $F_j=P^{(j)}f$, $V_j=\operatorname{Var}_{P^{(j)}} f$. Successive nonzero weights obey $\pi_{j+1}/\pi_j\le 2a$ (also $p\le a$). Comparison with $F_0$ and a geometric Cauchy–Schwarz sum give
\[
 \operatorname{Var}_{\pi}F_J\le C\sum_{j<n}\pi_{j+1}|F_{j+1}-F_j|^2 .
\]
Explicitly weight the squared increments in $|F_k-F_0|^2$ by $2^{k-1-j}$ for $j<k$ and use $4a<1/2$. To compare $j$ and $j+1$, take the product with $H$ up through $j$ and $L$ thereafter. It is dominated by $2e^b P^{(j)}$ and $2P^{(j+1)}$ because $T_*$ includes both endpoint masses. This includes $j=0$. Comparing means through this product bounds the squared difference by $4e^b V_j+4V_{j+1}$. Since $ae^b\le1$, the between-length variance is bounded by $C\sum\pi_j V_j$. Use the conditional product gaps and forget $J$ in the energies. This proves a uniform gap for the visible data of one run at fixed marks.

**Including the marks.** At one scale let $m$ denote all marks, $\rho_m$ the product of the run data laws and $F(m)=\rho_m f(m,\cdot)$. Write $Y$ for all data. The preceding product argument gives
\[
 \mathbb E_m\operatorname{Var}_{\rho_m} f(m,Y)\le C\sum_x D_x(f),
                                                                    \tag{6}
\]
since holding even the marks at $x$ fixed reduces that site's averaged variance. For the remaining variance use independence of the marks across sites and resample the marks at $x$ to get $m'$. Split $F(m')-F(m)$ into
\[
 \rho_m[f(m',Y)-f(m,Y)] +
           (\rho_{m'}-\rho_m)f(m',Y).                              \tag{7}
\]
The first squared term summed and averaged costs at most $C\sum_x D_x(f)$ by Jensen and the single-site comparison. Indeed given all data and other marks, the mark law at $x$ dominates a fixed multiple of the fair replacement law by (5). The true conditional mark energy is bounded by the whole-site energy.

For the second term, $R=d\rho_m/d\rho_{m'}$ depends only on data of runs in the deterministic set $S_x$ whose gate footprints read $x$. There are at most $Cnr^3$ such runs, and any given run belongs to at most $Cnr^3$ of these sets. By (5), $R\le e^{C\eta}$. Both laws on each affected run are within $p$ in TV of fair data, so $\rho_{m'}(R-1)^2\le Cnr^3p$ by product coupling and the ratio bound. Cauchy–Schwarz therefore bounds the second squared term by
\[
 Cnr^3p\ \operatorname{Var}_{\rho_{m'}}\!
       \left[\mathbb E_{\rho_{m'}}(f(m',Y)\mid Y_{S_x})\right].
\]
After averaging, $m'$ has the original mark law for every $x$. For fixed $m'$ the projection onto $Y_{S_x}$ keeps precisely the orthogonal centered run subsets contained in $S_x$. Each nonempty subset survives at most $Cnr^3$ times, by choosing one of its runs. Hence the sum costs at most $C(nr^3)^2p$ times the left side of (6), uniformly bounded by (6). This proves (1) at one scale. Apply the simultaneous-update product argument again over scales. The derivation works on local functions directly, or first on finitely many bit coordinates and then by $L^2$ convergence on the same support.

## 4. Exponentially small information given the whole complement

Work at one scale. Draw two conditionally independent fields $X_1,X_2$ given a common complement of $A\cup B$. Cross the $B$ coordinates to get $X_3,X_4$. With $Z_z^i=Z_z(X_i)$ put
\[
 D_z=\log\frac{Z_z^1 Z_z^2}{Z_z^3 Z_z^4}.
\]
Only runs with a footprint hitting both sets contribute. The expected sum of $D_z$ equals twice the sum of the conditional forward and reverse divergences, averaged over the exterior. This follows by integrating the log ratio of the joint density against the joint and the product marginals, as in [the shell proof, (4)](../proofs/coarse-shield.md). In infinite volume there are finitely many relevant runs per scale. We need an **upper** bound on each expectation. Deterministically $D_z\le Cr^{5/4}$ by (4).

For a given run let $A_*,B_*$ be the slot indices whose data or gate footprints intersect the respective sets. These are deterministic sets. Each slot footprint lies within $15r$ in graph distance of its center. Define $h=\min\{|i-j|:i\in A_*,j\in B_*\}$ for a run meeting both.

For $h\le3$, draw the two lengths from the respective posteriors given each visible field, independently across replicas. Each replica has its correct unconditional law, including the lengths. The posterior probability $u$ that at least one length is positive has mean at most $2p$. The $00$ contribution to $Z_z^1 Z_z^2$ is at most one, so $Z_z^1 Z_z^2\le 1/(1-u)$. Since $Z_z^3Z_z^4\ge(1-p)^2$, on $u\le1/2$ this gives $D_z\le 2u+4p$. Use the deterministic bound and Markov's inequality on the rest. The expected cost is $O(r^{5/4}p)$.

For $h\ge4$, order the two posterior lengths as $j\le k$. In a product of two length summands all slot factors outside
\[
                          [j,k+1]\cap[1,n]
\]
have the same functional form in both copies. Indeed each slot contributes its start or continuation probability, its failure probability or one, and one of the three emission densities. Call the pair bad if the displayed interval meets **both** $A_*$ and $B_*$. On every other pair the contribution is preserved on crossing, either in the same order if the interval misses $B_*$, or by exchanging the two lengths if it misses $A_*$. A slot cannot meet both sets and all its remaining inputs are common exterior data. The rule is a bijection on the good ordered pairs because the decision is symmetric in the two lengths. If $u$ is now the posterior probability of bad pairs, $Z_z^3Z_z^4\ge(1-u)Z_z^1Z_z^2$.

On a bad pair choose consecutive opposite labels in the ordered list of hits of $A_*,B_*$ in the interval. Between them are at least $h-1$ untouched slots, all strictly above $j$ and at most $k$. Drop slot $k$ if present. There remain at least $h-2$ common data patches with $H$ in the longer run and $L$ in the shorter. On any fixed such interval of $v$ slots, testing the mean of the $vM$ signs at $\eta/2$ has each error at most $e^{-vM\eta^2/8}=e^{-vr/8}$ by the independent sign bound. Identical observations require an error in at least one replica. Apply the bound **in each marginal** conditional only on its own marks and length, then take a union bound over intervals and orientations. This gives $\mathbb Eu\le 2n^2 e^{-(h-2)r/8}$ up to an absolute factor. There is no independence assertion for the two replicas or a claim about the crossed-field law. On $u\le1/2$ use $D_z\le2u$ and elsewhere the deterministic bound. Combining both cases,
\[
                 \mathbb E D_z\le C r^C e^{-c r(1+h)}.              \tag{8}
\]
Choose a minimizing pair of slots and charge the run to some $x\in A$ in the first footprint. Then $d(x,B)\le(30+h)r$. At most $Cnr^3$ runs per scale read $x$. Retain part of the exponential for the sum over scales and charge the rest to $d(x,B)$. Conditional on the entire exterior the laws factor by scale. KL divergence adds by the product formula, or by increasing finite coordinate algebras. This proves (2) in both orders, uniformly in period. For an infinite far region $B$ and finite $A$, write the swap ratio using just the density of $A$ given its entire exterior, with the law of $B$ given the common complement as reference on $B$. The normalizers for $A$ cancel between original and crossed pairs, leaving exactly the finitely many run factors meeting $A$ at each scale. The proof is unchanged.

## 5. A fixed local obstruction

In infinite volume let $f_s$ read the sum of the two data signs at a site with offset zero and labels $1,n-1$ at scale $r_s$. Take the single continuous, bounded reading $f=\sum_{s\ge s_0}2^{-s}f_s$. At displacement $d_s=(n-2)r$ along $e_1$, the first reading at zero and the second at $d_s e_1$ belong to the same run. On $J=n$ their conditional means are both $\eta$. All other conditional sign means are nonnegative and at most $\eta$, and a nonzero mean requires a run start. Given all lengths and marks the products here have nonnegative means, by independence of distinct data patches. Thus
\[
 \operatorname{Cov}(f_s,\tau_{d_s e_1} f_s)
 \ge \eta^2\left[p a^{n-1} r^{-Cn}-4p^2\right]\ge e^{-2r}
\]
for large $s$, using the independent gate lower bound in §1 and $n\sqrt r+n\log r=o(r)$. Earlier scales have disjoint generating randomness at this displacement, since each reading depends only on the slots of its run, in slices at most $(n-1)r$ away at its own scale. Later scales together can cost at most $\sum_{j>s}4\cdot 4^{-j}p_j^2$ by the same nonnegativity. Independence of scales gives covariance at least $4^{-s}e^{-2r}/2$ eventually. Since $d_s/r\to\infty$, this proves the asserted unit root. The same failure transfers to any purported uniform periodic exponential bound by local convergence.

The example avoids an invariant hidden phase. Every finite collection of bit coordinates is a finite-range function of independent randomness. The obstruction is the absence of a common rate across increasingly rare readings, combined into a single bounded observable. If desired one may append one more visible sign per site with mean $f/4$ given the original site, independently across sites (increase $s_0$ so $|f|\le1$). The **single new sign** then has the same slow tail up to $1/16$. Its local channel leaves (2) unchanged by the chain rule with the original sites retained. It preserves finite energy. For (1) disintegrate first over the signs, using their product variance bound. For the variance of the conditional mean apply (1) on the original sites, then Jensen over the new signs outside the updated site, whose law depends only on the original exterior. Both terms are bounded by constants times the new whole-site energy.

## 6. A sufficient replacement using only averaged probabilities

Here is a route to a **true exponential** with an additional hypothesis. It applies to finite tori, or to growing finite-window marginals of one infinite law. Assume (1). In the latter case (1) passes to each marginal with the same constant because conditioning on fewer exterior variables increases the averaged conditional variance. Use rate-one heat baths for the exact law under consideration. Write $K_x$ for the single-site conditional given all other variables, $K_{x,h}$ for that given the other variables at distance $\le h$, and set
\[
 E_{x,l}=\{\|K_x-K_{x,l-1}\|_{\rm TV}>e^{-\alpha l}\},
                   \qquad l\in\{1,2,\ldots\}.                       \tag{9}
\]
Here TV is the supremum over events. On finite tori (2) and Pinsker give $\Pr(E_{x,l})\le C e^{-(c-2\alpha)l}$ for small $\alpha>0$, by identifying the mean KL with the singleton shell information. For an infinite law use its shell estimate with the **entire** far field, then project to a marginal whenever the radius $l-1$ neighborhood is present. This last form is explicitly available for the [retained law](../proofs/coarse-shield.md#5-meaning-and-limits). For a general infinite-volume argument one must justify extending a bound for two finite sets to this form.

**Extra test.** In a stationary heat-bath history with any prescribed deterministic finite update list, allow also a prescribed frozen region where rings are skipped. For designated pre-update readings at $x_i$ with integer $l_i$, assume
\[
 \Pr\left(\bigcap_i\{X(t_i-)\in E_{x_i,l_i}\}\right)
            \le C_0^{\#i}e^{-\alpha\sum_i l_i}                     \tag{10}
\]
whenever the closed spatial balls $B(x_i,l_i)$ are disjoint. It suffices to test the full history and the frozen histories used below, for balls with the smaller neighborhoods present. This is an average over the initial equilibrium law and the actual update draws. There is no bound conditional on their values. The case of strictly finite-range kernels passes with a large $C_0$. The one-event bound alone cannot justify multiplying the costs.

**Proof.** For bounded readings on disjoint $A,B$ let $d=d(A,B)$. Freeze the region $S=\{x:d(x,A)\ge d\}$ in a second chain. On the infinite lattice use a finite window containing $B$ and a full collar outside $\{d(x,A)<d\}$. Start the full and frozen chains from the same equilibrium configuration with common rate-one Poisson clocks. Couple the updates outside $S$ maximally with fresh uniform coins deciding disagreement, drawing from the appropriate common or residual distributions. For each deterministic clock list either marginal has its prescribed stationary evolution.

Regard $S$ as always available as a source of disagreements. At a disagreement created at $x\notin S$, let $l$ be the distance to the nearest previous disagreement **other than $x$**, or to $S$, whichever is nearer. The two truncated conditionals at radius $l-1$ agree. The disagreement therefore requires (9) in one of the two pre-update fields, or a coin at most $2e^{-\alpha l}$. Any final disagreement on $A$ traces back by the most recent update at each disagreeing site to a strictly time-ordered chain of update balls, beginning on $A$ when followed backwards and ending with a ball hitting $S$. Each ball meets the next. The process is finite and there were no initial disagreements outside $S$.

Whenever two nonconsecutive balls meet, erase all intervening balls. The surviving list remains time ordered and connected, with the same first and last balls. Its odd balls are disjoint, and so are its even balls. For a fixed surviving list of $j$ rings and radii, assign one of the three necessary events at each ring. Within each parity use (10) for each of the two separate histories and the iid coin estimate for the third group. Hölder across the six groups and a union bound over assignments give, conditional on the clocks,
\[
           C_1^j \exp[-(\alpha/6)\textstyle\sum_i l_i].
\]
The erased rings impose no condition in this upper bound. In particular one never conditions the next draw on the realized disagreement path.

The radii sum is at least $d/2$ by connectedness. For given radii there are at most $|A|\prod_i C(1+l_i)^8$ choices of centers by four-dimensional ball growth and successive overlaps. The expected number of ordered clock tuples at prescribed centers over time $T$ is $T^j/j!$ by Poisson factorial moments, also for repeated centers. Paying half the radius exponent for the distance and summing the rest gives
\[
 \Pr\{\text{disagreement on } A\text{ at }T\}
       \le |A|e^{-\alpha d/24}\exp(C_2 T).
\]
In the frozen system the expectation of the final $f$ times the initial $g$ is exactly $\mu(fg)$ by stationarity and freezing. In the full chain it differs from $\mu(f)\mu(g)$ by at most $e^{-\lambda T}\sqrt{\operatorname{Var} f\operatorname{Var}g}$ by (1) and the continuous-time variance identity. Taking $T=vd$ with $0<v<\alpha/(24C_2)$ proves
\[
 |\operatorname{Cov}(f,g)|\le C\min(|A|,|B|)\|f\|_\infty\|g\|_\infty
                       e^{-m_*d},\qquad
 m_*=\min(\lambda v,\alpha/24-C_2v)>0 .                              \tag{11}
\]
One may swap the roles of the supports. This separates the stochastic decay estimate from the estimate of propagation in space. For a finite-range antecedent see [Bertini, Cancrini and Cesi, Theorem 4.1 and Lemma 4.2](https://www.numdam.org/item/AIHPB_2002__38_1_91_0.pdf#page=13) on continuum gas dynamics. A different finite-range argument for projections appears in [the lattice review](lattice-frontier.md#3-a-local-block-variance-criterion-with-a-quadratic-cutoff-allowance), following [Gosset and Huang, v3](https://arxiv.org/abs/1509.06360v3). Neither source gives (10) here.

## 7. Matched Wilson interpretation

Fix the compact connected simply connected simple group, faithful unitary representation, Haar law on positive links and all sectors of the [matched run](../proofs/retained-gap.md#1-the-one-remaining-dynamical-hypothesis-of-this-test). Start on the periodic four-cube of side $P_pD_N$ at $\beta_{NpN}$, spacing $\ell_0/D_N$, and follow the actual kernels to one sufficiently fine fixed $k$. Use positive links as coordinates, with graph distance on the line graph (adjusting endpoint distances by at most one), spacing $\ell_0/D_k$ and $X=\bar\beta+b_G\log D_k$. Ball growth still has degree four. Apply (1) and (10) either uniformly on those retained tori along the refinement or in the finite-window version of §6 on their matched limit. First take the chosen cutoff accumulation at fixed period, then increasing periods. Torus bounds pass on continuous cylinders. The shell result gives the singleton estimate in (9) at any sufficiently small $\alpha$ of order $X^{-2}$. The [static replicated defect estimate](shield-bootstrap.md#3-a-positive-local-representation-with-rare-long-interactions) concerns a common pair at one time. Stationarity does not couple distinct update times to that same pair. I do not see a deduction of (10) from it.

With (11), take time last, reflection in zero conjugating the value and inverting reversed links, and $\partial=1-\tau_1$ with one unit $D_k$ sites. The difference readings have zero mean. Thus the reflected pairing of each retained polynomial difference is $O_f(e^{-m_*D_k j})$ at integer lag $j$. Under the independently audited whole-word hypotheses of [the one-grid argument, §7](../proofs/retained-gap.md#7-stronger-version-using-whole-words), the corresponding physical lower bound above the vacuum in each covered phase is
\[
        \ell_0^{-1}\min\{m_*D_k,3D_k/(8X^2)\}.
\]
This is conditional on the new inputs. Equilibrium resampling time has no physical normalization in that formula. The example rules out using just (1), positivity, finite energy and (2) for the missing step. It leaves open what stronger propagation bounds follow from the particular Wilson history, reflection structure or a different dynamics.

**Comparison after deriving the counterexample.** The concurrent [sweep criterion](../proofs/sweep-propagation.md#1-finite-law-and-an-unproved-inequality), SHA-256 prefix `e5afed285e27`, uses an ordered product of whole-color refreshes. The distinction from ordinary heat-bath relaxation matters even for independent Haar links. For the rate-one single-link Poisson semigroup $P_t$, take an arbitrarily small positive-probability event $E$ on one link. With probability $e^{-t}$ it has not been updated, so
\[
       \|P_t 1_E\|_4/\|1_E\|_2\ge e^{-t}\mu(E)^{-1/4}.
\]
Thus no finite such time gives a bounded $L^2\to L^4$ operator for nonatomic single-link marginals. The same argument works for a small gauge-invariant plaquette event with $e^{-4t}$ whenever its law is nonatomic. A deterministic complete refresh of independent links has no such obstruction. This observation neither proves nor rules out the ordered-sweep hypothesis.

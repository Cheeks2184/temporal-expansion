# Hypercontractive color sweeps and ordinary retained correlations

Independent statement-first challenge, 16 December 2026. **The conditional implication passes.** The time for hypercontractivity can be arbitrarily large after the tile side is fixed. The proof uses the actual construction of the long factors, in particular a way of assigning their causes to either preliminary field or to fresh coins. It requires no estimate (8) of the [finite block test](shield-bootstrap.md). The hypercontractivity hypothesis for Wilson laws is **open**.

I examined [the representation, §§1–3](shield-bootstrap.md) and [its audit](shield-bootstrap-audit.md), SHA-256 prefixes `eacc36a1190c`, `f5d81939f836`, and [the retained implication](../proofs/retained-gap.md), `dab8aaa2ce45`, at initial HEAD `c0c3c4aecdd4c1314e0d4a1e89ce4b984730e2f7`. I import the pointwise inputs of those notes from the [pinned November history](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/RG/History.lean#L155-L241), Apache 2.0 with notices. This is an analytic argument for further review, without new kernel replay.

## 1. Statement and first objections

Use the compact connected simply connected simple group and faithful unitary representation of the cited notes. Take probability Haar, all sectors of the periodic four-cube of side $P_pD_N$ in sites, price $1-\operatorname{ReTr}(U_f)/d_{\rm rep}$, actual $\beta_{NpN}$ and matched random blocking to one sufficiently fine fixed $k$. Write $\mu$ for this finite retained probability law at spacing $\ell_0/D_k$. Use tile intervals of lengths $b$ to $2b$ in retained sites and periodic max distance in tiles, with positive links assigned to their tails. Take $b\ge X^3$ sufficiently large for §3 below. That threshold is independent of the sweep estimate.

Short factors have declared tile diameter at most $w$ (take 6 without extra labels). Use a fixed cyclic order of a deterministic partition into at most $q$ colors, with distinct tiles of one color farther apart than $w$. Greedy coloring needs at most $(2w+1)^4$ colors, including on nondivisible periods. At step $t$ resample the **entire** color $C_t$ jointly given its complement. Write
\[
 K_t h=\mathbb E_\mu[h\mid V_{C_t^c}],\qquad P_{a:b}=K_a\cdots K_b
\]
for the one-field operators, with an empty product equal to the identity. The order here applies the transitions from $a$ through $b$ in chronological order. Assume that $m_0$ full sweeps from every starting color have $L^2(\mu)\to L^4(\mu)$ norm at most one, uniformly on the required tails of parents and periods. Set $L=q m_0\ge1$. By $L^p$ contraction, **any** consecutive $L$ or more transitions have the same bound, even if there are fewer colors. One privileged starting color would also suffice with $L=q(m_0+1)$.

For bounded observables $f,g$ supported on nonempty tile sets $A,B$ at distance $d$, I obtain
\[
 |\mu(fg)-\mu(f)\mu(g)|
 \le C_L\min(|A|,|B|)\,\|f\|_\infty\|g\|_\infty e^{-\rho_L d},
 \qquad \rho_L\ge \frac{c_w}{L\log(2L)}.                         \tag{1}
\]
The constants are independent of the torus, mesh and observables. The covariance is bilinear. Centering and conjugation may be included in the probes.

Three tempting arguments fail. A single color need not be a product given its exterior. A representation proved only almost surely for two independent exteriors cannot simply be restricted to equal exteriors. Finally, multiplying stationary one-time probabilities along a random path would ignore both dependence over time and selection of the path. Even a tiny one-time probability can stay unchanged under repetitions of the same event in a frozen process. The following proof deals with the three issues separately.

## 2. Coupling the update and starting a discrepancy at one probe

Given any two input fields with exteriors $e,e'$ for the current color, draw independent preliminary updates $U,V$ from the two ordinary heat baths, including their respective unchanged exteriors. Expose the union mask and activation bits $\mathcal E$ of the representation on this pair. Use fresh independent uniforms to implement the bits. Condition on the record, **without** conditioning on the actual uniform values.

Here is why this works even on the diagonal. If $p$ is the positive retained density and $a_\eta$ the probability of record $\eta$ at the preliminary pair, the unnormalized density on the free paired tiles at that record is proportional to
\[
             p(e,u)p(e',v) a_\eta((e,u),(e',v)).
\]
The denominator before recording is the product of the two exterior normalizers. Substitute the pointwise restoration telescope and multiply by the activation probabilities. Every inactive tail contributes a constant and every active tail its local positive part. The constraints on the union mask are local and fix all start indices. This is exactly the product in [audit §3](shield-bootstrap-audit.md#3-exact-conditional-law-and-adaptive-pins) with the exterior values inserted. Use the everywhere positive history, deterministic local fillings and the bounds on every matching mask fiber, including the exact terminal increment. No arbitrary modification on a product-null set is allowed here. In particular the positive part agrees with the required difference on the fiber by the deterministic bound. A disintegration known only for $\mu\otimes\mu$ would leave a real gap in this argument.

Join updated tiles belonging to the same declared factor support. Exterior tiles are fixed and do not join components. Given the exteriors and a feasible record, the paired variables in distinct components are independent by integration over product Haar. Mark a component if an incident factor reads an exterior tile where $e,e'$ differ. We may also mark components incident to a prescribed set of updated tiles. Every unmarked component has a swap-invariant conditional paired law, since each incident factor is itself symmetric and its exterior values coincide. The choice uses the record and fixed exterior data only.

Keep $U$ for the first chain. Use $V$ on marked components of the second and copy $U$ to the second on all unmarked components. To check the second marginal, swap the preliminary pair on all unmarked components. This preserves its conditional law and turns the new second output into $V$. An extra multiplier in this argument must be invariant under that swap. After integrating the record, each output conditional on the full past is its own ordinary heat bath. Only enforce coalescence for this step. The resulting pair need not have the preliminary record.

For $T$ successive steps put $h_i=P_{i+1:T} f$. Telescope
\[
 \mu(gf)-\mu(g P_{1:T}f)=\sum_{i=1}^T \mu[g(I-K_i)h_i].            \tag{2}
\]
Use a separate coupling per summand. Start at $X_{i-1}=Y_{i-1}\sim\mu$. At step $i$ mark exactly the components meeting $B\cap C_i$. Later use only the differing-exterior rule. The swap on unmarked components at step $i$ leaves $g(U)$ fixed. It follows that
\[
 \mathbb E[g(X_i)h_i(Y_i)]
 =\mathbb E[g(U)h_i(V)]=\mu[(K_i g)(K_i h_i)]=\mu[g K_i h_i].
\]
The middle equality uses preliminary conditional independence **before** recording. Marginal transition laws at all future joint histories therefore give
\[
 \mu[g(I-K_i)h_i]=\mathbb E\{g(X_i)[f(X_T)-f(Y_T)]\}.             \tag{3}
\]
Both real trajectories have marginal $\mu$ at every step, although their joint law changes. A discrepancy at $A$ at time $T$ traces back to $B$ through one displacement per step $i,\ldots,T$. At the first step its predecessor is a tile of $B$ in the marked component. Subsequently an unchanged discrepancy stays put, and a new one has a predecessor among the differing exterior tiles read by its component. This reasoning gives existence of a path and selects no path in the probability calculation.

## 3. One long displacement has a rare certificate on a single field or fresh coins

Each long start or active tail of scale $s=2^j\ge2$ is centered at a tile $z$ and its full read, including the face margin, fits in radius $4s$. Enlarge to $Hs$ with $H=4+w$. A component connects different updated tiles only by long factors, since no short factor meets two updated tiles. A displacement from $x$ to $y$ of length $r>w$ therefore gives a chain of intersecting enlarged long balls covering the two endpoints. A short factor reading the predecessor costs at most $w$ extra at that end, covered by the enlargement. This also applies at the initial step.

The following refinement of the [joint length estimate](shield-bootstrap-audit.md#4-long-events-crossing-chains-and-constants) matters for time dependence. Each actual long ball has at least one of three certificates.

* For a long start the union has a connected witness through a site in $z$, of size at least $bs/64$, contained in the radius-$bs$ site ball. At a terminal start this ball covers the torus. At least one of $U,V$ has more than $\delta= X^{-2}/2$ hot faces per witness vertex on average. The existence of such a witness on $U$ alone or on $V$ alone gives the first two types. Drop every test about the other field and the actual start.
* For an active tail the corresponding uniform at some site of $z$ and scale $s$ is at most $2a_j$, using (4)–(5) of the representation. Supply uniforms even at unused indices. This third certificate depends solely on the fresh array.

For **one fixed type** and prescribed disjoint enlarged balls, the joint cost under its own marginal is at most $e^{-\Lambda\sum s}$ for any required fixed $\Lambda$ once $b$ is large enough. For the single-field types use $K=(\log X)^3/3-\log 2$ as a conservative all-subset exponent. In a witness with $n\ge\delta bs/64$ hot faces a depth-first traversal from the anchor orders them with total travel at most $2n/\delta$. The [face enumeration](../proofs/signed-locality.md#5-from-deterministic-to-mean-bounds) gives a summand $(486e^2\delta^{-4}e^{-K})^n\le e^{-Kn/2}$ eventually in $k$. Disjoint balls guarantee jointly distinct face lists before relaxing the count. For the third type use independence of distinct uniform indices. A sufficient per-ball bound after summing over anchor sites is
\[
 (2b)^4\left(2e^{-K\delta bs/128}+2C(1+U_k)e^{-c'\theta bs/2}\right)
                       \le e^{-\Lambda s}.                          \tag{4}
\]
Here $U_k,c',\theta$ are the regular budget and rates of the representation. The estimate holds already for $b\ge X^3$ eventually at fixed $\Lambda,w$. No tail bound conditional on either exterior is used.

Greedily retain disjoint enlarged balls of the chain in decreasing radius. Every removed ball lies in the triple of its eliminator. The triples connect the endpoints, so shorten to a simple chain of triples, starting at $x$. Its original enlarged balls are disjoint and $S=\sum s\ge r/(6H)$. Some type certifies balls of total size at least $S/3$.

For a prescribed $x$ and real threshold $R>w$, define $E_a(x,R)$ on type $a$ alone. Ask for *some* chain of triples rooted at $x$, with disjoint untripled balls, $S\ge R/(6H)$, and a subset of size sum at least $S/3$ certified by type $a$. Put **no** conditions on the other balls apart from geometry. A displacement of length at least $R$ from $x$ implies the union of these three events. Under the one-field or fresh-array marginal $\pi_a$,
\[
                      \pi_a(E_a(x,R))\le e^{-R/(6H)}.                \tag{5}
\]
Indeed for consecutive sizes $s',s$ with $s'=0$ initially, at most $(6H(s'+s)+1)^4$ centers are possible. Allowing a binary subset decision per ball, extract $e^{-R/(6H)}$ and sum over lengths by choosing
\[
         \sum_{s\ge1} 2(13H)^4(1+s)^8 e^{-(\Lambda/3-1)s}<1/2 .
\]
Apply (4) only to disjoint lists before summing the larger count. Thus the whole spatial entropy of a **single update** has been paid before any loss depending on $L$. Pricing individual balls after thinning times could require $b$ to depend on an as yet unknown hypercontractivity time.

## 4. Discarded proposals and several times

Fix one type and deterministic times $t_1<\cdots<t_j$ at mutual gaps at least $L$. For deterministic events $D_t$ in that type, let $I_t$ indicate occurrence on the corresponding **preliminary** sample or uniform array. Then
\[
              \Pr(I_t=1\text{ at all selected times})
                         \le \prod_t \pi_a(D_t)^{1/8}.              \tag{6}
\]
For the array this follows from the independent draws. For a field type, let $Z$ be the corresponding **real** trajectory $X$ or $Y$ and $\mathcal F_{t-1}$ the full joint past. We have
\[
 p_t=\mathbb E[I_t\mid\mathcal F_{t-1}]
     =(K_t\mathbf1_{D_t})(Z_{t-1}).
\]
This holds also at the initial marked step. Set $I_t/p_t=0$ where $p_t=0$. Its conditional mean is at most one. Iterating over selected times gives $\mathbb E\prod_t(I_t/p_t)\le1$. Cauchy–Schwarz now yields
\[
 \mathbb E\prod_t I_t
 =\mathbb E\left[\sqrt{\prod_t(I_t/p_t)}\sqrt{\prod_t p_t}\right]
 \le (\mathbb E\prod_t p_t)^{1/2}.                                \tag{7}
\]
Equality on the left uses that the $I_t$ are indicators. There is no assertion that the proposed field survives coalescence.

The last expectation is along a stationary one-field Markov trajectory. Write $u_t=K_t\mathbf1_{D_t}$, so $0\le u_t\le1$ and $\|u_t\|_4\le\mu(D_t)^{1/4}$. Between consecutive selected pre-update states the transition $P=P_{t:t'-1}$ satisfies
\[
                    \|u_t P h\|_2\le\|u_t\|_4\|h\|_2 .
\]
Iterate backwards from the last multiplier, using $\|u_{t_j}\|_2\le\|u_{t_j}\|_4$ and integrating against $\mu$. This proves (6). In particular we do not need a two-chain hypercontractivity assumption or independence of the fields at widely separated times.

## 5. Counting paths and mixing in sweep time

Use $T=JL$ and divide the interval $[i,T]$ of (3) into blocks of $L$ steps aligned from the end, with the first block possibly shorter. There are $m\le J$ blocks. Keep just the successive path endpoints $z_0,\ldots,z_m$ with $z_0\in B$, $z_m\in A$. Write $r_j=d(z_{j-1},z_j)$.

In a block with $r_j>wL$ some step travels at least $r_j/L$. Before the first such step the accumulated travel is less than $r_j$, so its origin lies within $r_j$ of $z_{j-1}$. By (5) one can specify the time, origin and type of a necessary event with at most $3L(2r_j+1)^4$ choices. This union bound costs no factor for the intermediate shorter path. For fixed choices in all such blocks, group their events by type and block parity. Select a group carrying at least one sixth of the total $r_j$ over these blocks. Its times are separated by an intervening full block. Applying (6) to this deterministic group bounds the probability by
\[
  \exp\left(-\frac{\alpha}{L}\sum_{r_j>wL} r_j\right),
                       \qquad \alpha=\frac{1}{288H}.
\]
The group can be chosen from the specified data alone. If there are no long blocks use the bound one.

Thus for given block endpoints the probability is at most the product of $3L e^{\alpha w}(2r_j+1)^4e^{-\alpha r_j/L}$ over all blocks, allowing the trivial bound for short blocks. Counting successive endpoints costs at most another $(2r_j+1)^4$. Since $\sum_j r_j\ge d$, the probability of a discrepancy anywhere in $A$ is at most
\[
 |B|e^{-\alpha d/(2L)} M_L^m,\qquad
 M_L=3L e^{\alpha w}\sum_{r\ge0}(2r+1)^8e^{-\alpha r/(2L)}.
                                                                    \tag{8}
\]
Here $M_L\ge3$ and $M_L\le C_w L^{10}$ by grouping $r$ in intervals of length $L$. The torus cannot increase the counts. The argument sums over prescribed endpoints, events and times. Conditioning on an observed path would invalidate (6).

Finally, for any length-$L$ transition $P$ and centered bounded real $h$, compare the quadratic coefficients at zero in
\[
               \mu[(1+uPh)^4]\le (1+u^2\|h\|_2^2)^2 .
\]
They give $\|Ph\|_2\le 3^{-1/2}\|h\|_2$, also for complex $h$ by real and imaginary parts. The residual $|\mu(gP_{1:T}f)-\mu(g)\mu(f)|$ is at most $3^{-J/2}\|g\|_\infty\|f\|_\infty$. This needs no self-adjointness of the ordered sweep.

Take
\[
 J=\left\lfloor\frac{\alpha d}{4L\log M_L}\right\rfloor,
 \qquad \rho_L=\frac{\alpha}{8L\log M_L}.
\]
For each $m$ there are $L$ initial steps $i$ giving that many blocks. Summing (3) with (8) costs at most $3L|B|e^{-\alpha d/(4L)}\|g\|_\infty\|f\|_\infty$ by the geometric series. The residual costs at most $\sqrt 3 e^{-\rho_L d}\|g\|_\infty\|f\|_\infty$ since $\log 3>1$. The empty sum when $J=0$ causes no problem. Repeat with probes exchanged to obtain (1), for example with $C_L=3L+\sqrt3$. No step requires a relation between the price in (4) and $L$.

### An invariant-subspace weakening

For these Wilson laws it even suffices to assume the norm bound on **gauge-invariant functions**. The two field events in (5) only use hot-face indicators, hence are invariant even if the repair algorithm breaks gauge covariance. Each $K_t$ commutes with gauge transformations since the law is invariant and each exterior sigma algebra is preserved. Thus (6) for the needed events only uses invariant multipliers and invariant continuations. The contraction for the residual is needed on invariant probes only. For $d>2$ the vertex sets of the two link supports are disjoint. Averaging $fg$ over independent vertex gauges then gives the product of the two gauge averages, with no increase in supports or suprema. Invariance of $\mu$ therefore recovers (1) for arbitrary probes as well. For $d\le2$ enlarge the constant using the trivial covariance bound. This weakening does not justify testing a selected family of invariant probes.

## 6. Physical consequence and limits

Use time last, $\Theta$ the reflection at zero with reversal of directed links as needed and complex conjugation, $\tau_n$ translation forward by $nD_k$ sites, and $\partial=1-\tau_1$. At each fixed lag for the bounded continuous cylinder tests of [the single-grid argument, (2)](../proofs/retained-gap.md#1-the-one-remaining-dynamical-hypothesis-of-this-test), the supports of $\Theta\partial f$ and $\tau_n\partial f$ have distance at least $nD_k/(2b)-O_{f,k,b}(1)$ eventually in period. Both means vanish by stationarity and tile counts are bounded at fixed probe. Pass first along the matched parent limit $N\to\infty$ at fixed periods, then along the selected increasing periods on all fixed windows. Only then take the lag root. This gives even the limsup bound there with
\[
                              m=\rho_L D_k/(2b).
\]
With all the additional hypotheses of [the retained proof, §7](../proofs/retained-gap.md#7-stronger-version-using-whole-words), the physical energy above the vacuum in each covered phase has lower edge at least $\min(m,3D_k/(8X^2))/\ell_0$. With just the stress version the bound is $\min(m,D_k/(4X^2))/(2\ell_0)$. Nonzero positive spectral weight, completeness and identification of the physical theory require the separate inputs there. Sweep time is auxiliary. There is no direct identification of either sweep spectrum or the tile algebra with the physical ones.

A necessary scale follows on the same matching as the [block scale test](../proofs/block-scale.md). The whole-word cap exceeds $m$ eventually, so for its fixed nonzero positive-energy difference pairing $B$,
\[
             \frac{bL\log M_L}{D_k}
              \ge \frac{\alpha}{16\log(B(0)/B(1))}.
\]
Thus boundedly many sweeps with fixed geometry on tiles polynomial in $X$ cannot work cofinally under those assumptions. This does not exclude one fixed depth or $L$ very large in $k$.

### Controls and prior art

* A product law is refreshed in one sweep. For a nonproduct example take independent disjoint pairs of fair signs with joint density $1+\lambda xy$ against fair product, $|\lambda|\le1/\sqrt3$, with each pair neighboring. If $x$ is refreshed before $y$, first average the test over $y$ given $x$ to get $a+cx$, then the sweep gives $a+\lambda c y$ on the old field. For real coefficients its fourth moment is at most $(a^2+c^2)^2$ by expansion. Conditional expectation contracts $L^2$. Reverse the roles for the opposite order. The product estimate follows by applying each factor's bound with the other variables fixed and using $\|h\|_{L^4_y L^2_x}\le\|h\|_{L^2_x L^4_y}$ by Minkowski. Positivity handles complex tests. This checks nonvacuity outside Wilson theory.
* The [tilted phase mixture and gapless Gaussian controls](shield-bootstrap.md#7-why-one-ordinary-mean-can-be-misleading) have only short factors and violate (1) at growing distance. Hence they cannot have the assumed uniform sweep bound. In a decoupled product the sweep restricted to functions of either factor is its own sweep, so testing only a good sector could miss such a spectator. A sector lost before the retained level requires the separate physical readout hypotheses.
* [Bertini, Cancrini and Cesi, Theorem 4.1 and Lemma 4.2](https://www.numdam.org/item/AIHPB_2002__38_1_91_0.pdf#page=13) combine finite propagation with relaxation for a finite-range continuous gas. [Kastoryano and Eisert, Theorem 9](https://arxiv.org/pdf/1303.6304#page=12) use locality and a gap for a reversible Liouvillian. [Gandolfi, Theorem 3.1](https://arxiv.org/pdf/1804.04247#page=10) bounds event covariance by active hyperbond connectivity in a static two-copy representation. These precedents motivate different parts of the argument. None is invoked for coalescing proposals with unequal exteriors or for the several-time estimate (6). I make no priority claim.

The remaining Wilson question is uniform ordinary single-field hypercontractivity at one fixed stop and tile scale. The representation and rare-factor price alone do not establish it.

### Subsequent comparison

After writing the argument above I compared [the concurrent proof](../proofs/sweep-propagation.md), SHA-256 prefix `e5afed285e27`. Its conditional implication also passes. In its (9) swapping the components meeting $B$ changes $g(X)-g(Y)$ to its negative and gives the required identity with the factor $1/2$. The resulting $X'$ agrees with $X$ off those components, as does the second output of my initial update. Its separate Cauchy–Schwarz loss for the initial event is safe. Its use of residue classes in (5) is valid by applying the spaced-time bound to the $h$th powers, and its forward segment bound only needs one aligned product. Counting endpoints for each individual step gives its stated positive rate. My §5 instead counts block endpoints and one necessary large step per long block, saving a factor of order the hypercontractivity time in the large-time scaling of the sufficient rate. The invariant-subspace weakening and this quantitative refinement are additional observations for review.

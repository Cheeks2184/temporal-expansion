# Audit of spatial propagation under cyclic resampling

16 December 2026. Independent analytic review of [sweep-propagation](../proofs/sweep-propagation.md), SHA-256 `e5afed285e272a66f0df0bfe279c09a4e4a4c2cd084cd0a01c6666818f866d05` (19,532 bytes). Equation numbers refer to that version.

**Verdict. The conditional implication passes, including the displayed rate.** I found no invalid step in (1) through (9) or the physical transfer with the stipulated whole-word inputs. The sweep estimate (1) remains open uniformly in the period. Below I give two useful precision points about the record and the filtration, a fixed-period check on the actual law, and a sufficient single-interval test for the weaker hypothesis in §6. The last two are additional arguments for review. This audit does not certify the separate quantitative improvement in [shield-sweeps](shield-sweeps.md).

## 1. Which law is conditioned

Use the stated compact connected simply connected simple group and faithful unitary representation, all sectors, price $1-\operatorname{ReTr}(V_f)/d_{\rm rep}$, probability Haar on positive links and the matched periodic Wilson cube of side $P_pD_N$ at $\beta_{NpN}$. The actual blocking history gives the density $p$ of $\mu$ on side $P_pD_k$ with spacing $\ell_0/D_k$. Fix one sufficiently fine $k$, then the tile scale $b\ge X_k^3$ sufficiently large. The deterministic partition, coloring and order may be chosen for each torus before sampling, with common bounds and padding. The conflict degree is at most $(2w+1)^4-1$ even with wraparound.

I checked the local November source at [revision c1bb5a55](https://github.com/yang-mills-group/OpenAI-YM-20261104/tree/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM), Apache 2.0 with notices. In [History](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/RG/History.lean#L155-L241) the evaluation, initial density and successive pushes are functions with actual equalities. [Law](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/OPE/Therm/Law.lean#L31-L55) gives pointwise positivity, normalization and symmetry. [Block](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/RG/Block.lean#L39-L78) gives the product output noise. I import the [shell estimates](../proofs/coarse-shield.md) at `8ce1f31de88d` and the [restoration and truncation argument](shield-bootstrap.md) at `eacc36a1190c` with [its audit](shield-bootstrap-audit.md) at `f5d81939f836`. No independent replay of the construction.

For fixed exteriors $e,e'$ of the current color and free interiors $u,v$, put $D(e)=\int p(e,u)\,du$. If $a_\eta$ is the conditional probability of the union mask and activity record $\eta$, the joint density at that record is
\[
 \frac{p(e,u)p(e',v)}{D(e)D(e')}a_\eta((e,u),(e',v)).
\]
Both denominators are positive and finite. The [local Borel filling](../proofs/plaquette-healing.md#4-ratios-and-exceptional-sets) can use identical deterministic conventions for both members. Freeze the union mask through all partial restorations. At that mask all starting indices are fixed, with no separate probability factor for their choice. Each tail $e^d$ times the inactive probability is $e^{-a_j}$, and times the active probability is $e^d-e^{-a_j}$. This is nonnegative everywhere on the matching fiber by the deterministic sparse-predecessor bound, including the jump to an exact terminal value. Its positive part extends the factor locally. Multiplying by all local mask constraints gives the claimed product for **every** $e,e'$, including $e=e'$. One could change a generic disintegration of two independent diffuse exteriors arbitrarily on that diagonal. The density calculation avoids that problem.

**Record convention.** Condition here on the bits, integrating out the uniforms. Keeping their exact values would leave different factors. For example, take two signs in each replica, with pair density proportional to $e^d$ against fair product, $d=(a/2)(x_1x_2+y_1y_2)$, $a=\log 2$. The inactive bit alone makes the density constant because its probability is $e^{-a-d}$. Requiring also that the activation uniform lie below $1/4$ forces $d=-a$, since the three activation thresholds are $0,1/2,3/4$. The two sites in each member are then perfectly anticorrelated despite the inactive bit. The candidate exposes only the indices as required.

Use declared supports, even for a factor whose value happens to be constant at the observed argument. These supports can use the entire prescribed truncation windows. An input-dependent minimal support could change under an attempted swap.

Only free tiles in a common factor are joined. Shared fixed exterior arguments cause no dependence after conditioning. On every positive-mass record product Haar thus gives a product of normalized component laws $\bigotimes_C Q_C$. If a component is untouched, swapping it preserves each incident factor, since all paired exterior arguments there agree. The symmetry is needed for each factor, beyond just symmetry of the full unconditioned pair. Hence $Q_C^1=Q_C^2$ on those components. Given that record the second output has law
\[
  \bigotimes_{C\ \mathrm{touched}} Q_C^2
       \otimes \bigotimes_{C\ \mathrm{untouched}} Q_C^1
  =\bigotimes_C Q_C^2 .
\]
The first output is unchanged. Averaging the record recovers both entire heat baths at each joint past. This proves the Markov law of either trajectory by iteration, including for correlated incoming fields. It imposes no requirement that the output pair still realize the record.

## 2. Large displacements from one update

A short factor meets at most one updated tile. Between distinct updated tiles in one component every connecting hyperedge therefore comes from a long factor. The step to a differing exterior can use one final short factor. Radius $4s$ suffices for the site read and face margin in tiles, so the surplus for $c>w+10$ absorbs that final step. An isolated updated tile with only short incident factors can move a discrepancy by at most $w$. The same argument with no exterior step works inside the initial swapped component.

Failure at the preceding dyadic scale gives $R_y\ge bs/64$. At a nonterminal start the maximizing set has size $n<bs/32$ and lies in the site ball. At the terminal start the ball covers the torus, allowing $n$ to exceed $bs$. More than $\epsilon n$ distinct union faces implies more than $\epsilon n/2$ in at least one member, even with overlap. The member can change from ball to ball.

For a single member set $K=(2/3)(\log X)^3$ as in the shell calculation using the [paid array](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/Integration/WilsonThermalReplicaChessboard.lean#L61-L86). Order $q>\epsilon n/2$ distinct faces by first visits in a traversal from the root. Total travel is at most $2n<4q/\epsilon$, with zero increments allowed for several faces at one base. The weighted increment sum including plane is at most $6(1+2/(e^\epsilon-1))^4\le486\epsilon^{-4}$. Thus the witness probability per tile and scale is bounded by
\[
 (2b)^4\sum_{q\ge\epsilon bs/128}
   (486e^4\epsilon^{-4}e^{-K})^q
 \le 2(2b)^4 e^{-K\epsilon bs/256}.
\]
There is no sum over animals or extra factor from summing $n$. In disjoint enlarged balls all lists are jointly distinct. Apply the all-subset bound **before** relaxing the count to unrestricted walks. For the coin alternative index by site and scale within each update, charging at most $(2b)^4\,2a_j$ per ball, with independent arrays including unused entries. Both bounds are at most $e^{-\Lambda s}$ at the stated choices of $k,b$ for any required fixed $\Lambda$. No pinned-exterior estimate was used.

Greedy selection covers each removed ball by tripling the radius of an intersecting selected ball of at least its size. Consecutive old intersections give consecutive triple intersections even on the periodic metric. Erasing loops leaves a simple chain with disjoint untripled balls and displacement at most $6cS$ for $S=\sum s_i$. The first center has at most $(6cs_1+1)^4$ choices and each later one at most $(6c(s_{i-1}+s_i)+1)^4$. Including compositions gives at most $A^S$ lists, for example $A=2^9(6c+1)^4$ using $1+s\le2^s$.

Assign one valid type per selected ball **after** shortening. One type covers at least $S/3$ by size. In its single-type event keep disjointness and geometry, then forget all certificates outside its subset. The subset choice costs at most $2^S$. This yields (3)–(4) with
\[
 R=2A e^{-\Lambda/3}<1,\qquad
 \kappa=-\log R/(6c),\qquad C_0=\max(e^{\kappa w},(1-R)^{-1}).
\]
In particular there is no product assumption across replicas or across paths. The internal entropy of each step is paid before the time estimate.

## 3. Ordered products and hidden proposals

Let $a=s_0l$, $P=K_1\cdots K_a$. For bounded centered real $f$ the quadratic coefficient test gives $6\|Pf\|_2^2\le2\|f\|_2^2$. Extend by density. The adjoint has the same centered norm, but no reverse-order $2\to4$ inequality follows by adjunction. None is required. A forward segment of length $h=a+l$ loses at most $l-1$ steps before alignment. Its prefix contracts $L^4$, its suffix contracts $L^2$, and the aligned middle maps $L^2$ to $L^4$ by (1).

For observation times $j<j'$ at distance at least $h$ the transition on functions is $Q=K_{j+1}\cdots K_{j'}$. The bound $\|u_j Qv\|_2\le\|u_j\|_4\|v\|_2$ iterates backwards, ending with integration against $\mu$. The chain has common one-time law $\mu$ and a fixed time-dependent schedule. Shift invariance of the path law is unnecessary. Hölder across residues modulo $h$, using $u_j^h$ within each residue and then taking the $h$-th root, gives (5).

**Filtration convention.** At step $i$ include all previous proposals, records, used randomness and outputs, with fresh independent randomness still unrevealed. On either side let $I_i$ be the prescribed proposal indicator and $p_i=(K_i1_{A_i})(X_{i-1})$. Then $\mathbb E[I_i\mid\mathcal F_{i-1}]=p_i$ and $\mathbb E[I_i/p_i\mid\mathcal F_{i-1}]=1_{\{p_i>0\}}$ with the zero convention. Products over deterministic selected times are nonnegative supermartingales. No inverse-moment hypothesis is needed. Almost surely
\[
 \mathbb E\prod_i I_i
 =\mathbb E\left[\sqrt{\prod_i (I_i/p_i)}\sqrt{\prod_i p_i}\right]
 \le(\mathbb E\prod p_i)^{1/2}
 \le\prod\mu(A_i)^{1/(8h)} .
\]
The last step applies (5) at times $i-1$ since $\int p_i^{4h}\,d\mu\le\mu(A_i)$. This is valid even when the second proposal is discarded. It would not justify choosing events by first seeing the completed path.

For a prescribed sequence of origins and lengths, take the union over assignments to the three types. Hölder with exponents $3,3,3$ gives (7), since the coin group even has exponent one before Hölder. For an extra initial event use its unconditional bound $3p_{r_0}$ and Cauchy–Schwarz against the suffix, whose unconditional chains each start with law $\mu$. This gives the stated $1/(48h)$ including the initial step. Alternatively, draw a common full predecessor of law $\mu$ in (9) and keep just its exterior. Both $X$ and $X'$ have the correct transition conditionally on that predecessor. The ratio proof then includes the insertion itself and $1/(24h)$ suffices. The weaker printed constant is safe.

## 4. Insertion, path sum and energy

Equation (8) telescopes because $f_{i+1}-f_i=(1-K_i)f_{i+1}$. In (9), before recording, $\mathbb E[f_{i+1}(X)g(Y)]=\mu[(K_i f_{i+1})(K_i g)]$ by conditional independence. Given the common exterior and record, swapping the components meeting $B$ is a measure-preserving involution which reverses the sign of $g(X)-g(Y)$. This works for arbitrary nonlinear $g$ because all its updated arguments are exchanged together. Exterior arguments agree. This proves the half-difference identity. The suffix coupling has the specified conditional marginal expectations given all insertion data.

Trace a final discrepancy back through exterior holds or touched components. It must end in an initially swapped component meeting $B$. If $B$ misses the color, the summand vanishes. Use the probability of the existence of such a path by summing over deterministic vertex lists. Centering $f$ leaves its differences unchanged, so the insertion costs at most $2\|f_{\rm original}\|_\infty\|g\|_\infty$ times that probability.

With the candidate's $C_1,\rho,L$, split $\sum r_i$ in half. One half pays for $d=d(A,B)$ and the other sums the next vertex using an injective shortest representative on the torus. This costs $|B|L^m e^{-\rho d/2}$ for $m=t-i+1$. For the printed $t$ the sum over insertions costs at most $4|B|e^{-\rho d/4}$ in units of the original sup norms. The residual obeys
\[
 3^{-\lfloor t/a\rfloor/2}
 \le 3^{(1+1/a)/2}
       \exp[-\rho d\log 3/(8a\log(2L))].
\]
This includes $t=0$. Exchange supports and split complex probes into real and imaginary parts. For (2) one may take $C=16$ and the printed $\gamma$. Empty supports give zero covariance.

For the [one-grid test](../proofs/retained-gap.md) at `dab8aaa2ce45`, time is last, $\partial=1-\tau_1$ and $\Theta$ reflects at zero, reverses directed links as needed and conjugates the entire first difference. Both $\Theta\partial f$ and $\tau_n\partial f$ have zero ordinary mean by the actual symmetries. At each fixed integer $n$, the separation in tiles is at least $nD_k/(2b)-O_{f,k,b}(1)$ eventually, since the longest tile interval is $2b$. The tile counts are bounded for a fixed probe. Take the matched parent limit first at fixed selected period, then the increasing-period limit on fixed continuous cylinders, finally the lag root. This yields even the limsup bound with $m=\gamma D_k/(2b)$.

Equivalently, on buffered gauge-invariant polynomials the reflected quadratic form of $(1-T_k)v$ at lag $n$ is $\int x^n(1-x)^2\,d\sigma_v(x)$ for the positive contraction $T_k$. Any mass in $(e^{-m},1)$ contradicts that bound. Density excludes this open interval in the retained spectrum, leaving the stationary point alone. The [band inclusion (9)](../proofs/retained-band.md) at `4aac2a5142b3` then gives the advertised lower bound $\min(m,3D_k/(8X_k^2))/\ell_0$ above the vacuum in every covered phase. This uses the same all-order history, signed localization, physical word coverage and phase support. The weaker stress route alone gives only $\min(m,D_k/(4X_k^2))/(2\ell_0)$. Nonempty positive spectrum and physical identification are separate obligations. Sweep time never enters the unit conversion.

## 5. Checks and a weaker sufficient test

**Finite-period check on the actual law.** Fix $k,p$ and let $J$ count all retained positive links. The single-link log oscillation bound gives $e^{-D}\le p(V)\le e^D$ with $D=C X_kJ$, uniformly in parent cutoff. Each conditional color density relative to its Haar law lies between $e^{-2D}$ and $e^{2D}$. A full sweep $S$ samples each coordinate exactly once. Multiplying its successive densities gives a kernel relative to $\mu$ between $\delta=e^{-(2l+1)D}$ and $M=\delta^{-1}$. Splitting off $\delta\mu$ gives centered norm at most $1-\delta$, while Cauchy–Schwarz gives $\|S\|_{2\to\infty}\le\sqrt M$. Choose $s$ with $\sqrt M(1-\delta)^{s-1}\le1/2$. For centered $g$ put $u=\|g\|_2$. Expanding around a real constant $z$ gives
\[
 \mu[(z+S^s g)^4]\le z^4+\tfrac32 z^2u^2+\tfrac12 |z|u^3+u^4/16
 \le (z^2+u^2)^2 .
\]
Thus (1) holds for some $s$ even uniformly in $N$ at fixed period. This estimate deteriorates with the entire retained volume. It cannot yield the period-uniform hypothesis.

**Single-interval alternative.** In addition to a uniform centered contraction after fixed sweeps, it suffices to have some fixed $H\ge1$ and $C,c>0$ such that for every starting color $i$, tile $x$ and $r>w$,
\[
 \|M_{K_i1_{E_{x,r}}}\,K_i\cdots K_{i+H-1}\|_{2\to2}\le C e^{-cr},
\]
where $M_v$ multiplies by $v$. This refers only to the deterministic one-field events of §3. For selected pre-update times spaced by $H$, the intervening suffix contracts $L^2$ and the last multiplier acts on $1$, which the extra kernels preserve. Thus backward iteration bounds the expectation of the product of the $p_i$ by the product of these bounds. Arbitrary times cost a power $1/H$ by residues and $p_i^H\le p_i$. The ratio argument costs another half power. Increase $C$ for short displacements. This proves the path input in §6. Hypothesis (1) implies the displayed test at $H=h$ by Hölder and (4). Whether the restricted test can be proved directly for Wilson remains open.

**Negative controls.** For the refresh-or-hold kernel of §6 the exact persistence probability over $t$ transitions is $p(1-\delta+\delta p)^t$. Choosing $ct>1$ and letting $p\downarrow0$ defeats the proposed product bound. Even a bounded defective sweep norm need not enforce uniform strict contraction in general. For fair signs with density $1+\lambda xy$ relative to fair product, $0<\lambda<1$, one sweep refreshing $x$ then $y$ maps into functions of the old fair $y$, giving norm at most $2^{1/4}$ from $L^2$ to $L^4$, yet it sends $x$ to $\lambda y$. Let $\lambda\uparrow1$. This control loses uniform finite energy. In finite range the [tilted phase mixture and gapless Gaussian](shield-bootstrap.md#7-why-one-ordinary-mean-can-be-misleading) violate (2), so cannot meet the uniform contraction hypothesis there. A decoupled slow factor is detected by testing functions of it alone. A factor erased by the retained map would require the separate band inclusion to rule it out.

## 6. Primary comparisons

* [Sheffield, §8.1.3, Lemmas 8.1.5–6](https://arxiv.org/pdf/math/0304049#page=102) gives conditional component symmetry and measure-preserving swaps for two random surfaces with boundary data. [Hasenbusch, pp. 9–10](https://arxiv.org/pdf/1410.7161#page=9) exchanges clusters away from fixed spins in a paired simulation. [Gandolfi, Theorem 3.1](https://arxiv.org/pdf/1804.04247#page=10) bounds static event covariance by active hyperbond connectivity. These are close to the swap in (9). Here the second output can also copy a component while the first stays fixed.
* [Dyer, Sinclair, Vigoda and Weitz, Lemma 3.1 and §4](https://people.eecs.berkeley.edu/~sinclair/st_full.pdf#page=8) control disagreement paths and derive spatial mixing for local spin dynamics. [Bertini, Cancrini and Cesi, Theorem 4.1 and Lemma 4.2](https://www.numdam.org/item/AIHPB_2002__38_1_91_0.pdf#page=13) combine relaxation with finite propagation for a finite-range continuum gas. The present resampling can have arbitrarily long jumps within a single color.
* [Mossel, O'Donnell, Regev, Steif and Sudakov, Theorem 5.4](https://arxiv.org/pdf/math/0410560#page=14) bound visits to prescribed sets along inhomogeneous reversible finite chains by spectral gaps. Their bound allows the refresh-or-hold behavior above. The present estimate uses forward hypercontractivity and a separate conditional ratio for discarded proposals.
* [Galves et al., Theorem 1](https://arxiv.org/pdf/1008.2740#page=6) decompose infinite-range single-site rates into local kernels. Here the positive decomposition is of the paired static density. [Caputo and Parisi, Theorem 2.3 and Corollary 2.4](https://arxiv.org/pdf/2004.10574#page=7) start from spatial mixing to obtain block entropy inequalities. Neither supplies the unproved cyclic sweep input.

These comparisons establish context only. I make no priority claim.

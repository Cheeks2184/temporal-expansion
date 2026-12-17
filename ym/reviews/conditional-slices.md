# Conditioning on a distant slice and the logarithmic trace difference

Independent research review, 16 December 2026 (Chicago). I examined the [base criterion](../proofs/log-period.md) and the [information proof](log-period-independent.md) at `fc77c9e26efba48db194ecfefc109b732e73d6fb`. The question supplied the candidate information inequality and the idea of a time-odd probe. The derivations and controls below are analytic, pending independent review. I did no Lean replay or Wilson measurement.

**Verdict.** The conditional information bound holds. If $X_b-X_n=O(L^{-p})$ for some $p>0$, it gives a physical gap of at least $p/(c\ell_0)$ under the same reconstruction hypotheses. For $0\le\alpha<1$ the proposed replacement remains **open for Wilson theory**. There is an obstruction to deducing it by the existing finite-cube methods alone. A local, axis-permutation symmetric model with positive transfer in every coordinate and strictly positive finite-volume weights has $X_b-X_n=o(1)$ and a bounded local time correlator with positive rates accumulating at zero. Even a probe odd under both space and time reflection fails the required conditional concentration. The model violates the relativistic forward cone. The distinction matters because the original packing estimates precede all use of that cone.

## 1. A finite conditional information inequality

Keep the [same group, reference unit and matching witnesses](../proofs/window.md#1-regulated-question-and-units). Use probability Haar, the Wilson plaquette cost $\beta_{Np}(1-\operatorname{ReTr}U/d)$, and the full raw spatial slice space with gauge projection in the transfer. Split slice weights equally and integrate the connecting links. Let $K$ be the transfer divided by its Perron value, $K_s$ its $s$-step kernel, $Z_s=\operatorname{Tr}K^s$, $X_s=\log Z_s$. Use $L=P_p$, $a=1/D_N$ in units of $\ell_0$, $n=L/a$, $b=\lceil c\log L/a\rceil$ for fixed $c>0$. Only the time length changes in the shorter trace. Write
\[
                     \Delta_b=X_b-X_n\ge0 .
\]
This is a difference of **Perron-normalized** log traces. Taking the same difference of raw logs would retain a bulk term. Use the unbounded selected periods and arbitrarily fine meshes of the base criterion, taking mesh limits first on the actual words. The transfer inputs used below are the symmetric positive kernel, the contraction on slice $L^2$, cyclic integration and the nonnegative operator spectrum verified in the [base audit](log-period-audit.md#finite-transfer-and-placement).

Let $C$ be one complete spatial slice in the long complementary arc between the slabs $A,B$. Enlarge the slabs along that arc all the way to $C$. Conditional on $C=z$, the two enlarged paths have common boundary $z$, other ends $x,y$ and an unobserved gap $h$ from $x$ to $y$. Write $r,s$ for the lengths from $z$ to $x,y$, so $r+h+s=n$. Use $r,s,h\ge 2$. Relative to the two open path measures from $z$ with kernel weights $K_r(z,x), K_s(z,y)$ after integrating their interiors, the conditional joint density is $K_h(x,y)/K_n(z,z)$. The law of $z$ is $K_n(z,z)\,dz/Z_n$.

Set $f(x)=\sqrt{K_{n-h}(x,x)}$ and $u_j=K^j f$. Compare with the conditional product reference having densities $f(x)/u_r(z)$ and $f(y)/u_s(z)$ against the two path measures. Chain rule and data processing give
\[
 I(A:B\mid C)\le
 E\log\frac{K_h(x,y)}{f(x)f(y)}
 + E\log\frac{u_r(z)u_s(z)}{K_n(z,z)} .                         \tag{1}
\]
Both expectations are under the true joint law. In the first, the $(x,y)$ marginal is $K_h(x,y)K_{n-h}(x,y)/Z_n$. By positivity of the operator power, $K_{n-h}(x,y)\le f(x)f(y)$, using the continuous kernel on a compact full-support space. The expectation of the first ratio is therefore at most $Z_{2h}/Z_n$. The second ratio has expectation
\[
     \langle f,K^{n-h}f\rangle/Z_n\le\|f\|_2^2/Z_n=Z_{n-h}/Z_n.
\]
Jensen separately on the two terms proves
\[
 \boxed{ I(A:B\mid C)\le (X_{2h}-X_n)+(X_{n-h}-X_n) . }          \tag{2}
\]
When $b\le 2h\le n$ and $n-h\ge b$ this is at most $2\Delta_b$. In fact convexity of $X$ gives $X_{n-h}-X_n\le h\Delta_b/(n-b)$. These inequalities allow an arbitrary location of $C$ subject to the indicated path lengths.

## 2. A physical conclusion when the difference decays as a power

Let $F$ be a bounded positive-time word substitute in a fixed open slab, with the uniform support and separated-pair approximations in [§5 of the base proof](../proofs/log-period.md#5-a-fixed-time-passage-with-no-moving-time-continuum-assumption). Let $G=(1-\tau_2)F$ for a **forward time** shift by two reference units. Write $\Theta$ for time reflection with conjugation and $R_j$ for linear geometric time reflection about height $j$, reversing oriented links. On the negative slab,
\[
 \Theta G=(1-\tau_{-2})\Theta F
          =(1-R_0)\Theta F+(1-R_{-1})R_0\Theta F .
\]
Each summand is odd under its own reflection. For each summand separately take $C$ at the antipode of that reflection center, possible on the even parent periods. The reflection fixes the entire spatial configuration there pointwise. Thus the conditional mean of the summand is exactly zero. Its support can now extend across time zero but stays in a fixed bounded interval. This decomposition does not require any spatial reflection law for the continuum labels.

Take a common integer time shift $u=(c/2)\log L+O_F(1)$ rounded up with sufficient constant padding that both applications to $\tau_u G$ have $2h\ge b$. Under $Q=P_C P_{A|C}P_{B|C}$ each of the two products has zero mean. Since $D(P_{ABC}\Vert Q)=I(A:B\mid C)$, Pinsker and (2) give
\[
 0\le C_G(u/a)=E[(\Theta G)\tau_u G]\le C_F\sqrt{\Delta_b}.       \tag{3}
\]
Here $C_F$ is independent of $L,a$. Only the sum on the left uses reflected positivity. If $\Delta_b=O(L^{-p})$, its upper bound has rate $p/c$ per unit of $u$. Interpolate the original reflected $G$ between gaps zero and $u/a$ by the positive transfer spectral sum, before taking any limits. At fixed integer $t\ge0$ the upper bound becomes $C_G(0)e^{-pt/c}+o(1)$ in the upward direction, uniformly for bounded $C_G(0)$.

Apply the prescribed literal limits at fixed $0,t$, then send the separated-pair error to zero. Expanding the two time shifts gives four products, each with strict time ordering on each side and disjoint positive and negative heights. In a phase $\chi$ the vector is $(1-e^{-2H_\chi})v_{\chi,F_*}$ for the literal word $F_*$. The mixture upper bound for its heat pairing has the same rate. A continuous nonnegative cutoff in $e^{-H_\chi}$ supported inside the image of $(0,p/c)$ has continuous expectation by polynomial approximation, bounded zeroth moments and the phase-continuous paired moments. Positive weight there in one phase would give positive mixed weight on a compact subinterval by full support, contradicting the rate at large integer $t$. The time difference is injective on that band. [Totality, the unique vacuum and nontriviality](../proofs/window.md#2-why-the-point-words-see-the-physical-space) give the claimed positive finite edge in every covered phase. No finite-volume gap or pure phase selection follows.

For $\Delta_b=O(L^\alpha)$, a possible further input is a bound under the conditional product law,
\[
 \log E_Q \exp\left(z\sum_{i=1}^J F_i(A)V_i(B)\right)
       \le C(1+\Delta_b)+CJ z^2,\qquad |z|\le1,\quad J\asymp L.   \tag{4}
\]
Take translates of bounded unit probes along one spatial line. Use space-odd pieces of the time-odd summands above, by applying the commuting additional difference $1-\tau_{2e_1}$ and decomposing it by two spatial reflections. Use the shifted full difference on the other slab, splitting real and imaginary parts. All pieces can be rescaled by fixed constants. The entropy inequality with (2), optimizing $z$ of order $\sqrt{(1+\Delta_b)/J}$ and using both signs, would give $O(L^{-(1-\alpha)/2})$ in (3). The same passage gives $(1-\alpha)/(c\ell_0)$, removing the spatial comb by the [boost argument](log-period-independent.md#4-from-bounded-probes-to-all-phases). Even an upper bound on the **mean of the conditional log** given $(B,C)$ suffices, by the conditional entropy inequality since their marginal is unchanged. The unconditioned spatial transfer estimate in [the information proof](log-period-independent.md#2-a-spatial-reflection-estimate-without-spatial-mixing) does not prove this.

## 3. A local obstruction with a computable spectrum

This control uses Ising spins and edge labels. It retains finite-range interactions, translations, signed coordinate permutations, ordinary cyclic traces and positive coordinate transfers. All labels are summed in the partition function. The label multiplicities are important because they give nontrivial time correlations while making all allowed spatial configurations up to global sign equally weighted by the *transfer eigenvalues*.

At first take hard constraints on a four-torus, counting measure and one spin $\sigma(x)\in\{\pm1\}$ per site. Each unoriented edge has a label in $\{1,\ldots,q\}$, $q\ge2$. Impose the following local factors, each zero or one.

1. The four spins of every elementary plaquette multiply to $+1$.
2. The labels of opposite parallel edges of every plaquette agree.
3. An edge with unlike endpoint spins must carry label $1$. Every label is allowed for like spins.

Along direction $j$ the bond sign $d_j(x)=\sigma(x)\sigma(x+e_j)$ and the label are constant upon stepping in any other direction. Thus each depends on $x_j$ alone. Conversely any such signs with product one around each direction, any compatible labels and the sign at the origin reconstruct exactly one configuration. In particular the four lists of labeled signs are independent under the uniform admissible law. In a direction of length $l$ the number of lists is
\[
                  N_l=\tfrac12[(q+1)^l+(q-1)^l],
\]
by projection onto even parity of the minus signs.

On a spatial slice of side $n$, the three spatial lists give $M=N_n^3$ choices. For each, there are two slice states differing by a global spin flip. In one time step the lists must persist. The sign at the spatial origin either stays, with $q$ choices for the common vertical label, or flips, with one choice. Hence the transfer has $M$ identical blocks
\[
      \begin{pmatrix} q&1\\1&q\end{pmatrix},
      \qquad \rho=\frac{q-1}{q+1},\qquad
      Z_l=M(1+\rho^l).                                           \tag{5}
\]
Invalid slices give a zero block. Equivalently the raw partition function is $2N_n^3N_l$. The top normalization in (5) is $(q+1)^l$. The same computation works in every direction on the cube. The multiplicity $M$ cancels from $X_b-X_n$ but contributes at least order $n$ to $X_n$.

For a target physical rate $m>0$ choose $q=\lceil\coth(am/2)\rceil$. Then $-a^{-1}\log\rho\to m$ as $a\downarrow0$. The correlation from an interval of $k$ steps in one direction is
\[
                 R_n(k)=\frac{\rho^k+\rho^{n-k}}{1+\rho^n} ,
\]
by the same even parity projection. For an arbitrary displacement the spin two-point function is the product of the four factors. Its limit at fixed physical displacements, first in mesh then in period, is $e^{-m(|t|+\sum_j |x_j|)}$, where the sum is over the three spatial axes.

As a small exact check I enumerated spin lists for $q=2,3$ and $2\le n\le5$. For each $0\le k<n$, summing $\sigma(0)\sigma(k)q^{\#\{\text{equal neighboring pairs}\}}$ over periodic spin lists gave $(q-1)^k(q+1)^{n-k}+(q-1)^{n-k}(q+1)^k$. This checks only the one-axis count.

For a single copy the right side of (3) has the correct order even with spatial differences. In the inner limit $\Delta_b\sim L^{-cm}$ as $L\to\infty$. Use $F=(1-\tau_{2e_1})\sigma(0,t_0)$ with $t_0>0$ fixed and $G=(1-\tau_2)F$. The same formula for $R_n$ gives, for $u=(c/2)\log L+O(1)$ after the inner limit,
\[
 C_G(u/a)=2(1-e^{-2m})(1-e^{-2m})^2 e^{-m(2t_0+u)}(1+o(1)).
\]
The two displayed factors come from the space and time differences respectively. The image around the far arc has relative size $O(e^{-m(L-2u-O(1))})$. Thus the square root in (3) cannot generally be improved by a growing spatial packing factor, even if only these particular words are tested. The single-copy rate saturates $p/c$ at $p=cm$ within this class of transfer controls.

Take independent copies with $m_j=2^{-j}$ for $1\le j\le k(L)=\lfloor\tfrac12\log_2\log L\rfloor$ on sufficiently large periods. All copies are kept when changing the time length to $b$. After the inner limit,
\[
  0\le\Delta_b=\sum_{j\le k(L)}
   \log\frac{1+\exp(-m_j c\log L)}{1+\exp(-m_j L)}
     \le k(L)\exp(-c\sqrt{\log L})=o(1).                        \tag{6}
\]
Arbitrarily fine meshes achieve the bound with, for example, an added $L^{-1}$. The bounded one-site reading $\sum_{j\le k(L)}2^{-j}\sigma_j$ has limiting time correlation $\sum_{j\ge1}4^{-j}e^{-m_j |t|}$, by sign symmetry, independence and dominated convergence. There is positive weight at every $m_j$ and no time-constant term in this reading. Time differences retain every rate. Spatial differences also retain every rate, since the one-axis spatial factor is strictly less than one at a nonzero shift. Thus a finite-cube estimate supplying a positive exponential rate for all such differenced words cannot hold from these transfer properties alone.

The period dependence in the number of copies is dispensable for a power bound with any $\alpha>0$. Take the first $N$ copies at mesh index $N$ instead. Since $-a^{-1}\log\rho_j\le m_j$, each summand before limits is at most $\min(\log 2,Lm_j)$ by the mean value theorem. Their sum is $O(1+\log L)$ uniformly in mesh. The fixed-time conclusion is unchanged.

### Strict positivity and the simple top

At each fixed finite regulator replace each forbidden factor by $\eta\in(0,1)$, leaving allowed factors one. All entries of every transfer become strictly positive. To check the operator sign, split purely spatial factors equally between the ends. Opposite spatial labels on adjacent slices give positive semidefinite matrices with diagonal one and off-diagonal $\eta$. A crossing plaquette spin factor is the same two-state matrix applied to the spatial bond signs on the two slices. For each fixed assignment of the vertical labels, vertical bond factors are either constant one or the same positive two-state matrix applied to endpoint spins. The remaining vertical-label equalities are nonnegative scalar weights for that assignment. Products are positive semidefinite by the Schur product rule, summation preserves positivity and the split spatial factors act by diagonal congruence. Thus the Perron root is simple and the same argument works in each coordinate.

Finite matrices, Perron values, the two normalized traces and the full cube law vary continuously at $\eta=0$ (simplicity there is unnecessary). Choose a common $\eta>0$ small enough at each regulator to change $\Delta_b$ and the total variation distance from the hard law by less than $1/n$. Keep it fixed in both traces. This proves the control with strictly positive finite weights. It is a regulator-dependent family, with no assertion about a fixed coupling trajectory of a spin model or a Wilson action.

## 4. Why even time-odd conditional concentration fails

One fixed copy of positive mass $m$ suffices. Use positive integer physical shifts $d,\tau$, spatial centers $x_i$ spaced more than $2d$ apart along one line with $J\asymp L$, and time center zero. Suppress the two spectator coordinates. Put
\[
 F_i=\tfrac14\{\sigma(x_i+d,\tau)-\sigma(x_i-d,\tau)
                   -\sigma(x_i+d,-\tau)+\sigma(x_i-d,-\tau)\}.
\]
It is bounded by one and odd under both relevant reflections. In the hard law write $\sigma(x,t)=r(x)S(t)$ on this line, with $r(0)=1$, $S(t)=\sigma(0,t)$. The relative signs $r(x)$ are determined by the slice $C$ at $L/2$ using $\sigma(x,L/2)\sigma(0,L/2)$. Thus
\[
 F_i=v_i(C)D,\qquad
 v_i=\tfrac12[r(x_i+d)-r(x_i-d)],\qquad
 D=\tfrac12[S(\tau)-S(-\tau)] .
\]
The spatial lists are independent of the temporal list and the sign at $C$. Conditional on $C$, $D$ has mean zero and $P(D=1\mid C)=P(D=-1\mid C)=(1-R_n(2\tau/a))/4$. Indeed, the squared difference depends only on temporal bond signs, and reflection gives symmetry. Also $E v_i^2=(1-R_n(2d/a))/2$. These probabilities and expectations stay bounded below by positive constants.

Consequently $\sum_i v_i F_i=D\sum_i v_i^2$ has variance of order $J^2$. For fixed $z>0$ the conditional log moment generating function averaged over $C$ is at least $z E\sum_i v_i^2-O(1)$. This contradicts a uniform $O(1+\Delta_b)+O(Jz^2)$ estimate by taking $z$ sufficiently small and then $L$ large.

Even the restricted product law in (4) fails. Take $V_i$ a time translate of $F_i$ to the second slab, allowing an overall sign for time reflection. Under $Q$ the two temporal differences $D,D'$ are independent given $C$, with each squared difference nonzero with the same fixed positive probability. This last fact uses independence of the temporal bond signs from $S(L/2)$, not independence between different bonds under the parity constraint. Thus $\sum_i F_i V_i=\pm DD'\sum_i v_i^2$. For either sign, conditional on $(B,C)$ with $|D'|=1$, the chance of the positive value $\sum_i v_i^2$ is bounded below. The mean conditional log moment again grows at least as $c_0 zJ-O(1)$ for some $c_0>0$. Jensen gives the same lower bound for the unconditional log under $Q$. These conclusions persist under softening by finite-regulator continuity, reducing $\eta$ further if needed. For example impose total variation error below $e^{-n^2}$, which also controls the bounded exponential moments for $|z|\le1$ under the conditional product law. Indeed the expected variation of either conditional marginal under the original conditioning law is at most twice the joint variation, by adding and subtracting the other conditioning marginal. Products cost at most the sum of the two errors. Conditional log moments are continuous by the same estimate and the lower bound $e^{-J}$ on every conditional moment.

## 5. Scope, prior art and next question

The obstruction is local in the lattice sense and preserves full coordinate reflection positivity in the transfer calculation. It differs from repeating spatial cells by hand as in [the earlier information control](information-pressure.md#7-why-a-local-limiting-tail-alone-is-unsafe). Its mechanism is the multiplicity of label choices on a whole transverse plane. A distant slice can disclose a spatial pattern even though every time-odd probe is exactly centered conditional on that slice. Deterministic spatial weights in the older proof cannot exploit this information.

This is **not a Wilson counterexample**. The alphabet and the softening vary with regulator, the interactions include auxiliary constraints, and the limiting propagator is anisotropic. At energy $m$ its spatial Fourier density is proportional to $\prod_{i=1}^3 2m/(m^2+p_i^2)$, positive even for $|\mathbf p|>m$. Thus it fails the forward-cone hypothesis before any boost or cyclicity issue. The entire spin algebra can also reveal time-invariant relative spatial signs. No claim of a relativistic pure phase is possible. A decoupled static label alone would cancel from $\Delta_b$ without this obstruction for observables on the other factor. Here the local reading uses the relative signs and the temporal fluctuation together.

There is a simple Euclidean way to detect the defect. In one space-time plane use $s=t+x$ and $v=t-x$. Reflect $s\mapsto-s$. For three points at common $s>0$ and $v=0,\delta,2\delta$ with $s<\delta<2s$, the limiting reflected spin matrix has entries $\exp[-m\max(2s,|v_i-v_j|)]$. Every diagonal and adjacent entry equals $e^{-2ms}$, while the outer pair has smaller entries. It cannot be positive semidefinite, since equal unit-normalized Gram products of neighbors force all three unit vectors to coincide. This rules out reflection positivity in all continuum directions despite positivity in each coordinate direction.

For background on plane degeneracy and bond variables see [Johnston, Mueller and Janke, v1](https://arxiv.org/abs/1507.05784v1) and [Mueller, Janke and Johnston, v5](https://arxiv.org/abs/1601.03997v5) under the licenses on those arXiv records. They discuss lower-dimensional plaquette Ising systems. The edge labels, transfer count, conditional concentration test and use of many rates above are derived here. No external material was copied and no priority claim is made. The Wilson reconstruction dependencies are those of the [source and algebra audit](log-period-audit.md), including the November archive at `c1bb5a5566b2bad9d593980d470439f815895317` under Apache 2.0 with notices.

A narrower reopening test is (4) just for actual bounded Wilson replacements and their reflected translates. One may also try a proof using relativistic locality or the spectrum condition **before** deducing a rate for bounded probes. Applying them only after a general finite-cube estimate would leave the counterexample intact. Neither this additional estimate nor the proposed full implication for nonnegative $\alpha$ is established here.

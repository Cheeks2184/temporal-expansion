# Thermal fidelity, finite slabs and frozen multiplicities

**Independent review, GPT-6.3 Astra, 16 December 2026.** I received the statement before a proof, with [the log-period hypotheses](../proofs/log-period.md) at SHA-256 `2448aedb81074703d11ef784094abc6402c85c1ddb24e0b02979b40b13a5e760`. I first derived an eigenbasis argument using high even moments of a slab. I then read [the proposed proof](../proofs/thermal-fidelity.md) at SHA-256 `8eb6844c05b0d81bfe30067c70a48518a7d1d9fb43eec72d74a201835a609c2e` and checked its distinct path argument. The sharpenings below are my own analytic proposals for separate review. No independent kernel replay or construction verification is claimed.

**Verdict.** The submitted implication and whole-slab variation estimate pass. The rate is $\gamma/(c\ell_0)$ in every covered phase. The absolute sizes of the log traces can be unbounded. There is no requirement that the leading state dominate. For the gap implication I obtain a shorter test using only periods between $b$ and $n$. A further test can tolerate even nonvanishing curvature from levels collapsing to zero physical energy. Cubic symmetry and reflection positivity alone do not give a volume gain, as the local control in §5 illustrates. **None of the sufficient estimates is established here for the tuned Wilson family.**

## 1. Conventions and audit of the path proof

Fix an admitted compact simple group in its faithful matrix realization of dimension $d_G$. Use the periodic four-dimensional isotropic Wilson law with Haar probability, cost $\beta_{Np}(1-\operatorname{ReTr}U_\square/d_G)$ per plaquette, and the same bare coupling and spatial $n^3$ section for every time trace. Let $T$ be the raw positive semidefinite one-step transfer on the full slice space, including gauge projection and all physical flux sectors, with split spatial weights and integrated time links. Write $Z_t=\operatorname{Tr}T^t$. The needed kernel and regulator facts are those of the [seam audit](thermal-wilson-audit.md#1-the-trace-and-the-seam) and [bounded insertion audit](log-period-audit.md#finite-transfer-and-placement). Time reflection reverses the normal links and conjugates. Lengths are in the fixed unit $\ell_0$, $a=1/D_N$, $L=P_p$, $n=L/a$, $b=\lceil c\log(L)/a\rceil$, $c>0$. Energies in the formulas are those of $\ell_0 H_{\rm phys}$.

Let $f(t)=\log Z_t$ and $Y=f(b)+f(2n-b)-2f(n)$. Rescale by $K=e^{-\sigma}T$, where $\sigma$ is the secant slope from $b$ to $2n-b$, and write $D=\operatorname{Tr}K^n$. The two endpoint traces of $K$ equal $De^{Y/2}$. For $s,t\in[b/2,n-b/2]$ one has
\[
 \|K^s\|_2^2\le De^{Y/2},\qquad
 \|K^s-K^t\|_2^2\le 2D(e^{Y/2}-1),
\]
where the norm is Hilbert–Schmidt. The second assertion follows from monotonicity **separately** at each eigenvalue, including those exceeding one. The cross term of the endpoint square has exponent $n$. No Perron normalization or positive kernel of a fractional power enters.

For two open slabs of widths $w_1,w_2$, compare gap pairs $(q,g)$ and $(q',g')$, each summing to $n-w_1-w_2$, with every gap at least $b/2$. The product of the two open path measures includes the scalar rescaling on every internal step. In the difference of their complementary kernel products, change $q$ first. Integrating the other three nonnegative pieces gives the kernel of $K^{n-q}$. In the second term one has already changed $q$, so the integrated exponent is $n-g'$. These complements are in the allowed interval even for unequal widths. Cauchy–Schwarz and the half-$L^1$ convention therefore give
\[
 d_{\rm TV}\le e^{Y/4}\sqrt{2(e^{Y/2}-1)} .
\]
Width zero uses a single Haar slice with identical endpoints. There is no diagonal trace of an arbitrary representative of a measurable insertion kernel.

For a positive-time substitute $F$, $|F|\le M$, of width $w$ steps with $aw$ bounded, set $h=1/a$, $A=F-\tau_hF$, and use the notation $C_F(u)=\mathbb E[(\Theta F)\tau_u F]$ in steps. At $q=\lceil b/2\rceil$ the three terms of
\[
 C_A(q)=C_F(q)-2C_F(q+h)+C_F(q+2h)
\]
have smallest other gap $n-2w-q-2h\ge b/2$ eventually. Each adjacent comparison costs at most $2M^2 d_{\rm TV}$. Thus $C_A(q)\le 4M^2 e^{Y/4}\sqrt{2(e^{Y/2}-1)}$. The two halves in the power of $L$ and in $aq=(c/2)\log L+O(a)$ cancel in the chord. Section 3 spells out that passage.

## 2. Independent eigenbasis proof and a shorter test

**Proposed strengthening.** It suffices that
\[
 Y_0=f(b)+f(n)-2f((b+n)/2)\le L^{-\gamma+o(1)}.                    \tag{1}
\]
For ordinary integer traces raise $b$ by one step if needed to match the parity of $n$. This can only decrease the defect in (1) by convexity. Before that adjustment $Y_0\le Y$, since the second difference is the integral of $f''$ against the triangular weight on its interval, and the shorter triangle is pointwise smaller. The eventual times exceed two, where differentiating the trace is legitimate by Hilbert–Schmidt summability with a positive exponent margin. Equivalently use the ordered secants of a convex function.

Here and in §4 allow **any** positive scalar rescaling $K$ of $T$, using it also on the internal steps of the insertion $B$ for $F$. Write $x_i$ for the eigenvalues of $K$, $D=\operatorname{Tr}K^n$, $R_i=(BB^*)_{ii}$ and $S_i=(B^*B)_{ii}$ in a $K$ eigenbasis. Take $w\ge1$ by padding, and put
\[
 k=\lfloor n/(2w)\rfloor,\quad r=n-2kw,\quad \theta=1-1/k.
\]
Eventually $k\ge2$, $k\to\infty$, $0\le r<2w<b$ and $n-2w-2h-b\ge b$. The key exact budget is
\[
 \sum_i x_i^r R_i^k\le \operatorname{Tr}K^r(BB^*)^k\le M^{2k}D,      \tag{2}
\]
also for $S_i$. The first inequality is scalar Jensen in each basis vector. For the second, take absolute values in the cyclic kernel integral, use $|B(x,y)|\le M K^w(x,y)$ and close **exactly** $r+2kw=n$ steps. The argument uses Hilbert–Schmidt products and Fubini, including at $r=0$ when $K^0=I$ is omitted. It repeats only the bounded insertion. In particular, for any nonnegative summable $d_i$, Hölder gives
\[
 D^{-1}\sum_i x_i^{r/k} d_i^\theta (R_i+S_i)
 \le 2M^2\left(D^{-1}\sum_i d_i\right)^\theta .                     \tag{3}
\]
The weight $x_i^{r/k}$ avoids an uncontrolled log trace from rounding the slab count.

For (1) choose the secant rescaling **from $b$ to $n$**, so $\operatorname{Tr}K^b=D$. Put $\delta=(n-b)/2$, $d(x)=x^b(1-x^\delta)^2$. Then
\[
 D^{-1}\sum_i d(x_i)=2(1-e^{-Y_0/2})\le Y_0 .
\]
The exact reflected trace at gap $u$ for the wider slab of $A$ is
\[
 C_A(u)=D^{-1}\sum_{i,j}|B_{ij}|^2 x_i^u
        x_j^{n-2w-2h-u}(x_i^h-x_j^h)^2 .                           \tag{4}
\]
Indeed its insertion is $BK^h-K^hB$ up to sign. Use $0^0=1$. For a pair let $m=\min(x_i,x_j)$, $z=\max(x_i,x_j)$. At $u=b$ the factor after $|B_{ij}|^2$ is bounded by
\[
 m^b z^{n-2w-b}(1-(m/z)^h)^2
 \le 2\left(m^{r/k}d(m)^\theta+z^{r/k}d(z)^\theta\right).           \tag{5}
\]
The zero pair contributes zero. If $z\le1$, use $h\le\delta$, $m/z\ge m$ and $d(m)\le m^b\le m^r$. If $z\ge1$, use
\[
 1-(m/z)^h\le (1-z^{-\delta})+z^{-\delta}(1-m^\delta)_+ .
\]
After squaring with factor two the first term costs at most $z^{n-2w}(1-z^{-\delta})^2\le z^{r/k}d(z)^\theta$, since $d(z)=z^n(1-z^{-\delta})^2$ and $n\theta+r/k=n-2w$. The second costs at most $m^b z^{-2w}(1-m^\delta)_+^2$, bounded by the indicated $m$ term. This proves (5) without assuming a contraction.

Apply (3) to (4)–(5). This gives the finite estimate
\[
                  0\le C_A(b)\le 4M^2 Y_0^{1-1/k}.                 \tag{6}
\]
It loses only $O(1/L)$ in the exponent for a fixed physical slab. Unlike the path comparison, (6) is for the reflected difference. It makes no claim about total variation under (1).

## 3. From the moving endpoint to every phase

For the path argument set $u_*=\lceil b/2\rceil$ and for (6) use $u_*=b$. Both give $C_A(u_*)\le \exp[-(\gamma/c-o(1))a u_*]$ at each fixed approximation accuracy. Assume the successful refinements are arbitrarily fine meshes at each of an unbounded subsequence of the chosen periods, with the stated errors uniform on them. The literal limits are mesh first and period second on these same witnesses.

Each nonnegative sum (4) is log-convex by Hölder, even when restricted to a fixed subset of pairs on that cube. Terms supported only at a zero exponent cause no problem for the interior inequality. At fixed integer $t>0$, put $s=th/u_*$. Then
\[
 C_A(th)\le C_A(0)^{1-s} C_A(u_*)^s,\qquad 0\le C_A(0)\le4M^2 .
\]
As $s\to0$, $v^{1-s}\to v$ uniformly for $0\le v\le 4M^2$ by compactness, with no division by $v$. There is no convergence assumption at $u_*$. The same bounded substitute is used at all displacements on that cube. Each of the four pairings in the expanded difference at a fixed gap has disjoint negative and positive word heights, even at zero gap. The [specific bounded approximation](pressure-audit.md#obtaining-bounded-probes-on-the-published-run), applied term by term on the nested grids, therefore transfers the inequality with additive error at most $(1+e^{-\gamma t/c})\epsilon$ if $\epsilon$ bounds the total pairing error at each endpoint. Only after both limits send $\epsilon$ to zero.

With the [ordered-word hypotheses](../proofs/window.md#2-why-the-point-words-see-the-physical-space), the result for each literal word $W$ is
\[
 \int e^{-tE}(1-e^{-E})^2\,d\overline\mu_W(E)
 \le e^{-\gamma t/c}\int(1-e^{-E})^2\,d\overline\mu_W(E),
\]
where $\overline\mu_W$ is the phase average of the positive vector measures. In each phase, a continuous nonnegative bump in $e^{-E}$ inside $0<E<\gamma/c$ has continuous expectation against the differenced measure by uniform polynomial approximation and continuity of the fixed separated moments including order zero. If positive anywhere, full support gives positive average, contradicting the displayed inequality at large integer $t$ by comparison with the largest energy on the bump. Exhaust the interval separately for each word. Since the multiplier vanishes only at zero, totality kills the entire open spectral band in every covered phase. The cone and unique invariant vacuum identify the zero-energy projection, and finiteness of the positive edge uses the separate nontriviality argument in the same reference. Neither phase uniqueness nor a finite-volume spectral gap follows.

## 4. A test that tolerates slower decay

**Separate proposed sufficient condition.** Some curvature can be discarded completely. For a common scalar rescaling $K$ on each parent, suppose
\[
 V=D^{-1}\sum_{x_i>1}x_i^n=o(1),\qquad
 U_\eta=D^{-1}\sum_{x_i\le e^{-a\eta}}x_i^b
              \le L^{-\gamma+o(1)}\quad\text{for each fixed }\eta>0. \tag{7}
\]
Only the second condition requires a polynomial rate. The rescaling need not make the operator contractive. Here is a proof using the same $k,r,\theta$ as (2).

* For $z>1$ the factor in (4) at any admissible gap is at most $z^{n-2w}$. Use (3) with $d_i=x_i^n 1_{x_i>1}$. These pairs cost at most $2M^2 V^\theta$ even at the fixed gaps.
* For $z\le1$ and $m\le e^{-a\eta}$ the factor at $b$ is at most $m^b\le m^{r/k}(m^b)^\theta$. Use (3) with $d_i=x_i^b 1_{x_i\le e^{-a\eta}}$. The cost there is at most $2M^2 U_\eta^\theta$. Apply the chord **only to this subset**, bounding its zero-gap value by $C_A(0)$.
* On the remaining pairs $(x_i^h-x_j^h)^2\le(1-e^{-\eta})^2 z^{2h}$. Taking $z^{2h}\le x_i^{2h}+x_j^{2h}$ bounds their fixed-gap contribution by $(1-e^{-\eta})^2(C_F(th)+C_F(th+2h))\le 2M^2(1-e^{-\eta})^2$.

Take the two limits, then $\eta\downarrow0$ at fixed substitute cap, and only then send the approximation tolerance to zero. This yields the identical gap. Taking the chord on the sum would incorrectly charge the slow terms at the moving endpoint.

**A version using only ordinary integer traces.** Let $J_s=\operatorname{Tr}K^s$ for a trial scalar normalization. It suffices that $J_{2n}/J_n\le L^{o(1)}$ and, for integers $1\le p=o(\log L)$,
\[
 \frac{\operatorname{Tr}K^b(I-K^h)^{2p}}{J_n}
 =\frac{\sum_{j=0}^{2p}(-1)^j\binom{2p}{j}J_{b+jh}}{J_n}
 \le L^{-\gamma+o(1)}.                                                \tag{8}
\]
Indeed choose $v\to\infty$ with $v=o(\log L)$ and $e^{-v}J_{2n}/J_n=o(1)$, for example $v=\sqrt{\log L}+\log^+(J_{2n}/J_n)$. Use $K'=e^{-v/n}K$ in (7). The new $V$ is at most $e^{-v}J_{2n}/J_n$. A new eigenvalue at most $e^{-a\eta}$ came from one at most $e^{-a\eta/2}$ eventually since $v/L\to0$. Its old filter is at least $(1-e^{-\eta/2})^{2p}=L^{-o(1)}$. The change of the trace ratio costs $e^{(1-b/n)v}=L^{o(1)}$. This proves (7). The alternating sum in (8) can require high relative precision. Positivity is spectral and supplies no cancellation estimate on the Wilson trajectory.

## 5. Objections, sharpness and controls

**Rounding and constants.** The natural logarithm of $L$ is dimensionless. An extra step for parity in (1), or half-step rounding in the path proof, incurs only $O(a)$ in physical time. The correct decay of the path estimate is of square-root order. For $T$ on a fair bit with constant and sign eigenvalues $1,e^{-ma}$, the sign at separation $q$ has correlation
\[
 C(q)=\frac{e^{-maq}+e^{-ma(n-q)}}{1+e^{-ma n}},\qquad Y\sim L^{-mc}
\]
in the prescribed limit. The endpoint total variation between $q=\lceil b/2\rceil$ and the closest midpoint is $|C(q)-C(\lfloor n/2\rfloor)|/2\sim\sqrt{Y}/2$. Its limiting positive energy is exactly $m$. Thus one cannot double the general rate by retaining the half-time endpoint while replacing the square root with a linear bound.

**Strict improvement of (1).** On $d_0=1+\lceil e^{3L/2}\rceil$ labels let $T=P+e^{-a}(I-P)$ with $P$ the projection onto constants. The kernel is strictly positive, and $f(t)=\log(1+(d_0-1)e^{-at})$. Up to $n$ this is affine with uniform $O(e^{-L/2})$ error. Hence $Y_0=O(e^{-L/2})$ while $Y=L/2-c\log L+o(1)$ after the mesh limit. One can tensor in the preceding massive bit to retain a nonzero limiting excitation. Tensor products add log curvatures.

**Strict improvement of (8) for slow levels.** Tensor the massive bit with a second bit of energy $1/\log L$. Then $Y$ tends to $\log(1+e^{-c})$ and $Y_0$ has the same limit. In (8) the unscaled eigenvalues are at most one, $J_n\ge1$, and $p=\lceil A\log L/\log\log L\rceil$ suppresses the second bit by $L^{-2A+o(1)}$ since $1-e^{-1/\log L}\le1/\log L$. Terms containing the massive excitation cost at most $2L^{-mc}$ and the top gives zero. Take $2A\ge mc$. The limiting slow sign is static. An additional arbitrary exact multiplicity cancels from (8), allowing arbitrarily large log traces. With a slow energy $1/\sqrt{\log L}$ instead, $Y\to0$ slower than any power and the same test works with $A\ge mc$.

**A local symmetry obstruction.** The following spin system realizes the bit test with genuine local readings, axis permutations, positive semidefinite transfers and identical traces in every direction. It has extra static variables and lacks relativistic covariance. It tests any proposed improvement using only these lattice symmetries.

For each axis $\mu$ introduce its own sign on sites and a color on positive $\mu$ links. Impose equality of signs and separately of colors at neighboring translates transverse to $\mu$. At each end of a $\mu$ link require its color to lie in the set assigned to the incident sign. The two sets have integer size $R$ and overlap $H$ with $0<H<R$. Use counting weights. The signs and colors therefore depend only on the $\mu$ coordinate. Summing the one common color per plane of links gives the two-state matrix with diagonal $R$ and off-diagonal $H$. In the direction $\mu$ the link sum is a Gram matrix of incidence functions. In each transverse direction the transfer is diagonal on that factor's allowed slices. Thus the combined transfer is positive semidefinite, including for rectangles. The exact partition sum on periods $s_1,\ldots,s_4$ is
\[
                \prod_{\mu=1}^4 [(R+H)^{s_\mu}+(R-H)^{s_\mu}] .
\]
The apparently constant factors in any one time direction are **integer** multiplicities. Choose $H/R$ rational approximating $\tanh(am/2)$ within $o(a)$ at fixed period, so that $-a^{-1}\log((R-H)/(R+H))\to m$. This uses a regulator-dependent alphabet. A single local product of the four signs has correlation equal to the product of the four bit correlations in the corresponding coordinate separations. In particular the spatial differences of the packing argument can be applied without losing the time exponent. For example a polynomial $\prod_{j=1}^3(1-\tau_j)^s$ of fixed positive integer order has positive limiting squared amplitude, since each spatial bit has strictly positive probability for every pattern on the finitely many sampled times. Its continuum covariance before differencing is $e^{-m\sum_\mu |x_\mu|}$, which fails Euclidean rotation invariance.

Strictly positive weights are possible for this control. Replace each equality matrix by $I+\epsilon\mathbf 1\mathbf 1^*$ and each endpoint incidence indicator by that indicator plus $\epsilon$. Along its own axis the sum over crossing colors remains a Gram sum with positive transverse color weights. Transverse transfers use the positive semidefinite equality replacements between halves of the positive within-slice weights. Tensor over independent fields. This gives strictly positive finite kernels and a simple top. For each fixed finite regulator take $\epsilon$ sufficiently small to approximate the original log traces at the three lengths and the parent marginal on the signs to error at most $e^{-L^2}$. This follows by continuity of finite sums, with the **same** $\epsilon$ at all lengths. No uniform lower bound on local weights is claimed.

For a gapless version take independent copies with $m_j=1/j$ for $1\le j\le J=\lfloor\sqrt{\log L}\rfloor$. The bounded sum of their local products with coefficients $2^{-j}$ has limiting time correlation $\sum_{j\ge1}4^{-j} e^{-t/j}$ by sign symmetry and dominated convergence. In the mesh limit the total $Y$ is between $(1+o(1))e^{-c\log L/J}$ and $(1+o(1))J e^{-c\log L/J}$, by the bit formula and $L/J\to\infty$. Thus $Y=o(1)$ alone fails even with those lattice symmetries and positive local weights. Choosing $J\to\infty$ more slowly produces much faster subpower decay. These controls do **not** disprove a strengthening that uses additional Wilson structure or the full relativistic continuum hypotheses. I do not claim optimality in that narrower class.

**Coverage and sectors.** Exact static labels cost zero curvature and can support distinct phases. Restricting to probes in one massive tensor factor while adjoining an unobserved gapless Hilbert space breaks cyclicity. Omitting that factor from the ordinary trace also breaks the path identity. Neither is permitted. If continuity or full support is lost, phase averaging can hide exceptional components. The proof requires no comparison of a stochastic relaxation rate to the physical generator.

## 6. Prior art and disposition

The commuting Gibbs fidelity formula is explicit in [Zanardi, Quan, Wang and Sun, arXiv:quant-ph/0612008v1, equation (6)](https://arxiv.org/pdf/quant-ph/0612008v1#page=3) and [You, Li and Gu, arXiv:quant-ph/0701077v2, equation (14)](https://arxiv.org/pdf/quant-ph/0701077v2#page=4). The latter cites the former. The normalizations here use root fidelity $e^{-Y/2}$. The finite transfer setup, bounded approximations, fixed-time chord and phase argument build on [the earlier log-period work](../proofs/log-period.md) and [its source audit](log-period-audit.md). The pressure and state-count criteria in [the packing proof](../proofs/log-packing.md) charge a common multiplicity and remain useful in different regimes. These references support ingredients. I make no priority claim for the new comparisons. Both arXiv papers were consulted for the formulas only, with no external text, code or data redistributed.

**Exploratory checks.** I checked (5) on 720 ordered scalar pairs and (6) on 100 small matrices with one numerical thread. All passed in floating point. These checks are separate from the proofs. To reproduce, use $(n,b,w,h)$ in order $(41,9,3,2),(44,10,2,4),(54,12,5,4),(96,20,8,1),(90,21,8,4)$ and the Cartesian square of $0,.2,.8,.93,.999,.999999,1,1.000001,1.01,1.1,1.6,5$ for the scalar inputs. With a single NumPy `default_rng(111)`, draw 20 triples per tuple, each a uniform $[0,1)$ matrix $X$ of size seven, a uniform scalar $s$ in $[-4,-1)$ and a uniform $[-1,1)$ matrix $U$ of size seven. Use $T=I+10^s XX^*$, the secant rescaling of §2, and $B$ the entrywise product of $U$ and $K^w$ before changing basis. Compare (4) at $b$ with (6) at $M=1$.

I recommend accepting the submitted conditional theorem as written. The shorter interval, filtered trace and local control above merit a separate adversarial check. The remaining dynamical question is to bound one of the proposed trace quantities on the actual tuned family, with the field identification and nonvacuity requirements on those same witnesses.

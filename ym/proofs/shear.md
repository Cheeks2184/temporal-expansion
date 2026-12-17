# The spin-two part alone suffices

**Conditional theorem.** Use a covered, nontrivial four-dimensional vacuum phase with [the full stress and reconstruction assumptions](stress.md#input-correspondence). Include the symmetric tensor law and conservation used in [the positive stress representation](stress-power.md). Let \(P^0=H\), and \(d=\inf\operatorname{spec}(H|_{\Omega^\perp})\), which can be zero. Define the one-variable function
\[
 S(t)=\int_{\mathbb R^3}\langle T_{12}(t,\mathbf x)T_{12}(0)\rangle_E\,
            d^3\mathbf x,\qquad t>0 .
\]
Here and below the earlier insertion is adjoint paired. The indices are **two distinct spatial axes**. Its vacuum expectation is zero by rotations. Use one physical unit throughout. The integral is absolutely convergent and \(S\) is the Laplace transform of a positive, nonzero measure with lower edge \(m_2\). Then
\[
                      d\ \le\ m_2\ \le\ 2d.                           \tag{1}
\]
Thus it suffices to bound the lightest stress spectral weight of spin two. This use of spin means the traceless symmetric representation at a timelike rest momentum. No stable particle of any spin is postulated. Neither a gap for the trace nor a bound on a putative scalar improvement is needed.

## Spatial integration

Write \(R=\sqrt{t^2+|\mathbf x|^2}\). The spatial transform of a single shell in the conventions of (1) of [the stress representation](stress-power.md) is
\[
 \int\frac{d^3\mathbf k}{2E}\, e^{-tE+i\mathbf k\cdot\mathbf x}
        =\frac{\pi}{2}\int_0^\infty u^{-2}
                          e^{-R^2/(4u)-su}\,du,\quad E=\sqrt{s+|\mathbf k|^2}.
\]
Use the elementary Gaussian transform in \(\mathbf k\) with subordination for \(e^{-tE}/(2E)\). A factor \(\Pi_{ij}\) for spatial indices acts by \(-\partial_i\partial_j+s\delta_{ij}\). Each product of two such factors yields a bound by a numerical constant times
\[
 \int_0^\infty u^{-4} e^{-R^2/(8u)-su/2}\,du
          \le C R^{-6} e^{-R\sqrt s/4}.
\]
Indeed the derivatives give polynomials in \(\mathbf x/\sqrt u\) and \(su\) after pulling out \(u^{-2}\), absorbed by the first exponential loss. Split the remaining exponent equally and use the arithmetic-geometric mean inequality on one half. Writing \(\rho=\alpha+2\beta/3\), this is integrable in \(s\) for every \(R\ge t_*>0\), uniformly in the phase. For example the time-time pair at \(t_*/8\), restricted to \(1\le|\mathbf k|\le 2\), bounds a positive constant times
\(\int e^{-t_*\sqrt{s}/8}(2+\sqrt s)^{-1}\rho(ds)\). Its uncentered value has a finite maximum by compactness and continuity. This proves in particular a uniform \(O(R^{-6})\) estimate for spatial stress components at \(t\ge t_*\). Spatial integration and the shell mixture may be interchanged.

At \(\mathbf k=0\) only the term \(\tfrac12 s^2 \beta(ds)\) contributes. At zero mass every term vanishes by continuous extension of the spatial Fourier density, of order \(|\mathbf k|^3\) on the null shell. Hence
\[
 S(t)=\frac{(2\pi)^3}{4}\int_{(0,\infty)} s^{3/2} e^{-t\sqrt s}\,\beta(ds).
                                                                    \tag{2}
\]
In particular \(S(t)=o(t^{-3})\) as \(t\to\infty\), by dominated convergence for any fixed phase. Contact terms have no support here. Zero momentum is a spatial Fourier density, **not** a projection onto a normalizable zero-momentum state.

## A local derivative retrieves the generator

The key point is that (2) ignores all scalar spectral weight. It would be incorrect to infer directly that \(T_{00}\) has no such weight. Instead form the local fields
\[
          D_{ij}=\partial_i T_{0j}-\partial_j T_{0i}\quad (i\ne j).
\]
On the scalar part, the time-row amplitude is proportional to \(p_0 p_j\), so the curl vanishes identically. This holds also at the nonzero light cone. By (2), if the shear transform has no weight in \(0<E<m\), then every compactly smeared \(D_{ij}\) applied to the vacuum has zero projection on those energies. Its one-point function vanishes. Indeed the only remaining term has \(s\ge m^2\), implying \(E\ge m\). All statements use its positive norm measure, without projection of an unbounded operator onto a spectral subspace.

Fix \(v\) with joint spectrum compact in \(P_*-V\), \(0<P_*^0<m/2\), away from energy zero. For a compact field word \(B\), the distribution
\[
          F(x)=\langle v,[D_{ij}(x),B]\Omega\rangle
\]
has the same thickened causal support and asymmetric frequency hole as in [the single-channel proof](stress.md#the-asymmetric-hole-lemma). Derivatives preserve locality and joint Schwartz bounds. The first term has frequency support in \(P_*-V\) by the smoothed-field argument there, and the second term in \(p^0\ge m\) by the field's vacuum vector. Consequently \(\widehat F=0\) throughout \(|p^0|<m-2P_*^0\), **for all spatial momenta**.

On a time-compact test \(f\), take a cutoff \(c\) equal to one on a sufficiently large spatial ball. Spatial integration by parts gives, without summing over \(i\),
\[
 D_{ij}(x^i c f)=-T_{0j}(cf)-T_{0j}(x^i f\,\partial_i c)
                                  +T_{0i}(x^i f\,\partial_j c).
\]
The last two terms commute with \(B\) by the choice of cutoff. For real \(f\) of integral one the first commutator applied to the vacuum is the negative of the generator of translations in the \(j\)-th coordinate applied to \(B\Omega\), by the same implementation law with a spatial translation. Call that signed generator \(P_j\). Linear extension to arbitrary compact \(f\) follows by subtracting a fixed normalized test. Thus the spatial first moment of \(F\) is the constant \(-\langle v,P_j B\Omega\rangle\).

This moment is a tempered distribution in time. On the support of \(F\) insert a cutoff \(\theta(\mathbf x/(1+t^2)^{1/2})\) that is one on an enlarged cone and compact in the ratio. Multiplication by \(x^i\) and this cutoff maps Schwartz time tests continuously into spacetime Schwartz tests. Taking the spatial cutoff radius to infinity against any such test gives the same moment by convergence on this enlarged cone, using rapid time decay. A time test with frequency support in the open strip and nonzero integral therefore makes the moment vanish, since the compact spatial cutoff times \(x^i\) leaves the time-frequency support unchanged.

It follows that \(P_j v=0\) for each \(j\), by cyclicity and compact spectral support of \(v\). The usual countable patch cover puts the entire joint spectrum with \(0<p^0<m/2\) on the rest axis. A nonzero point there can be boosted to a nonzero spatial momentum still below \(m/2\), contradicting covariance of the joint spectral support. Therefore \(d\ge m/2\). If \(\beta=0\), this works for arbitrarily large \(m\), contradicting nontriviality. Conversely a physical gap \(d>0\) forbids timelike shells with \(\sqrt{s}<d\) carrying spin-two weight, since every small rest neighborhood on such shells has physical energy below \(d\). This proves (1). For a free scalar of mass \(M>0\), \(T_{12}\) creates pairs with opposite spatial momenta and amplitude proportional to \(k_1 k_2\). It is nonzero arbitrarily close to threshold on positive solid angle. Thus \(m_2=2M=2d\) is possible.

## Exact target on the Wilson witnesses

Use the [same scale convention, representation, trajectory, field coefficients and period subsequence](window.md#1-regulated-question-and-units). Fix a microscopic grade-four token projecting to the spatial shear. The two signs from the continuation \(-\zeta_1\zeta_2=-1\) cancel in its pair. For fixed \(t>0\) take the adjoint-reflected two-point Wilson return at \((-t/2,0),(t/2,\mathbf x)\). At each fixed grid of \(\mathbf x\) in \([-R,R]^3\), first take the UV limit at fixed period, then the chosen infinite-period limit. Form the ordinary spatial integral as a Riemann limit of those finite sums, then send \(R\to\infty\). These operations give
\(\bar S(t)=\int_X S_\chi(t)\,d\nu(\chi)\).
Indeed at fixed \(t\) the separated correlations are continuous, the uniform spatial bound above is integrable, and Fubini applies. The resulting \(S_\chi(t)\) is continuous in the character by the same domination. This proof does **not** replace the spatial integral by the spatial zero mode of a single regulated torus.

For a common threshold \(m>0\) it suffices that
\[
          \bar S(t_n)\le \exp[-mt_n+o(t_n)]\quad(t_n\to\infty).
\]
Indeed for almost every character the positive Laplace measure has no weight below \(m\), by integrating against a fixed positive time damping and using positivity. One can see this without a measurable choice of spectral measures. If one phase has weight below \(m\), then for some \(r<m\), \(t_2>t_1>0\) it satisfies \(S_\chi(t_2)>e^{-r(t_2-t_1)}S_\chi(t_1)\), using the lower bound from that weight at large \(t_2\). The strict inequality persists on an open set of positive phase probability with \(S_\chi(t_2)\) bounded below. Log convexity from (2) gives a common lower bound there proportional to \(e^{-rt_n}\), a contradiction. Thus every phase has physical gap at least \(m/(2\ell_0)\). Conversely a common physical lower bound \(m/\ell_0\) gives \(\bar S(t)\le e^{-m(t-t_*)}\bar S(t_*)\) for \(t\ge t_*\).

## A low-frequency version requiring no ultraviolet subtraction

In a fixed phase, fix \(t_*>0\) and set \(z\ge0\). A time displacement avoids contact terms. By (2) the convergent transform
\[
 G(z)=\int_0^\infty\cos(\sqrt z\,v)S(t_*+v)\,dv
      =\frac{(2\pi)^3}{4}\int_{(0,\infty)}
               \frac{s^2e^{-t_*\sqrt{s}}}{s+z}\,\beta(ds)
\]
has a germ holomorphic at \(z=0\) **if and only if** there is a gap. Its Taylor radius is exactly \(m_2^2\). Indeed, for \(z>0\) the \(n\)-th derivative divided by \((-1)^n n!\) has denominator \((s+z)^{n+1}\) in this integral. Its limit at zero by monotone convergence is the \(n\)-th moment of \(1/s\) under the finite positive measure \((2\pi)^3s e^{-t_*\sqrt s}\beta(ds)/4\). The \(n\)-th roots tend to its essential supremum by restriction to any positive-measure set above a proposed smaller bound. Infinite moments exclude analyticity as well. In the gapped case the geometric expansion converges for \(|z|<m_2^2\). The argument applies equally to the mean by positive mixture. Proving a finite number of derivatives or a local Taylor series without controlling its radius would be insufficient.

**Independent check.** A [different local divergence](../reviews/shear-channel.md#a-local-field-with-the-requisite-spectral-support) gives the energy charge directly and establishes the same factor without the final boost. The two arguments share the asymmetric spectral completion. The [separate direct proof of that completion](../reviews/stress-integrated.md) and the [classical comparison](stress.md#the-asymmetric-hole-lemma) indicate exactly what is used. The new dynamical input still needed is a positive radius or another quantitative infrared bound for these particular fields.

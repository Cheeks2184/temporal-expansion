# A scale constraint on block influence

Use the [two-copy finite block argument](../reviews/shield-bootstrap.md) with [the independent audit](../reviews/shield-bootstrap-audit.md). Its added hypothesis is the joint price (8) for large local sensitivity, including realized interior pins and essential diameter over feasible outer collars. The short tile side is $b$ retained sites, $H$ is the geometric enlargement constant there, and $b\ge X_k^3$. The other inputs are those of [the single-grid whole-word transfer](retained-gap.md#7-stronger-version-using-whole-words) on the **same** matched trajectory, for a compact simply connected simple group.

**Correction to how the coupling in §5 is read.** At a queried site the probability of disagreement given the exposed history is the total variation of the two current conditional laws. This is at most the diameter for the pins already exposed, almost surely. The latter is bounded by the eventual maximum $W_x$ on the realized path. With the fresh uniform coin $U_x$ the valid conclusion is the event inclusion
\[
           \{\text{disagreement at }x\}
           \subset \{U_x\le q\}\cup\{W_x>q\}.
\]
Do not condition the probability again on $W_x\le q$. That event can select the coin outcome. The [audit](../reviews/shield-bootstrap-audit.md) gives a positive-weight example and checks that only the inclusion enters the chain count.

**Consequence.** Choose one ordered word whose mixed spectral measure has nonzero positive-energy mass, which exists under [coverage and the nonzero norm check](window.md#2-why-the-point-words-see-the-physical-space). Write $C(n)$ for its reflected correlation at an added displacement $n\ell_0$, and
\[
 B(n)=C(n)-2C(n+1)+C(n+2).
\]
Then $0<B(1)<B(0)<\infty$. Indeed the integrand for $B(n)$ is $x^n(1-x)^2$ at $x=e^{-\ell_0 E_{\rm phys}}$. The heat operator has no kernel and the time difference removes all stationary weight. This choice of word and normalization is independent of $k$.

At every sufficiently fine stop passing the test along the specified ordered tails, ordinary clustering in (13) gives the single-grid difference rate $m_k=D_k/(12Hb)$. The width cap $3D_k/(8X_k^2)$ exceeds this rate. Therefore the whole-word bound gives $B(1)\le e^{-m_k}B(0)$ and
\[
               \boxed{\displaystyle
             \frac{Hb}{D_k}\ \ge\
             \frac{1}{12\log\!\big(B(0)/B(1)\big)} >0 .}
\]
It is a necessary scale condition under the named hypotheses, without a numerical calibration of the right side.

In particular, a proof using a fixed tile geometry and only polynomially many retained sites in $X_k=\bar\beta+b_G\log D_k$ cannot succeed on a cofinal sequence of depths. A dilute exceptional set at microscopic scale can coexist with failure of the short-factor influence test. The argument leaves open one fixed physical block scale. The [audit's last section](../reviews/shield-bootstrap-audit.md#a-necessary-scale-for-any-successful-tile-test) gives a related obstruction under weaker readout inputs.

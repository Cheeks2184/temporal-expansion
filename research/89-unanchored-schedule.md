# A finite redshift schedule without timing the returns

At 949549c the question was whether a finite set of launches in measured proper time could attain the optimal count dependence after removing both last-return anchors. Uniformly spaced emission data alone give the upper estimate O((δ+N⁻³)¹⁄⁴) by interpolation and [the continuous experiment](85-unanchored-returns.md). A useful discriminant is whether replacing a designed proper launch by its unknown conformal coordinate costs more than fourth order in its mesh spacing. A receipt time is never supplied to the reconstruction.

Fix the flat FLRW experiment and dimensionless variables of note 85. Use two identified null lengths 0<a<b, their ratio of bounded type, fixed A<0<H with **H−A>b**, and an a priori true conformal launch width at least b. For instance m(H−A)≥b suffices when g≥m. Listen through H+b/m. The rate g,g⁻¹ and derivatives in the prior of note 80 are uniformly controlled on the extended slab, with slack around coasting, g(0)=1 and g′(0)=0. The observation is the emitted-to-received frequency ratio of each labeled pulse at its programmed launch; the comparison is to the coasting log ratio ℓ within uniform tolerance δ. For large N and small δ, the optimal worst-compatible magnitude of calibrated tidal acceleration at this record is

    Θ(max{N⁻¹, δ¹⁄⁴}).

This concerns a deterministic design against coasting, with exact implementations of the nominal launches and measured path identities. Two separate obstructions supply the lower order. The new part is a construction achieving it using frequencies alone on the unanchored proper-time schedule.

## Calibrating the unobserved coordinate from a support grid

Write u=B(y), B′=g, T(u)=exp(B⁻¹(u)), S=log(T′)−u, and I=[p,q]=[B(A),B(H)]. The measured residual fℓ(y) equals Fℓ(B(y)), where Fℓ(u)=S(u+ℓ)−S(u). Include a uniform support grid with O(n) launches on **each** path over [A,H]. Bounds on g away from zero and on its first three derivatives give bounded C³ norms of S and fℓ on the necessary domains. The second derivative bound follows by interpolation on the fixed slab when only the first and third bounds are specified. Quadratic interpolation through three consecutive grid points, one-sided near endpoints, gives

    ‖fℓ‖∞ ≤ CE,      ‖fℓ′‖∞ + ‖Fℓ′‖∞ ≤ C E²ᐟ³,      E=δ+n⁻³.

For the second estimate use a three-point derivative formula of step E¹ᐟ³, choosing its direction into the interval. Its noise error is O(E/step), and its Taylor error is O(step²). Composing with B⁻¹ costs at most 1/m.

We also need ‖B(y)−y‖∞≤C E²ᐟ³. Let W=a+b, and K=[p,q+a]. Any rotation by a modulo W within a length-W subinterval of K follows +a and reverse b edges that launch in I. Compare S on the first j orbit nodes with its starting value; the error is at most CjE. Bounded type gives largest circular gap O(1/j) and minimum separation at least c/j, as in [note 71](71-coordinated-returns.md). Inside adjacent lifted nodes, linear interpolation costs O(j⁻²) because S″ is bounded. At a cut endpoint the two nearest nodes on the same side give a one-sided extrapolant with bounded weights by the separation estimate. No periodicity of S across the cut is assumed. Taking j comparable to E⁻¹ᐟ³ bounds the oscillation on that entire interval by C E²ᐟ³. A uniformly finite overlapping chain covers K because q−p≥b and its width is bounded above. Since 0∈I and S(0)=0, this bounds |S| on I. Integrate T′=exp(u+S) from T(0)=1. On the fixed compact domain T(u)=exp(u)+O(E²ᐟ³); taking logarithms and substituting u=B(y) gives the required coordinate error. [Slater, gaps of an irrational rotation](https://doi.org/10.1017/S0305004100042195)

## A schedule expressed only in the measured time

Choose x∈(A,H−b)∩(−W,0); this open intersection exists by the strict nominal width and interior marked event. Rotate from zero by a modulo W on [x,x+W). Each forward observation launches in [x,x+b], including when reading a b-edge in reverse. This leaves fixed positive clearance at both ends of the proper launch interval. Hence for all sufficiently small E, a scheduled y and its true launch B(y) both belong to I, even when the receipt is beyond H. From the measured value and the two preceding estimates,

    |Fℓ(y)| ≤ |fℓ(y)| + ‖Fℓ′‖∞ |B(y)−y| ≤ δ+C E⁴ᐟ³.

The coordinate error and the slope of the residual **multiply**. Each alone is too large to substitute directly into the finite-word bound.

Take n an inward convergent denominator of a/W. The first n steps reach η>0 comparable to 1/n, and the next n reach 2η in the same lift for large n. Sum the nominal conformal differences over each word and subtract. Taylor's formula for the resulting second difference gives

    |S″(0)| ≤ C [n³(δ+E⁴ᐟ³) + n⁻¹].

Use an inward denominator comparable to min(cN,δ⁻¹ᐟ⁴), with n comparable to cN at zero tolerance. This leaves room for both support grids and 2n labeled edges. Bounded type bounds the ratios of successive inward denominators. Then δ=O(n⁻⁴) and E=O(n⁻³). The calibrated acceleration equals S″(0)=−g″(0). If tolerance is unknown at design time, use a common full grid and one orbit prefix through twice the largest denominator; all shorter prefixes are available for the bound.

For any N queried launches, project their coasting emissions and receipts onto the length-W circle. The [empty-arc construction](71-coordinated-returns.md) leaves every sampled edge value and slope exactly unchanged with an acceleration of order 1/N, even on the coasting transcript of a deterministic adaptive schedule. The true width perturbation is O(N⁻⁴), admissible under the strict nominal margin. The [continuous ripple](85-unanchored-returns.md) supplies the δ¹⁄⁴ obstruction independently of the design. These bounds use a priori slack; an additional independently timed clock or a different path model changes the experiment.

The [model replay](../experiments/unanchored_schedule.py) constructs B(y)=y+λ(sin y−y), inverts each true launch and reception, and compares nominal and true-coordinate word increments. For n=21, reducing λ from 0.01 to 0.001 changes the maximum edge transfer from 2.59×10⁻⁵ to 2.49×10⁻⁷. At n=144 direct differencing can amplify the accumulated transfer and even reverse the sign of the naive acceleration estimate away from coasting. The result bounds the set of histories compatible with coasting measurements; it does not guarantee that such an estimator works for arbitrary input histories. The exact nominal critical width H−A=b lacks the fixed launch clearance used here.

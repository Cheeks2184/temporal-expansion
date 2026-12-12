# 537 · A calibrated phase removes the uniform rotation obstruction

**LV2/P4.** [Protocol 95c44d9](../predictions/acoustic-retimed-phase.md). The [536](536-acoustic-uniform-objection.md) obstruction compares every coefficient with the same free phase. Retain the [534](534-acoustic-phase-band.md) action, metric, interval and k=15000 H₀. Assume β is supplied and lies between zero and 10⁻⁸ M². Allow the reference phase to depend on that coefficient. The larger values are tests of the exact isolated quadratic equation. Treating all omitted operators as negligible there is an extra assumption.

## Canonical transformation

With m=1+r>0 the original action for π in acoustic conformal time σ has twice the density Z²[m π′²−(k²−3a²Ḣ)π²]. Set dν=dσ/√m, J=Z m^(1/4) and Y=Jπ. With a subscript ν denoting a derivative,

    Y_νν + (k²−V)Y=0,       V=J_νν/J+3a²Ḣ.

This is the Liouville transformation, with its endpoint shear included. In the normalized coordinates of 534, the matrix mapping (√k U,p/√k) to (√k Y,Y_ν/√k) has diagonal (m^(1/4),m^(−1/4)), zero upper right and lower left

    m^(3/4) [g l + (ln m)′/4]/k,     g=r/m.

Indeed p=mU′−r l U. Both the matrix and inverse have determinant one. A free rotation through kΔν sandwiched between the initial map and inverse final map is the comparator in the original coordinates.

For derivation and replay put H_s=aH/c, n=−Ḣ/H², x=c², L=−5−3x and use subscript N for d/d ln a. From r proportional to a⁻⁸/c one gets r_N=Lr, g_N=g(1−g)L. Thus

    w=(ln J)_N=1+3x+gL/4,
    V/H_s²=m[(4−n−3x+gL/2)w+w_N+w²]−3xn.

At β=0 this gives the polynomial in 534. The mass term has no extra m because the time transformation makes the gradient and kinetic weights equal.

## Uniform norm control

In the new normalized coordinates the same ordered integral bound gives operator error ≤exp(I)−1 with

    I=∫₁² |V/H_s²| H/(ck√m) da.

The [rational interval replay](../experiments/acoustic_retimed_phase.py) partitions a and β into equal cells. It encloses each integrand with rational operations, square roots rounded outwards to 10⁻¹⁰ using integer square roots, then rounds each upper bound up to a multiple of 10⁻¹². Sum over a before maximizing over β bins. The analogous positive delay integrand at the upper β endpoint is kc(1−1/√m)/(a²H). Run python -m experiments.acoustic_retimed_phase.

The 16×4 and 32×8 enclosures give I below 0.001758 and 0.000743 respectively. Thus the latter gives error below 0.000744 using I/(1−I). The unreduced phase delay at the upper endpoint exceeds 1705 radians. This is an accumulated phase, without a claim that its endpoint modulo 2π is large. Since m≤1+6.16, H_s/k≤1/2100, |L|≤8 and |l|≤4H_s, each endpoint matrix and inverse has norm below 1.66 by the diagonal norm plus the absolute shear. Hence the error in the original normalized coordinates is less than 0.00206 after both transformations. This comparison includes the endpoint conversion and does not restore the coefficient-independent rotation of 536.

**Judgments.** Conditional proved-math supporting corollary with a rational interval replay. In this isolated quadratic model the large positive interval produces a calibratable phase. There is no new fit. A matched scalar gives identical propagation. Without a measured coefficient, a physical short-distance range, higher-operator bounds, metric feedback and an observable this is neither a survey validation nor a derivation of the effective action. Negative kinetic cases are unchanged.

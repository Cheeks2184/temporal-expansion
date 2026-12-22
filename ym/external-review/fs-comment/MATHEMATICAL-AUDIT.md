# Independent mathematical audit

Revision `8286be6`, `ym/critique/faizal-shabir/paper.tex`. Every item below was re-derived by hand by the lead reviewer before any internal review was read. "✓" means the statement and its proof are correct as printed. Notation follows the manuscript: h(z) = z⁻², r_n(x) = x_{n+1} − x_n + a·x_n³, s_n(a,D) = (D + 2an)^{-1/2}, ℓ = log b, a = Bℓ.

**Result: no mathematical error found in any lettered result or unlabelled example.** Remarks marked ▸ are observations for the authors, none of which invalidates a statement.

Numerical cross-checks are in [evidence/numerics.py](evidence/numerics.py) with output in [evidence/numerics-output.txt](evidence/numerics-output.txt).

---

## Section 2: direction

### S1 ✓

- **x_n → 0.** From c·x_n³ ≤ x_n − x_{n+1} on a positive tail, the cubes are summable.
- **Secants.** The numerator is negative; the denominators are −ℓ and +ℓ.
- **Floor of f.** With η = min{δ, √(B/(2(C+1)))}, at interior points with f ≤ η one has μf′ ≤ −f³(B − Cf²) < 0, since Cη² ≤ CB/(2(C+1)) < B. If 0 < u < v ≤ M and f(u) ≤ η, a minimum of f on [u,v] cannot sit at u (f′(u) < 0 gives smaller values to the right) nor at an interior point p (there f(p) ≤ f(u) ≤ η forces f′(p) < 0). So the minimum is at v only and f(v) < f(u). With v = M: every u has f(u) > η or f(u) > f(M).
- **Ratio.** x_n → 0 and f(s_n) ≥ min{η, f(M)} > 0 give x_n/f(s_n) → 0.

▸ The decrement (D) enters the ratio statement only through x_n → 0. The obstruction is the floor of f, which comes from keeping one f on all of (0, M]. The text states this modelling choice; it is what makes "any samples" true.

**Constant cells.** For 0 < z ≤ η, Bz³ > Cz⁵ because z² ≤ B/(2(C+1)) < B/C. ✓
**Two fixed points.** A piecewise-constant interpolant on the descending grid with decreasing steps satisfies F_j(u) ≤ F_j(v) for u < v, while f(u) > f(v); ratio convergence at both points would give f(u) ≤ f(v). ✓

### S2 ✓

Cauchy's mean value theorem for f and log on [u,v] gives ξ with y − x = L·ξf′(ξ); put z = f(ξ) ∈ (y,x). Then |y − x + αz³| ≤ CLz⁵, so x − y ≤ Lz³(B + Cz²) ≤ (3/2)αx³. For w ∈ [y,x], |w³ − z³| ≤ 3x²(x − y) ≤ (9/2)αx⁵, costing (9/2)α²x⁵. With 3αx² ≤ 1, x − y ≤ x/2, so x ≤ 2y and x⁵ ≤ 32y⁵. Both displayed bounds follow with E = CL + 9α²/2. ✓

**Sample curve.** For u > 1, f_B^{-2} = 1 + 2B log u, so μf_B′ = −Bf_B³ exactly; f_B ≤ 1/2 forces u > 1, so (W) holds with C = 0, δ = 1/2. Consecutive samples satisfy w²(1 + 2az²) = z², hence z − w = 2az²w²/(z+w) ∈ (0, az³] and

 az³ − (z − w) = az²(z − w)(z + 2w)/(z + w) ≤ 2a²z⁵. ✓

(D) with c = a/2 needs 4w² ≥ z(z+w), true once w²/z² ≥ 1/2. ✓

**Changing conventions.** k₊ = qk with 0 < q < 1 gives k = k₊/q > θk₊ for θ ≤ 1; x_{j+1} ≥ x_j + cx_j³ gives x_m ≥ x₀ + mcx₀³ by induction since the sequence increases. ✓

### S3 ✓

- Discrete drift: for 0 < w ≤ z − cz³, h(w) − h(z) = (z−w)(z+w)/(z²w²) ≥ 2(z−w)/z³ ≥ 2c, using z(z+w) ≥ 2w².
- Continuous drift: μ(h∘f)′ = −2f⁻³μf′ ≥ 2(B − Cf²) ≥ B, so h(y₀) − h(y_m) ≥ Bmℓ.
- Endpoints: |x_j − y_j| ≤ Ay_j³ ≤ y_j/2 gives y_j ≤ 2x_j and |h(x_j) − h(y_j)| ≤ Ay_j(x_j + y_j)/x_j² ≤ 6A.
- Adding: (2c + Bℓ)m ≤ [h(x_m) − h(y_m)] + [h(y₀) − h(x₀)] ≤ 12A. ✓

**One matched step** (M = b⁶, x_j = s_j(a, 1+12a), c = a/2, A = 2a): y₀ = x₀; h(x₁) − h(y₁) = 4a; |x₁ − y₁| = 4ax₁²y₁²/(x₁+y₁) ≤ 2ay₁³ since 2x₁² ≤ y₁(x₁+y₁); Ay₁² = 2a/(1+10a) ≤ 1/2. ✓

**Moving windows** (p = m(m+1), x_j = s_j(a, 1+2ap), u_j = b^{p−j}): h(x_j) − h(f_B(u_j)) = (1+2ap+2aj) − (1+2a(p−j)) = 4aj. On a cell the squared ratio lies in [(1+2a(p−j−1))/(1+2a(p+j)), 1), so the deficit is at most (2j+1)/(p+j) ≤ (2m−1)/(m(m+1)) ≤ 2/(m+1). The decrements hold with c = a/2 because H/(H+2a) ≥ 1/2 when H ≥ 2a. ✓ (Numerically: worst deficit 0.0098 at m = 100 against the bound 0.0198.)

### S4 ✓

- **(2) ⇒ (1).** S2 on each late cell with L = ℓ, α = a; both smallness conditions hold eventually. K = Lℓ + 9a²/2. ✓
- **(1) ⇒ (2).** p(s) = x − ax³s + r·s²(3−2s) + a(x³−y³)·s²(s−1). Then p(0) = x, p(1) = x − ax³ + r = y, p′(0) = −ax³, p′(1) = −ax³ + a(x³ − y³) = −ay³. Adjacent pieces share value and slope, so the function is C¹ in t and hence in μ.
- With Kx² ≤ a and 6ax² ≤ 1: |r| ≤ ax³, 0 ≤ x − y ≤ 2ax³, a|x³ − y³| ≤ 6a²x⁵ ≤ ax³. The basis functions satisfy 0 ≤ s²(3−2s) ≤ 1, |s²(s−1)| ≤ 4/27, |6s(1−s)| ≤ 3/2, |3s²−2s| ≤ 1. So |p − x| ≤ 3ax³ ≤ x/2, x/2 ≤ p ≤ 3x/2, |p³ − x³| ≤ 3ax³·(19/4)x² ≤ 21ax⁵, and

 |p′ + ap³| ≤ 2|r| + 2a|x³−y³| + 21a²x⁵ ≤ (2K + 33a²)x⁵ ≤ 32(2K+33a²)p⁵.

 Since μf′ = p′/ℓ and a = Bℓ, L = 32(2K+33a²)/ℓ. ✓

**Alternating example.** x_n = (D + 2an + a(n mod 2))^{-1/2} with D = 1+2a is s_j(a/2, D) sampled at j = 2n + (n mod 2), whose index advances are 3 and 1. Each single step of s(a/2, D) has decrement ≥ (a/4)z³ because H/(H+a) ≥ 1/2 for H ≥ a, and extra steps only lower the value further. h-increments alternate 3a, a. If (x_n − x_{n+1})/x_n³ → v then G_n → 2v, so no fifth-order step bound can hold. ✓

---

## Section 3: sums

### H1 ✓

n·x_n² → 1/(2λ) by squaring. For the rate: m(S_{m+1} − S_m) = (m+k)r_{m+k} − k·r_{m+k} → d and m(log(m+1) − log m) → 1 with the stated two-sided bound, so for v < d the sequence S_m − v·log m is eventually increasing, and symmetrically above. ✓

▸ This is the Stolz–Cesàro theorem for the weight log m.

**Remarks.** 4^{-(n+1)} satisfies (D) with c = 1 (needs 3/4 ≥ x_n²) and has summable squares. ✓ Uniqueness of λ from the limit of n·x_n² gives the log b = 1 remark; 2 < e < 3. ✓

### H2 ✓

With x_n = s_n(a,D), T(x,U) = x + U, V = 0, L = A = C = 1:

| Row | Checks |
| --- | --- |
| y = x + x², U = 0 | |x−y| = x² ≤ x²+y²; d_n = x²; y/x → 1; y_n − y_{n+1} ≥ x_n − x_{n+1} ≥ (a/2)x_n³ ≥ (a/16)y_n³ once y_n ≤ 2x_n |
| y = x, U = x² | p_{n+1} = x_{n+1}² ≤ x_n² ≤ q·p_n + (x_n²+y_n²); d_n = x_n² |
| y = x, U = 0 | d_n = 0 |

Divergence of Σx_n² is H1. ✓ The ‖K_n‖ → 0 remark is the standard geometric-convolution argument. ✓

**Cost of iteration.** With w_m = mP_m, w_{m+1} − qw_m = qP_m + (m+1)r_{m+k} → d, hence w_m → d/(1−q); the log-average follows from H1. ✓ (Numerically, with q = 0.6: m·P_m = 5.86800 at m = 10⁶ against 5.86806.)

### H3 ✓

v_n = (x_n − x_{n+1})/x_n³ = a − r_n/x_n³ → a; t_n = 1 − v_nx_n² → 1; G_n = (1 − t_n²)/(x_n²t_n²) = v_n(1+t_n)/t_n² → 2a; Cesàro gives h(x_n)/n → 2a.

Euler recurrence with u = ax² ≤ 1/2: G − 2a = a[(2−u) − 2(1−u)²]/(1−u)² = a·u(3−2u)/(1−u)². The factor (3−2u)/(1−u)² lies in [3, 8] on [0, 1/2], so a²x² ≤ G − 2a ≤ 12a²x². Summing with H1 gives divergence. ✓

▸ The exact asymptotic is h(x_n) = 2an + (3a/2) log n + O(1), which is classical and also Theorem I.17 of the December paper with β₁ = 0. (Numerically the ratio (h(x_n) − h(x₀) − 2an)/log n climbs slowly toward 3a/2: 0.897 against 1.05 at n = 10⁶, consistent with an O(1)/log n correction.)

**Quarter normalisation.** (11) forces G_n → 4a, hence L_{2a}(x); this contradicts L_a(x) by uniqueness of the limit of n·x_n². ✓ I confirmed in the TeX source that (10.68) reads 1/(4g_{k+1}²) = 1/(4g_k²) + β₀ log b + …, while (10.72) has h_{k+1} − h_k = 2β₀ log b.

**Analytic tests.** For Φ_d with ax² ≤ 1/2: |w| = |x|(1 − ax²) and |dw²| ≤ x². Starting both at (z,0), the couplings coincide and the activities are 0 and x_n² from index one. ✓ For Ψ: Ψ(z, z²) = (z − az³ + az·z², z²) = (z, z²); the scalar error a|x||k| has the form allowed by (10.35); (10.42) fails at every such point. ✓

**Hypothesis 1 granted.** |x − y| = |h(x) − h(y)|·x²y²/(x+y) and x²y²/(x+y) ≤ max(x,y)·min(x,y)² ≤ w_n³. ✓

▸ The granted bound |h(x_n) − 2an| ≤ C fails for the Euler recurrence by H3. What the estimate uses is boundedness of h(x_n) − h(y_n).

---

## Section 4: repairs

### R1 ✓

D_{n+1} = D_n − a(x_n³ − y_n³) + e_n = (1 − d_n)D_n + e_n and (n+1)d_n → 3/2. With d_n ≤ 1 and (n+1)d_n ≥ 5/4,

 (n+1)|D_{n+1}| ≤ (n − 1/4)|D_n| + (n+1)|e_n|,

which rearranges to the reserve inequality (9) and telescopes. For |r_n| ≤ Cx_n^p with p > 3 the speed tends to a; the weighted errors are O(n^{1−p/2}), summable iff p > 4. ✓

**p = 4.** With z = x_n ≤ 1, w = x_{n+1}: 0 ≤ z² − w² ≤ az³·2z; (z+z²)³ − z³ = 3z⁴ + 3z⁵ + z⁶ ≤ 7z⁴; |r_n(x)| ≤ 2a²z⁵ ≤ 2a²z⁴. So |r_n(y)| ≤ (2a² + 2a + 7a)z⁴ ≤ (9a + 6a²)y_n⁴, and |D_n| = x_n² is not summable. ✓

### R2 ✓

Cubes are summable, so d_nD_n = a(x_n³ − y_n³) is absolutely summable; summing the recursion gives E_n = Σ_{j≥n} d_jD_j − D_n. If Σ|D| < ∞ then Σ_n|Σ_{j≥n}d_jD_j| ≤ Σ_j(j+1)d_j|D_j| < ∞. Conversely Z_n = D_n + E_n satisfies Z_{n+1} = (1 − d_n)Z_n + d_nE_n (using E_n − E_{n+1} = e_n), and R1's argument applies with forcing d_nE_n. ✓

### R3 ✓

Eventually k_{n+1} ≤ t·k_n. With s = (3+t)/4, Bernoulli gives s⁴ ≥ 4s − 3 = t. At a late index with k_n ≤ x_n⁴: |r_n| ≤ 3Cx_n⁵, so x_{n+1} ≥ s·x_n and k_{n+1} ≤ t·x_n⁴ ≤ x_{n+1}⁴. Otherwise x_n < k_n^{1/4} eventually, a geometric majorant. On the second branch Σx_n² ≤ Σx_n < ∞ excludes any positive leading equivalent. ✓

Two trajectories: both on the first branch → R1 with p = 5. If x is summable and |x − y| ≤ A(x² + y²) with Ax, Ay ≤ 1/2 then y ≤ 3x. Under leading equivalents neither can be summable. ✓

**Polynomial example.** For 0 ≤ k ≤ 1, |−(3/4)k² + k⁶| ≤ 2k². With x = k²: x′ = k² − k⁶ − (3/4)k² + k⁶ = k²/4 = (k/2)². ✓ At x = 0, 0 < k ≤ 1/2: first output −(3/4)k² + k⁶ < 0. ✓

### R4 ✓

t = (1+q)/2, s = (7+t)/8, s⁴ ≥ 4s − 3 = (1+t)/2 > t. Induction hypothesis: x_n > 0, k_n ≤ x_n, V_n = x_n + Ak_n ≤ R. Then the input is in the box; k_{n+1} ≤ (q + C(R² + R))k_n ≤ t·k_n; |r_n| ≤ Cx_n⁵ + 2Cx_nk_n ≤ (a/2)x_n³ + 2Cx_nk_n; x_{n+1} ≥ x_n(1 − (3a/2)R² − 2CR) ≥ s·x_n; k_{n+1} ≤ (t/s)x_{n+1}; and

 V_{n+1} ≤ x_n − (a/2)x_n³ + (2Cx_n + At)k_n ≤ V_n − (a/2)x_n³

because 2Cx_n ≤ 2C = A(1−t). The ratio k_n/x_n⁴ contracts by t/s⁴ < 1. ✓

### R5 ✓

x_nx_{n+1}u_n = a²x_n⁵ − (1 + ax_n²)r_n, so with ax_n² ≤ 1, x_{n+1} ≥ s·x_n and |r_n| ≤ Cx_n⁵ + 2Cx_nk_n,

 |u_n| ≤ s⁻¹((a² + 2C)x_n³ + 4Ck_n/x_n) ≤ W_n − W_{n+1}

using x_n³ ≤ (2/a)(V_n − V_{n+1}) and geometric decay of k_n/x_n at rate t/s. The initial terms give B_* as printed. For the difference,

 (1/x − 1/y) + a(x − y) = (y − x)(1 − axy)/(xy), whose absolute value is P_n − a|x_n − y_n| when axy ≤ 1,

and the reverse triangle inequality bounds the change from the errors u_n. Telescoping gives the finite estimate. The lower bound on aA_∞ follows because P_m ≥ ε > 0 for all m would give |x_m − y_m| ≥ εx_my_m with m·x_my_m → 1/(2a). ✓

▸ Numerical check with two *different* maps, all mixed terms active, different F and D: the defect |P_m + aA_m − D_*|/(z+w) at m = 4·10⁵ is 10.9, 10.5, 9.7, 8.5 for (z,w) = (0.02, 0.025) down to (0.0025, 0.003125), and 2.1 for nearly equal bare values. Bounded, as the theorem says.

---

## Section 5: limits

### T1 ✓

The update w²(1+z²) = z² is the a = 1/2 sample step. (x−y)(x+y) = m·x²y², so m·y³/2 ≤ x − y ≤ x² (using m·y ≤ 1). On the block n ≤ 2m², so y ≥ 1/(2m) and each of the m² terms is at least 1/(16m²). ✓ (Numerically the block sums are 0.17 to 0.29.)

▸ Here D_* = |m − √(m²+m)| → 1/2, so T1 is the necessity direction of R5 in a concrete family.

### T2 ✓

P(t) = diag(1, e⁻ᵗ) is a positive definite contraction semigroup fixing Ω; ⟨Ω, XP(m)XΩ⟩ = e⁻ᵐ; ‖P(τ) − P(2τ)‖ = e⁻ᵗ − e⁻²ᵗ ≤ τ. HXH = diag(1, −1) and HP(t)H is the symmetric stochastic matrix with the stated entries. E_{m,n} = P(mτ_{n+1}) − P(2mτ_n) = diag(0, e^{−mτ_n/2} − e^{−2mτ_n}) has norm ≤ (3/2)mτ_n and kills Ω. The constant discrepancy satisfies both displayed inequalities trivially. ✓

Row variant: z = w = √τ_i, activities mτ_{n+i}; the response P(k) is 1-Lipschitz in the activity; Σ_n|τ_{n+i} − 2τ_{n+i}| = 2τ_i → 0. ✓ Zero-activity variant: x_{n+1}/x_n ≥ √(8/10) ≥ 4/5 and (4/5)³ ≥ 1/2 give x_n³ ≥ τ_nx₀³. ✓ Q = diag(0,1): ⟨Ω, XQXΩ⟩ = 1. ✓ Power estimate by the standard telescoping identity. ✓

▸ The content is the consistency requirement of the Lax equivalence theorem: P(2τ) agrees with P(τ) to O(τ), not o(τ).

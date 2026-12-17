# Track M5c — Wilson thin-rectangle moments, thermal state counting, coupling response: independent audit

Reviewed commit `c9669cc763c3d613305dfeec9759d7e3b05e153e` (verified with `git rev-parse HEAD`).
Reviewer: Claude (Fable 5.2), 17 December 2026. One session, roughly two hours including about
seven minutes of compute. Nothing outside `ym/external-review/fable/` was modified.

**Files read.**

| File | How much | Audited? |
| --- | --- | --- |
| `ym/reviews/wilson-strip-moments.md` | all (166 lines) | every step of §§1–4 |
| `ym/reviews/purity-uv-audit.md` | all (227 lines) | §§3–6 every step; §§1–2, 7 read only (they concern the external RG construction, not this track) |
| `ym/reviews/thermal-dynamics.md` | all (173 lines) | §§1–3 every step; §4 logic read, barrier arithmetic not rechecked; §5 read, not audited |
| `ym/experiments/wilson_strip.py` | all, and run | yes |
| `ym/reviews/wilson-strip-audit.md` | all, after my own assessment | §3 items (A),(B) checked; (C)–(E) read only |
| `ym/reviews/thermal-wilson-audit.md` | all, after | compared |
| `ym/reviews/thermal-dynamics-audit.md` | all, after | §5 inequality (A) checked; application (B) not |
| `ym/reviews/thermal-transport.md` | all, after | §1 compared; §§2–5 (moving band) not audited |
| `ym/reviews/purity-rg.md` | first 12 lines | no |
| `ym/proofs/purity.md`, `ym/proofs/log-period.md` | statements only (first ~30 lines each) | no |
| `ym/LEDGER.md` rows ST, HT, WD; `STATUS.md` line 31 | those lines | compared with proofs |

External sources actually opened: Chatterjee arXiv:1602.01222v6 (PDF downloaded, pages 1–5 read as
text: setup, Theorems 2.1–2.3; proofs not read). Brennecke arXiv:2511.07297v2 and the abstracts of
arXiv:2006.16229, hep-lat/9905002 were seen only through an automatic page summariser, not read by
me line by line. The coefficient 8/21 was confirmed by a web-search snippet attributed to
hep-lat/0106019, which I did not open. Borgs–Seiler (CMP 91, 1983) was seen only as a search summary.

Statement-first notes are in `ym/external-review/fable/work/M5c-statement-first-notes.md`; its header
states exactly when they were typed (after reading the three proofs, before any internal audit).

## Summary table

| Ledger ID | Precise statement | Verdict | Dep. class | Substance | Confidence | Remaining concerns |
| --- | --- | --- | --- | --- | --- | --- |
| **ST** | Fixed faithful compact `G ⊂ U(d)`, Wilson law `exp(−β Σ_f ‖1−U_f‖²/2)`, any untwisted periodic 4-torus with all sides ≥ 2, `1 ≤ r ≤ N`: `E‖1−U_{1×r}‖⁴ ≤ C_d min(1,(r/β)²)` for all `β>0` (finite groups too), and `≥ c_G min(1,(r/β)²)` if `dim G>0`, `β≥1`. More generally `‖ ‖1−U_{1×r}‖ ‖_{L^p} ≤ C_d √(pr/β)`. | **CORRECT** (every step of §§1–4 checked) | A | Real estimate. Upper bound = Gaussian domination in the transfer direction with a transported source; lower bound = routine one-side conditioning. "Sharp" means sharp in order only. | high | Prior-art section omits the infrared-bound / Gaussian-domination lineage. The project experiment checks only reduced finite models. |
| **HT** | `β` large, `M=⌊β^{1/4}⌋`, `s ≥ M`, `2 ≤ q ≤ M`: `|log Z(q,s) − qA − Φ(q)| ≤ C_G q s³/M` and `|log Tr(T/λ_0)^q − Φ(q)| ≤ C_G q s³/M`, `Φ` = free lattice gas of `dim G` photons in open boxes. Hence `log Tr(T/λ_0)^q ∼ (dim G)π² s³/(45 q³)` when `q→∞`, `q⁴/M→0`, and `≤ C s³ β^{−3/16}` for all times `≥ β^{1/16}`. | **NO ERROR FOUND** (all steps of §§3–6 examined; four routine sub-steps accepted without full write-out, listed below) | A (uses ST) | Real, technical estimate: a quantitative, general-group, periodic-time version of Chatterjee's leading free energy. The conclusion itself is the expected lowest-order lattice Stefan–Boltzmann law. | medium-high | Window opens only for `β ≳ 10⁵` (q=2) to `10¹⁸` (q=8); constants not effective; at fixed small box the true trace is NOT `Φ(q)` (colour-singlet projection); time extent → 0 in physical units. |
| **WD** | Same `G`. For `b` large and every torus with all sides ≥ `4(2b)^{1/3}`: `∫_b^{2b} t² K_t(u) du ≤ C_G V b^{−7/6}`, `K_t = Cov_u(A_0, A_{⌊t/2⌋})`. Via `|E[uS]/V − 3h/2| ≤ C u^{−1/6}` and `u²t²K_t ≤ Var(uS) − (3h/2)V + CVu^{−1/6}`. | **CORRECT** for (1)–(4), (9)–(11) (every step checked) | A (uses ST) | Correct but weak: the right side is never small (`≥ c b^{1/6}`), the gain over convexity is `b^{−1/6}`, and the true free-field size is far smaller. Routine once ST is available. | medium-high | No application follows; `K_t` is a very loose proxy for the diagonal variance that actually drives `X_t'`. |

No error, gap or counterexample was found in any of the three. The substantive findings are about
scope, novelty and what does not follow.

---

## Result-by-result

### ST — thin Wilson rectangle (`ym/reviews/wilson-strip-moments.md`)

**Statement as I understand it (question 1).**

* *Observable.* On an untwisted periodic four-dimensional lattice, choose an axis of period `N`
  (called time) and a single transverse link `e=(i,j)`. `U_{1×r}` is the `G`-valued holonomy of the
  axis-parallel rectangle with short side `e` and long sides the `r` consecutive time links above
  `i` and above `j`. With `‖A‖² = tr(A*A)/d`, `‖1−U‖² = 2 − 2 Re tr U/d`, so the quantity is
  `E(2 − 2 Re tr U_{1×r}/d)²` under `Z^{-1} exp(−β Σ_f ‖1−U_f‖²/2) ∏ dHaar` — the ordinary Wilson
  measure with `β(1 − Re tr U_f/d)` per plaquette, all sectors, no gauge fixing.
* *`r`* is the long side in lattice sites, `1 ≤ r ≤ N`. At `r=N` the rectangle closes on itself:
  `U = x_e P_j x_e^{-1} P_i^{-1}`, the short link "commuted" through two adjacent Polyakov loops.
* *What is transported.* An auxiliary unit vector `θ` in the real space `E = M_d(C)` (`D = 2d²`).
  The one-step increments `x_{k,e} − u_{k,i} x_{k+1,e} u_{k,j}^{-1}` live in `E`; the temporal
  plaquette weight is exactly `exp(−β‖increment‖²/2)`. `θ` is carried along the two long sides by
  `R_u: A ↦ u_i A u_j^{-1}`, so that the paired scalars sum to `(θ, Y)` with
  `Y = √β (x_{0,e} − Q_r x_{r,e})` and `‖Y‖ = √β ‖1−U_{1×r}‖` (telescoping). Transport is what lets
  a source be inserted without fixing temporal gauge, which on a time circle would destroy
  `Z = Tr T^N`.
* *Claim.* (1) two-sided fourth moment, constants independent of the torus; (2) sub-Gaussian
  `L^p` bound; exponential moment `E exp(cβ‖1−U‖²/r) ≤ C_{d,c}` for `c<1/2`.

**Statement-first attempt.** Expected order: `U_{1×r}` is an ordered product of `r` transported
plaquettes, each with `‖1−U_p‖² ≈ h/(2β)` (equipartition: `3h/2` per site over 6 plaquettes). If the
increments add like a random walk, `‖1−U‖² ∼ r/β`, fourth moment `∼ (r/β)²`, saturating at `O(1)` for
`r ≳ β`. For U(1) in the free-field approximation, `Φ ∼ N(0, G_r/β)` with
`G_r = ⟨1_R, P_exact 1_R⟩ = V^{-1} Σ_{k≠0} |f_r(k)|² (|k̂_0|²+|k̂_j|²)/|k̂|²` and
`E|1−e^{iΦ}|⁴ = 6 − 8e^{−σ²/2} + 2e^{−2σ²} ≈ 3σ⁴`. So the leading prediction is
`E‖1−U‖⁴ ≈ h(h+2)(G_r/β)²`, with `G_r/r` between 0.29 and 0.53 on the tori I computed (table below).
This agrees with `min(1,(r/β)²)`. The triangle inequality alone gives only `(r²/β)²`; the *second*
moment `∼ r/β` follows from transfer log-convexity; the fourth needs real cancellation. My blind
sketch of the lower bound (one-side conditioning, conditional mean contracts by `1−c/β` on the
complement of `G⁰`-fixed vectors) coincided with §4, except that I obtained the contraction by a
total-variation/translation argument and §4 uses a cleaner Fisher-information integration by parts.
My upper-bound sketch was hint-guided (see notes file).

**Step-by-step check.**

* §1 lines 24–35. `T = e^{−βV/2}(G P)e^{−βV/2}` with `G(x,y)=∏_a e^{−β‖x_a−y_a‖²/2}` the restriction of
  a positive-definite Gaussian kernel and `P` the commuting gauge average. `T ≥ 0`, bounded kernel on
  a compact space, `Z = Tr T^N = ‖T‖_{S_N}^N`. Verified.
* §1 lines 37–42. `‖1 − x_a u_j y_a^{-1} u_i^{-1}‖ = ‖x_a − u_i y_a u_j^{-1}‖`; telescoping with unit
  weights; `(θ_k, v) = (θ, Q_k v)` by orthogonality of `R_u`. Verified.
* §1 (3)–(5). Derivative order `l` raises angular degree by at most `l`; rotations preserve degree;
  constants at both ends; so `P_m` acts as the identity up to order `m` and
  `F_m^{(j)}(0) = E∫(θ,Y)^j dθ`, `j ≤ m`. The reset by `J, J*` at `r=N` is necessary. Verified.
* §2 first inequality of (6). `W e^{h²/2}` on the marked link is
  `exp(−β‖(I−θ⊗θ)(x_e − R_u y_e)‖²/2)`, a degenerate Gaussian, still positive definite; the fibrewise
  operator commutes with the joint action `f(y,θ) ↦ f(u^{-1}·y, R_u^{-1}θ)`; so `L = L_1Π = ΠL_1Π ≥ 0`.
  `M_q L M_q^*` has kernel `W e^{h²/2} e^{iqh}` because `(R_u^{-1}θ, y_e) = (θ, R_u y_e)`.
  `E_ξ e^{iξ(h−a)} = e^{−h²/2+ah−a²/2}` gives `e^{−a²/2}K_{a+ib} = E_ξ[e^{−iaξ}B_{ξ+b}]`,
  `K_{ib} = E_ξ B_{ξ+b} ≥ 0`. Two Cauchy–Schwarz steps give `e^{−a²/2}K_{a+ib} = K_{ib}^{1/2} C K_{ib}^{1/2}`,
  `‖C‖ ≤ 1`; Hölder with exponents `2N, ∞, 2N`. Verified.
* §2 second inequality. Pointwise operator norm of the matrix kernel `K_{ib}(x,y)` is `≤ T(x,y)`;
  positivity gives `‖K_{ib}‖_{S_N}^N = Tr K_{ib}^N ≤ b_m Z`. Verified.
* §3. `|F_m(z)| ≤ b_m^{r/N} e^{(Re z)² s²/2}`; Cauchy at radius `√m/s`; spherical factor `3/(D(D+2))`;
  `C_d = max{16, (e²/2) D(D+2) C(D+4,4)}` recomputed and agrees. Series for the exponential moment
  converges for `2c<1` (Stirling). Verified.
* §4. `E_p(∂_X log p)² = −E_p ∂_X² log p ≤ C_Gβ` (six incident faces); integration by parts identity
  for `f(g)=gv` checked sign by sign; `‖(E_p g)|_H‖ ≤ 1 − c/(1+β)`; the `r` links of one long side
  lie in pairwise distinct faces (also for `N=2` and transverse period 2), each occurs once in the
  loop; block structure `H ⊕ H^⊥` is preserved by group averages. Verified.

**Uniformity.** `C_d` depends on `d` only; `c_G` on the group and representation. Neither depends
on the volume, the other periods, or `N`. Sides ≥ 2 are needed (positive links and based faces
distinct). The upper bound does not use `β ≥ 1` or `dim G > 0`.

**Errors / gaps.** None. Presentation points only:

1. "Sharp" in the ledger means the *order* in `r` and `β`. The constants are far apart
   (`C_1 = 60e² ≈ 443` against measured ratios below 6.2).
2. Prior art (§ "Prior art checked") cites Simon–Yaffe, Chatterjee's conditioning lemma and Faria da
   Veiga–O'Carroll, but not the Gaussian-domination / infrared-bound literature
   (Fröhlich–Simon–Spencer 1976; Fröhlich–Israel–Lieb–Simon 1978; Borgs–Seiler 1983, which uses
   infrared bounds for finite-temperature lattice Yang–Mills). *From memory, unverified beyond a
   search summary for Borgs–Seiler.* The key step (6) is that mechanism run along one direction
   with Schatten–Hölder in place of chessboard reflections. The transported direction and the
   polynomial compression are, as far as I know, the new packaging.

**Limiting cases and numerical tests (question 4).**

*Free-field `G_r` (my script, exact lattice sums).* `G_r/r`: 16×4³: 0.502 (r=1), 0.387 (r=4),
0.360 (r=8), 0.328 (r=16). 8×2³: 0.531, 0.392, 0.292 (r=8). 16×2³: 0.292 at r=16. Bounded above
and below, including sides of 2 and the full period.

*Heat-bath Monte Carlo of the actual 4D Wilson measure (my script; `ym/experiments/` contains no
lattice Monte Carlo, by a keyword search of its 13 scripts).* Ratio `E‖1−U_{1×r}‖⁴ / min(1,(r/β)²)`, range over `r=1..N`:

| Group, lattice | β | min ratio | max ratio |
| --- | --- | --- | --- |
| U(1), 16×4³ | 1.5 | 0.89 | 5.14 |
| U(1), 16×4³ | 2 | 0.52 | 4.27 |
| U(1), 16×4³ | 4 | 0.37 | 2.12 |
| U(1), 16×4³ | 8 / 16 / 32 | 0.30 / 0.26 / 0.28 | 0.80 / 0.77 / 0.76 |
| U(1), 16×2³ | 4 / 16 | 0.42 / 0.20 | 2.02 / 0.87 |
| U(1), 8⁴ | 8 / 16 | 0.28 / 0.30 | 0.77 / 0.76 |
| SU(2), 16×4³ | 2 | 3.03 | 6.14 |
| SU(2), 16×4³ | 4 / 8 / 16 / 32 | 1.55 / 1.19 / 1.05 / 1.37 | 4.41 / 3.94 / 3.84 / 3.79 |
| SU(2), 16×2³ | 4 / 16 | 1.50 / 0.96 | 4.35 / 4.18 |
| SU(2), 8⁴ | 8 / 16 | 1.17 / 1.45 | 3.94 / 3.83 |

All ratios lie in `[0.19, 6.2]` over two decades of `(r/β)²`, on both sides of the crossover
`r ≈ β`, for an abelian and a non-abelian group, including side-2 tori and `r=N`. U(1) agrees with
the free-field prediction to a few per cent at `β ≥ 8` (e.g. 16×4³, β=16, r=8: MC `8.75(12)e-2`,
prediction `8.37e-2`). SU(2) agrees with `15 (G_r/β)²` at `r=1` (β=32: MC `3.70e-3`, prediction
`3.69e-3`). Finite groups: lower bound obviously fails (plaquettes freeze), as the source says.
These are naive-error simulations on small tori; they test the order, not uniformity in volume.

*What `ym/experiments/wilson_strip.py` checks (run; all assertions pass, output reproduced below).*
(i) In a reduced model with two `Z_3`-valued bonds and a `Z_3` relative gauge rotation (`N=3`,
`β=1.7`, toy potential), equality between brute-force enumeration of `(3/8)E|Y|⁴` and `4!` times
the fourth Taylor coefficient of the compressed transfer product (4): this is identity (5),
including the transport convention (reversed phase gives 2.149 instead of 0.751) and the necessity
of the reset (0.486 without). (ii) One instance of the two norm ratios in (6) (0.917 and 0.973,
both ≤ 1) and positivity/Hermiticity of `K_{ib}`. (iii) Identity (5) in a second reduced model
with a six-element non-commuting group acting on real 2×2 matrices, degree ≤ 2 compression.
All "expected" values are hard-coded, so it is a regression test of algebra and conventions. It
does **not** test a four-dimensional lattice, a continuous group, the scaling in `r` or `β`, the
lower bound, or uniformity.

**Comparison with internal reviews (read afterwards).** `wilson-strip-audit.md` §1 checks the same
steps and reaches the same verdict; it also notes the lower bound fails at transverse period one,
which I had implicitly excluded. It found the mislabelled ratio 0.92138 (cube of the norm ratio),
which I did not look for. It adds that degree `⌊j/2⌋` compression suffices; I did not check that.
Its §3 extensions: I verified (A) (log-semiconcavity of the conditional product density with constant
`6β/m`, by the triangular right-translation and the variance identity) and the lower half of (B).
(C)–(E) are not examined. Neither internal document mentions the Gaussian-domination literature,
and neither ran a four-dimensional simulation.

---

### HT — periodic-time Wilson estimate (`ym/reviews/purity-uv-audit.md` §§3–6)

**Statement as I understand it (question 2).** `G` as above, `h = dim G`. Lattice `q × s³`, periodic,
untwisted. `f = log Z`. `T` = one-step transfer on the full slice space, `λ_0` its top eigenvalue,
`X(q,s) = f − q log λ_0 = log Tr(T/λ_0)^q ≥ 0`, `F = 2f(q) − f(2q)` (minus log purity). Cut the
spatial torus by one Cartesian grid into open boxes `B` with sides in `[M,2M)`, `M=⌊β^{1/4}⌋`,
cutting every wrap. `λ_j` = transverse eigenvalues of the open-box curl-curl, `ω_j = arcosh(1+λ_j/2)`,
`c_β = j(0)(2π/β)^{h/2}`, `A = 3s³ log c_β − (h/2)Σω_j`, `Φ(q) = −hΣ log(1−e^{−qω_j})`.
Claim (5): for `β ≥ β_0(G)`, all `s ≥ M`, `2 ≤ q ≤ M`:
`|f − qA − Φ(q)| ≤ C_G q s³/M` and `|X − Φ(q)| ≤ C_G q s³/M`. Consequences: the asymptotic and (11).

It is a statement about `Tr(T/λ_0)^q` with the *actual* `λ_0`. It is proved through periodic
partition functions at different time extents on the same slice, at the same `β`:
`(f(2l)−f(l))/l ≤ log λ_0 ≤ f(l)/l`, `l=⌊M/2⌋`. So `λ_0` is controlled, but only to additive
precision `C s³/M`, i.e. `β^{−1/4}` per slice site. The purity statement is a pure ratio of
partition functions.

**Statement-first checks.** (i) `∏_{n<q}(2cosh ω − 2cos(2πn/q)) = 2cosh(qω) − 2 = e^{qω}(1−e^{−qω})²`:
the Gaussian determinant on a period-`q` circle is exactly zero-point energy plus Bose factor, so
`qA + Φ(q)` is the exact free answer and there is no lattice-artefact error in `Φ` for small `q`,
only in its comparison with `π²/45`. (ii) `2∫d³k/(2π)³ (−log(1−e^{−q|k|})) = π²/(45q³)`.
(iii) Degree-of-freedom count: `3 s³ q` powers of `c_β` is right only if each cut link keeps one
plaquette; the proof does that. (iv) Error per site `β^{−1/4}` against thermal term per site
`∼ q^{−4}`: ratio `q⁴/M`. So the `o(1)` relative error on an extensive quantity is exactly a
per-site precision statement, and it is legitimate only in the window `q⁴ ≪ β^{1/4}`. Uniformity in
`s` comes from additivity of both bounds over boxes, not from any control of the whole torus.
(v) Zero modes: spatial torons are removed by cutting every wrap; the temporal root holonomy `g`
is a genuine non-Gaussian modulus with a twisted one-loop weight; it costs `O(log)` per box.
I predicted that at a *fixed small* box `X` would not tend to `Φ` for non-abelian `G`.

**Step-by-step check.**

* §3 gauge choice and (6). Tree on the cylinder; `qe_B` chart variables plus `g`; time face
  `a_k + d_0 b_k − Ad_{g_k} a_{k+1}`. `Q_g` is positive definite for every `g` (curl-free on a
  contractible box and zero on a spanning tree ⇒ zero; then `b` constant, zero at the root). Verified.
* (7). `|det[U,D]|=1`; chord→transverse Jacobian `det(D*D)^{1/2}` cancels the `b` integrals; twisted
  circulant determinant `2(cosh qω_j − cos θ)`; `J_B(g) ≤ J_B(1)`. Verified by hand and numerically
  (script check B, max log-det discrepancy `2.8e-13`, with my own BFS tree).
* §4 moment input (8): this is ST (2), needed with `p=16` (or `p=4`, as the internal audit notes).
  Chords in the ordered tree are products of ≤ 2 conjugated thin rectangles, temporal `W` of ≤ 3; I
  drew the loops and agree. Rectangle lengths are below their periods. Short direction may be time
  with period 2: allowed by ST.
* Face Taylor bound `|v(U_f) − ‖l_f‖²/2| ≤ C(‖1−U_f‖a_*² + a_*⁴)`: rederived (BCH remainder `O(a_*²)`,
  `‖1−e^L‖² = ‖L‖² + O(‖L‖⁴)`). Mean scaled error `C(M/√β + M²/β) ≤ C/M` — this is where
  `M = β^{1/4}` comes from. Verified.
* Entropy inequality (9). I rederived it: `log Z = E log H − βΣE S_B − D(ν‖π)` exactly, then
  `D(ν‖⊗π_B) ≥ Σ D(ν_B‖π_B)`. Gauge invariance of the box marginal makes the relative entropy equal
  in gauge-fixed coordinates. Mixture identity gives `+log 2`; bad part dropped by sign; on the good
  part `−D(ν_g‖γ) ≤ log γ(total) = log∫J_B(g)dg ≤ log J_B(1)`. Replacing `ν(𝒢)` by 1 costs
  `M^{−20}|log J_B|`. Verified. This step is what avoids any large-field analysis: the *true* measure
  supplies its own small-field bound through ST.
* Cut links: spanning tree of retained crossing faces per interface, leaf integration
  `≤ C β^{−h/2}`, `3b_0` roots cost `O(b_0 log β) ≪ qs³/M`. Verified (needs the Cartesian grid, which
  the source states only loosely; the ledger row and the internal audit make it explicit).
* §5 lower bound. `g` restricted to radius `β^{−2}` (cost `O(log β)` per box, action change `C/β`
  per seam face). Inequality (10) via Schur complement ≥ integral positive-definite boundary Gram
  form: argument checked, and confirmed numerically on boxes up to 7³ (script check C:
  `log det H_0 − log det (H_0)_{II}` between 86 and 830, always ≥ `log det` of the boundary Gram
  form, which is positive). Variances `O(M)` for `b` and `O(M log 2M)` for chords: argument checked,
  numerics consistent (chords 2.2, 4.5, 7.3, 10.5, 14.0 for `M=3..7` against `M log 2M` = 5.4 … 18.5).
  Odd cubic Taylor term vanishes by joint sign symmetry of the trial law; quartic remainder
  `M² log²(2M)/β ≤ C/M`; Jensen. Cut-link balls of radius `β^{−1/2}`; every crossing face has all
  four links within `O(β^{−1/2})` of the identity, so costs `O(1)`. Verified.
* §6. Open-box spectrum `4Σ sin²(πn_i/2m_i)` with multiplicity `(k(n)−1)_+`: confirmed to `3e-14`
  on six boxes (script check A). `λ_0` bracket: verified. (11): `X` decreasing in time, evaluate at
  `⌊M^{1/4}⌋`; `−3/16 = 1/16 − 4/16`. (12): elementary. Riemann-sum limit `hπ²/45`: integral
  recomputed analytically; numerics below.

Routine sub-steps I accepted without writing out in full: Laplace bound `∫e^{−βv} ≤ Cβ^{−h/2}`
uniformly; the geometric-sum bound on sine coefficients of a straight segment; uniform convergence
of the box Riemann sums (checked numerically and for the leading integral only); uniformity of the
chart Taylor constants over the group.

**Errors / gaps.** None found. Presentation points: the source says "open boxes with sides in
`[M,2M]`" without saying the partition is one Cartesian grid, which the interface-tree argument
needs; `log(j/j(0))` is `O(|X|²)`, better than the stated `O(|X|)`; the source quotes an older hash
of the strip file than its audit does.

**Normalisation questions asked in the assignment.**

* *Vacuum subtraction by `λ_0^q`.* Sound, with the precision stated above.
* *Lattice artefacts at small `q`.* `Φ(q)` is exact for every `q ≥ 2` including the two based
  faces at `q=2`. Only the continuum coefficient needs `q → ∞`. My numerics for the infinite
  lattice: `q³Φ/(h vol)` over `π²/45` = 2.045 (q=2), 1.378 (q=4), 1.066 (q=8), 1.0151 (q=16),
  1.0066 (q=24), 1.0037 (q=32); `(ratio−1)q²` = 3.85, 3.80, 3.77 at q = 16, 24, 32 (grid 1000³),
  converging to my analytic value `(8/21)π² = 3.760`. This is the standard Wilson-action
  Stefan–Boltzmann correction `1 + (8/21)(π/N_τ)² + …` of finite-temperature lattice perturbation
  theory.
* *Zero modes and moduli.* Handled correctly; contribution non-extensive.
* *Window.* The relative error is `≲ C_G q⁴/β^{1/4}`. Ignoring the unknown `C_G`: `q=2` needs
  `β ≳ 6.6·10⁴`; `q=2` at 10 % needs `β ≳ 7·10⁸`; `q=8` (where the lattice artefact is still 6.6 %)
  at 10 % needs `β ≳ 3·10¹⁸`. With asymptotic freedom the lattice spacing is then `exp(−O(β))`
  in physical units. The statement is asymptotic and non-vacuous, but lives entirely at
  temperatures within a factor `β^{1/16}` of the cutoff.
* *Extensivity.* Justified in the window, as explained; outside it the theorem gives only the
  bound `C s³ β^{−3/16}`, which is proportional to the slice volume.

**Exact small-system tests (question 4; my script `oneplaq_transfer.py`).** Smallest open box
(one plaquette, `e_B=4`, single transverse eigenvalue `λ=4`, `ω = arcosh 3`) times `Z_q`; `T` is an
explicit matrix in the character basis.

* U(1): `f(q) − qA − Φ(q)` = +0.083, +0.027, +0.0080, +0.0027, +0.0008, +0.0003 at
  `β = 10, 30, 100, 300, 1000, 3000` (q=2), i.e. `→ 0` like `0.8/β`; `log λ_0 − A → 0` like `0.4/β`;
  `X(q) → Φ(q)` (q=2: 0.029879 both). This confirms the constants `j(0)`, `c_β`, the determinant
  cancellation, and `Φ`, for the actual Wilson weight.
* SU(2): `f(q) − qA − Φ(q) → log[(1−x)²/(1+x)]`, `x = e^{−qω}` (q=2: −0.08853 at β=3000 against
  −0.08877; q=3: −0.01480 against −0.01516). This is what integrating the twisted determinant (7)
  over the root holonomy predicts (`∫dg (1−x)²/(1−2x cos2φ+x²) = (1−x)²/(1+x)`), so it confirms (6)–(7)
  and the role of `g` in a non-abelian case. Consequently `X(q) → −log(1−x²)`, **not** `Φ(q) = −3 log(1−x)`:
  at q=2, `X = 0.000867` while `Φ = 0.0896`. The physical content: `Φ` counts free unconstrained
  gluon oscillators; the true spectrum is their colour-singlet part. In the theorem this is an
  `O(log)`-per-box effect absorbed by the error term, so HT is unaffected, but "thermal state
  counting" is accurate only at leading extensive order.
* The `λ_0` bracket and monotonicity of `X` hold numerically in both groups.

A direct numerical test of (5) in 3+1 dimensions at the required `β` is not feasible.

**Novelty (question 5).** Chatterjee (arXiv:1602.01222, Theorem 2.1, read by me): for `U(N)`,
`d ≥ 2`, on the open cube `B_n`, `F(B_n,g_0) − ½(d−1−d/n+n^{−d})N² log g_0² → (d−1) log(∏_{j<N} j!/(2π)^{N/2}) + N²K_d`
as `n→∞`, `g_0→0` jointly, with no rate. I checked that this is the same normalisation: the
one-link Laplace factor `c_β` equals `∏j!(2π)^{−N/2} g_0^{N²}` for `β = N/g_0²`. According to the
summariser's reading of Brennecke (arXiv:2511.07297v2, not read by me directly),
`K_d = −((d−2)/2)∫_{[0,1]^d} log Σ_k 2(1−cos 2πx_k)`. With `∫dk_0/2π · log(2−2cos k_0+λ) = arcosh(1+λ/2)`
this is exactly `lim A/s³ = 3 log c_β + hK_4`. So:

* the *vacuum* part of HT (`log λ_0 = A + O(s³β^{−1/4})`) reproduces the known leading free energy,
  extended to any compact `G`, to anisotropic periodic time, and with a rate uniform in volume;
* the *thermal* part `Φ(q)` and the coefficients `π²/45`, `8π²/21` are textbook lattice perturbation
  theory;
* what I did not find in the literature I could reach is a rigorous statement resolving the
  `q`-dependence, which needs the rate (an `o(1)` per site cannot see `q^{−4}`). The method
  (box decoupling, axial tree, small-field Gaussian comparison) is Chatterjee's; the periodic time
  circle, twisted determinant, entropy upper bound fed by ST, and `λ_0` extraction are the
  additions. I cannot certify novelty; it is plausible.

**Comparison with internal reviews.** `thermal-wilson-audit.md` checks the same points (seam,
determinant, entropy, pinning, extraction), reaches the same verdict, and independently obtains
`8hπ⁴/(945q²)` and the Chatterjee–Brennecke match. It did an exact-integer check of (10) on a 3³
box; mine is floating point on boxes up to 7³. It does not test an interacting system. Neither it
nor the source records that at fixed box the non-abelian trace differs from `Φ` by the singlet
projection, though both treat the holonomy correctly.

---

### WD — coupling response (`ym/reviews/thermal-dynamics.md`)

**Statement as I understand it (question 3).** `S = Σ_f v(U_f)`, `dμ_u ∝ e^{−uS}`, `S = Σ_j A_j` with
`A_j` = time faces from `j` to `j+1` plus half the spatial faces of both slices. `C_t(k) = Cov_u(A_0,A_k)`,
`K_t = C_t(⌊t/2⌋)`. There are `b_0(G)`, `C_G` such that for all `b ≥ b_0` and all periodic tori
`(t, s_1,s_2,s_3)` with every side ≥ `4(2b)^{1/3}`: `∫_b^{2b} t² K_t(u) du ≤ C_G V b^{−7/6}`, `V = t∏s_i`.
Quantifier order: constants are uniform over tori.

**Statement-first checks.** (4) ⇒ (1): `∫_b^{2b} Var(H)/u² du = [−E S]_b^{2b} = αV/(2b) + O(Vb^{−7/6})`
and `∫ αV/u² = αV/(2b)`; they cancel. The exponent is `−1 − 1/6`, and `1/6` is the error exponent in the
mean energy. Since `V ≥ 256(2b)^{4/3}`, the right side is at least `c b^{1/6}`: never small.

**Step-by-step check.**

* §1 (2)–(3). `X_t' = t(a_0 − ā)`, `F_t'/(2t) = Σ p_i(p_i/M_2 − 1)(a_i − ā)`, `M_3/M_2² ≤ M_2^{−1/2}`,
  pair weights `∝ cosh((k − t/2) log(λ_i/λ_l))` minimised at the midpoint. `B = BP` so the kernel of
  `T` causes no trouble. Verified, and confirmed numerically on the one-plaquette Wilson transfer
  for U(1) and SU(2) at `β = 0.5 … 128`, `t = 4, 5, 8`: `X_t'` from the formula matches finite
  differences, and every instance of (2), (3) holds.
* §2 dilation. Chords in the tree frame are translations of the original links at fixed tree, so
  moving a chord moves one link; a moved link has both endpoints strictly interior, so only internal
  faces change. `E[σ_D Y] = E[D_* Y]` is integration by parts on the group. Scores of different
  boxes are orthogonal; scores of one time half annihilate the action of the other half and of the
  odd leftover step (I checked the layer bookkeeping at the seams). Verified.
* (7)–(9). Divergence of the cut-off radial field `= h + O(|a|)`; chord count `3v_D + O(v_D/r)`;
  boundary fraction `w/r = r^{−1/2}`; nonlinear error `u·E[‖g‖a_*²] ≤ C r/√u`; cutoff-gradient error
  `O(1)` per boundary face. With `r = u^{1/3}`, `w = √r`, every error is `O(u^{−1/6})` per site: the
  exponent is the balance `r/√u = r^{−1/2}`. `E H_D = αv_D`, `Cov(H,σ_D) = 2αv_D`, `Var σ_D = 4αv_D`
  up to `O(v_D u^{−1/6})`. Verified.
* (10) and the midpoint. `Var(H − ½Σσ) = Var H − αV + O(Vu^{−1/6})`. Split into the two halves:
  cross-covariance unchanged and `≥ m²u²K_t`; `Var Ỹ_1 + Var Ỹ_2 ≥ 2Cov`; odd step adds
  `(4m+1)u²K_t`. Total `≥ t²u²K_t`. Verified.
* §3 (11), (1). `Var H/V = e − ue'`; integration in `d log u`. Verified.

So the "Wilson dilation identity" is the virial / Schwinger–Dyson identity for an approximate
dilation localised in boxes; the response/variance computation is a Cramér–Rao-type subtraction.
"Wilson-specific" means only that it is done for the actual Wilson law in a tree gauge.

**Errors / gaps.** None in (1)–(4), (9)–(11).

**How weak is it?** Free-field estimate (mine): each mode with `ωt ≲ 1` contributes `≈ 1/(2t²)` to
`u²K_t`, so `t²u²K_t ≈ ½·#{modes with ω ≲ 1/t} ∼ h s³/t³`, against the bound `V u^{−1/6} = t s³ u^{−1/6}`.
The bound exceeds the truth by `t⁴u^{−1/6} ≥ 256 u^{7/6}`. In the same regime the first half of (4)
has true rate `1/u`: my 8⁴ Monte Carlo gives `e(u) − α` = 0.027(2), 0.013(2) for U(1) and
0.129(6), 0.061(3) for SU(2) at `u = 8, 16`. On the one-plaquette toy, `K_t` exceeds the diagonal
variance `Σp_i(a_i−ā)²` by factors from about `10²` (β=2) to `10¹¹` (β=128), and the bound in (2)
exceeds `|X_t'|` by factors between 10 and `10⁶`:
`K_t` is dominated by off-diagonal "squeezing" transitions which do not move `X_t` at all (in a
Gaussian theory `X_t` is `u`-independent while `u²K_t` is a positive constant). The source says as
much ("a large midpoint may be due entirely to transitions between distinct energies").

**Comparison with internal reviews.** `thermal-dynamics-audit.md` §§1–3 check the same steps with
the same verdict and add the exact chord count and the remark that an unrestricted variance
reducer would destroy the midpoint bound. I additionally verified its §5 inequality (A) line by
line (Rényi secant, `χ²` identity `e^{d_t}−1`, clipping, telescoping, `g²/v = 4H tanh(R/4H)`): it is
correct. A toy check with a single period gives `4H tanh(X_b/4H)` between `4·10^{−15}` and `8·10^{−4}` against
`𝒜²` between `10^{−5}` and 6, again showing the looseness. Application (B), the packing implication and the
moving-band argument of `thermal-transport.md` §§2–5 are not examined here.

---

## Answers to the six questions, in brief

1. See ST above. Order `min(1, r²/β²)` is what a free-field computation gives; both directions and
   uniformity hold.
2. See HT above. Coefficient and normalisation are right; non-Gaussian corrections are controlled
   only in mean and only to `β^{−1/4}` per site, which suffices exactly in the stated window; the
   statement concerns `Tr(T/λ_0)^q` and `λ_0` is controlled to that same precision.
3. See WD above. Identity, variance computation and exponent `−7/6` are right.
4. Done: U(1) and SU(2) Monte Carlo in 4D and free-field sums for ST; exact one-plaquette transfer
   matrices for HT and WD; Gaussian determinant, spectrum and pinning checks.
5. HT's bulk constant is Chatterjee's (with Brennecke's evaluation); its thermal term is standard
   lattice perturbation theory; the rigorous rate and periodic-time control appear to be new but
   are a technical refinement. ST's method descends from Gaussian domination; WD is an elementary
   consequence of ST.
6. **Mass gap.** Nothing. All three are weak-coupling, short-distance statements about the lattice
   measure in lattice units. ST controls loops of length up to `β` sites; HT controls the thermal
   trace for time extents below `β^{1/16}` sites and box sides `β^{1/4}`; WD needs sides `≥ 4u^{1/3}`
   and still carries the lattice volume. Under asymptotic freedom every one of these lengths is
   `exp(−cβ)` in physical units, where the theory is free regardless of whether it has a gap.
   A gap would require `log Tr(T/λ_0)^t` to be small at *physical* times; HT's bound there is
   `C s³β^{−3/16}` with `s ∼ L/a(β)`, exponentially large in `β`. A two-level factor with splitting
   tending to zero changes `X` by at most `log 2` and is invisible to all three results. The
   project documents say this themselves.

## Things the project claims that the proofs do not support

I found no claim in the three primary files, the ledger rows ST/HT/WD, or `STATUS.md` line 31 that
goes beyond what is proved. The hedges there ("at vanishing physical duration", "diverges for a
fixed physical box", "the remaining V costs too much", "no uniform thermal rank bound, seed, or
physical gap follows") are accurate. Three points of emphasis rather than error:

* Ledger ST: "sharp" is sharp in order only.
* `STATUS.md` "thermal state counting": the count is of free gluon modes at leading extensive order;
  at fixed box size the Gauss-law projection changes the trace by a large factor (shown above for
  SU(2)). The window is also astronomically weak coupling, which the status line does not convey.
* ST's prior-art paragraph says no statement of (6)–(7) was found "in this limited check"; the
  closest established technique (infrared bounds / Gaussian domination) was not among the sources
  checked.

Ledger caveats I did not resolve: the "further density and conditional Haar assertions" of the strip
audit ((C)–(E)) and the "moving-period argument" remain unreviewed by me as well.

## Scripts run (commands + outputs)

All from `ym/external-review/fable/scripts/M5c/`, system `python3` (NumPy 1.26.4), with
`OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1`. Full outputs are in `scripts/M5c/logs/`.

**1. Project experiment** — `python3 ym/experiments/wilson_strip.py` (from repo root; 1.3 s, 102 MB):

```
partition Z_3=0.001745819693456549; independent enumeration Z_3=0.001745819693456548
  weights=(1.0, 1.0, 1.0): enumeration=0.75091885988054 transfer=0.75091885988054 absdiff=3.331e-16
  weights=(1.0, -0.75, 0.3): enumeration=1.12487347730453 transfer=1.12487347730453 absdiff=6.661e-16
  weights=(1.0, -1.0): enumeration=1.78970745952010 transfer=1.78970745952010 absdiff=1.110e-15
  full-period N=r=2: enumeration=0.41246657175473
  full-period N=r=4: enumeration=1.06109407561013
  reversed g-phase control=2.14919925 (reported 2.14919925)
  omitted angular reset=0.48601212 (reported 0.48601212)
  complex-source ratio=0.9171690687 (reported 0.9171690687)
  imaginary-source ratio=0.9730742953 (reported 0.9730742953)
  trace K_ib^3/(9Z)=0.9213783457 (reported 0.9213783457)
  K_ib Hermitian residual=5.079e-16, min eigenvalue=-8.447e-17
  direct transported sum=2.749166392088155 (reported 2.749166392088245)
  compressed fourth derivative=2.749166392088245 (reported 2.749166392088250)
  reversed transport compressed=1.818710115642815 (reported 1.818710115642815)
```
(excerpt; exit code 0, all assertions pass; log `logs/project_wilson_strip.log`).

**2. `strip_mc.py`** — free-field sums and heat-bath Monte Carlo.

```
python3 strip_mc.py gauss 16 4      # also: gauss 8 2, gauss 16 2, gauss 16 8
  r=  1  G_r=0.501658  G_r/r=0.501658
  r=  4  G_r=1.548204  G_r/r=0.387051
  r=  8  G_r=2.876579  G_r/r=0.359572
  r= 16  G_r=5.250000  G_r/r=0.328125
for b in 1.5 2 4 8 16 32; do python3 strip_mc.py u1 16 4 $b 300 11; done
for b in 4 16;            do python3 strip_mc.py u1 16 2 $b 300 12; done
python3 strip_mc.py u1 8 6 8 200 13
for b in 2 4 8 16 32;     do python3 strip_mc.py su2 16 4 $b 150 21; done
for b in 4 16;            do python3 strip_mc.py su2 16 2 $b 150 22; done
```
Sample (`u1 16 4 16`), columns `r, E‖1−U‖², E‖1−U‖⁴, err, ratio, free-field prediction`:
```
    1   0.031697   2.994362e-03  8.9e-06       0.7666              2.873352e-03
    4   0.096839   2.719298e-02  1.9e-04       0.4351              2.593481e-02
    8   0.176552   8.746316e-02  1.2e-03       0.3499              8.371830e-02
   16   0.309246   2.574467e-01  7.1e-03       0.2574              2.480745e-01
  ratio range over r=1..16: min=0.2574 max=0.7666
```
Sample (`su2 16 4 16`):
```
    1   0.095180   1.501116e-02  4.4e-05       3.8429
    8   0.493253   3.834839e-01  1.3e-03       1.5339
   16   0.834208   1.048550e+00  7.8e-03       1.0486
  ratio range over r=1..16: min=1.0486 max=3.8429
```
Ratio ranges for every run are in the ST table. Note on `logs/strip_mc_batch.log`: its line
`beta*<1-Re tr U_p/d>` is the average over the three `(0,j)` orientations only; on the anisotropic
16×2³ lattice that is 0.271, while the all-orientation average is 0.2502(11) (equipartition). I
added the all-orientation line to the script afterwards and reran the isotropic lattices:
```
python3 strip_mc.py u1 8 8 8 80 31    -> e(u) = E[uS]/V = 1.5266 +- 0.0022  (alpha = 1.5)
python3 strip_mc.py su2 8 8 8 60 32   -> e(u) = 4.6292 +- 0.0056            (alpha = 4.5)
python3 strip_mc.py u1 8 8 16 80 33   -> e(u) = 1.5131 +- 0.0018
python3 strip_mc.py su2 8 8 16 60 34  -> e(u) = 4.5610 +- 0.0028
python3 strip_mc.py u1 16 2 16 300 41 -> all six orientations 0.2502 +- 0.0011
```
(`logs/strip_mc_8x8.log`). Errors are naive 10-bin errors and are probably underestimates.

**3. `ht_gaussian.py A B C`** (78 s) and `ht_gaussian.py D` (12 s; finer grid with
`HT_D_N=1000 HT_D_Q=16,24,32,48`):

```
A. box (3, 4, 5): v=60 e=133 transverse=74 formula count=74 max|diff|=1.60e-14 min eig=0.96775
   box (6, 6, 6): v=216 e=540 transverse=325 formula count=325 max|diff|=3.20e-14 min eig=0.53590
B. box (3, 3, 3): chords=28 |det[U,D]|=1.000000000000 max abs log-det difference over q in (2,3,5), theta in (0,0.7,pi) = 2.84e-13
C. box        q  n_var  k_pinned  logdetH0-logdet(H0)_II  logdet(boundary Gram)  max Var(chord)  M log(2M)  max Var(b)
   (3, 3, 3)  2    108      96        86.462472             77.284177 (sign +1)       2.2475      5.375     2.4446
   (5, 5, 5)  2    600     384       363.673633            309.395877 (sign +1)       7.3307     11.513     4.6242
   (7, 7, 7)  2   1764     864       830.067148            695.324766 (sign +1)      13.9745     18.473     6.7665
D. q=  4  q^3 Phi/(h vol)=0.30218186  ratio to SB=1.377784
   q=  8  q^3 Phi/(h vol)=0.23379452  ratio to SB=1.065975
   q= 16  ratio to SB=1.015057  (ratio-1) q^2=3.8545   [(8/21) pi^2 = 3.7598]   (grid 1000)
   q= 24  ratio to SB=1.006595  (ratio-1) q^2=3.7986
   q= 32  ratio to SB=1.003685  (ratio-1) q^2=3.7730
   finite open boxes: m= 128  ratio to SB  q=4: 1.3734   q=8: 1.0540   q=16: 0.9731
                      m=  32  ratio to SB  q=4: 1.3299   q=8: 0.9296   q=16: 0.6434
```
(excerpts; the `q=48` row at grid 1000 gives 3.70 and is under-resolved near `k=0`). The finite-box
rows show the `O(q/M)` boundary deficit of `Φ` in a box of side `m`.

**4. `oneplaq_transfer.py ht`** (6 s):

```
 group u1
  beta= 1000.0 nmax= 314 log lam0 - A = +0.000401
     q=2: f-qA-Phi=+0.00080 (pred +0.00000) X=0.029877 Phi=0.029879 predX=0.029879
     q=3: f-qA-Phi=+0.00120 (pred +0.00000) X=0.005063 Phi=0.005063 predX=0.005063
 group su2
  beta= 3000.0 nmax= 522 log lam0 - A = +0.000120
     q=2: f-qA-Phi=-0.08853 (pred -0.08877) X=0.000867 Phi=0.089638 predX=0.000867
     q=3: f-qA-Phi=-0.01480 (pred -0.01516) X=0.000026 Phi=0.015190 predX=0.000026
  bracket at beta=100, l=6: (f(2l)-f(l))/l=-31.1746942614 <= log lam0=-31.1746942613 <= f(l)/l=-31.1746942612
```

**5. `oneplaq_transfer.py wd`** (2 s) and `oneplaq_transfer.py ent` (23 s):

```
 u1  beta= 32.0 t=4: X=8.623e-04 X'=+1.490e-07 (fd +1.490e-07) bound=3.094e-04 ok=True | F'=+2.977e-07 boundF=6.187e-04 ok=True | minC=6.936e-06 K=6.936e-06 diagVar=1.670e-12 (3) ok=True | E[uS]=8.0514 (Gaussian dof/2 = 8.0) u^2 t^2 K=1.136e-01
 su2 beta= 32.0 t=4: X=8.391e-07 X'=-3.024e-09 (fd -3.024e-09) bound=1.690e-05 ok=True | F'=-6.048e-09 boundF=3.380e-05 ok=True | minC=2.128e-05 K=2.128e-05 diagVar=6.812e-13 (3) ok=True | E[uS]=24.0458 (Gaussian dof/2 = 24.0) u^2 t^2 K=3.486e-01
 audit-5 (A): u1 b=4 beta=8.0: X_b=8.4602e-04 lhs=8.4602e-04 A^2=6.2292e+00 ok=True
```
All 30 parameter sets satisfy (2) and (3); all 12 satisfy (A).

## Coverage limits

* No formal proof and no interval arithmetic. All numerics are double precision; Monte Carlo errors
  are naive.
* ST: fully checked on paper. Simulations cover tori up to 8⁴ and 16×4³ only, two groups.
* HT: checked on paper at the level of rigour of the write-up; four routine sub-steps accepted (listed).
  No numerical test of (5) itself in 3+1 dimensions is possible at the required `β`; the exact tests
  are on a one-plaquette spatial box, which checks normalisation and the holonomy mechanism, not the
  box-decoupling errors. Constants `C_G`, `β_0` are not effective and I did not try to make them so.
* WD: (1)–(4), (9)–(11) checked on paper; inequalities (2), (3) tested on a toy. §3 "convex
  comparison" and (12) read and plausible, not checked line by line. §4 barrier constants
  (`Ψ`, 0.0215, 0.30/√199) not rechecked. §5 not audited.
* Internal-audit extensions: strip audit (C)–(E), response audit (B) and packing, transport §§2–5:
  not examined.
* `purity-uv-audit.md` §§1–2 (the comparison with the external RG construction, equation (4) there):
  out of scope here and not examined.
* Novelty: no systematic literature search. Brennecke's formula and the Engels–Karsch–Scheideler
  equations were not read directly. The Gaussian-domination attribution is from memory.

# Independent review of 687 · Pressure scatter

**LV2/P2 · 2026-12-12 · GPT-6.3 Astra, high effort.** I reviewed [Pressure.lean](../../formalization/Pressure.lean) and [687](../../research/687-clock-pressure-formal.md) at `c090e66ec117d780fd0a9aafd29c0f31fa5ec7b2` against the [registration](../../predictions/clock-volume-reversal.md) at `dc19b48`. The test was whether the two unit equations alone suffice for the factor four used in [686](../../research/686-clock-volume-reversal.md), and whether the physical substitution preserves the inequality.

**Accept as proved-formal for the pointwise inequality only.** Supporting corollary. The note draws the formal boundary correctly. No correction required. Keep P2 open.

## Replay and independent algebra

I extracted `formalization/` from the reviewed commit into an empty temporary directory. With Lean 4.32.1 (`f054605aea4b840552cca2e725580bffd1e1b704`), both `LEAN_NUM_THREADS=1 lake build Pressure` and `LEAN_NUM_THREADS=1 lake env leanchecker Pressure` exited 0. The target is in Lake's default build and the workflow explicitly runs its checker. I also imported the fresh module. The only reported axioms of `Pressure.scatter` are `propext`, `Classical.choice` and `Quot.sound`. There is no `sorryAx` or assumed physical law.

The printed type quantifies over `R : Type` with `Lean.Grind.CommRing`, `LE`, `LT`, `Std.LawfulOrderLT`, `Std.IsLinearOrder` and `Lean.Grind.OrderedRing`. The only coordinate assumptions are u²+x² = w²+z² = 1. The proof obtains 1−(uw+xz) ≥ 0 and 1+(uw−xz) ≥ 0 by sums of squares. Its multiplication by 4xz transports an **equality**, so no sign assumption slips in. I instantiated the theorem over the rationals at (3/5, ±4/5) and (4/5, 3/5).

As an independent check I verified the following polynomial identity via Lean stdin with just the commutative ring and the two unit equations, using `by grind` without invoking `Pressure.scatter`.

    (u−w)² + (x−z)² − 4xz(x−z)²
      = (1−uw−xz)² + (ux−wz)² + (x−z)⁴.

Over the reals equality requires identical vectors. For positive unequal u,x with w=x and z=u, the squared chord divided by xz(x−z)² is 2/(ux), tending to 4 as u,x approach 1/√2. Thus no larger uniform coefficient works even in the first quadrant. This limit tests the algebra alone. Realizing a limiting ratio on a constrained evolving leaf is a separate question.

## Physical substitution and scope

On one regular compact leaf use [684](../../research/684-clock-volume-work.md)'s positive branch with common V,W,Q for the homogeneous reference. Take v=(√A/N,bs/N)=(u,x), and similarly v_b=(w,z) at s_b=W/V. The lapse law N²=A+b²s² supplies both unit equations. With proper average ⟨·⟩ and fixed positive A,b, the charge is Q=λV[⟨s⟩+(A/b²)⟨1/s⟩]. Convexity of 1/s gives λ≤λ_b. Hence the leaf constant L=λ/b satisfies 0<L=ρx≤ρ_b z. For pressure magnitude P=Lx,

    4(P−Lz)² = 4L²(x−z)² ≤ 4ρρ_b xz(x−z)² ≤ ρρ_b |v−v_b|².

The first inequality uses positivity and the multiplier bound. The second uses the theorem and positive densities. The trial center Lz need not equal P_b. Averaging with dV/V and minimizing over constant centers gives 4 Var(P) ≤ ρ_b ⟨ρ |v−v_b|²⟩. The charge projection ⟨ρ v·v_b⟩=ρ_b then makes the right side 2ρ_b² e, with e=⟨ρ⟩/ρ_b−1. This recovers the dimensionless factor 1/2 without dividing by x−z or e. The projection, variance, regularity, evolution, contraction allowance and short-time saturation in 686 all lie outside the checked theorem.

## Prior art, relevance and judgments

The [684 review](clock-volume-work.md) already derives the real first-quadrant result by half angles. I checked [Barvinsky, Kolganov and Vikman, Eq. 4.17](https://arxiv.org/pdf/2011.06521v1#page=7) for the lapse-weighted charge and [Buchert, Eqs. 12d–g](https://arxiv.org/pdf/gr-qc/0102049v2#page=9) for proper-volume evolution and commutation. Neither supplies this factor-four certificate. Retain the replay alongside 686 because the coefficient controls the covariance estimate. The underlying circle algebra is elementary.

- **Empirical viability remains open against flat ΛCDM.** The bound compares dark material on equal-volume leaves within κ=2. It gives no observed expansion scatter, nonlinear evolution guarantee or distance residual.
- **Predictive superiority is unestablished.** GR with identical constrained matter and data gives the same bound. Constant vacuum pressure has zero variance. No withheld measurement tests either cosmology here.
- **Explanatory superiority is unsupported.** Both descriptions can use the same geometry, minimal ordinary matter and averaging rule. The rolling sector supplies the calibrated lapse law, clock, winding, charge and branch. Giving GR those inputs recovers the estimate, while Λ requires a vacuum density and no rolling mode. The proof selects neither the law nor its scales.

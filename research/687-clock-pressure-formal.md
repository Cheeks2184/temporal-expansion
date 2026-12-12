# 687 · Kernel scope of the pressure scatter inequality

**LV2/P2.** [Registration dc19b48](../predictions/clock-volume-reversal.md). The [Lean source](../formalization/Pressure.lean) covers the pointwise algebra used in [686](686-clock-volume-reversal.md). On any linearly ordered commutative ring with the listed Lean order structure, if u²+x²=w²+z²=1, then

    4xz(x−z)² ≤ (u−w)²+(x−z)².

The proof uses nonnegative squares, polarization and polynomial rearrangement. It has no positivity premise on the coordinates. To apply it on the physical real branch, identify x,z as local and reference sound speeds, multiply by ρρ_b, and use ρx≤ρ_b z. The pressure variance, measure, charge projection, solution regularity and differential estimates remain outside the kernel proof.

From formalization/ run LEAN_NUM_THREADS=1 lake build Pressure and LEAN_NUM_THREADS=1 lake env leanchecker Pressure. The module prints the axiom dependencies of Pressure.scatter. CI builds and checks this target.

**Judgments.** Proved-formal supporting corollary for the pointwise inequality after [independent replay](../reviews/2026-12-12-transfer/clock-pressure-formal.md). This verifies an algebraic step in a material estimate. It does not measure expansion scatter, establish physical viability or show predictive or explanatory superiority. The comparator and prior art are those of 686.

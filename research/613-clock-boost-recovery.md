# 613 · Expansion recovery is robust to the homogeneous speed change

**LV2/P1.** [Registration 8d50a83](../predictions/clock-boost-recovery.md). Use [589](589-clock-local-offset.md) at b=10⁻¹⁰ and d=2×10⁻⁸. Replace the homogeneous normal speed v_i at b by αv_i, 1≤α≤2, retaining its field value. This tests whether the velocity preparation in [605](605-clock-offset-boost.md) by itself spoils homogeneous expansion. For related scalar stability work see [Gorini et al.](https://arxiv.org/abs/astro-ph/0504576). Use conserved ideal radiation and dust with the spectator extension in [580](580-clock-local-basin.md). Recompute H using the new density.

## A uniform barrier

Use C=ρ⋆√r and L=√r/Hᵣ as in 589. Initially 1.19999≤v_i/(√r d b²)≤1.2001 by [601](601-clock-offset-peaks.md) and [604](604-clock-offset-backward.md). At the new speed ρ=V/√(1−α²v_i²) is between .99999ρ⋆ and 1.00001ρ⋆. The momentum P=b³ρ αv_i therefore obeys

    1.196 C d b⁵ ≤ P(b) ≤ 2.404 C d b⁵.

For b≤a≤d bootstrap t≤2d. Positivity of P_a implies t increases, and density conservation bounds ρ from above by its launch value and from below by V>.99999ρ⋆. Thus both radiation-normalized H factors remain between 1 and 1.001. In 589 the lower force estimate now uses V²/(ρρ⋆)≥.99999²/1.00001. The bounds 5.98 C d a⁴≤P_a≤12.02 C d a⁴ still hold. Integrating from b propagates the displayed momentum interval with b replaced by a. The original displaced solution satisfies the same bounds from zero to b. Integrate Y_a≤2.41 L d a³ in two pieces, using continuity of Y at b. The earlier piece only bounds the chosen launch label and does not propose a speed discontinuity in physical evolution.

As in 589, .998(t⁵−d⁵)/5≤2.41 d a⁴/4 implies t<1.33d. At d the log-state radius max(|ln(t/d)|, |ln(P/P_b(d))|/2.5) is below .36 since P_b(d)=C d⁶g(d). Apply 589's inward estimate to reach radius ≤.0072 at 10⁻⁶. For b≤a≤d the two scalar densities are within .00001ρ⋆ of the plateau. From d to 10⁻⁶ the log-state box gives t≤1.44a and P≤exp(.90) C a⁶, keeping the same density allowance. With identical positive spectators the expansion error is below .00002 there. From 10⁻⁶ through today 580 bounds |ln(H/H_b)| by 8.48×10⁻⁷.

**Judgments.** Conditional mathematical draft pending review. The changed homogeneous momentum is an extra boundary choice, with no new force or fitted parameter needed for this bound. A GR scalar with the same potential reproduces the recovery. The result does not transport the random inhomogeneous histories of 610 to today, establish a physical speed distribution, or validate growth, lensing or a likelihood. No predictive or explanatory superiority follows.

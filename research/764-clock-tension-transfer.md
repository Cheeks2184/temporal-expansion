# 764 · Carry the growing perturbation seed through release

**LV2/P1 and LV3/O1.** [Protocol efa258d](../predictions/clock-tension-transfer.md). Compare the [constant-tension phase](761-clock-tension-release.md) followed by the original action with the unmodified [rolling calculation](745-clock-pair-gravity.md). Use its ideal species and compensated reset at 10⁻¹⁰, the same nonzero comoving harmonic, a_m=10⁻⁸ and 0<x_final≤.07 at 10⁻⁶. The reset includes an imposed dark initial condition, without a claim of pure growing behavior. For barotropic conservation see [Ma and Bertschinger](https://arxiv.org/abs/astro-ph/9506072).

## The free barotrope admits a growing velocity mode

Use [743's variables](743-clock-pair-band.md). Before release the free sector has p=−T²/ρ, so c²=dp/dρ=T²/ρ² is also its rest squared speed. Use d_d=I−3v_d, initially zero. Then

    d_d′=−x²(v_d−h),    v_d′=(3c²−q)v_d+c²d_d+M.

The positive term can amplify a free velocity error. Control this particular reset relative to x². First q>1.80 on the earlier interval. Indeed the pair trace divided by T_γ⁴ is at most 2y²(y+1)exp(−y)/π², y=m_e/T_γ, by [749](749-clock-pair-restart.md). Its maximum at 1+√3 is below .38. The photon density alone exceeds .65 T_γ⁴, and pair energy is at least the trace. Their combined trace fraction is thus below .38/(.65+.38). The matter fraction is below .011 by 749, and the free dark density fraction is below 6·10⁻²⁸ by [763](763-clock-tension-background.md) and 745. The total trace fraction is below .40. Also 1−c²≤(a_c/a)⁶≤10⁻³⁶, hence q_d≤10⁻⁶² on this interval.

Apply [750's barriers](750-clock-pair-surface.md) with the free dark component treated as one more barotrope, |d_d|≤5x² and |v_d|≤30x². Its density contribution is included in Σq_i d_i, so |M|≤(10+4)x²/3. The angular hierarchy, h and ordinary variables obey the same bounds since x≤x_m<.00073 (here x_m is the horizon ratio at release). The extra density row obeys the same barrier. At the free velocity barrier the outward derivative divided by x² is at most

    1.20·30 + 5 + 5 = 46 < 48 ≤ 2(q−1)·30.

Consequently |I|≤95x² for the incoming free solution. This uses the growing barrier itself, not decay of arbitrary incident errors.

## Trace matching and propagation

The integral defining the crossing has zero first variation at fixed clock value for a single nonzero harmonic, including its volume and lapse contributions. Its background derivative is positive. Thus no homogeneous time shift enters. In Newtonian coordinates the local event displacement is Hδτ=−w_d on the constant clock leaf. The full stress there agrees by 761. In particular the two density derivatives agree in the background by conservation, so D_d and w_d are continuous also at the reference Newtonian time. Pressure derivatives need not agree. A coordinate pressure perturbation can jump even though the physical trace matches. The homogeneous H and its derivative match, so the continuous potentials, ordinary states and dark variables satisfy both constraints with the same Φ′. There is no delta source or angular restart.

Bound the ordinary difference just before release by [752's comparison](752-clock-vacuum-transfer.md). Both matrices on the ordinary block differ from the dark-free background by at most 50 times their dark fractions, hence from one another by less than 10⁻²⁵. The free extra forcing q_d v_d and the rolling one together cost less than 10⁻⁵¹. Initial x²/q_γ is identical. The same 1000·ln(100) variation estimate gives ordinary difference below 10⁻¹⁸. At release the two dark differences are bounded by 125x_m²<6.67·10⁻⁵ using the rolling barriers of 750.

Form an intermediate rolling solution with those dark changes and 749's compensations relative to the unmodified solution. Its endpoint errors are below 5.27·10⁻⁹ times .0667. The actual switched solution has identical dark data to this intermediate one and remaining launch norm below 2·10⁻¹⁸. The post-release propagator and readings cost at most 2500 together, so all five differences are below 3.52·10⁻¹⁰. No hierarchy truncation enters.

**Judgments.** Conditional proved-math supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-tension-transfer.md). This preserves an internal linear seed test with a specified initial velocity and density. The amplified independent mode, validity before the reset, nonlinear stability and late growth response still require testing. The calibrated ruler comparison and this transfer do not validate a survey likelihood. Identical stress histories in GR tie. ΛCDM needs no release ratio or independent dark mode. No predictive or explanatory superiority follows.

**Arithmetic correction.** The initial draft used 1.25·30+5+5<45, which fails at 47.5. The offline replay caught it. The existing trace estimate gives q>1.80, restoring the strict velocity barrier without changing any endpoint allowance.

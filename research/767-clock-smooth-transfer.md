# 767 · Bound the thermal seed by the integrated charge change

**LV2/P1 and LV3/O1.** [Protocol 3f18c44](../predictions/clock-smooth-transfer.md). Use [766's multiplier law](766-clock-tension-smooth.md) and the fixed comoving band, ideal mixture, compensation and epochs of [764](764-clock-tension-transfer.md). Let the width fraction (λ_c−λ₀)/(Q/W−λ₀) be positive and at most one half. For the fluid perturbation conventions see [Ma and Bertschinger](https://arxiv.org/abs/astro-ph/9506072). The question is whether changing the pressure response during release spoils the late seed.

## A finite integral in place of a slope estimate

Primes now denote ln a derivatives and K_λ denotes a constitutive derivative. Write s=c², d=1−s and L=(ln K)′. Since ρ=K/(b√s) and p=−sρ, conservation gives s′/s=2L+6d and c_a²=p′/ρ′=s(1+2L/(3d)). The winding relation gives d/s=J K_λ/(WK), J=Q−λW. Consequently

    C=3(s−c_a²)=−2sL/d=2(ln J)′≥0,
    ∫ C d ln a ≤ 2 ln 2

up to a_m, since λ decreases and J lies between J_m/2 and J_m. Also d/s=J²b²/(AK²V²)≤(a_c/a)⁶ using **a_c of 763**, hence d≤10⁻³⁶ from the reset onward through release. The energy sandwich of 766 preserves 764's q>1.80 and q_d≤10⁻⁶².

For a nonzero mode the fixed-clock perturbation of K vanishes, so δp_rest=s δρ_rest. With [745's variables](745-clock-pair-gravity.md), v=v_d, conservation gives

    v′=−qv+sI+M,     (I−3v)′=−CI−x²(v−h).

This follows by writing δp/(ρ+p)=sI−3c_a²w_d and differentiating the enthalpy normalization. In particular C=0 gives the constant-tension barotrope and C=12s restores the rolling rows. The constraints propagate by separate conservation.

## Weighted estimate

Take P=I−2v, R=3v−I, so v=P+R and I=3P+2R. Use Y²=|P|²+(2/3)|R|². Then

    R′=CI+x²(v−h),    P′=P+(2−q)v−dI+M−R′.

The C terms contribute C(−3|P|²+4|R|²/3) to (Y²)′/2 because the mixed terms cancel. Thus they cost at most 2C in the growth rate of Y. Since |v|≤√2.5 Y and |I|≤√15 Y, the other homogeneous terms cost at most

    1+.20√2.5+10⁻³⁶√15+√(5/3)√2.5 x² < 1.32.

Bootstrap Y≤500x² together with [750's ordinary barriers](750-clock-pair-surface.md). The extra density term q_d(I−3v) is smaller than 10⁻⁵⁸ x². Hence |M|≤5x² by the energy constraint and the ordinary rows close unchanged, including the infinite angular tail. The external forcing (M+x²h,−x²h) costs at most √70 x². Since (ln x²)′≥1.60 and Y starts at zero, variation of constants gives

    Y/x² ≤ exp(4 ln 2)√70 / .28 < 479.

This closes the bootstrap independently of the width. It controls a prescribed incident state and does not bound the amplification of arbitrary incoming velocities by the same absolute number.

## Late readings

At release, relative to unmodified rolling, both dark changes are below (500√15+30)·.00073²<.00105. The ordinary comparison of 764 still applies. The ordinary matrices differ by less than 10⁻²⁵, the incoming ordinary norm is below 4, and the extra momentum forcing from both dark velocities is below 10⁻⁵¹. The initial ordinary entries coincide. The resulting ordinary difference is below 10⁻¹⁸. The law joins smoothly and has precisely the original coefficients thereafter. Use [749's compensated restart](749-clock-pair-restart.md) scaled by 1.05, followed by the residual ordinary transfer at cost at most 2500 times 2·10⁻¹⁸. All five endpoint errors are below 5.54·10⁻⁹ per unit seed.

**Judgments.** Conditional draft pending review. This passes the internal transfer target for a range of a supplied parameter. A matching GR scalar history with the same seeds gives identical linear behavior. ΛCDM needs no dark preparation. No withheld growth or lensing data enter, and no empirical adequacy, predictive advantage or explanatory saving follows. The interaction scale and actual thermal history remain open.

# Can a dilute clock's pair shift be isolated from its first finite-box density mode?

**LV2/D47.** In [note 374](374-scattering-zero-and-clock-mass.md) a fixed potential at its ground-channel scattering zero gives a nonzero binary coefficient g for a distinguishable excited atom on the same pole-free scattering branch. The [spectral review](../reviews/2026-12-09-transfer/euler-ensemble-and-mass-defect.md) asks whether the excitation carries measurable weight. The test at 95ac10b specifies a finite box and a weak, uniform probe. Compute the infrared dressing and level separation within the zero-temperature, single-phonon approximation for a mobile atom. The bath has the attractive three-body energy density g₃n³/6 used in [note 370](370-dilute-branch-amplification.md). This sign is relevant to the proposed gravitational source. The [mobile-impurity calculation](https://arxiv.org/abs/1503.06979v2) supplies the density vertex and explains why the infinite ideal bath is a singular limit.

### Allowed modes and the first-order state

Use ordinary proper time in a static cubic periodic cell, ℏ=1. Prepare N ground atoms at density n. After a uniform spin flip, the bath density is (N−1)/L³, denoted n_b. Project onto the cold scattering branch, retaining the excited atom's kinetic term with mass m_e=m+Δ and the linear coupling g to bath density. A constant mean-field shift g n_b is shared by the impurity momentum states. At this order it cancels from energy denominators. The quadratic bath frequencies and one-phonon amplitudes for k=2πj/L, j a nonzero integer triple, are

    ε_k=k²/(2m),        ω_k=ε_k √(1−k_J²/k²),        k_J=2√(m|g₃|) n_b,
    |A_k|²=(g² n_b/L³)(ε_k/ω_k)/(ω_k+k²/(2m_e))².

The factor ε_k/ω_k is the squared density matrix element of a Bogoliubov excitation in units of the condensate density. Opposite impurity and bath momenta preserve the zero total momentum of the pulse. Put s=√(1−k_J²/k_min²), k_min=2π/L. Whenever s>0 all retained modes are stable and ω_k≥s ε_k. The probability in the first-order correction to the bare impurity is bounded by

    Σ |A_k|² ≤ [4m² g² n_b L / ((2π)⁴ s (s+m/m_e)²)] Σ_{j≠0}|j|⁻⁴.

The lattice sum converges in three dimensions. Extending this positive majorant beyond the low-energy momentum cutoff bounds the retained modes. It supplies no vertex for possible high-energy or bound-state channels. In the prepared quadratic bath the depleted fraction is also small in this window. For k_J/k_min bounded away from one, the Bogoliubov occupation v_k²=[(1−k_J²/(2k²))/√(1−k_J²/k²)−1]/2 is bounded by a constant times k_J⁴/k⁴. Its sum divided by N is O(k_J⁴L⁴/N). The fraction of a uniform spin flip drawn from noncondensed atoms is therefore small in this model. Microscopic short-range depletion is a separate correction.

### One preparation satisfying the three inequalities

Fix positive reference scales L₀,n₀ and take L=L₀(n/n₀)⁻ᵖ with 1/3<p<1/2, along integer preparations N tending to infinity. Then k_J/k_min tends to zero, n_b L tends to zero, and n_b L² tends to zero. The box grows while its longest wavelength stays shorter than the unstable wavelengths. The summed first-order dressing tends to zero and the first recoil-plus-phonon energy is at least (s+m/m_e)(2π)²/(2mL²). Its ratio to |g|n_b tends to infinity. A pulse lasting much longer than 1/(|g|n_b) can have bandwidth narrower than the leading pair shift and the first sideband. These comparisons use fixed masses and couplings. Taking the infinite-volume limit at fixed density first would admit unstable bath modes.

**Physical scope.** This gives a joint preparation for resolving the linear shift in the projected linear-density-vertex calculation. The prepared scattering-branch energy difference is Δ+g n_b at binary mean-field order. The bound controls one-phonon admixture only. Below-threshold momentum-channel coupling, multibody binding, finite lifetime, microscopic pulse matrix elements, temperature and higher orders must be controlled to establish a line in a real sample. The required interrogation time diverges in the limit. The experiment assumes an external clock and a box, and it measures a linear pair-energy correction where the restricted clock requires a quadratic correction. Einstein gravity given the same material and preparation yields identical comparisons. No observational viability or independently selected clock or vacuum scale follows.

For an observable line the linewidth Γ and pulse duration must admit Γ≪1/t_int≪|g|n_b. In the retained quadratic bath the total depletion at N and N−1 tends to zero, so the overlap of the two preparations also approaches unity at this order. [Independent spectrum and lifetime analysis](../reviews/2026-12-09-transfer/rolling-flux-and-clock-spectrum.md)

# Independent Fourier-weight replay for D42

**Revision and assignment.** Independent CAMB PPF control of the registered Fourier-weight test, 2026-12-08. Workspace base: `eff4d6978b333cb5560832777c540a5dacbf6355`. The question is how much of the centered top-hat variance derivative at z = 0.51 lies above the fixed horizon-crossing momenta from the early-cutoff audit. No growth data or survey statistic enters.

**Decision.** The primary registered metric-entry cutoff, at the tree estimate E₂ = H, leaves **13.8283%** of dσ²_cb/d ln a above k = 0.200225 Mpc⁻¹. It passes the registered “substantial” criterion (>10%) and the coarse/fine share changes by 0.000083 percentage points. The share is definition-sensitive: the alternative E₂ = 18H metric boundary gives 41.748%, while scalar-sound-horizon boundaries at the respective equalities give 0.831% and 2.027%. These are overlap fractions for a PPF control, not fractional errors on the CLASS scalar transfer.

## Prior method, inputs, and calculation

Note 111 already defines the cb-comoving top-hat statistic, and the preceding independent CAMB review already used CAMB 1.6.6, the relative-velocity gauge correction, Simpson integration in ln k, and a five-point ln a derivative. This replay extends that control by splitting the per-k derivative before integration. CAMB's versioned [1.6.6 transfer source](https://github.com/cmbant/CAMB/blob/1.6.6/camb/results.py) specifies q = k in a flat universe and its σ_R radius units; the [1.6.6 parameter source](https://github.com/cmbant/CAMB/blob/1.6.6/camb/model.py) specifies set_matter_power's k input in Mpc⁻¹, not k/h. The tree cutoff is the [Baumann et al. partial-wave criterion](https://arxiv.org/abs/1502.07304) already cited in the early-cutoff review. This is a reproducible project calculation, not a new method.

The control reuses the frozen lapse history and distance-fit inputs from `verify.py`: h = 0.66824149, ω_b = 0.0225531783, ω_c = 0.1174184, y₀ = 0.61795352, A_s = 2.1×10⁻⁹, n_s = 0.965, pivot 0.05 Mpc⁻¹, T_CMB = 2.7255 K, Y_He = 0.245, one 0.06 eV thermal neutrino plus massless neutrinos totaling N_eff = 3.046, and the analytic lapse w(a) supplied to PPF on 8,193 log-spaced scale factors from 10⁻⁹ to 1. CAMB evolves linear transfer functions; accuracy boosts and k/time sampling follow `verify.py`'s coarse/fine settings.

For each redshift, I formed

$$
P_\mathcal{R}(k)\left[k^2\,\delta_{cb,\mathrm{com}}(k,z)\,W(8k/h)\right]^2,
\qquad P_\mathcal{R}=A_s(k/0.05)^{n_s-1},
$$

with W(x) = 3j₁(x)/x and δ_cb,com = δ_nonu + 3H(ω_b/(ω_b+ω_c))(v_b−v_c)/[(1+z)c_light k]. CAMB's transfer arrays require restoring their k² factor. I took the five-point centered derivative of this per-k variance integrand in ln a, integrated the total and each side of the threshold with Simpson's rule in ln k, and linearly interpolated the split value at the cutoff in ln k. The split fractions are also the derivative fractions for σ, since dσ/d ln a = (dσ²/d ln a)/(2σ) and the factor 1/(2σ) is common to all k at the target epoch.

The equality momenta were independently solved from E₂⁴ = 30πF c_s⁵/(1−c_s²), E₂/H = 1 or 18, using the early-cutoff scalar branch and CAMB's background H(a). At each equality, metric entry is k = aH/c_light and scalar sound entry is k = aH/(c_s c_light), with c_s → 1/√5. The roots agree with the cutoff calculation recorded in [early-cutoff.md](early-cutoff.md).

## Results

`k` is physical Mpc⁻¹ in CAMB's transfer grid. Convert to h Mpc⁻¹ by dividing by h = 0.66824149. “Above” means k greater than the fixed threshold, i.e. modes that entered earlier under that definition. Contributions are dσ²/d ln a (dimensionless); fractions use the full fine total 0.555729404.

| Boundary | a at equality | k (Mpc⁻¹) | k (h Mpc⁻¹) | Fine contribution below | Fine contribution above | Fine share above | Nominal share above |
|---|---:|---:|---:|---:|---:|---:|---:|
| Metric entry at E₂ = H | 1.0971581×10⁻⁵ | 0.20022510 | 0.29962986 | 0.478881224 | 0.076848143 | 13.82834% | 13.82842% |
| Metric entry at E₂ = 18H | 1.7141417×10⁻⁵ | 0.12942621 | 0.19368180 | 0.323724566 | 0.232005326 | 41.74789% | 41.74848% |
| Scalar sound entry at E₂ = H | 1.0971581×10⁻⁵ | 0.44771694 | 0.66999273 | 0.551113210 | 0.004616151 | 0.83065% | 0.83054% |
| Scalar sound entry at E₂ = 18H | 1.7141417×10⁻⁵ | 0.28940581 | 0.43308567 | 0.544465687 | 0.011263701 | 2.02683% | 2.02681% |

The fine run used 1,149 k samples (requested kmax = 12h Mpc⁻¹ = 8.0189 Mpc⁻¹; tabulated qmax = 8.11179 Mpc⁻¹; 80 points per log interval, AccuracyBoost 1.5, step 0.0025). The nominal control used 564 samples (requested kmax = 7h Mpc⁻¹ = 4.6777 Mpc⁻¹; tabulated qmax = 4.78198 Mpc⁻¹; 42 points per log interval, AccuracyBoost 1.0, step 0.005). Both used lAccuracyBoost = 1.2 and accurate massive-neutrino transfers. Split-side sums close to the total within 8.8×10⁻⁷ relative. Each above-share change is below 0.0006 percentage points.

The physical-unit check is material. At E₂ = H, 0.200225 Mpc⁻¹ is 0.299630 h Mpc⁻¹. Treating the physical number 0.200225 as if it were already h Mpc⁻¹ moves the physical threshold to 0.133799 Mpc⁻¹ and changes the above-share from 13.828% to 39.421% (+25.592 percentage points).

## Relevance, prior-art check, and limits

**Classification and relevance.** Computed, conditional; independent validation applies to the Fourier weighting only. Supporting relevance to D42, corollary novelty. Under the registered metric-entry E₂ = H boundary the weighting is substantial by its preregistered criterion. Changing to scalar sound-horizon entry changes that classification for this statistic. No result here establishes that early scalar uncertainty produces a transfer error, bounds matching data, or changes the D42 growth prediction.

The prior-method check found this top-hat derivative and independent PPF control already recorded in note 111 and `primordial-growth.md`; the official versioned CAMB documentation identifies the transfer and radius conventions. I found no new method claim to promote. The PPF pressure closure differs from the specified lapse-scalar stress evolution, so these shares only check the spectator-matter Fourier weighting. A scalar completion or finite-epoch matching model is still needed to translate overlap into a theoretical error budget. The tabulated boundaries are definitions at fixed background epochs; moving the cutoff between metric entry, the 18H margin, and scalar sound entry has the large differences shown above.

## Reproduction fingerprint

- Existing independent control `/tmp/d42-camb-review/verify.py`, SHA-256 `f2f07d9a0d7ede784797d403b480c977f0c274c69565daf8767b16cf88d833b9`.
- CAMB Python 1.6.6 compiled library `camblib.so`, SHA-256 `0c7b19dbc68eb58d6e0d9e96a58f33599b2ec35a53a08ea29fa60973ccfc40f0`.
- Fine replay `/tmp/d42-camb-review/weight_replay.py`, SHA-256 `fa5b579b58213bbbdbcfa4f729e8de07df4526b202561fd7a7285af164db89e8`.
- Nominal replay `/tmp/d42-camb-review/weight_replay_nominal.py`, SHA-256 `d6bdf57432c43eae95f00332ae0c819b35797b3d4faf7d847c00e928e254d578`.
- Physical-versus-h/Mpc unit check `/tmp/d42-camb-review/weight_replay_units.py`, SHA-256 `a16310250c30e257d28ebe0b477618673a16425632d0f18c94a694e2c898b8fb`.
- Actual checks: `/tmp/d42-camb-review/bin/python /tmp/d42-camb-review/weight_replay.py` — PASS; `/tmp/d42-camb-review/bin/python /tmp/d42-camb-review/weight_replay_nominal.py` — PASS; `/tmp/d42-camb-review/bin/python /tmp/d42-camb-review/weight_replay_units.py` — PASS; all from the repository worktree at the stated base revision, with scratch outputs under `/tmp`.

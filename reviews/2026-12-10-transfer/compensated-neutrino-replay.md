# Independent discrete-ordinates replay of note 411

**Review of revision `b9418f1f9a84edeea0b245d98352edc6a4625e29`.** The ledger row whose classification this pass can sharpen is [claims.md, LV2/P1 finite abundance and free-streaming compensation](../../ledgers/claims.md#L389). A genuinely independent collisionless transfer that puts the registered 257-sample Weyl maxima above or below 0.002 would decide whether the perfect-radiation approximation passes for each launch and output. I find the four maxima and the two column decisions in [note 411](../../research/411-compensated-neutrino-transfer.md) are reproduced.

## Independent method

I used discrete angular ordinates rather than the checked-in truncated multipole hierarchy. In the Ma–Bertschinger convention the massless brightness satisfies

    ∂τ F(k,μ) + ikμ F = 4(Φ̇ − ikμΨ),
    Fℓ = i^ℓ (1/2) ∫₋₁¹ Pℓ(μ) F(k,μ) dμ.

For each of 16, 32 and 64 Gauss–Legendre nodes μᵢ, I integrated the direction-by-direction streaming equation directly. For the ordinary-radiation and metric variables divided by α₀, α₀=3Rx=3×10⁻⁸a¹⁰, it is

    F̂ᵢ,N = −(10+iKμᵢ)F̂ᵢ + 4(Φ_N/α₀ − iKμᵢ Ψ/α₀).

The quadrature projections supply F₀, F₁, F₂ and F₃; I set σ=F₂/2 and vν=3F₁/(4K). There is no high-ℓ closure or reflected boundary moment. I coupled these ordinates to the exact dark conservation equations, a perfect-photon fluid, the momentum Einstein equation, and the slip constraint Φ−Ψ=6fσ/Kᵣ² with f=0.4. I integrated the perfect-radiation reference separately from note 409’s exact four-variable (v,y,Φ/α₀,Φ_N/α₀) system on the same background. Both routes use independent classical RK4 code and 257 equal-ln-a samples.

The initial data were the registered common radiation fractional density and velocity, with

    d=y−4v,   δ̂r=−(α/α₀)d/[3(1−β)],   v̂r=−(α/α₀)v/[4(1−β)],

and zero brightness multipoles ℓ≥2. I also ran the angular equations in unscaled ordinary-radiation and metric variables, then divided readouts by α₀. This independently checks the a¹⁰ normalization. The Hamiltonian constraint was used only as an independent reconstruction:

    Φ̂H = −3[(1−β)(δ̂r+4v̂r)+(α/α₀)(d/3+v)]/(2K²).

The angular streaming equation, massless hierarchy normalization and shear relation match Ma and Bertschinger’s primary derivation, Eqs. (23d), (47), (48) and (50). Their discussion also explains why a naive high-ℓ zero boundary can reflect errors into low moments; the present angle-space solve avoids that truncation choice. The prior-art neutrino-velocity isocurvature mode of Bucher, Moodley and Turok already shows that vanishing total momentum need not fix the photon/neutrino dipoles. Note 411’s contribution is a different finite-slice preparation and its quantitative comparison with the registered rolling-mode budget. [Ma & Bertschinger, arXiv v1](https://arxiv.org/pdf/astro-ph/9506072v1) · [Bucher, Moodley & Turok, arXiv v2](https://arxiv.org/pdf/astro-ph/9904231v2)

## Results

All differences below are hierarchy minus perfect radiation, in units of α₀, on the 257 registered samples. The decision rule is an absolute 0.002 limit for each output.

| Launch (v,y) | max abs(ΔW)/α₀ | max abs(ΔW_N)/α₀ | Signed final (ΔW, ΔW_N)/α₀ | Decision |
|---|---:|---:|---:|---|
| (1,0) | 0.00222152430523 | 0.0799999658203 | (−6.46274857×10⁻⁶, −4.32822716×10⁻⁵) | Reject for both outputs |
| (0,1) | 0.000051483545535 | 0.00077490724911 | (−1.28573629×10⁻⁶, −8.73582678×10⁻⁶) | Pass both sampled budgets |

For (1,0), the potential maximum is at a=0.269690199439, before radiation-only horizon entry at a=0.5; the rate violation is already 0.0799999658203 at launch. For (0,1), the potential maximum is at a=0.294099247913. The near-zero final differences in the first column do not remove its transient failure.

## Convergence and constraints

| Check | (1,0), max abs(ΔW), max abs(ΔW_N) | (0,1), max abs(ΔW), max abs(ΔW_N) |
|---|---:|---:|
| Ordinates 16→32 | 8.826×10⁻¹⁶, 3.567×10⁻¹⁵ | 2.330×10⁻¹⁶, 9.381×10⁻¹⁶ |
| Ordinates 32→64 | 1.195×10⁻¹⁵, 4.968×10⁻¹⁵ | 3.073×10⁻¹⁶, 1.237×10⁻¹⁵ |
| Time steps 2048→4096 | 1.018×10⁻¹², 5.363×10⁻¹² | 5.456×10⁻¹⁴, 8.653×10⁻¹⁴ |
| Time steps 4096→8192 | 6.338×10⁻¹⁴, 3.331×10⁻¹³ | 3.410×10⁻¹⁵, 5.412×10⁻¹⁵ |
| Raw variables vs α₀-normalized, 32 ordinates/4096 steps | 6.797×10⁻¹⁴, 3.566×10⁻¹³ | 7.869×10⁻¹⁶, 2.235×10⁻¹⁴ |

At 64 ordinates and 4096 time steps, max |Φ−Φ_H|/α₀ is 4.169×10⁻¹³ for (1,0) and 1.834×10⁻¹⁴ for (0,1). On the launch slice the normalized density and momentum constraints cancel to numerical zero; the independently reconstructed Φ_H is −1.332×10⁻¹⁵ and 0, respectively. The direct initial Weyl rates are 0.0799999658203 and −4.04×10⁻¹⁶, matching f(α/α₀)v/5. These controls confirm both launches and the a¹⁰ rescaling.

## Replay and disposition

The successful command was `python3 /tmp/independent_neutrino_ordinates.py`, working directory `/home/joshua/.t3/worktrees/temporal-expansion/t3-caa9e3fd-915f67f8e8dc2306`. It uses Python 3 standard-library math only, RK4, Gauss–Legendre node generation, and serial runs; no numerical-library threads or project files were changed. The command is replayable from the equations and quadrature description above. The shell had no `python` alias and system Python lacked SciPy, so I used the standard library rather than installing or changing dependencies.

**Judgment:** accept the sampled numerical result as **computed, conditional, supporting, corollary**. It independently confirms that the perfect-radiation approximation misses both outputs for the velocity column and meets both registered sampled limits for the density column. The transfer remains a constraint-compatible synthetic finite-start example, not a selected primordial distribution or an observational prediction. It has no baryons, photon collisions, realistic thermal evolution, physical launch prior or likelihood; maxima are over the fixed samples and do not provide a continuous-time or wavenumber-uniform bound. Empirical viability and predictive superiority remain open. GR with identical matter, couplings, background and initial data gives the same transfer, so explanatory superiority is unsupported.

Resource check: the enclosing `/sys/fs/cgroup/user.slice/user-1000.slice/user@1000.service/app.slice/app-t3code.slice` reported `pids.events=max 30487153`, `pids.current=328`, `pids.max=2769` at start and `max 30487153`, `pids.current=319`, `pids.max=2769` at finish; no new denial was observed. The reviewed inputs were read and replayed from `b9418f1f9a84edeea0b245d98352edc6a4625e29`. The shared checkout advanced to `6ef4f46515d80978e017d2cf302bfe926ed608bb` during the work; the intervening changes are limited to the manuscript and a prediction registration, not the note or numerical source reviewed here. The pre-existing deletion of `reviews/2026-12-08-primary-fit/explanation.md` and untracked `experiments/kids_tomography.py` were untouched.

The [original independent solver](neutrino_ordinates_replay.py) is archived alongside this report. From the repository root run `python3 reviews/2026-12-10-transfer/neutrino_ordinates_replay.py` to reproduce the angular, step-size, constraint and normalization comparisons.

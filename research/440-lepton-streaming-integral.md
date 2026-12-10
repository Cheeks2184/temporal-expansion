# 440. A characteristic integral for the short-wave massive-neutrino density

**LV2/P1.** [Note 435](435-lepton-event-transfer.md) found a large dependence on momentum resolution at k=0.02/Mpc and a separate long-wave launch sensitivity. [Note 438](438-lepton-compensated-launch.md) reduced the latter with an explicit physical compensation. Return to the former at the original uncompensated launch. Compare the hierarchy at two fitted cosmologies with a solution of the angle-dependent collisionless equation using the metric history of each run. This can distinguish an error in following the massive particles on the supplied metric from a change in the metric and the photon clock. The [registration at 04f22fd](../predictions/lepton-streaming-integral.md) fixes all numerical choices and the decision before the integrals are evaluated. [Ma and Bertschinger](https://arxiv.org/abs/astro-ph/9506072v1) · [CLASS non-cold relics](https://arxiv.org/abs/1104.2935v3)

## Propagation on a given metric

Use synchronous CDM-comoving coordinates with conformal time τ in Mpc and comoving wavenumber k in inverse Mpc. In the scalar synchronous metric write the Fourier spatial perturbation as k̂ᵢk̂ⱼh+(k̂ᵢk̂ⱼ−δᵢⱼ/3)6η. Let e=√(q²+a²m²/Tν₀²), q the dimensionless comoving momentum, v=q/e, u the cosine of the angle to the wavevector, and L=d ln f₀/d ln q. For the summed uncharged thermal pair f₀=2f with f=(1+exp q)⁻¹, L=−q(1−f). The linear equation for fractional occupation Ψ on that metric is

    Ψ′+iku v Ψ = L[(h′+6η′)u²/2−η′].

Between source τ and event τe define x(q,τ)=k∫τ^τe v(q,t)dt. Integrating along the particle trajectories and taking the angular average uses ⟨exp(−ixu)⟩=j₀(x) and ⟨u²exp(−ixu)⟩=[j₀(x)−2j₂(x)]/3. The initial spectral monopole per unit variation of ξ² is ψi=(1−f)(1/2−f−tq), with continuum t=15/(14π²). Thus the event monopole is

    Ψ₀ = ψi j₀(xi) + L ∫ [h′j₀(x)/6 − (h′+6η′)j₂(x)/3]dτ.

The two terms are the freely transported distribution and the gravitational response. Normalize the q²e f₀ energy moment by its background integral. The independent event reading adds the photon-clock contribution −3(1+wν)δγ/4, with wν the background pressure-to-density ratio calculated from the same positive weights. In the massless free limit the phase is common to all q and the exactly matched energy moment vanishes. In the zero-wavenumber limit the j₂ source vanishes and the metric term gives LΔh/6, with the standard synchronous continuity sign. Use both δγ and the massive density from the same synchronous coordinates. The temperature and photon-tagged quantity share the assumptions of note 435.

## Registered results

Each entry below is the hierarchy density minus the independently integrated density on its own metric at the indicated photon event. Values are dimensionless per unit spectral amplitude.

| Fit | Momentum bins | Angular cutoff | a=0.001 | a=0.01 | a=0.1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| κ=2 | 24 | 24 | -2.2824e-08 | +0.00010809 | -0.0011214 |
| κ=2 | 40 | 24 | +2.0069e-09 | -6.1568e-06 | +0.0015488 |
| κ=2 | 80 | 24 | +3.0313e-09 | +2.621e-07 | +4.216e-05 |
| κ=2 | 80 | 48 | +3.0305e-09 | +3.2966e-07 | -5.9387e-07 |
| ΛCDM | 24 | 24 | -2.4594e-08 | +0.00010735 | -0.0010926 |
| ΛCDM | 40 | 24 | +3.6612e-09 | -6.0983e-06 | +0.0016156 |
| ΛCDM | 80 | 24 | +5.6437e-10 | +2.777e-07 | +5.3763e-05 |
| ΛCDM | 80 | 48 | +1.1879e-09 | +2.468e-07 | -4.973e-07 |

On the finest hierarchy the separated terms are as follows. The first three columns after the event sum to the independent reading.

| Fit | a | Freely streamed density | Metric response | Photon-clock adjustment | Hierarchy density |
| --- | ---: | ---: | ---: | ---: | ---: |
| κ=2 | 0.001 | -0.0002648514 | +2.29857e-06 | -1.644079e-06 | -0.0002641939 |
| κ=2 | 0.01 | -0.002511959 | +3.37742e-07 | -6.855171e-07 | -0.002511977 |
| κ=2 | 0.1 | +4.975809e-10 | -1.60133e-05 | +8.558993e-08 | -1.652107e-05 |
| ΛCDM | 0.001 | -0.0002653276 | +2.299152e-06 | -1.644431e-06 | -0.0002646717 |
| ΛCDM | 0.01 | -0.002478077 | +3.25816e-07 | -6.948951e-07 | -0.002478199 |
| ΛCDM | 0.1 | +5.002944e-10 | -1.605381e-05 | +8.589206e-08 | -1.646472e-05 |

| Fit | Finest hierarchy vs conditional integral | 24→48 angular cutoff at 80 bins | 40→80 bins at cutoff 24 | Joint 2% decision |
| --- | ---: | ---: | ---: | --- |
| κ=2 | 0.0236% | 1.7145% | 60.0043% | Fail |
| ΛCDM | 0.0201% | 2.2023% | 63.0462% | Fail |

Both full tests fail. Refining the continuum momentum and time quadrature changes its event density by at most 2.07×10⁻⁷ of that history's largest fine magnitude. The fine launch starts at a=5.24×10⁻⁶ (rolling) or 5.23×10⁻⁶ (vacuum) and the exact initial metric row is included. The maximum offset of the discrete temperature projection from its analytic value is 3.12×10⁻⁹. At a=0.1 the fine freely streamed term is about 5×10⁻¹⁰. The driven term sets the sign of the conditional continuum reading. In contrast, at 40 bins and angular cutoff 24 the evolved hierarchy gives a large *positive* late reading at both fits. Changing to 80 bins at the same cutoff changes the continuum reading on the supplied histories by less than 6.3×10⁻⁷ at the late event. This is much smaller than the corresponding change in the hierarchy density. Thus most of that change arises in the kinetic integration on a given history. The comparison does not separate angular closure and momentum quadrature errors beyond the registered one-at-a-time tests.

The percentages in the decision table use the maximum of the three absolute finest hierarchy densities, reached at a=0.01. At a=0.1 the hierarchy–integral discrepancy is about 3.7% (rolling) or 3.1% (vacuum) of the corresponding much smaller conditional reading. The tested integral relies on metric and photon histories interpolated from CLASS. Refining the integration nodes for that fixed interpolant tests neither the continuum Einstein solution nor the time sampling of the source history itself. No observed lepton fluctuation or shear enters.

**Reproducibility.** Apply the [diagnostic output patch](../experiments/class-v3.3.4-lepton-stream-output.patch) to the v3.3.4 source with the lapse and spectral patches of [note 435](435-lepton-event-transfer.md) in that order. This diagnostic uses the original uncompensated spectral launch and prints synchronous metric sources and the exact initial event. The patch SHA-256 is 4500cca7c1620534b63e076a045cea05b5c28bc98c7c363e467ed2016ce2b89f. The local executable SHA-256 is b3ff1d8e82af9082b20f2b6ac646bf100b5dee6eb63b948948f14a5bcb919dd2. Build with make -j1 class. Run the [NumPy/SciPy driver](../experiments/lepton_streaming_integral.py) with `python -m experiments.lepton_streaming_integral CLASS_BINARY` and one numerical thread. The code prints the failed scientific screen after evaluating both cosmologies.

**Judgments.** This provides a conditional kinetic benchmark at one wavelength and three events. The original short-wave resolution claim remains open. The two backgrounds both fail the frozen refinement requirement, so this is a solver diagnosis and supplies no comparative observational advantage. Equal-input GR has the same kinetic equation, geometry, phase-space state, ordinary species and matching data. No explanatory input has been eliminated. Computed, conditional, supporting, corollary. Independent scientific review pending. A subsequent test should feed the continuum density, momentum and shear integrals back into the Einstein equations or evaluate an independently resolved metric. The finite-launch physical covariance must still be specified.

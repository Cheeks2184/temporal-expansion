# Independent numerical replay: lensed-candle geometry

**Scope and revision.** Read-only replay of the frozen geometry at repository revision `ad12735873ba72870da898b06c13cf1917481a7c`. Used the registered redshifts `z_d=0.348`, `z_s=1.7834` and the `refined` endpoint vectors in `data/induced-primary-fits.json`, as specified by note 166. No event fluxes, residuals, delay measurements/products, likelihoods or model posteriors were read or evaluated.

**Independent method.** Integrated the flat-FLRW comoving distance in scale factor with composite Simpson quadrature:

\[
r(z)=\int_{1/(1+z)}^1 \frac{c\,da}{a^2 H(1/a-1)}.
\]

Used the archived dust-limit massive-neutrino density and radiation convention from note 166, with `y0=1` for vacuum and the archived `y0` for the restricted endpoint. Evaluated

\[
X=\frac{r_d}{(1+z_s)(r_s-r_d)}.
\]

This scale-factor Simpson calculation is independent of the project's composite-midpoint implementation.

**Results.** Values below use 8192 Simpson panels; distances are in Mpc and `X` is dimensionless.

| Endpoint | `r_d` | `r_s` | `r_s-r_d` | `X` |
| --- | ---: | ---: | ---: | ---: |
| Vacuum | 1401.41700825618 | 4960.99279657423 | 3559.57578831805 | 0.141446927109991 |
| Restricted κ=2 | 1405.68481447484 | 4957.70291688986 | 3552.01810241501 | 0.142179558025070 |

The signed contrast is

\[
\ln(X_{\kappa=2}/X_{\Lambda})=+0.00516617863938981,
\qquad X_{\kappa=2}/X_{\Lambda}=1.00517954635.
\]

Thus the restricted endpoint predicts the larger `X`, by about 0.518%. Simpson refinement changed the log contrast by `+7.73e-15` from 2048 to 4096 panels and `−1.37e-14` from 4096 to 8192 panels.

**Gaussian precision requirement.** With a fixed prediction contrast `δ=0.00516617863938981` and one Gaussian measurement of `ln X` with known standard error `σ`, the fixed-endpoint expected separation is `Δχ²=(δ/σ)²`. Requiring `Δχ²=6` gives

\[
\sigma_{\ln X,\max}=|\delta|/\sqrt{6}=0.00210908359776.
\]

If the only uncertainty is the standardized candle's absolute magnitude, `ln X` changes by `−(ln 10/5) δM`; the corresponding maximum magnitude uncertainty is `σ_M=(5/ln 10)σ_{ln X}=0.00457981684 mag` (about 4.58 millimagnitudes). These are ideal fixed-point requirements and omit all other sources of uncertainty.

An unconstrained additive zero-point offset in `ln X` absorbs the fixed contrast exactly, so the profiled fixed-point separation is `Δχ²=0` regardless of the nominal measurement precision. The calculation therefore establishes geometric contrast and an ideal calibration requirement only; it does not establish empirical preference.

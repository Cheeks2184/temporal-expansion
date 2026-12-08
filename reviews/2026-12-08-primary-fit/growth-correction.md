# D40 independent review of the halo concentration correction

Examined `d3ef2e8d75d91c33c8d3222bd4750a1e4da088e7` with GPT-6.2 Sol at high effort, alongside CLASS v3.3.4 and CAMB 1.6.6. **The stock CLASS implementation of HMcode 2016 reverses the direction of the Dolag concentration correction for the fitted lapse point.** At fixed present matter fraction, its CPL tangent gives a concentration multiplier of 0.90121. Evaluating the same growth-index prescription on the lapse history gives 1.02896. Solving the smooth-dark-energy growth equation on that history gives 1.01804 relative to the corresponding exact vacuum solution. This is a transfer check for the nonlinear contribution to primary CMB lensing. The numbers measure a halo-profile factor. The change in a lensed spectrum or in joint χ² requires a separate calculation. [Lapse point and linear transfer](../../research/111-primordial-growth.md) · [Registered likelihood comparison](../../predictions/primary-planck.md)

## Source and convention

Mead et al. (2016), equation (13), multiply the Bullock mass–concentration relation by the same-density dark-energy to vacuum ratio of linear growing modes raised to 1.5. Normalize each mode to unity today, so $D(1)=1$. The original Dolag et al. comparison used the asymptotic ratio of $D(a)/a$. At a common redshift the factors of $a$ cancel. Both CLASS and CAMB use $z_\infty=10$ by default and apply the multiplier at halo observation redshifts $z<10$. The exponent is an empirical improvement on the original first-power prescription. Mead et al. tested the nonlinear power response against gravity-only simulations with $w_0=-1$ and $w_a=-1,-0.5,0,0.5,0.7$. That calibration covers their simulated CPL histories and matter assumptions. It supplies no accuracy bound for the logistic history or its finite-sound-speed scalar. [Dolag et al. 2004](https://doi.org/10.1051/0004-6361:20031757) · [Mead et al. 2016, equation (13) and §3.1](https://arxiv.org/abs/1602.02154)

- **CLASS 3.3.4.** `hmcode_dark_energy_correction` obtains $w_0=w(1)$ and $w_a=-dw/da\vert_1$ from the actual background. It passes those two numbers to `hmcode_growint`, which assumes $X_{\rm CPL}(a)=a^{-3(1+w_0+w_a)}\exp[-3w_a(1-a)]$. It computes $D_\gamma(a)=\exp[-\int_a^1 \Omega_m(x)^\gamma\,d\ln x]$ with $\gamma=0.55+c(1+w_0)$, where $c=0.05$ for $w_0>-1$ and $c=0.02$ for $w_0<-1$. The CLASS version enum `hmcode_version_2015` also handles input `2016` and uses the 1.5 exponent. The code's growth-index formula evaluates $w$ today. Linder's calibration evaluates it at $z=1$. [CLASS concentration correction](https://github.com/lesgourg/class_public/blob/v3.3.4/external/HMcode/hmcode.c#L1024-L1097) · [CLASS growth-index implementation](https://github.com/lesgourg/class_public/blob/v3.3.4/external/HMcode/hmcode.c#L1387-L1491) · [Linder 2005, equations (16)–(18)](https://arxiv.org/abs/astro-ph/0507263)
- **CAMB 1.6.6.** `assign_HM_cosmology` obtains only the two `Effective_w_wa` parameters. The default equation-of-state table stores $w(1)$ and the negative estimated endpoint slope as these two parameters, leaving the nonlinear module to evaluate the CPL history. In `conc_bull` the dark-energy numerator is the smooth-component growing mode computed by `fill_growtab` from that history. The reference is a growth-index calculation for flat vacuum at the same $\Omega_{m,0}$. An installed CAMB 1.6.6 probe of logarithmically spaced tabulations on $[10^{-9},1]$ gives estimated $w_a=-2.67459,-4.14171,-4.23638$ with 129, 1025 and 8193 nodes, respectively. These approach the analytic tangent $-4.24957$ while retaining its wrong extrapolation. The dense-table effective parameters give a smooth-component correction near 0.89016. [CAMB dark-energy table and effective parameters](https://github.com/cmbant/CAMB/blob/1.6.6/fortran/DarkEnergyInterface.f90#L154-L215) · [CAMB concentration prescription](https://github.com/cmbant/CAMB/blob/1.6.6/fortran/halofit.f90#L1303-L1366) · [CAMB growth solve](https://github.com/cmbant/CAMB/blob/1.6.6/fortran/halofit.f90#L3080-L3149)
- **Formation redshift is a second use of growth.** In CLASS the normalized smooth-component growth table used in the formation-redshift equation is built from `pba->w0_fld` and `pba->wa_fld`. The logistic branch uses separate parameters and leaves those at their CPL defaults. Correcting only `hmcode_growint` leaves this formation-redshift history approximately vacuum-like. CAMB uses the tangent-based ODE table for formation redshifts as well. The newer CLASS HMcode variants also consume the shared growth table. [CLASS use of the growth table](https://github.com/lesgourg/class_public/blob/v3.3.4/external/HMcode/hmcode.c#L258-L290) · [CLASS formation-redshift calculation](https://github.com/lesgourg/class_public/blob/v3.3.4/external/HMcode/hmcode.c#L583-L635) · [CLASS growth-table parameters](https://github.com/lesgourg/class_public/blob/v3.3.4/external/HMcode/hmcode.c#L2346-L2374) · [CAMB formation-redshift calculation](https://github.com/cmbant/CAMB/blob/1.6.6/fortran/halofit.f90#L1495-L1536)

## Fixed-point discrimination

Take $a=(1+z)^{-1}$, $y_0=0.61795352$, $\kappa=6$ and $\Omega_{m,0}=0.31489759116088983$ from the native-distance fit. Hold this present matter fraction fixed in all rows. Conservation gives $X_{\rm lapse}(a)=\rho_{\rm de}(a)/\rho_{\rm de,0}=[y_0+(1-y_0)a^{3\kappa}]^{-1/\kappa}$ from $w_{\rm lapse}=-y_0/[y_0+(1-y_0)a^{3\kappa}]$. The matched derivative gives $w_a=-3\kappa y_0(1-y_0)=-4.24956541$. At $z=0.51$ the exact and tangent density ratios are 1.0834624 and 0.6214657. At $z=1$ they are 1.0835290 and 0.1886369. At $z=10$ they are 1.0835294 and $8.9235\times10^{-8}$. The lapse tends to vacuum pressure with finite early density. The tangent tends to phantom $w=-4.86752$ with vanishing early density.

For an independently computable baseline, use flat matter plus smooth dark energy and discard radiation in the growth equations, as in the concentration prescription. Write $E^2=H^2/H_0^2=\Omega_{m,0}a^{-3}+(1-\Omega_{m,0})X$ and $\Omega_m(a)=\Omega_{m,0}a^{-3}/E^2$. Conserved subhorizon pressureless matter gives

$$
 D''+(2+H'/H)D'-\tfrac32 \Omega_m(a)D=0,\qquad
 H'/H=-\tfrac32[1+w(a)(1-\Omega_m(a))],
$$

where the prime here denotes $d/d\ln a$. Impose the growing mode $D'\simeq D\simeq a$ at $a=10^{-4}$ before dividing by $D(1)$. This ODE assumes a smooth scalar and treats the present massive-neutrino density as part of the pressureless component. It checks the halo prescription's idealized growth function. Scale-dependent growth remains an output of the Boltzmann hierarchy. The scalar sound speed squared at the fitted point rises from 0.124 today to 0.200 in the past, giving a subhorizon regime where the smooth approximation is motivated. [Lapse stress and propagation speed](../../research/108-mixed-modes.md)

| History in the numerator | CLASS-style index / vacuum index | Linder $w(z=1)$ index / vacuum index | ODE / vacuum index | ODE / vacuum ODE |
| --- | ---: | ---: | ---: | ---: |
| Flat vacuum or CPL $(-1,0)$ | 1.000000 | 1.000000 | 0.999861 | 1.000000 |
| Exact lapse | 1.028963 | 1.017802 | 1.017894 | 1.018036 |
| Lapse's CPL tangent | 0.901211 | 0.883481 | 0.889899 | 0.890023 |
| Distance-fitted CPL shape $(-0.81951008,-0.64598131)$ at matched $\Omega_{m,0}$ | 1.003429 | 0.997003 | 0.997371 | 0.997510 |

The entries are concentration multipliers at $z_\infty=10$, including the 1.5 power. The small offset in the mixed ODE/index vacuum baseline comes from the distinct integrators. The fitted CPL shape uses its actual CPL background in every column and demonstrates a prescription dependence of about 0.6 percentage points at matched matter density. At $z=1$ the normalized exact-ODE growth relative to the vacuum is 1.008567 for the lapse and 0.964704 for its tangent. At $z=10$ the ratios are 1.011988 and 0.925268. Evolving this smooth radiation-free approximation to $z=100$ gives 1.012013 and 0.924993, so the shift of the diagnostic redshift changes the result by less than 0.05 percentage points in the concentration multiplier. Both numerical codes apply a redshift gate at $z<10$, independently of where the diagnostic asymptote has converged.

The CLASS 1024-node scale-factor spline integral agrees with log-scale-factor adaptive quadrature to better than $10^{-7}$ relatively for all five histories tested, including both vacuum representations. Lowering the ODE initial $a$ to $10^{-5}$ and tightening its tolerance by ten changes the normalized growth at $z=10$ by less than $10^{-8}$ relatively. Flat vacuum ODE growth $D(1/11)=0.11536867298845$ agrees with the normalized analytic solution $E(a)\int_0^a dx/[x^3 E(x)^3]$, which gives $0.11536867298695$. The vacuum growth-index integral gives 0.11537936913359. Retaining the expected $\Omega_{r,0}\simeq9.36\times10^{-5}$ difference between the present dark-energy fraction and $1-\Omega_{m,0}$, with each code's own treatment of the missing density in its growth Hubble function, changes the concentration factors by less than $1.4\times10^{-4}$ in absolute units. [Heath 1977](https://doi.org/10.1093/mnras/179.3.351)

## Disposition

Supporting relevance to D40. The sign reversal is specific to this source path and the fitted lapse history. Its cause is the CPL tangent used far from $a=1$. The prior art already relates halo concentration to growth and documents the 2016 power. The contribution here is a source check and numerical counterexample for the proposed likelihood transfer. A repair of the HMcode prescription requires both a genuine-history concentration correction and genuine-history formation growth, with a separately retained equal-matter-density vacuum reference. An alternative comparison can use matched linear lensing and an instantaneous-$w$ Halofit sensitivity, whose default CLASS implementation obtains $w(a)$ from the background. Both options still require lapse-specific simulations to calibrate the nonlinear response. A change in fit classification requires independently converged likelihood minima and a measured difference in the decision statistic across lensing prescriptions. [CLASS Halofit background input](https://github.com/lesgourg/class_public/blob/v3.3.4/external/Halofit/halofit.c#L94-L113)

## Reproduce the factor table

Run the Python block with SciPy 1.18.1. Source checks used the unchanged CLASS v3.3.4 `external/HMcode/hmcode.c` (SHA-256 `2eb8b59b35db995c093f000dd9cf5c8b6dc06de80570c9b0dee4ad7af8b77162`) and CAMB tag `1.6.6` files `fortran/halofit.f90` (SHA-256 `e7c4954830906f1d5311703189d605b9bd3af440956907ae9252b35a28001c95`) and `fortran/DarkEnergyInterface.f90` (SHA-256 `5a4358c4862ba46bae57e3591e389bf7d802683fa86afa2a003fad4503eb5bb9`). The project supplies its own analytic history and fit inputs.

~~~python
from math import exp, log
from scipy.integrate import quad, solve_ivp

matter_today = 0.31489759116088983
y0, kappa = 0.61795352, 6.0
a_eval = 1 / 11

def cpl(w0, wa):
    return lambda a: (a**(-3*(1+w0+wa))*exp(-3*wa*(1-a)), w0+wa*(1-a))

def lapse(a):
    denominator = y0 + (1-y0)*a**(3*kappa)
    return denominator**(-1/kappa), -y0/denominator

def background(history, a):
    density, w = history(a)
    matter = matter_today*a**-3
    fraction = matter/(matter + (1-matter_today)*density)
    return fraction, -1.5*(1+w*(1-fraction))

def indexed(history, w_at):
    w = history(w_at)[1]
    gamma = .55 + (.05 if w >= -1 else .02)*(1+w)
    integral = quad(lambda x: background(history, exp(x))[0]**gamma,
                    log(a_eval), 0., epsabs=1e-12, epsrel=1e-12)[0]
    return exp(-integral)

def solved(history, a_initial=1e-4, rtol=1e-11):
    def derivative(x, state):
        amplitude, velocity = state
        matter, slope = background(history, exp(x))
        return velocity, 1.5*matter*amplitude-(2+slope)*velocity

    fraction = background(history, a_initial)[0]
    growing_slope = 1-3*(1-fraction)/5
    initial = a_initial**growing_slope
    result = solve_ivp(derivative, (log(a_initial), 0.),
                       (initial, growing_slope*initial),
                       t_eval=(log(a_eval), 0.), method="DOP853",
                       rtol=rtol, atol=rtol*1e-4)
    assert result.success
    return result.y[0, 0]/result.y[0, 1]

vacuum = cpl(-1., 0.)
vacuum_index, vacuum_ode = indexed(vacuum, 1.), solved(vacuum)
tangent = cpl(-y0, -3*kappa*y0*(1-y0))
distance_cpl = cpl(-.81951008, -.64598131)
for name, history in [("vacuum", vacuum), ("lapse", lapse),
                      ("tangent", tangent), ("distance CPL", distance_cpl)]:
    growth = solved(history)
    assert abs(growth/solved(history, a_initial=1e-5, rtol=1e-12)-1) < 1e-8
    ratios = (indexed(history, 1.)/vacuum_index,
              indexed(history, .5)/vacuum_index,
              growth/vacuum_index, growth/vacuum_ode)
    print(name, *(f"{ratio**1.5:.6f}" for ratio in ratios))
~~~

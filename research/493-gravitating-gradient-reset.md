# 493 · Does gravitational compensation spoil the fifth power?

**LV2/P1.** Test whether the [492](492-gradient-reset.md) power survives finite dark gravity in the perfect-radiation system. An error of lower order in the launch ratio, or sign loss from gravitational feedback, would invalidate that extrapolation. Use the exact linear equations and normalized regular solution of [443](443-adiabatic-clock-margin.md), with t=Kᵣ proportional to a, 0<t≤1, prime d/d ln t and unit initial potential. At t=1 take 0<R,x≤10⁻⁴. Thus R≤10⁻⁴t⁴, x≤10⁻⁴t⁶. Use the classical growing branch as a mathematical reference. This does not authorize extrapolating an EFT to the singular endpoint.

## Size of the required compensated change

Let Z=(v,y,Φ,Π) from 443. Denote the zero-abundance, unit-sound-speed test solution by Z₀. The maximum-norm logarithmic norm of the test matrix is ≤1 by rows (−1, at most 0, 1, at most −8/3). The finite matrix differs in absolute row sum by at most 0.002801 t⁴. Indeed the first two differences are bounded by 2x+2R and 16x+9R respectively, the third vanishes, and the last is at most 5α+R/3+6R with α≤3Rx. The bound of 443 gives ‖Z‖∞≤1.1. Propagate the difference with the test matrix. At the past endpoint the difference is O(t²) from 443 and the test series. Its homogeneous contribution vanishes since growth is at most t/s from s to t. Therefore

    ‖Z−Z₀‖∞ ≤ 1.1·0.002801 ∫₀ᵗ (t/s)s⁴ d ln s < 0.0011 t⁴.

For E=3δᵣ/4−d, d=y−4v, the Einstein energy constraint yields

    E=−t²Φ/2 − [3(Π+Φ)+αd/2]/[2(1−β)] − d.

Here β≤R and 3δᵣ/4 uses the actual radiation density. Subtraction gives |E−E₀|<0.011 t⁴. In detail the terms multiplying the solution difference cost at most [1/2+3+5]·0.0011 t⁴, while the extra denominator and dark density terms cost at most [3·2.2R/2+5.5α/4]/(1−R). From 491, |E₀+0.36t²|≤0.3708t⁴/4 at f=0 by integrating the bounded derivative remainder.

At u≤1/2 impose equality of the two enthalpy-normalized densities, leaving both velocities fixed and setting Δρᵣ=−FΔd, F=ρd+pd. The total density and momentum changes vanish so both initial metric perturbations vanish **in the difference**. The required change is

    D = Δd = E(u)/(1+3F/(4ρᵣ)),       0.30 u² < −D < 0.42 u²,

since F/ρᵣ=Rx(1+x)^(−3/2). No extra independent radiation mode is adjusted later.

## Uniform transport over arbitrarily long launch intervals

Use [409](409-finite-abundance-matching.md)'s compensated system for the difference. Call the four variables (V,Y,P,J) after multiplying (Δv,Δy,ΔΦ/α₀,ΔΠ/α₀) by (t/u)³/D. Here α₀=3Rx. The initial values are (0,1,0,0). Let M be their maximum absolute value over the finite interval. The scaled metric rows have diagonal damping 7 and at least 10. The off-diagonal sums are 1 and at most 5+1/3+0.0004, so neither metric component can set a larger maximum than both dark variables.

The first two equations are V′=Y+p and Y′=−5Y−t²V+q. The row differences in 409 give |p|≤0.000401 t⁴ M and |q|≤0.002801 t⁴ M. Use the test solutions V₀,Y₀ of 492, for which |V₀|≤1/5, |Y₀|≤1. If L=sup |V−V₀|, integrating the Y deviation first and then V gives

    L ≤ L/10 + (0.000401+0.002801/5)M/4,
    sup |Y−Y₀| ≤ L/2 + 0.002801 M/4.

The first estimate uses the integrated decay kernel ≤1/5, the second simply drops decay. Hence L<0.000269 M and the second deviation is <0.000835 M. Consequently M<1.001. The sum of both deviations is below 0.00111. At horizon entry the test difference V₀−Y₀ lies between 0.143 and 0.229. Restoring D gives

    0.042 u⁵ < ΔI(1) < 0.097 u⁵,
    max(|ΔΦ(1)|,|ΔΠ(1)|) < 0.421 α₀(1) u⁵.

In particular the feedback and the change in the required launch displacement are both included. This uses a different horizon variable from the full conformal Hubble ratio. Its advantage is the exact scaling in a. No instantaneous thermal plasma energy is equated to the frequency of the dark perturbation.

**Judgments.** Conditional proved-math supporting corollary with independent review. The signed result is specific to the matched density and unchanged velocities, in perfect radiation with a single nonzero linear harmonic. It gives no nonlinear clock guarantee, cooling history, likelihood or predictive preference. The same material in GR shares the result. A finite collisionless fraction introduces stress in the metric equations and needs a separate bound.

[Independent derivation, numerical challenge and scope](../reviews/2026-12-11-transfer/gravitating-gradient-reset.md)

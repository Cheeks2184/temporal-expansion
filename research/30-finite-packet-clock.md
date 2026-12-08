# Can finite lattice packets resolve the carrier ordering?

The [carrier calculation](25-lattice-beat-clock.md) gives different moving/rest beat ratios on one common limiting cone. The decision is whether finite-band packets can produce disjoint *measured* ratio intervals on a common, unambiguously sampled window. Use externally calibrated, coherent quadrature at lattice sites, a prepared momentum branch, and known support width. The baseline for both clocks in the ideal Lorentz continuum carrier limit is $\sqrt{1-\beta^2}$. A finite packet and its separate rest calibration can bias the reported rates. Group velocity and wave-packet spreading in periodic structures are established. [Schelling et al.](https://doi.org/10.1063/1.1465106) · [Measured phononic waveguides](https://doi.org/10.1088/1367-2630/17/11/113032)

## Bounds valid for every acquisition sample

For each gap $m>0$, $\omega(k)^2=m^2+4c^2\sin^2(k\ell/2)/\ell^2$. Take the lower-branch carrier $k_j$ satisfying $\omega'(k_j)=v$, or $k_j=0$ for the independent rest packet. Assume initially aligned spectral phases and a nonnegative real amplitude density of unit integral on $|k-k_j|\le\delta$. A smooth compactly supported density realizes a finite-energy packet on the infinite chain. The initial center is the same site for all modes. Sample moving packets at $x_n=n\ell$, $t_n=n\ell/v$, and use the same times at the origin for rest packets. The ideal instrument supplies the positive-frequency quadratures. The complex beat uses one amplitude times the conjugate of the other, with its sign chosen to report the higher minus lower frequency.

At the moving center, factor out $e^{-iF_jt}$, $F_j=\omega(k_j)-vk_j$. The remaining normalized envelope $E_j$ averages $e^{-iDt}$ with $D=\omega(k)-vk-F_j$. The exact dispersion gives
$$
\omega\omega''=c^2\cos(k\ell)-(\omega')^2,\qquad
0\le(\omega'/c)^2\le\cos^2(k\ell/2).
$$
It follows that $|\omega''|\le c^2/m$. Taylor's theorem at the chosen stationary phase gives $|D|\le d_j=c^2\delta^2/(2m_j)$ including all higher dispersion. For $0\le t\le T$ with $d_jT<\pi/2$, the phasors lie in a convex sector. Thus $\Re E_j\ge\cos(d_j T)>0$, $|\arg E_j(t)|\le d_jt$ and $|\partial_t\arg E_j|\le d_j/\cos(d_jT)$ by bounding $|E_j'|$. The continuous center expression interpolates the *phase for the proof*. Only its values on actual lattice sites are observed. These inequalities also hold for the rest readout.

For either beat, the endpoint mean rate differs from its carrier value by at most $B=d_i+d_j+2\epsilon/T$ if each measured beat sample's circular phase error is bounded by $\epsilon$. To unwrap uniquely by nearest increments, require the true beat-rate bound times the sample spacing plus $2\epsilon$ to be strictly below $\pi$. A positive amplitude alone would not guarantee unwrapping. For moving and rest carrier beats $M,S>B$ the resulting measured moving/rest ratio lies in
$$
[(M-B)/(S+B),\ (M+B)/(S-B)] .
$$
Shared-mode errors can be correlated arbitrarily. These are deterministic enclosures.

## A discriminating window

Take $c=1$, $\ell=0.1$, $v=0.6$, $\delta=0.01$, rest gaps $(1,2)$ and $(2,3)$, in consistent length and time units. Use 36,000 site crossings, $T=6000$, and an assumed per-sample beat phase error of at most 0.1 rad. Each normalized amplitude stays above 0.9553 of its initial value. The largest measured phase increment in magnitude is bounded by 0.367 rad, including the rest beats. The enclosures are [0.7990592, 0.7994491] and [0.7978086, 0.7980784] rounded outward. The gap of more than 0.0009808 separates the measured ratios even at the worst allowed packet and readout biases. The same finite-width bounds about a common continuum carrier (0.8 here) give overlapping admissible intervals, well above the upper end for gaps (2,3). [Offline calculation](../experiments/packet_clock.py)

The spectral-phase and amplitude assumptions carry physical content. Two disjoint subbands with equal integrated amplitudes and opposite phases can cancel exactly at the initial site despite the same support width. A specified carrier branch, rest-gap scale, sample times and positive-frequency readout remain essential. The 0.1 rad error is an assumed bound with no instrument likelihood. The example establishes an ideal externally sampled local measurement. Implementing an autonomous moving detector with its own clock, finite interaction and backreaction remains open.

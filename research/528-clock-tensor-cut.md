# 528 · A tensor source can make two clock quanta

**LV2/P4.** [Protocol 343bd12](../predictions/clock-tensor-cut.md). Use the static prescribed geometry, ground state and fixed-sector reduction of [419](419-clock-mode-matching.md) and [527](527-clock-constraint-measure.md). Take the large-box limit at fixed charge and winding densities. No stationary self-gravitating box is assumed. Work in matter light and ℏ units. Compare [Creminelli et al.](https://arxiv.org/abs/1809.03484) on decay into subluminal scalars. Their higher-derivative interaction is not assumed here.

## Vertex and support

Set the independent higher-derivative coefficients to zero at tree level. Write the spatial metric as exp(h) with transverse traceless perturbation h, unit lapse and zero shift. Its determinant stays one. The homogeneous solution is unchanged. The pulled-back four-form contains no metric. At quadratic order in the material fluctuations the label equation still sets nonzero δλ to zero. K is constant. With ϕ=√K η, the only linear tensor vertex with two fluctuations comes from expanding −c²(exp(−h))ⁱʲ ∂ᵢϕ ∂ⱼϕ/2. A second-order homogeneous adjustment again multiplies a stationary equation. Here c is the material sound speed.

Normalize one polarization by hᵢⱼ=√2 eᵢⱼ γ/M_P with e:e=2, so that the Einstein kinetic density M_P² ḣ:ḣ/8 gives γ̇²/2. This fixes source units. For frequency ω>0 and momentum vector k, the amplitude up to phase for a pair p+q=k is

    ℳ = √2 c² eᵢⱼ pᵢ qⱼ / M_P.

The two contractions of the identical scalar fields are included. Set k=|k| in scalar expressions and s=ω²−c²k². The triangle inequality requires ω≥ck. At equality the collinear amplitude vanishes. Above threshold each daughter magnitude lies in [(ω/c−k)/2,(ω/c+k)/2]. The entire interval must be inside the effective band for an unqualified integral.

## Two phase space calculations

Use dΦ₂ with factors d³p/[(2π)³2cp] for each daughter and (2π)⁴ times the four conservation deltas. Rescaling both spatial momenta by c leaves a net c⁻³ and a massless phase integral 1/(8π). In these rescaled variables a boost along k leaves transverse components unchanged. In the pair rest frame their parent radial magnitude is √s/2. The unit-direction average of (eᵢⱼ nᵢ nⱼ)² is 4/15 by rotational symmetry. Thus the mean squared amplitude is s²/(30 M_P²). For one polarization define the positive cut weight

    D = (1/4) ∫ dΦ₂ |ℳ|² = Θ(s) s²/(960π M_P² c³).

The 1/4 combines identical final states and the discontinuity to imaginary-part conversion. For a freely normalized on-shell probe ω=k, its perturbative number loss rate would be D/ω, with amplitude damping half that. D has dimensions of energy squared.

Directly integrating the energy delta over the cosine with respect to k gives dp/(8πc³k) after azimuthal averaging. With q=ω/c−p, the parallel momentum is (p²+k²−q²)/(2k). The azimuth-averaged squared amplitude is c⁴(p²−p_parallel²)²/M_P². The [radial replay](../experiments/clock_tensor_cut.py) integrates this quartic with three Gauss points. Run python -m experiments.clock_tensor_cut. All six unit-k checks pass. At ω=k=1 the three rates in inverse Planck-mass-squared units are 0.0070735530, 0.0003453883 and 0.0000164194 for c=1/3, 2/3 and 9/10.

## What runs

For retarded convention exp(−iωt) and inverse propagator ω²−k²−Π_R, the positive-frequency imaginary part is −D. A subtracted representation of this channel in the ideal linear theory therefore includes

    Π_R = s² log[(c²k²−(ω+i0)²)/μ²] / (960π² M_P² c³) + local terms.

The logarithm has precisely the required cut and reality property. At fixed k the difference is polynomial for a finitely subtracted dispersion relation with no other poles or cuts and polynomial growth. Locality of subtractions in space is an additional EFT assumption. An additive coefficient multiplying s² in Π_R must increase by 2/(960π² M_P² c³) per unit ln μ for this contribution. Lower-derivative renormalizations alone cannot cancel that scale dependence for a general source. Polynomial contact terms, including the two-tensor seagull, cannot remove the pair cut. This identifies a projected running combination, without choosing a unique covariant operator or fixing its finite part. A finite physical cutoff limits this representation to the nonanalytic low-energy part plus matching terms.

**Judgments.** Conditional proved-math and computed supporting corollary. A pure cosmological constant has no analogous material pair channel. A scalar with the same canonical metric vertex and speed ties it. The state, linear dispersion, metric coupling and tensor normalization were supplied. No empirical exclusion, superior calibration or origin of the clock action follows. A finite box gives lines instead of a continuum. Expansion, mixing with gravity, stimulated emission, other derivative vertices and the physical daughter band must be controlled before comparing to a gravitational-wave observation.

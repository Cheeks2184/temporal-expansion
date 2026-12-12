# 548 · The disconnected cost of the mixed contrast

**LV3/O1.** [Protocol 21f5032](../predictions/mixed-lensing-variance.md). Use [547](547-mixed-lensing-bispectrum.md) on a single equilateral triangle of three distinct flat-sky Fourier vectors. No two are negatives of one another. Evaluate the disconnected covariance from linear Gaussian fields, pairing this triangle with its conjugate. A real-part estimator introduces the same factor of one half in both variances. These are per-triangle ratios, without mode counts or window coupling.

Let S>0 be the common angular power of the in-band matter projection. Write G=M+N and κ=M+L with M the in-band projection and N,L uncorrelated with M. Noise includes all uncorrelated convergence outside the band in the Limber approximation. Divide the two-field power matrix by S and put

    A=1+x,    B=1+y,    C=1+r,

for tracer auto, lens auto and cross respectively. Thus x,y≥0, r²≤xy. Here r is a normalized noise covariance, not its correlation coefficient. Assume statistical isotropy, real cross power and no connected noise moments.

## Wick check

Each vector can contract only with its own conjugate. In units of the noiseless in-band cubic variance S³, the three lens placements give three diagonal BA² and six cross AC² terms. The tracer-only subtraction adds 4A³ and the mixed cross terms subtract 12CA². Hence

    V=1+3x²+4x³+3y(1+x)²+6(1+x)(r²−2xr).

For independent noises this also follows by expanding in independent fields. The one-N terms cancel exactly, the three two-N terms have coefficient −1 and the three-N term has coefficient −2. For each of three L placements the two remaining legs give (1+x)². Linear dependence on tracer noise therefore vanishes only if y=0 in the independent case. Lensing power from outside the band is costly even for noiseless tracer positions. At y=x=r the noise fields agree in mean square and V=(1+x)³ as required. For correlated noise the additional term can have either sign relative to the independent result. The pure M product always has coefficient one and is orthogonal to the rest under these assumptions.

## Can the placement weights help?

Let the three lens coefficients be aᵢ and the pure tracer coefficient d. At equilateral symmetry the matter contribution is normalized by Σaᵢ=3. Cancellation of a common quadratic tracer contribution gives 2Σaᵢ+3d=0. With aᵢ=1+uᵢ the excess variance is

    A(AB−C²) Σuᵢ² ≥ 0.

Indeed the placement covariance has equal diagonal and equal off-diagonal entries and the zero-sum vector is orthogonal to the pure tracer column. Equality for unequal weights requires singular field covariance. If the three insertion kernels are independently arbitrary, each requires Σaⱼ−aᵢ+d=0 separately, already forcing equal weights. This optimization concerns exactly the four products in 547. Other data or additional estimators change the problem.

The [symbolic replay](../experiments/mixed_lensing_variance.py) expands all 16 ordered product pairs, the independent-field decomposition and the two-dimensional weight variation. Run python -m experiments.mixed_lensing_variance. Gaussian moment factorization is standard. The application is the particular subtraction.

**Judgments.** Conditional mathematical check pending review. The contrast can remove a mean contamination and still have a substantial variance penalty. This is not a measured covariance, an absolute validation or evidence for superiority. Both models would require a calibrated survey window, tracer noise, source distribution, correlated selection and connected covariance. An extra selection-dependent bispectrum in the noise also changes the mean.

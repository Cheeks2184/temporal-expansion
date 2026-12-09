# Exact quartic and radial-current check

GPT-6 Luna, xhigh, configured priority worker. Read-only computational assignment on the note 341 normalization at 1c733e5ce588ee62dc9b4aa4ab20d499f5c85a82. The following is the worker's returned calculation.

For samples ordered (p(1),p(s),p(0),p(−s),p(−1)), s=1/√2, the exact polarization rows and absolute row sums are

* +++ gives (11/2,−4−2√2,2,−4+2√2,1/2), sum 16.
* −−− gives (−1/2,4−2√2,−2,4+2√2,−11/2), sum 16.
* ++− gives (−35/6,28/3+2√2,−10,28/3−2√2,−17/6), sum 112/3.
* +−− gives (17/6,−28/3+2√2,10,−28/3−2√2,35/6), sum 112/3.

Because the polarization is separately affine, its cube maximum occurs at a vertex. Symmetry reduces these to the four rows. Thus the exact bound is 112‖p‖∞/3, attained by T₄(x)=8x⁴−8x²+1 at (1,−1,−1), and by −T₄ at (1,1,−1).

For P(c)=Σ binom(4,j)kⱼcʲ, K(c)=P′(c)/4. Its polarized form is k₁+k₂(a+b+d)+k₃(ab+bd+da)+k₄abd. For x=φ′/r, y=φ″, and α₁=P′(c)/4, α₂=k₂+2k₃c+k₄c², α₃=k₃+k₄c, the radial current is j_c(x)=α₁x+α₂x²+α₃x³/3. The subtracted equation equals r⁻²∂ᵣ[r³j_c(x)], and j_c′(x) is the polarized P′ at (c,c+x,c+x) divided by four.

The worker used exact arithmetic in ℚ(√2) in an inline standard-library Python calculation, with one numerical thread. Interpolation and extremizer assertions passed. This checks the constant and the current normalization. Scientific scope and prior art belong to the independent physics review.

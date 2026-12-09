# Computational replay of note 301

Independent Luna worker, GPT-6 Luna, xhigh. Report for revision 636b2485030f9166d1d45ba0807d210eb09bd824.

Checked commit in a clean /tmp archive (SHA-256 6b8e33aea8b0d47cc88ecf2433d7b622773543eb8a0001b09718c1a1c00c1955). The derivation review's header names the earlier revision cfb2a37. I replayed the current note from the target commit.

- `python3 -m unittest discover -s tests` with all four thread limits set to 1, in the archive. PASS, 71 tests in 1.696s.
- Exact Fraction/Laurent-polynomial replay. PASS, 7 identities. Confirmed F=Fₓ=0 under the stated u(x), m(x) substitutions, x²(u(x)−u₀)=2x³−u₀x²+L²/64 (the review’s cubic is 64 times this), and with C=−μu₀ and v=μL/(4x), the meson cubic equals (μ³L/x³) times the note’s cubic. Also verified the meson stationary mass map and derivative relation. The first verifier attempt hit a limitation handling a negative power of a scaled monomial. The corrected exact verifier passed.
- Local links in note 301. PASS, 3/3 resolve.

No algebra mismatch found. A branch-specific mass-dependent contact can tune a branch with an added matching premise. The single-light-hypermultiplet analysis does not cover mutually nonlocal collisions. This supplies no cosmological empirical or predictive evidence. No repository changes by the worker. The scratch archive was removed.

# Literature-search record

Independent review of `research/yang-mills` at commit `c9669cc763c3d613305dfeec9759d7e3b05e153e`.
All searches were run on 17 December 2026. This file is the reproducible record
asked for in the review brief: Part I is the lead reviewer's overview; Part II
reproduces, track by track, the verified bibliographies, the unverified leads,
every logged query and the stated coverage limits.

# Part I. Overview

## How the search was done

Five independent literature tracks (L1 to L5) each took one cluster of results.
Each track restated the result in neutral terms and in other communities'
vocabularies, searched, opened the closest primary sources, compared hypotheses
and conclusions side by side, traced citations backward and forward for the
closest sources, and searched separately for 2025–2026 preprints and
AI-generated manuscripts. Three further tracks (X1a, C1, C2) read the primary
sources behind the external constructions and the challenged papers; their
source logs are in `work/X1a-external-status.md` §7,
`work/C1-challenges-eriksson-jacobsen.md` and `work/C2-challenges-lattice.md`.

Tools: a web search engine (standard and extended modes); direct queries to the
arXiv API, INSPIRE-HEP, Crossref, Semantic Scholar and zbMATH; direct downloads
of arXiv PDFs, DESY and KEK preprint scans, Zenodo records, GitHub repositories
and author-hosted PDFs. Helper scripts are under `scripts/L1` … `scripts/L5`,
`scripts/C1`, `scripts/C2`, `scripts/X1a`.

The lead reviewer separately confirmed from the arXiv API that the four
post-cutoff identifiers carrying the most weight in this review resolve to the
described papers: arXiv:2612.20720 (Xu, 13 December 2026), arXiv:2611.07400
(Grover, 5 November 2026), arXiv:2606.19362 (Faizal and Shabir, 9 June 2026)
and arXiv:2612.00849 (Misumi, 1 December 2026).

## Rules followed

- A source is cited for a theorem only if a track opened it in this session.
  Entries seen only as an abstract or through a secondary source are marked so.
- Recollections from training are kept out of the comparison tables and listed
  as unverified leads.
- No citation in this review was found to be fabricated, by the project or by
  the review tracks. Track X1a checked that all nine post-cutoff identifiers
  the project cites resolve to real documents matching its descriptions.

## What the search found: the prior art that matters

The table lists, for each cluster, the sources that most constrain a novelty
claim. "Opened" means the track read the cited statement in the source.

| Project result | Decisive prior source | Status | What it already contains |
| --- | --- | --- | --- |
| D, U (stress-tensor channel controls the gap up to a factor two) | K. Xu, arXiv:2612.20720 (13 Dec 2026; the paper says its text "was written entirely by GPT" and acknowledges GPT-6.3), §6, App. D–E | Opened | Compactly smeared curl of the stress tensor reproducing translations; null-orbit amplitudes drop out; "a spectral gap in the entire vacuum sector" from the translation Ward identity, under a stronger hypothesis (hole in all low-energy matrix elements). Three days before the project's first commit of D. Not cited by the project. |
| D | H. Ezawa, J. A. Swieca, Commun. Math. Phys. 5 (1967) 330 (DESY 66/38) | Opened | Jost–Lehmann–Dyson representation applied to the vacuum expectation of a current commutator (Goldstone theorem). Method only. |
| D, MH | H. J. Borchers, Ann. Henri Poincaré 3 (2002) 1, Thm 4.1 | Opened | "No gap with width larger than 2 m_1" by the same analytic technique; additivity of the spectrum. |
| D (physics content) | D. Karateev, arXiv:2012.08538, eq. (6.11); Karateev–Kuhn–Penedones arXiv:1912.08940 | Opened | Stress-tensor two-particle form factor normalised to −2m² at s = 0, so the stress spectral density cannot vanish above 4m². Assumes particles and analyticity. |
| P (one-box purity criterion) | OpenAI, "Sharp mass bounds for the two-dimensional O(4) model" (23 Sep 2026), Prop. 2.2; OpenAI, "The periodic spin-one Haldane gap" (24 Sep 2026), Prop. 4.3; T. Grover, arXiv:2611.07400; Bhattacharjee et al., Preprints 202611.1282 v2, Thm 15; M. Maloney, one-box criterion with threshold 1/48 (28 Nov 2026) | Opened | The purity method (all five). The same ratio on the same (n,2n,2n,2n) box for 4D gauge tori, with smaller admissible defects, is in Bhattacharjee et al. and Maloney. Only the threshold constant .943 is new in the project. |
| BS (metastable centre "star", slow Langevin dynamics for SU(n ≥ 5)) | L. Eriksson, AIRR ARR-2026-1EK8XY3VEJ9J78K0 (13 Dec 2026; self-published, not peer reviewed), Thm 1.3; C. Bachas, R. Dashen 1982 as quoted in Greensite–Olejník 2002; Piazza–Shen arXiv:2610.35286 §7 | Opened (Bachas–Dashen only through Greensite–Olejník) | The same well depth, the same four-cube function and the same gap bound for sides divisible by 4 or 8; the classical local minimum; the expectation that no β-uniform log-Sobolev constant exists. |
| DF, WF linear regime | Bhattacharjee, Bhattacharya, Lockwood, 30 Oct 2026, Lemma 132 (= Lemma 391 of Hexagon 2610.00341v7) | Opened (keyword search in six versions, not read through) | SU(2), one cube: small boundary plaquettes extend inside with small plaquettes. Not cited by the project. |
| WM | Preprints 202611.1282 v2, Thms 34–35; Faria da Veiga–O'Carroll arXiv:2205.07376, Thm 4; Chatterjee arXiv:1602.01222, Thm 8.1 | Opened | Periodic single-plaquette bounds by reflection positivity; box-averaged bounds for every exterior. No pointwise, all-moment, boundary-uniform bound was found. |
| MC, UV (local Maxwell limit) | Misumi arXiv:2612.00849, Lemma 9; Rajasekaran–Yakir–Zhou arXiv:2603.24555, Prop. 4; Chatterjee arXiv:2401.10507 | Opened | Local Gaussian limits in total variation where the Gaussian is massive (Higgs, twisted compactification). The massless Maxwell case was not found. |
| CG | Kosygina–Mountford–Zerner arXiv:0903.4928, Thm 1; Mountford–Mourrat 2013; David–Gloria–Mayboroda 2023, Thm 3; Kassel–Lévy arXiv:1607.05201, Prop. 2.16 | Opened | Scalar analogue (random walk with weak random killing: square-root law); Kato inequality for connection Laplacians. No gauge-field analogue found. |
| CT | S. Nakamura, Ann. Henri Poincaré 1 (2000) and Commun. Math. Phys. 214 (2000); N. Ueki 2016, Thm 2 | Opened (preprint versions) | Lifshitz tails for random magnetic fields: bracketing, "energy ≥ flux defect", large deviations. Abelian, i.i.d. or mixing fields. |
| EX, LR | Greensite–Olejník arXiv:0707.2860, eq. (6); Cao–Sheffield arXiv:2406.19321 §8 | Opened | Non-local vacuum kernel of the free photon field; hyperplane restrictions of Gaussian fields are fractional, hence non-Markov. Mechanism only; no affinity theorem. |
| SG, RB | Jarvis, ChatGPT and J. G. George, "Conditional Localization and Full Spectrum Tests for Lattice Models" (Zenodo 10.5281/zenodo.23227070, 7–8 Oct 2026), Lemma 6.3; OpenAI O(4) preprint §8, Prop. 9.1, Thm 9.2 | Opened | "Gap ≥ min(coarse rate, unresolved rate)" with the same hidden-slow-mode counterexample; reflection positivity through blocking and the "retained" vocabulary. Not cited for SG. |
| NE | Buchholz–Wichmann 1986 §4; Buchholz–Junglas 1989, Prop. 2.4 | Opened (preprint scans) | The forward direction of the nuclearity and thermal-pressure relation. |
| Faizal–Shabir square-sum objection | D. Z. Liu, Zenodo 10.5281/zenodo.23850671 (1 Nov 2026) | Opened, read in full | The same square-sum point. Not cited by the project. The sign and scale-direction conflict is not in it. |

## Access limitations

- Project Euclid refused automated access, so the older Communications in
  Mathematical Physics papers were seen as abstracts or preprint scans only:
  Kastler–Robinson–Swieca 1966, Requardt 1976, Buchholz–Fredenhagen 1982,
  Lüscher 1982, all of Bałaban's papers, Uhlenbeck 1982, Driver 1987, Gross
  1983, Borgs–Seiler 1983. A closer statement in Bałaban's work for DF or WC,
  or in the 1979–85 constructive literature for CG, cannot be excluded.
- One closely titled paper was not opened and should be checked by hand before
  any submission of D: J. Łopuszański, "The connection between the
  energy-momentum tensor and the tensor field in presence of a mass gap",
  Commun. Math. Phys. 38 (1974) 317–330.
- Bachas–Dashen 1982 is paywalled; its statement was verified only through the
  quotation in Greensite–Olejník.
- No textbooks were available (Haag, Streater–Wightman, Georgii,
  Glimm–Jaffe).
- MathSciNet was not available; zbMATH was queried by keyword only; Semantic
  Scholar was rate-limited for part of the session, so forward-citation traces
  are incomplete.
- Springer, Elsevier, Wiley and Preprints.org pages were partly blocked.
  Preprints 202611.1282 v4 was confirmed through Crossref only.
- The closest prior art for several results sits in non-refereed 2026
  manuscripts on Zenodo, GitHub, Preprints.org, Hexagon, AIRR and viXra, many
  of them AI-assisted. The tracks report what those manuscripts state; they did
  not audit their proofs. Unindexed repositories may contain more.

Every "potentially novel" verdict in `NOVELTY-REVIEW.md` therefore rests on
absence of evidence within these limits. It is not a certificate of
originality.

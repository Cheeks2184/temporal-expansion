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

# Part II. Track-by-track record (verbatim from the literature tracks)

## L1. Axiomatic QFT: stress-tensor criteria, spectral additivity, finite-data obstructions

Full report with result-by-result comparisons: [literature/L1-axiomatic.md](literature/L1-axiomatic.md).

### Bibliography (verified entries only)

Opened in full text:
- H. Ezawa, J. A. Swieca, Commun. Math. Phys. 5 (1967) 330–336, DOI 10.1007/BF01646447; preprint DESY 66/38, <http://www-library.desy.de/preparch/desy/1966/desy66-038.pdf>.
- H. J. Borchers, Fizika 17 (1985) 289–304, <https://hrcak.srce.hr/file/477001>.
- H. J. Borchers, Ann. Henri Poincaré 3 (2002) 1–17, DOI 10.1007/s00023-002-8609-6.
- W. Dybalski, Commun. Math. Phys. 300 (2010) 273, arXiv:0912.2013.
- D. Buchholz, "On the manifestations of particles", arXiv:hep-th/9511023.
- D. Karateev, JHEP 02 (2022) 186, arXiv:2012.08538.
- D. Karateev, S. Kuhn, J. Penedones, JHEP 07 (2020) 035, arXiv:1912.08940.
- M. Correia, J. Penedones, A. Vuignier, JHEP 08 (2023) 108, arXiv:2212.03917.
- K. Xu, arXiv:2612.20720v1 (13 December 2026).
- S. Bachmann, W. Dybalski, P. Naaijkens, Ann. Henri Poincaré 17 (2016) 1737, arXiv:1412.2970.
- J. B. Lasserre, arXiv:1011.0138.
- D. M. Kane, arXiv:1112.4900.
- M. Cho, B. Gabai, H. W. Lin, J. Yeh, Z. Zheng, JHEP 08 (2026) 147, arXiv:2511.08560.
- S. Caron-Huot, A. Pokraka, Z. Zahraee, arXiv:2309.04472.
- H. Duminil-Copin, V. Tassion, arXiv:1502.03050.
- A. Mihajlovic, arXiv:2611.11534v1.
- W. Dybalski, A. Stottmeister, Y. Tanimoto, arXiv:2612.00046v1.
- Y. Meurice, arXiv:2612.06189v1.
- nLab, "Is the Yang–Mills Millennium Problem solved?", status 30 November 2026, <https://ncatlab.org/nlab/files/YM-Mass-Gap-Status_2026-11-30.pdf>.
- B. Schroer, Eur. Phys. J. H 35 (2010) 53, arXiv:0712.0371 (searched by keyword only).

Abstract or record only:
- A. Cappelli, D. Friedan, J. I. Latorre, Nucl. Phys. B 352 (1991) 616, DOI 10.1016/0550-3213(91)90102-4.
- J. A. Swieca, Phys. Rev. D 13 (1976) 312, DOI 10.1103/PhysRevD.13.312.
- D. Buchholz, K. Fredenhagen, Nucl. Phys. B 154 (1979) 226, DOI 10.1016/0550-3213(79)90512-1.
- M. Requardt, Commun. Math. Phys. 50 (1976) 259, DOI 10.1007/BF01609406.
- H. J. Borchers, D. Buchholz, Commun. Math. Phys. 97 (1985) 169, DOI 10.1007/BF01206185.
- D. Buchholz, S. Doplicher, R. Longo, J. E. Roberts, Rev. Math. Phys. 4 (1992) 49, DOI 10.1142/S0129055X92000157.
- D. Buchholz, K. Fredenhagen, Commun. Math. Phys. 84 (1982) 1, DOI 10.1007/BF01208370.
- G. Morchio, F. Strocchi, DOI 10.1063/1.1623928, arXiv:hep-th/0301111; J. Bros, H. Epstein, arXiv:hep-th/0204118.
- H. B. Meyer, JHEP 01 (2009) 071, arXiv:0808.3151.
- P. Jorgensen, K.-H. Neeb, G. Ólafsson, arXiv:1608.04010; S. Lawrence, arXiv:2408.11766; C. O. Nancarrow, Y. Xin, arXiv:2211.03819; M. L. Wagman, arXiv:2406.20009; W. Detmold et al., arXiv:2601.22272, 2601.22273.
- A. T. Smith, DOI 10.5281/zenodo.24094978; P. Y. Wang, DOI 10.5281/zenodo.24648417.

### Unverified leads

- J. Łopuszański, Commun. Math. Phys. 38 (1974) 317–330, DOI 10.1007/BF01607951. Not opened; see D. Should be read by someone with Project Euclid access.
- D. Kastler, D. W. Robinson, J. A. Swieca, Commun. Math. Phys. 2 (1966) 108–120. Known here only through Ezawa–Swieca's summary.
- Swieca 1976 and Buchholz–Fredenhagen 1979, full texts. The latter's "momentum-space behavior of form factors" between non-vacuum states is the place where a D-like lemma would most plausibly be hiding.
- Buchholz–Fredenhagen 1982 and Fredenhagen, "On the existence of antiparticles", Commun. Math. Phys. 79 (1981) 141 (title from INSPIRE): equality of particle and antiparticle masses and the relation between sector and vacuum spectra. Recalled from training, NOT verified: Doplicher–Haag–Roberts II (1974) additivity for composed sectors, which gives "sector mass ≥ half the vacuum-sector gap".
- Recalled from training, NOT verified: O. W. Greenberg, J. Math. Phys. 3 (1962) 859; D. W. Robinson, Helv. Phys. Acta 35 (1962) 403; G. F. Dell'Antonio, J. Math. Phys. 2 (1961) 759 (a local field whose Fourier transform vanishes on suitable momentum-space domains is a generalized free field, by JLD). A search engine confirmed only that these references exist.
- Recalled from training, NOT verified: Haag, *Local Quantum Physics*, II.5.4; Wightman 1964; Widder's and Bernstein's theorems; Curto–Fialkow; Schmüdgen's and Lasserre's books; Simon 1980 and Lieb 1980 originals; Weinberg–Witten 1980; Meineri–Penedones–Spirig 2023 and Hartman–Mathys 2023–24 (seen as titles in a citation list).
- R. Verch, arXiv:math-ph/9904036 (returned by an arXiv query on energy-momentum tensor and mass gap in the axiomatic setting; not opened).
- JHEP12(2023)186 on broken Ward identities as integrated correlators (search result only), relevant to B's flux identity.
- B. Kuckert, arXiv:math-ph/0002040 (downloaded, not read): a modern statement of the JLD theorem.

### Search log

All entries 17 December 2026. Helper scripts (run as shown, stored in `ym/external-review/fable/scripts/L1/`): `insp.py` (INSPIRE literature API), `inspurl.py` (INSPIRE record links and abstract), `arx.py` (arXiv API search), `arxabs.py` (arXiv API by id), `oalex.py` (OpenAlex search), `s2.py` (Semantic Scholar search).

| # | Date | Tool/engine | Query or URL | Outcome (hits inspected, relevance, access failures) |
| --- | --- | --- | --- | --- |
| 1 | 2026-12-17 | WebSearch (extended) | energy-momentum tensor vacuum spectral support mass gap theorem "Jost-Lehmann-Dyson" stress tensor "mass gap" half threshold axiomatic quantum field theory | Surfaced Łopuszański 1974 and Kuckert math-ph/0002040; no D-type statement |
| 2 | 2026-12-17 | WebSearch | Ezawa Swieca "Spontaneous breakdown of symmetries and zero-mass states" Jost-Lehmann-Dyson Goldstone theorem proof | Located sources; Schroer review arXiv:0712.0371 |
| 3 | 2026-12-17 | WebSearch | Dybalski "stress-energy tensor" "asymptotic functionals" non-trivial particle content infraparticle | arXiv:0912.2013, opened |
| 4 | 2026-12-17 | WebSearch (extended) | "stress tensor" OR "energy-momentum tensor" "couples to" every particle two-particle form factor normalization … "4m^2" | arXiv:1912.08940, 2012.08538, 2212.03917 opened; 2407.10692, 2312.14960 not opened |
| 5 | 2026-12-17 | WebSearch (extended) | Yang-Mills mass gap criterion "stress tensor" OR "energy-momentum tensor" two-point function spectral gap Wightman axioms theorem 2026 preprint "factor of two" OR "m/2" | Zenodo and preprints.org claims, arXiv:2612.06189, 2309.04472; no stress criterion |
| 6 | 2026-12-17 | WebSearch (extended) | "yang-mills-group" OpenAI-YM continuum Yang-Mills theory Lean 2026 stress tensor mass gap discussion | News coverage only |
| 7 | 2026-12-17 | WebSearch (extended) | viXra OR "ai.vixra" OR preprints.org 2026 Yang-Mills mass gap proof "energy-momentum tensor" correlator "spectral gap" "Ward identity" "two-particle threshold" | **Found Xu, arXiv:2612.20720**; also Zenodo 24117822, hexagonmath 2611.00543, Smith |
| 8 | 2026-12-17 | WebSearch (extended) | "stress-energy tensor" local quantum field theory theorem "spectrum" "vacuum" "every state" … twice lowest mass rigorous | Nothing matching |
| 9 | 2026-12-17 | WebSearch | hexagonmath.org Yang-Mills mass gap AI generated proof 2026 stress tensor | nLab status note (opened), news |
| 10 | 2026-12-17 | WebSearch (extended) | "every state of positive energy couples to the stress tensor" OR "stress tensor couples to every state" OR … | Only arXiv:2612.20720 and 2012.08538 |
| 11 | 2026-12-17 | WebSearch | lattice QCD "energy-momentum tensor" correlator glueball "two-glueball" threshold … | arXiv:0808.3151 (abstract), 2410.02706 (not opened) |
| 12 | 2026-12-17 | WebSearch | Borchers "On the Gap in the Spectrum of the Translations" … preprint | Index entry; paper then obtained from Springer |
| 13 | 2026-12-17 | WebSearch | "additivity of the energy-momentum spectrum" OR "additivity of the spectrum" Wightman fields … Haag II.5 | Pointers only |
| 14 | 2026-12-17 | WebSearch (extended) | massless particles imply stress tensor spin-two spectral density power law infrared lower bound "C_T" … | Nothing matching |
| 15 | 2026-12-17 | WebSearch (extended) | stress tensor Ward identity derivative of two-point function … integrated three-point function over sphere "finite-size criterion" OR "Simon-Lieb" … | JHEP12(2023)186 and others, not opened; nothing matching B |
| 16 | 2026-12-17 | WebSearch | finitely many Euclidean correlator values cannot distinguish gapped from gapless … | arXiv:2611.11534 (opened), 2601.22272/3 (abstracts) |
| 17 | 2026-12-17 | WebSearch | Greenberg "Heisenberg fields which vanish on domains of momentum space" Robinson … | Secondary mentions only |
| 18 | 2026-12-17 | WebSearch | Swieca 1976 "Charge screening and mass spectrum" theorem statement … | Secondary mentions only |
| 19 | 2026-12-17 | WebFetch | projecteuclid.org …/cmp/1103860087.pdf; projecteuclid.org/euclid.cmp/1103840121 | Empty page (bot protection). ACCESS FAILURE |
| 20 | 2026-12-17 | WebFetch | jaswieca.if.uff.br … Swieca_CommMathPhys_5_1967-330.pdf | DNS failure |
| 21 | 2026-12-17 | WebFetch (3-step) | idp.springer.com → link.springer.com/content/pdf/10.1007/s00023-002-8609-6.pdf | PDF obtained, text extracted with `pdftotext`, read |
| 22 | 2026-12-17 | WebFetch (3-step) | same route for 10.1007/BF01607951, BF01609406, BF01773346 | Redirected to article page (paywall). ACCESS FAILURE |
| 23 | 2026-12-17 | WebFetch | research.draconitic.com/paper/etk5525y0yhp9 | HTTP 530; paper then taken from arXiv |
| 24 | 2026-12-17 | WebFetch | hexagonmath.org/2611.00543v1; zenodo.org/records/24117822 | Tool summaries only |
| 25 | 2026-12-17 | curl | arxiv.org/pdf/{1912.08940, 2012.08538, 2212.03917, 2612.06189, 0712.0371, math-ph/0002040, 2309.04472, 0912.2013, hep-th/9511023, 2612.20720v1, 1011.0138, 2511.08560, 2211.03819, 1412.2970, 1112.4900, 1502.03050, 2611.11534, 2612.00046} | All retrieved; `pdftotext -layout`; math-ph/0002040 not read |
| 26 | 2026-12-17 | curl | www-library.desy.de/preparch/desy/1966/desy66-038.pdf; inspirehep.net/files/34eb1db0…; hrcak.srce.hr/file/477001; ncatlab.org/nlab/files/YM-Mass-Gap-Status_2026-11-30.pdf; andrea-cappelli.github.io/…/cfl.pdf | Ezawa–Swieca scan read as images (pp. 1–8); BDLR scan pp. 1–3; Borchers 1985 text; nLab note; CFL download corrupt |
| 27 | 2026-12-17 | curl | archive.org/wayback/available and web.archive.org/cdx for Project Euclid URLs | Snapshot was the bot-block page; CDX "temporarily offline". ACCESS FAILURE |
| 28 | 2026-12-17 | `insp.py` | `title "Spontaneous breakdown of symmetries and zero-mass states"`; `title "Charge screening and mass spectrum"`; `t "energy-momentum tensor" and t "mass gap"` (0 hits); `a Lopuszanski and t "energy-momentum tensor"`; titles of Buchholz–Fredenhagen 1982, Requardt 1976, Borchers–Buchholz 1985, CFL 1991, Buchholz 1994 | Records and abstracts |
| 29 | 2026-12-17 | `insp.py` | `refersto:recid:50989` (52); `refersto:recid:7318` (23); `refersto:recid:840188` (9); `refersto:recid:1836856` (42) | Titles inspected |
| 30 | 2026-12-17 | `insp.py` | `abstracts.value:"energy-momentum tensor" and abstracts.value:"mass gap" and abstracts.value:"spectrum condition"` (0); `…"stress tensor"…"mass gap"…"two-particle"` (1: Karateev); `…"energy-momentum tensor"…"Jost-Lehmann-Dyson"` (0); `…"stress tensor"…"massless"…"spectral density"…"lower bound"` (0) | As stated |
| 31 | 2026-12-17 | `insp.py` | `refersto:arxiv:0912.2013`, `refersto:arxiv:2012.08538 and (…)` | Malformed (returned unrelated recent records); incidentally surfaced arXiv:2612.00046 |
| 32 | 2026-12-17 | `arx.py` | `abs:"stress tensor" AND abs:"mass gap" AND abs:Wightman` (0); `abs:"energy-momentum tensor" AND abs:"mass gap" AND (abs:axiomatic OR abs:Wightman OR abs:"algebraic quantum field theory")` (1: Verch math-ph/9904036, not opened); `all:"Jost-Lehmann-Dyson"` (6); `abs:"stress tensor" AND abs:"mass gap" AND abs:"spectral"` (1); stress/Yang–Mills/mass gap/rigorous (0) | As stated |
| 33 | 2026-12-17 | `arx.py` | `abs:"Yang-Mills" AND abs:"mass gap" AND submittedDate:[202601010000 TO 202612172359]` (18); `ti:"Chiral Ring" AND ti:"Mass Gap"`; `abs:"stress tensor" AND abs:"spectral gap" AND abs:"Ward identity"`; `abs:"stress tensor" AND abs:"spectral gap" AND abs:"vacuum sector"` | Last three return only arXiv:2612.20720 |
| 34 | 2026-12-17 | `oalex.py` | "energy-momentum tensor mass gap spectrum locality Jost-Lehmann-Dyson" (31); "stress tensor two-point function threshold twice lightest mass spectral condition axiomatic" (22); "energy-momentum tensor local charge time translations mass gap vacuum axiomatic quantum field theory Goldstone" (178); "stress tensor Ward identity spectral gap vacuum sector", from 2025 (544) | First page of each inspected; surfaced Smith, Wang, arXiv:2612.00234 (abstract read, unrelated) |
| 35 | 2026-12-17 | Semantic Scholar | paper and citations for DOI 10.1007/s00023-002-8609-6 (OK); three keyword searches via `s2.py` | Keyword searches failed with HTTP 429 |
| 36 | 2026-12-17 | zbMATH API | three `search_string` queries on energy-momentum tensor / mass gap / JLD / Wightman | "No results found"; I am not sure the query syntax was accepted |
| 37 | 2026-12-17 | Crossref, OpenAlex | DOI lookups for 10.1007/BF01607951, BF01773346, BF01609406, BF01208370, s00023-002-8609-6 | Bibliographic data |
| 38 | 2026-12-17 | Zenodo API | records 24094978, 24648417 | Descriptions read |
| 39 | 2026-12-17 | local `grep` | `2612.20720`, "chiral ring", "Kai Xu", "Swieca", "Goldstone", "Ezawa" in `ym/`; "mass gap" in `~/.cache/ym-research/continuum.txt` | Project does not cite Xu; cites KRS, BDL, Morchio–Strocchi, Borchers 2002, Bros–Epstein; external manuscript proposes no criterion |

### Coverage limits

- Project Euclid blocked automated access, and its Wayback snapshot was the block page. Old Communications in Mathematical Physics papers (KRS 1966, Łopuszański 1974, Requardt 1976, Fredenhagen 1981, Buchholz–Fredenhagen 1982, Borchers–Buchholz 1985, DHR) were therefore not opened. Springer served only Borchers 2002; Physical Review D and Nuclear Physics B papers were not attempted beyond abstracts. I did not attempt to defeat the access controls.
- Books (Haag, Streater–Wightman, Jost, Bogoliubov et al., Strocchi) were not available. A remark equivalent to D in a textbook or lecture note would not have been found by my searches.
- Semantic Scholar keyword search was rate-limited; zbMATH returned nothing and I am not certain its syntax was right; Google Scholar and MathSciNet were not available. No full-text search of the pre-arXiv literature was possible, so the negative result for D rests on title/abstract search, two citation traces and reading of the closest papers.
- Forward citations were inspected by title only.
- For TF and B the search was shallow (a few queries each). For C I did not open Cappelli–Friedan–Latorre.
- viXra, ai.viXra, AIRR and GitHub were reached only through general web search; I did not enumerate them. Of the 2026 self-published manuscripts only those named above were looked at, most by record or tool summary.
- Xu's preprint was read in the sections named; Appendices A–C were not read.

## L2. Four-dimensional Wilson lattice gauge theory at weak coupling

Full report with result-by-result comparisons: [literature/L2-wilson-weak-coupling.md](literature/L2-wilson-weak-coupling.md).

### Bibliography (verified entries only)

Opened in full text (the cited statements were read):

1. S. Chatterjee, The leading term of the Yang–Mills free energy, arXiv:1602.01222v6 (comment: to appear in J. Funct. Anal.).
2. S. Chatterjee, Yang–Mills for probabilists, arXiv:1803.01950 (Problems 4.1, 5.1, 5.2 and §6 read; none concerns the results of this track).
3. S. Chatterjee, A scaling limit of SU(2) lattice Yang–Mills–Higgs theory, arXiv:2401.10507v4; Prob. Math. Phys. 7 (2026) 339–381.
4. S. Chatterjee, A probabilistic mechanism for quark confinement, arXiv:2006.16229v5.
5. F. Rajasekaran, O. Yakir, Y. Zhou, Gaussian limits of lattice Higgs models with complete symmetry breaking, arXiv:2603.24555v1.
6. C. Brennecke, On the Leading Order Term of the Lattice Yang-Mills Free Energy, arXiv:2511.07297v2 (comment: to appear in J. Stat. Phys.).
7. T. Misumi, Glueball bound state and mass gap at weak coupling in SU(2) lattice gauge theory on R²×T² with 't Hooft flux, arXiv:2612.00849v1.
8. A. Mihajlovic, SU(2) Yang-Mills: Spectral Bounds, Vacuum Concentration, and Criteria for the Continuum Limit, arXiv:2611.11534v1.
9. P. A. Faria da Veiga, M. O'Carroll, On Yang-Mills Stability Bounds and Plaquette Field Generating Function, arXiv:2205.07376v2 (INSPIRE: Rept. Math. Phys. 95 (2025) 303).
10. C. Garban, A. Sepúlveda, Improved spin-wave estimate for Wilson loops in U(1) lattice gauge theory, arXiv:2107.04021v2.
11. T. Tlas, A Concentration of Measure Phenomenon in Lattice Yang-Mills, arXiv:2603.25236v1.
12. D. Bhattacharjee, U. Bhattacharya, J. M. Lockwood, Mass Gap of Four-Dimensional Lattice Yang–Mills Theory for Every Compact Simple Group, 30 Oct 2026, https://github.com/creelie/4Y-M/tree/v4.19.0 , doi:10.5281/zenodo.23821221.
13. D. Bhattacharjee, U. Bhattacharya, J. M. Lockwood, T. Romanov, One Cube Estimate Implies the Yang–Mills Mass Gap, Hexagon 2610.00341v7, 4 Nov 2026, https://hexagonmath.org/pdf/2610.00341v7 .
14. D. Bhattacharjee, U. Bhattacharya, J. M. Lockwood, T. Romanov, I. J. Sessford, S. Singha Roy, Lattice Yang–Mills at Weak Coupling, doi:10.20944/preprints202611.1282.v2 (20 Nov 2026); v1 (12 Nov) and v3 (26 Nov) of the same record under other titles were also opened.
15. Same six authors, The Yang–Mills Mass Gap from One Bound at One Scale, PDF dated 13 Nov 2026, https://github.com/creelie/4Y-M/blob/paper/papers/4Y-MPaper.pdf .
16. A. Phillips, D. Stone, Lattice gauge fields, principal bundles and the calculation of topological charge, Commun. Math. Phys. 103 (1986) 599–636 (pp. 599–602 read).
17. R. Caniato, D. Parise, Almost minimizing Yang–Mills fields: log-epiperimetric inequality, non-concentration, and uniqueness of tangents, arXiv:2410.15540v3.
18. M. Petrache, T. Rivière, Global gauges and global extensions in optimal spaces, Anal. PDE 7 (2014) 1851–1899, arXiv:1302.5659 (theorem list via ar5iv, summarised by the fetch tool).
19. M. García Pérez, A. González-Arroyo, J. Snippe, P. van Baal, Instantons from over-improved cooling, Nucl. Phys. B413 (1994) 535–552, arXiv:hep-lat/9309009.
20. P. Hernández, R. Sundrum, Interpolation of non-abelian lattice gauge fields, Nucl. Phys. B472 (1996) 334–348, arXiv:hep-lat/9602017.
21. E. Witten, A Note On Lattice Definition of Gauge Theories With Chiral Fermions, arXiv:2611.05051v2.
22. M. Lüscher, Abelian chiral gauge theories on the lattice with exact gauge invariance, arXiv:hep-lat/9811032v2.
23. F. Karsch, Lattice QCD at high temperature and density, arXiv:hep-lat/0106019.

Abstract only (publisher or arXiv abstract seen in this session):

24. M. Lüscher, Commun. Math. Phys. 85 (1982) 39–48, doi:10.1007/BF02029132.
25. T. Bałaban, Commun. Math. Phys. 95 (1984) 17–40, doi:10.1007/BF01215753; 96 (1984) 223–250, doi:10.1007/BF01240221; 98 (1985) 17–51, doi:10.1007/BF01211042; 99 (1985) 75–102, doi:10.1007/BF01466594; 99 (1985) 389–434, doi:10.1007/BF01240355; 102 (1985) 255–275, doi:10.1007/BF01229380; 102 (1985) 277–309, doi:10.1007/BF01229381; 109 (1987) 249–301, doi:10.1007/BF01215223.
26. K. Uhlenbeck, Commun. Math. Phys. 83 (1982) 11–29, doi:10.1007/BF01947068; 83 (1982) 31–42, doi:10.1007/BF01947069.
27. T. Tao, G. Tian, A singularity removal theorem for Yang–Mills fields in higher dimensions, arXiv:math/0209352.
28. B. Driver, Commun. Math. Phys. 110 (1987) 479–501, doi:10.1007/BF01212424. L. Gross, Commun. Math. Phys. 92 (1983) 137–162, doi:10.1007/BF01210842.
29. C. Borgs, E. Seiler, Commun. Math. Phys. 91 (1983) 329–380, doi:10.1007/BF01208780. C. Borgs, Commun. Math. Phys. 96 (1984) 251–284, doi:10.1007/BF01240222.
30. J. Fröhlich, T. Spencer, Commun. Math. Phys. 83 (1982) 411–454, doi:10.1007/BF01213610. J. Fröhlich, B. Simon, T. Spencer, Commun. Math. Phys. 50 (1976) 79–95, doi:10.1007/BF01608557.
31. J. Bricmont, J.-R. Fontaine, J. L. Lebowitz, E. H. Lieb, T. Spencer, Commun. Math. Phys. 78 (1981) 545–566, doi:10.1007/BF02046764.
32. T. Isobe, A. Marini, Calc. Var. 5 (1997) 345–358, doi:10.1007/s005260050070.
33. G. 't Hooft, Commun. Math. Phys. 81 (1981) 267–275, doi:10.1007/BF01208900.
34. M. Creutz, Ann. Phys. 326 (2011) 911–925, arXiv:1007.5502. J. Greensite, Š. Olejník, arXiv:hep-lat/0209138. B. Beinlich, F. Karsch, E. Laermann, Nucl. Phys. B462 (1996) 415–436, arXiv:hep-lat/9510031. H. Shen, arXiv:2611.39042.

### Unverified leads

Recalled from training or seen only as a bibliographic record or search snippet; not used as evidence above.

- S. Luckhaus, Partial Hölder continuity for minima of certain energies among maps into a Riemannian manifold (1988); R. Schoen, K. Uhlenbeck, A regularity theory for harmonic maps (1982); R. Hardt, F.-H. Lin, Comm. Pure Appl. Math. 40 (1987) 555–588 (Crossref record seen): extension lemmas for energy minimizers; the simply connected target hypothesis in Hardt–Lin is the natural analogue of the project's hypothesis on G.
- H. Federer, W. Fleming (deformation theorem); M. Gromov, Filling Riemannian manifolds (1983): the isoperimetric exponent (d−1)/d that reappears as 3/4.
- M. Petrache, T. Rivière, The resolution of the Yang-Mills Plateau problem in super-critical dimensions, arXiv:1306.2010 (arXiv listing seen; cited by the project).
- G. Mack, V. Petkova, Ann. Phys. 123 (1979) 442–467 (Crossref record seen); J. Fröhlich, R. Israel, E. Lieb, B. Simon (chessboard estimates): suppression of bad plaquettes at weak coupling under periodic b.c.
- E. Seiler, Phys. Rev. D 18 (1978) 482 (abstract snippet seen); B. Simon, L. Yaffe (1982): mean-level bounds on rectangular Wilson loops.
- D. Brydges, J. Fröhlich, E. Seiler, Ann. Phys. 121 (1979) 227–284 (Crossref record seen): lattice diamagnetic inequality.
- C. Bachas, R. Dashen: center vortices as local minima of the Wilson action (known to me only through the Greensite–Olejník abstract and a search snippet).
- I. Halliday, A. Schwimmer, Phys. Lett. B 101 (1981) 327 (Crossref record seen); A. Coste, A. González-Arroyo, J. Jurkiewicz, C. Korthals Altes (1985) on zero-momentum "toron" modes with β^{−1/4} amplitudes.
- J. Engels, F. Karsch, H. Satz, Nucl. Phys. B205 (1982) 239–252 (Crossref record and a search-result abstract snippet seen).
- "Kunz–Zumbach" on two-dimensional gauge theories: a Crossref query found nothing; I could not identify the paper.
- E. Carlen, D. Cordero-Erausquin, arXiv:0710.0870 (cited by the project for Gaussian entropy subadditivity; not opened by me).
- M. Faizal, A. Shabir, arXiv:2606.19362 (abstract only); ai.viXra items 2602.0033, 2602.0041, 2602.0085, 2602.0087 and AIRR paper ARR-2026-5FCQWZC9RM9TF9DV (search summaries only): 2026 manuscripts on mass-gap programmes; I did not open them and cannot say whether they contain statements overlapping this track.
- Bianchetti, Danesh (family names as given by Crossref), "Energy Minimization and a Yang-Mills Gap Theorem", J. Appl. Math. Phys. (2026), doi:10.4236/jamp.2026.147125 (Crossref title only; listed by Semantic Scholar as citing Chatterjee 2016).
- D. Bhattacharjee et al., Zenodo records 23729004, 24044466, 24055064 (metadata of two of them read; other versions of the manuscripts already listed).

### Search log

Helper scripts (all run; outputs summarised in the rows): `ym/external-review/fable/scripts/L2/arxiv_q.py`, `arxiv_abs.py`, `getpdf.sh`, `crossref_q.py`, `inspire_q.py`, `s2_cites.py`, `springer_abs.py`. All on 17 December 2026.

| # | Tool/engine | Query or URL | Outcome |
| --- | --- | --- | --- |
| A1 | arXiv API | all:"lattice Yang-Mills" AND all:"weak coupling" | 7 hits; none on point |
| A2 | arXiv API | all:"lattice gauge" AND all:"weak coupling" AND (cat:math.PR OR cat:math-ph) | 11 hits; found Misumi 2612.00849, Chatterjee 1602.01222, finite-group papers |
| A3 | arXiv API | all:"lattice gauge" AND all:"Gaussian" AND all:"total variation" | 0 hits |
| A4 | arXiv API | all:"lattice Yang-Mills" AND all:"scaling limit" | 3 hits; found 2603.24555, 2401.10507 |
| A5 | arXiv API | all:"Wilson action" AND all:"minimizer" | 9 hits; none relevant |
| A6 | arXiv API | all:"lattice gauge" AND all:"Uhlenbeck" | 0 hits |
| A7 | arXiv API | all:"lattice gauge" AND cat:math.PR, 2025-01-01 to 2026-12-17 | 14 hits; titles inspected |
| A8 | arXiv API | all:"Yang-Mills" AND cat:math.PR, same dates | 29 hits; titles inspected; opened Shen 2611.39042 (abstract), Brennecke |
| A9 | arXiv API | (lattice gauge OR lattice Yang-Mills) AND (math-ph OR math.AP OR math.DG OR math.FA), same dates | 53 hits; titles inspected; found Tlas 2603.25236 |
| A10 | arXiv API | au:Garban AND au:Sepulveda | found 2107.04021 |
| A11 | arXiv API | all:"spin-wave" AND all:"lattice gauge" | 4 hits |
| A12 | arXiv API | au:Chatterjee_Sourav AND (Yang-Mills OR gauge) | 11 hits |
| A13 | arXiv API | au:Cao_Sky | 16 hits; none on weak-coupling continuous groups |
| A14 | arXiv API | all:"lattice gauge" AND all:"arbitrary boundary conditions" | 3 hits; Chatterjee 2006.16229 relevant |
| A15 | arXiv API | "lattice gauge" AND "boundary conditions" AND "uniformly" AND "weak coupling" | 0 hits |
| A16 | arXiv API | "lattice gauge" AND "Gaussian" AND "weak coupling" | 4 hits; none relevant |
| A17 | arXiv API | discrete AND Yang-Mills AND (epsilon-regularity OR Uhlenbeck gauge OR Coulomb gauge), math cats | 0 hits |
| A18 | arXiv API | "lattice gauge" AND (Coulomb gauge OR Landau gauge), math cats | 1 hit; irrelevant |
| A19 | arXiv API | Yang-Mills AND "Plateau problem" | 4 hits; Petrache–Rivière |
| A20 | arXiv API | Yang-Mills AND "almost minimizer" | 1 hit; Caniato–Parise (opened) |
| A21 | arXiv API | Yang-Mills AND minimizer AND extension (math.AP/DG) | 2 hits; irrelevant |
| A22 | arXiv API | lattice AND Yang-Mills AND minimizers (math cats) | 8 hits; FdV–O'C; nothing on ground states |
| A23 | arXiv API | "simplicial gauge theory" OR (lattice gauge theory AND convergence AND math.NA) | HTTP 429; not rerun |
| A24 | arXiv API | au:Petrache AND au:Riviere | HTTP 429 twice; not rerun |
| A25 | arXiv API | (ti:"Yang-Mills" OR ti:"lattice gauge") AND (abs:"weak coupling" OR "large beta" OR Gaussian), 2026 | 29 hits; titles inspected; opened abstract of 2610.33874 (irrelevant) |
| A26 | arXiv API | "Wilson action" AND (local minima OR local minimum OR classical solutions), hep-lat | 2 hits; Greensite–Olejník |
| A27 | arXiv API | "Stefan-Boltzmann" AND (math-ph OR math.PR) AND (lattice OR gauge) | 0 hits |
| A28 | arXiv API | (lattice gauge OR lattice Yang-Mills) AND "Gaussian domination" | 0 hits |
| A29 | arXiv API | same AND "infrared bound" | 0 hits |
| A30 | arXiv API (id_list) and PDF download + pdftotext | 1602.01222, 1803.01950, 2401.10507, 2603.24555, 2511.07297, 2603.25236, 2107.04021, 2006.16229, 2611.11534, 2612.00849, 2606.19362, 2205.07376, 2410.15540, hep-lat/9309009, hep-lat/9602017, 2611.05051, hep-lat/0106019, hep-lat/9811032; abstracts only for 2611.39042, math/0209352, 1808.09196, 2111.12813, 2006.04987, 2201.03487, 2001.05627, 2202.10375, 2001.07453, hep-lat/0001009, 1007.5502, hep-lat/9510031, hep-lat/0209138, 2610.33874, 2612.00046, 2509.03513 | all retrieved; 2606.19362 downloaded but only its abstract read |
| W1 | WebSearch (extended) | nonabelian lattice gauge theory weak coupling "total variation" Gaussian limit "lattice Maxwell" plaquette fluctuations pure Yang-Mills theorem | led to Misumi Lemma 9 |
| W2 | WebSearch (extended) | lattice Yang-Mills weak coupling plaquette bound "uniform in boundary conditions" OR "arbitrary boundary conditions" SU(N) four dimensions rigorous | led to Mihajlovic 2611.11534, Zenodo 23729004, FdV–O'C |
| W3 | WebSearch (extended) | Wilson action lattice gauge "ground states" infinite lattice flat connections minimizers "finite modifications" OR "local perturbations" simply connected theorem | nothing on point |
| W4 | WebSearch (extended) | rigorous "Stefan-Boltzmann" lattice gauge theory weak coupling free energy theorem "transfer matrix" trace Wilson action SU(N) proof finite temperature free gluon gas mathematical | only numerical/perturbative items and Brennecke |
| W5 | WebSearch (extended) | lattice gauge field extension from boundary small plaquettes "simply connected" interpolation filling lemma action bound "Luckhaus" OR "Uhlenbeck" discrete Yang-Mills minimizer regularity lattice epsilon-regularity | led to Zenodo 23821221 (Lemma 132), Witten 2611.05051, Hernández–Sundrum |
| W6 | WebSearch (standard) | instanton "falls through the lattice" Wilson action no stable instanton minimal action lattice "dislocations" absolute minimum Wilson action fixed boundary cooling theorem | led to hep-lat/9309009, Creutz 1007.5502 |
| W7 | WebSearch (extended) | 2026 preprint lattice Yang-Mills Wilson measure "arbitrary boundary" OR "every exterior" plaquette "sub-Gaussian" OR "moment bound" weak coupling simply connected "n^{-2}" OR "thermal scale" beta^{1/4} | led to the Preprints.org v2 download link, Zenodo 24044466/24055064 |
| W8 | WebSearch (extended) | viXra OR "ai.vixra" OR "airr.science" OR "hexagonmath" 2026 lattice Yang-Mills weak coupling "Gaussian limit" OR "Maxwell limit" OR "flat ground states" OR "plaquette moments" Wilson action | Zenodo items on other topics; nothing on point |
| W9 | WebSearch (extended) | "Wilson action" "ground state" configurations infinite lattice Z^4 "locally minimizing" OR "minimizing against" OR "DLR ground state" gauge "SO(3)" OR "U(1)" nonflat "constant field strength" stable lattice classical ground states gauge theory theorem | pointer to Greensite review (Bachas–Dashen); nothing on point |
| W10 | WebSearch (standard) | Petrache Rivière "Global gauges and global extensions in optimal spaces" abstract extension of connections boundary controlled norm | bibliographic details; then ar5iv fetched |
| W11 | WebSearch (standard) | Engels Karsch Satz "Finite size effects in Euclidean lattice thermodynamics for non-interacting Bose and Fermi systems" lattice Stefan-Boltzmann gluon gas energy density N_tau corrections | bibliographic record and abstract snippet only |
| W12 | WebSearch (standard) | Borgs Seiler "Lattice Yang-Mills theory at nonzero temperature and the confinement problem" infrared bounds Gaussian domination Polyakov loop deconfinement abstract | abstract confirmed later on Springer |
| W13 | WebSearch (extended) | classical O(3) Heisenberg model lattice Z^2 "ground state configurations" all constant OR "ferromagnetic" theorem "local perturbations" no nonconstant ground states "lattice" instanton shrinks "topological charge" not conserved rigorous | no analogous spin-model theorem found |
| W14 | WebSearch (extended) | "lattice gauge" "relative entropy" OR "local limit" OR "total variation" Gaussian "spin wave" low temperature continuous symmetry "uniform in boundary conditions" XY OR "O(N)" gradient Gibbs measure local Gaussian approximation theorem | only BFLLS 1981 |
| W15 | WebSearch (standard) | "Energy Minimization and a Yang-Mills Gap Theorem" Bianchetti Danesh Journal of Applied Mathematics and Physics 2026 abstract | not found; remains an unverified lead |
| W16 | WebSearch (standard) | Seiler "Upper bound on the color-confining potential" 1978 Wilson loop lower bound chessboard; Simon Yaffe "Rigorous perimeter law upper bound on Wilson loops" 1982 abstract | Seiler abstract snippet only; Simon–Yaffe not found |
| W17 | WebSearch (standard; domains vixra.org, ai.vixra.org, rxiv.org, airr.science) | lattice Yang-Mills Wilson action weak coupling plaquette bound Gaussian mass gap 2026 | ai.viXra and AIRR manuscripts on log-Sobolev/Bałaban programmes; search summaries only, not opened |
| F1 | WebFetch | arxiv.org/abs/2603.25236, /2603.24555, /2511.07297, /2612.00849, /2410.15540 | metadata; abstracts then taken from the arXiv API |
| F2 | WebFetch and curl | projecteuclid.org (Lüscher 1982 full page and download link) | empty/blocked (bot protection) |
| F3 | WebFetch + Read (PDF pages 1–4) | web.mit.edu/~avp/Public/topology/1104114860.pdf | Phillips–Stone scan read |
| F4 | WebFetch | ar5iv.labs.arxiv.org/html/1302.5659 | theorem list of Petrache–Rivière 2014 (first 100 000 characters) |
| F5 | WebFetch and curl | preprints.org/manuscript/202611.1282/v2 (HTML) | blocked; PDFs obtained from the `download_pub` links for v1, v2, v3 |
| C1 | Crossref API | title/author queries for Lüscher 1982; Bałaban (five papers); Uhlenbeck (two); Driver; Gross; Borgs–Seiler; Fröhlich–Spencer; Bricmont et al.; Borgs 1984; "Kunz Zumbach lattice gauge theory two dimensions" (no match); Mack–Petkova; Fröhlich–Simon–Spencer; Pugh–Teper; Engels–Karsch–Satz; Isobe–Marini; Brydges–Fröhlich–Seiler; Luckhaus (no match); Hardt–Lin; 't Hooft 1981; Halliday–Schwimmer; Bachas–Dashen (no match); DOI lookups 10.20944/preprints202611.1282.v2 and 10.4236/jamp.2026.147125 | DOIs and bibliographic data |
| C2 | Springer pages (curl) | abstracts for DOIs 10.1007/BF02029132, BF01466594, BF01229381, BF01215753, BF01240221, BF01240355, BF01211042, BF01208780, BF01212424, BF01210842, BF01213610, BF01947069, BF01947068, BF02046764, BF01229380, BF01215223, s005260050070, BF01240222, BF01608557, BF01208500, BF01208900 | all abstracts retrieved |
| I1 | INSPIRE API | "a Balaban, T and t gauge" (15 records); "arxiv:1602.01222", "arxiv:2401.10507", "arxiv:2205.07376" (record lookups); "refersto:arxiv:…" | the refersto syntax returned the whole database and was discarded |
| S1 | Semantic Scholar API | DOI lookups for three classics (all closed access); citations of arXiv:1602.01222 (20), arXiv:2401.10507 (7), arXiv:2205.07376 (3), DOI:10.1007/BF01229381 (36), arXiv:2107.04021 (14) | titles inspected; citations of 2511.07297 and 2603.24555 returned nothing (rate limit) |
| Z1 | Zenodo API | records 23821221, 23729004, 24055064 | metadata and descriptions read |
| G1 | GitHub (MCP and raw) | `creelie/4Y-M`: root listing, tags, trees at v4.19.0, v4.47.1, v5.0.0; README at v4.19.0 and v5.3.0; `strong-coupling/forest/main.tex` and `main.pdf` at v4.19.0; `papers/4Y-MPaper.pdf` at v5.0.0 and on branch `paper` | read as stated above |
| G2 | GitHub repository search | Yang-Mills lattice "weak coupling" Wilson plaquette boundary proof pushed:>2026-06-01 | 0 results |
| H1 | curl | hexagonmath.org/pdf/2610.00341v7 | PDF text read (Lemmas 390–391, Props 392, 394, 397, Cor 395) |
| D1 | curl | hdl.handle.net/2027.42/46461 (Deep Blue copy of Bałaban's variational paper); Wayback availability for Project Euclid PDFs | blocked / not archived |
| L1 | local grep | project files for Bhattacharjee, hexagonmath, Misumi, Rajasekaran, Mihajlovic, "Theorem 34", "Lemma 390/391", Isobe, Luckhaus, Caniato, Petrache, Borgs, Karsch, 2401.10507 | used for the omissions section |

### Coverage limits

- Project Euclid and the Michigan repository refused automated access, so Lüscher 1982, all of Bałaban's papers, Uhlenbeck's two papers, Driver, Gross, Borgs–Seiler, Borgs, Fröhlich–Spencer and Bricmont et al. were seen as abstracts only. In particular I did not read the theorems of Bałaban's "regular configurations" and "variational problem" papers; a statement there closer to DF or WC than the abstracts suggest cannot be excluded.
- Federbush's phase-cell papers, Magnen–Rivasseau–Sénéor, Bałaban's large-field papers (1989), and Seiler's lecture notes were not searched or opened.
- The Bhattacharjee et al. manuscripts exist in many versions (GitHub tags v4.19.0 to v5.3.0, Hexagon v7, Preprints.org v1–v4, several Zenodo records). I opened six versions and searched them by keyword; I did not read them through (the largest is over 3 MB of text). Preprints.org v4 was not obtained. Statements overlapping this track in versions or sections I did not open are possible.
- viXra, ai.viXra, AIRR and rxiv were covered by one domain-restricted web search and one general search; their manuscripts were not opened. GitHub was covered by one repository search (no results) and the one repository named above.
- zbMATH and MathSciNet were not queried. INSPIRE's `refersto` query failed; forward citations rely on Semantic Scholar, which was rate-limited and whose coverage of 2026 preprints is thin.
- The arXiv API rate-limited two queries (A23, A24), which were not rerun.
- Theorem numbers for the 30 October 2026 manuscript are taken from its PDF at tag v4.19.0 (Theorem 124, Lemmas 131, 132, Proposition 133, Remark 134).
- I did not audit the correctness of any external manuscript. Absence of prior work in these searches is evidence of possible novelty, not proof.

## L3. Random covariant Laplacians: Green-kernel decay and Lifshitz tails

Full report with result-by-result comparisons: [literature/L3-covariant-laplacian.md](literature/L3-covariant-laplacian.md).

### Bibliography (verified entries only)

Unmarked entries: text downloaded and the passages cited in this report read (not necessarily the whole
paper). [A]: abstract or metadata only.

* Adhikari, A., Cao, S., Correlation decay for finite lattice gauge theories at weak coupling, arXiv:2202.10375. [A]
* Altland, A., Simons, B. D., Field theory of the random flux model, J. Phys. A 32 (1999) L353, arXiv:cond-mat/9811134. [A]
* Bałaban, T., Imbrie, J., Jaffe, A., Renormalization of the Higgs model: minimizers, propagators and the stability of mean field theory, Commun. Math. Phys. 97 (1985) 299, DOI 10.1007/BF01206191. [A]
* Bandeira, A. S., Singer, A., Spielman, D. A., A Cheeger inequality for the graph connection Laplacian, arXiv:1204.3873.
* Bhattacharjee, D., et al., Lattice Yang–Mills at weak coupling, Preprints.org (20 Nov 2026), DOI 10.20944/preprints202611.1282.v2. (title page and keyword scan)
* Biskup, M., König, W., Long-time tails in the parabolic Anderson model with bounded potential, Ann. Probab. 29 (2001) 636–682, arXiv:math-ph/0004014. [A]
* Boumaza, H., Najar, H., Lifshitz tails for matrix-valued Anderson models, arXiv:1111.3121. [A]
* Brydges, D., Fröhlich, J., Seiler, E., On the construction of quantized gauge fields. I. General results, Ann. Phys. 121 (1979) 227–284, DOI 10.1016/0003-4916(79)90098-8. [A; theorem numbers via Chandra–Chevyrev]
* Brydges, D., Fröhlich, J., Seiler, E., Diamagnetic and critical properties of Higgs lattice gauge theories, Nucl. Phys. B 152 (1979) 521, DOI 10.1016/0550-3213(79)90095-6. [A]
* Capitani, S., Lattice perturbation theory, Phys. Rep. 382 (2003) 113–302, arXiv:hep-lat/0211036.
* Chandra, A., Chevyrev, I., Gauge field marginal of an Abelian Higgs model, arXiv:2207.05443.
* Chatterjee, S., A scaling limit of SU(2) lattice Yang–Mills–Higgs theory, Prob. Math. Phys. 7 (2026) 339–381, arXiv:2401.10507. [A]
* Csikor, F., Fodor, Z., Heitger, J., Perturbative and non-perturbative studies of the SU(2)-Higgs model on lattices with asymmetric lattice spacings, Phys. Rev. D 58 (1998) 094504, arXiv:hep-lat/9804026.
* David, G., Gloria, A., Mayboroda, S., The landscape function on R^d, arXiv:2307.11182.
* de Forcrand, Ph., Localization properties of fermions and bosons, arXiv:hep-lat/0611034.
* Dybalski, W., Stottmeister, A., Tanimoto, Y., Lattice Green functions for pedestrians: exponential decay, Rev. Math. Phys. 36 (2024) 2430005, DOI 10.1142/S0129055X2430005X. (first page)
* Erdős, L., Lifschitz tail in a magnetic field: coexistence of classical and quantum behavior in the borderline case, arXiv:math-ph/0003023. [A]
* Erdős, L., Hasler, D., Wegner estimate and Anderson localization for random magnetic fields, arXiv:1012.5185; Anderson localization for random magnetic Laplacian on Z², arXiv:1101.2139; Anderson localization at band edges for random magnetic fields, arXiv:1103.3744.
* Eriksson, L., GitHub repositories `lluiseriksson/ym-multiscale-rg-gap` (created 2026-11-30) and `lluiseriksson/magnetic-laplacian-frustration-geometry` (created 2026-11-29). (README files; unrefereed; proofs not examined)
* Feldheim, O. N., Sodin, S., The umpteen operator and its Lifshitz tails, arXiv:2010.01552. [A]
* Fröhlich, J., Morchio, G., Strocchi, F., Higgs phenomenon without symmetry breaking order parameter, Nucl. Phys. B 190 (1981) 553, DOI 10.1016/0550-3213(81)90448-X. [A]
* Garban, C., Sepúlveda, A., Improved spin-wave estimate for Wilson loops in U(1) lattice gauge theory, arXiv:2107.04021.
* Ghribi, F., Hislop, P. D., Klopp, F., Localization for Schrödinger operators with random vector potentials, arXiv:0708.1774. [A]
* Greensite, J., Olejník, Š., Polikarpov, M. I., Syritsyn, S. N., Zakharov, V. I., Localized eigenmodes of covariant Laplacians in the Yang–Mills vacuum, arXiv:hep-lat/0504008.
* Greensite, J., Kovalenko, A. V., Olejník, Š., Polikarpov, M. I., Syritsyn, S. N., Zakharov, V. I., Peculiarities in the spectrum of the adjoint scalar kinetic operator in Yang–Mills theory, arXiv:hep-lat/0606008.
* Ichinose, I., Lattice Dirac fermions in a non-Abelian random gauge potential, Mod. Phys. Lett. A 17 (2002) 1355, arXiv:cond-mat/0107447. [A]
* Iida, H., Suganuma, H., Takahashi, T. T., Scalar-quark systems and chimera hadrons in SU(3)_c lattice QCD, Phys. Rev. D 75 (2007) 114503, arXiv:hep-lat/0703019.
* Kassel, A., Lévy, T., Covariant Symanzik identities, arXiv:1607.05201.
* Kennedy, T., King, C., Spontaneous symmetry breakdown in the abelian Higgs model, Commun. Math. Phys. 104 (1986) 327, DOI 10.1007/BF01211599. [A]
* Kenyon, R., Spanning forests and the vector bundle Laplacian, Ann. Probab. 39 (2011) 1983–2017, arXiv:1001.4028. [A]
* Kondo, K.-I., Order parameter for charge confinement and phase structures in the lattice U(1) gauge-Higgs model, Prog. Theor. Phys. 74 (1985) 152–169. [A]
* Kosygina, E., Mountford, T. S., Zerner, M. P. W., Lyapunov exponents of Green's functions for random potentials tending to zero, arXiv:0903.4928.
* Lepage, G. P., Mackenzie, P. B., On the viability of lattice perturbation theory, Phys. Rev. D 48 (1993) 2250, arXiv:hep-lat/9209022. [A]
* Maas, A., Accessing directly the properties of fundamental scalars in the confinement and Higgs phase, Eur. Phys. J. C 71 (2011) 1548, arXiv:1007.0729. [A]
* Mazzarello, R., Kettemann, S., Kramer, B., Tails of the density of states in a random magnetic field, Phys. Rev. B 71 (2005) 193302, arXiv:cond-mat/0412517. [A]
* Mine, T., Nomura, Y., Schrödinger operators with random δ magnetic fields, arXiv:1604.01573, DOI 10.1007/s00023-017-0559-0. [A]
* Mountford, T., Mourrat, J.-C., Lyapunov exponents of random walks in small random potential: the lower bound, arXiv:1206.6568, DOI 10.1007/s00220-013-1781-3; the upper bound, arXiv:1404.7051. [A]
* Nakamura, S., Lifshitz tail for 2D discrete Schrödinger operator with random magnetic field, Ann. Henri Poincaré 1 (2000) 823–835, DOI 10.1007/PL00001016. (preprint mp_arc 99-420 read)
* Nakamura, S., Lifshitz tail for Schrödinger operator with random magnetic field, Commun. Math. Phys. 214 (2000) 565–572, DOI 10.1007/s002200000276. (preprint mp_arc 99-488 read)
* Shen, H., Zhu, R., Zhu, X., Langevin dynamics of lattice Yang–Mills–Higgs and applications, Commun. Math. Phys. 407 (2026) 27, arXiv:2401.13299. [A]
* Simon, B., Yaffe, L. G., Rigorous perimeter law upper bound on Wilson loops, Phys. Lett. 115B (1982) 145–147, DOI 10.1016/0370-2693(82)90815-2.
* Ueki, N., Wegner estimates, Lifshitz tails, and Anderson localization for Gaussian random magnetic fields, J. Math. Phys. 57 (2016) 071502. (author-hosted manuscript read: `https://www.math.h.kyoto-u.ac.jp/users/ueki/gwgrm1.pdf`)
* Wilson, M., Curvature decay and the spectrum of the non-Abelian Laplacian on R³, arXiv:2511.03532. [A]

### Unverified leads

Bibliographic data confirmed where stated; content recalled from training or seen only in summaries.

* Bałaban, T., Regularity and decay of lattice Green's functions, Commun. Math. Phys. 89 (1983) 571–597,
  DOI 10.1007/BF01214744 (data from Semantic Scholar and Crossref). Abstract unavailable to me; a search
  summary says it treats covariant Laplacians with external gauge fields uniformly in the lattice spacing.
  Also Propagators and renormalization transformations for lattice gauge theories I, II (CMP 95, 96; 1984).
* Brydges–Fröhlich–Seiler 1979, full text: what the "mass generation mechanism" is, and "Theorem C".
* Seiler, E., Gauge theories as a problem of constructive quantum field theory and statistical mechanics,
  Lecture Notes in Physics 159 (1982): loop expansion (Thm 2.6 and Lem. 2.9 per Chandra–Chevyrev).
  Fröhlich's Cargèse 1979 lectures. A walk expansion combined with Wilson-loop bounds to give decay of
  string-dressed matter correlations may be stated there. This is the most likely place for an unnoticed
  partial precedent of CG.
* Fredenhagen–Marcu, CMP 92 (1983) 81; Barata–Fredenhagen, CMP 113 (1987) 403: charged states and
  string-dressed two-point functions in Z_2 theories.
* von Dreifus, H., Klein, A., Localization for random Schrödinger operators with correlated potentials,
  CMP 140 (1991) 133–147 (zbMATH): conditional regularity for correlated potentials.
* Kirsch–Martinelli CMP 89 (1983) 27–40; Simon, J. Stat. Phys. 38 (1985) 65–76; Sznitman's monograph (1998);
  Zerner 1998; Flury 2008; Wang 2001, 2002: cited by sources I opened, not opened themselves.
* Ueki, AHP 1 (2000) 473–498; Nakamura, Proc. Indian Acad. Sci. Math. Sci. 112 (2002) 183–187, DOI
  10.1007/BF02829649; Klopp–Nakamura–Nakano–Nomura, AHP 4 (2003) 795–811; Hislop–Klopp, JFA 195 (2002) 12–47;
  Ghribi, "Internal Lifshits tails for random magnetic Schrödinger operators" (2007); Hasler–Luckett 2013.
* Physics: Altshuler–Ioffe (1992) and Aronov–Mirlin–Wölfle (1994) on particles in random static magnetic
  fields; Wegner's gauge-invariant n-orbital model (1979); Vink–Wiese (1992) Laplacian gauge; Laine (1995)
  and Laine–Rajantie (1998) for the three-dimensional scalar mass counterterm; the references [24, 26] of
  Csikor et al. for the isotropic one-loop κ_c.
* Bourgain, "On random Schrödinger operators with random vector potential": not located under that title.
* PhilArchive NIETEO-12 (2026): "uniform non-concentration" of Wilson measures; blocked.
* The Federer–Fleming / Hardt–Lin attribution of the random-centre extension trick (from the M6 audit).

### Search log

All entries dated 2026-12-17. "WS" = WebSearch tool (std = standard, ext = extended); "arXiv" = export.arxiv.org
API via `arxiv_q.py`; "DL" = direct download with `fetch_pdf.sh`.

| # | Tool | Query or URL | Outcome |
| --- | --- | --- | --- |
| 1 | WS ext | exponential decay covariant Green function random lattice gauge field weak coupling annealed "covariant Laplacian" rigorous | Adhikari–Cao; Bałaban 1983; Dybalski et al.; cond-mat/0112202. No annealed result |
| 2 | WS ext | Lifshitz tail random magnetic field non-abelian OR "SU(2)" OR "Yang-Mills" OR "connection Laplacian" integrated density of states | Erdős 1998; Nakamura CMP; Klopp–Raikov; Kirsch–Metzger survey. Nothing non-abelian |
| 3 | WebFetch | export.arxiv.org API, two queries | Unreliable summaries (0 and 5 hits); replaced by direct API calls |
| 4 | arXiv | all:"covariant Laplacian" AND all:lattice | 8 hits; Greensite et al. (three), van der Sijs (two); rest unrelated |
| 5 | arXiv | abs:"random magnetic" AND abs:Lifshitz | 5 hits; only Ghribi–Hislop–Klopp relevant |
| 6 | arXiv | abs:"random magnetic field" AND (density of states OR Lifshitz OR Lifschitz OR Wegner), math categories | 3 hits: Erdős–Hasler |
| 7 | arXiv | abs:magnetic AND (Lifshitz/Lifschitz/Lifshits tail(s)) | 13 hits; Mine–Nomura, Klopp–Raikov, Leschke–Warzel, Erdős 2000 etc. |
| 8 | arXiv | abs:"random vector potential" | 31 hits, 30 shown; Ghribi–Hislop–Klopp; Ichinose (non-abelian Dirac); rest condensed-matter Dirac physics |
| 9 | arXiv | (connection / vector bundle / magnetic Laplacian) AND random AND (Green OR density of states OR Lifshitz OR localization) | 1 hit, unrelated |
| 10 | WS std | Simon Yaffe "Rigorous perimeter law upper bound on Wilson loops" | Indirect only; then found via rows 30 and 41 |
| 11 | WS std | Brydges Fröhlich Seiler "On the construction of quantized gauge fields. I" diamagnetic random walk | IHES links; abstract fragments |
| 12 | WS std | scalar quark lattice QCD "dynamical mass generation" Iida Suganuma Takahashi | hep-lat/0703019, hep-lat/0612019, 0809.0933 |
| 13 | WS std | Nakamura "Lifshitz tail for 2D discrete Schrödinger operator with random magnetic field" | Springer page; mp_arc 99-420 |
| 14 | WS std | Ueki "Gaussian random magnetic fields" Lifshitz tails Wegner | Author PDF; Osaka J. Math. 45 (2008) |
| 15 | WebFetch | link.springer.com PDFs and pages (PL00001016, BF01214744, chapter 978-1-4684-7571-5_5) | Redirect to login; not read |
| 16 | DL | Ueki gwgrm1.pdf; mp_arc 99-420 and 99-488 (gzipped PostScript); arXiv 1012.5185, 1103.3744, 1101.2139 | All read |
| 17 | WebFetch | faepsv.tugraz.at (Evertz–Jansen–Kastrup 1987) | Connection refused |
| 18 | DL | IHES P_78_237 (BFS I), two URLs; Project Euclid cmp/1103922931 (Bałaban 1983) | 403 "Accès protégé"; bot wall. Not read |
| 19 | DL | arXiv 1607.05201, 0903.4928, hep-lat/0504008, hep-lat/0606008, hep-lat/0703019, 2307.11182, 2107.04021, 1204.3873 | All read (relevant parts) |
| 20 | WS std | lattice scalar gauge one-loop mass counterterm "0.154933" tadpole | Not found directly |
| 21 | WS ext | Lyapunov exponent Green function random magnetic field OR "random vector potential" bottom of spectrum annealed | Mourrat; KMZ. Nothing magnetic |
| 22 | WS ext | Brydges Fröhlich Seiler 1979 "mass generation" random walk Wilson loop two-point function | Abstract only |
| 23 | WS std | "diamagnetic" lattice gauge "mass generation" Seiler random walk expansion | Chandra–Chevyrev 2207.05443 |
| 24 | DL | arXiv 2207.05443 | Read abstract, §3.3, §4 opening |
| 25 | arXiv | gauge field AND Green AND (annealed OR exponential decay), math categories | 0 hits |
| 26 | arXiv | covariant Laplacian, 2025-01-01 to 2026-12-17 | 6 hits (see CG section) |
| 27 | arXiv | Lifshitz tail(s), 2024-06-01 to 2026-12-17 | 21 hits, none magnetic or gauge |
| 28 | arXiv | (diamagnetic OR Kato inequality) AND gauge terms, 2023–2026 | 16 hits, none on Green decay |
| 29 | arXiv | (random holonomy / random connection / random gauge field) AND (Laplacian OR random walk OR Green), 2015–2026 | 10 hits, none relevant |
| 30 | INSPIRE | title "perimeter law" and a Yaffe; refersto:recid:11937 | Record 11937; 19 citing records inspected |
| 31 | INSPIRE | BFS I–III; Bałaban propagators I–II; "Regularity and decay of lattice Green" | BFS abstracts; Bałaban I–II abstracts; 1983 paper not indexed |
| 32 | WS ext | 2026 lattice Yang-Mills "covariant Laplacian" Green function exponential decay Wilson Gibbs "random walk" holonomy | Preprints.org 202611.1282; 2611.39042; 2612.06189; Zenodo items. None matching |
| 33 | WS ext | viXra / ai.vixra / preprints.org 2026 Yang-Mills "gauge-covariant Laplacian" Lifshitz annealed | Zenodo, Preprints.org, hexagonmath 2611.00543. None matching |
| 34 | WS ext | "random magnetic" OR "random gauge" Laplacian "annealed" Green decay "Wilson loop" perimeter "random walk representation" | Fröhlich–Spencer material; nothing matching |
| 35 | WebFetch + pdftotext | preprints.org manuscript download; d-nb.info/1390670554/34 | Bhattacharjee et al. (keyword scan); Dybalski–Stottmeister–Tanimoto (first page) |
| 36 | WebFetch | arxiv.org/abs/2611.39042; arxiv.org/abs/2611.11534 | Abstract summaries; unrelated |
| 37 | Crossref, Semantic Scholar | DOI 10.1007/BF01214744 | No abstract available |
| 38 | Semantic Scholar | citations of DOI 10.1007/PL00001016 | 31 records inspected; second call 429 |
| 39 | INSPIRE | refersto:recid:680284 (Greensite et al. 2005) | 38 records inspected. An earlier attempt with `refersto:arxiv:` syntax returned the whole database and was discarded |
| 40 | DL | arXiv hep-lat/0611034 (de Forcrand) | Read; only a passing mention of Laplacian modes |
| 41 | DL | math.caltech.edu/SimonPapers/153.pdf (after probing numbers 138–158) | Simon–Yaffe read in full |
| 42 | DL | arXiv hep-lat/0211036 (Capitani); hep-lat/9804026 (Csikor et al.) | Eq. (15.110); eqs. (48)–(52) |
| 43 | WS ext | Lifshitz tails "random hopping" OR "random unitary" OR "matrix-valued" OR "non-abelian" hopping lattice | Boumaza–Najar; Feldheim–Sodin; Shou–Wang–Zhang |
| 44 | WS std | Lifshitz tails correlated random potential Gibbs measure DLR mixing | Surveys only; nothing on Gibbs fields |
| 45 | WS std | "quenched" scalar propagator additive mass renormalization "critical hopping parameter" one-loop | Csikor–Fodor–Heitger; Lepage–Mackenzie |
| 46 | WS ext | "anti-concentration" OR "small ball" holonomy "lattice gauge" Wilson measure conditional density | PhilArchive NIETEO-12 (blocked); 2610.09147; 2604.16252 |
| 47 | WS ext | rigorous charged scalar two-point function lattice gauge weak coupling gauge-invariant perimeter self-energy | Kondo 1985; Barata–Fredenhagen 1987; Fredenhagen–Marcu 1983; Forsström 2401.09163 |
| 48 | WS ext | arXiv 2026 "lattice Yang-Mills" covariant / vector bundle / connection Laplacian random Green weak coupling | Eriksson GitHub repository; 2611.11534 |
| 49 | WS ext | arXiv 2025 2026 "random magnetic" Schrödinger / "magnetic Laplacian" lattice Lifshitz higher dimension | Nothing new |
| 50 | curl | raw.githubusercontent.com and api.github.com for the two Eriksson repositories | READMEs read; creation dates 2026-11-29 and 2026-11-30 |
| 51 | arXiv | lattice gauge ∧ (Laplacian ∨ Green ∨ random walk), math.PR/math-ph, 2025–2026 | First attempts 429; later 2 hits, unrelated |
| 52 | arXiv | magnetic ∧ random, math categories, 2023–2026; ti:"Lyapunov exponents of random walks in small random potential"; gauge ∧ (Anderson localization ∨ Lifshitz ∨ IDS) 2018–2026 | 3 unrelated; Mountford–Mourrat (2); 48 hits, 40 shown, none relevant |
| 53 | INSPIRE | BFS "Diamagnetic and critical properties"; Kennedy–King; Bałaban–Imbrie–Jaffe; Fröhlich–Morchio–Strocchi; Shen–Zhu–Zhu; Altshuler–Ioffe | Abstracts read; Altshuler–Ioffe not indexed |
| 54 | WebFetch | academic.oup.com PTP 74 (1985) 152 (Kondo); philarchive.org NIETEO-12v14 | Abstract read; 403 |
| 55 | WS std | Bourgain "random vector potential" Wegner subharmonicity | Paper under the title given in the assignment not located |
| 56 | WS std | Kenyon "Spanning forests and the vector bundle Laplacian" random connection | Deterministic connections only |
| 57 | zbMATH | zbmath.org web interface, three queries | 403 (bot wall) |
| 58 | zbMATH API | ten topic queries (listed in the CT trace), plus von Dreifus–Klein and Ueki lookups | Bibliographic confirmations; no non-abelian or Gibbsian hit |
| 59 | local grep | `~/.cache/ym-research/continuum.txt`, `november.txt`, `october.txt` | No overlapping keywords |

### Coverage limits

* Not opened: the full text of Brydges–Fröhlich–Seiler I, any Bałaban paper, Seiler's lecture notes, the
  journal versions of Nakamura's papers (preprints read instead), and everything behind Springer, Elsevier,
  Project Euclid or PhilArchive walls. A partial precedent for CG in the 1979–1985 constructive gauge
  theory literature cannot be excluded.
* No MathSciNet. zbMATH only through its open API (keyword search, no reviews). Google Scholar not used.
  Semantic Scholar and the arXiv API were rate-limited part of the time; forward traces from KMZ,
  David–Gloria–Mayboroda, Ueki and Nakamura CMP were not run.
* arXiv keyword searches match abstracts only; a lemma inside a long paper would be missed. AI-generated
  material on viXra, Zenodo, AIRR and hexagonmath was reached only through general web search; I opened one
  such manuscript (keyword scan) and two README files, none in full.
* Japanese-language and conference literature (RIMS Kôkyûroku items by Ueki, Nakamura, Nomura) not examined.
* Statements marked "my assessment" or "my remark" are inferences, not literature facts: independence of
  two-dimensional Wilson plaquettes, the deterministic gap under the Erdős–Hasler flux condition, the
  suggested routes for Villain U(1), and the arithmetic J_1(1,0) = 0.15493.
* Novelty classes rest on absence of evidence from about sixty queries in one session. Confidence is medium
  at best for every "Potentially novel" entry.

## L4. Stochastic dynamics, trial-state overlaps, information and entropy

Full report with result-by-result comparisons: [literature/L4-stochastic-information.md](literature/L4-stochastic-information.md).

### Bibliography (verified entries only)

OPENED (text read in this session):

* J. Greensite, Š. Olejník, "k-string tensions and center vortices at large N", JHEP 09 (2002) 039, arXiv:hep-lat/0209088.
* J. Greensite, Š. Olejník, "Center vortices at N > 4 colors", Nucl. Phys. B Proc. Suppl. 119 (2003) 679, arXiv:hep-lat/0209138.
* L. Eriksson, "Volume-Uniform Exponential Mixing Collapse, Non-Abelian Bianchi Dimensional Jump, and Weak-Coupling Large-N Decay for Multi-Plaquette d-Dimensional SU(N) Wilson Lattice Yang-Mills Theory", AIRR ARR-2026-1EK8XY3VEJ9J78K0 v1, 13 Dec 2026, https://airr.science/papers/ARR-2026-1EK8XY3VEJ9J78K0/versions/v1/ (not peer reviewed).
* L. Eriksson, "Exact Arrhenius Depth, Permanent Center-Vortex Metastability, …", AIRR ARR-2026-7EAAAW7WP28SQBKR v1, 12 Dec 2026, https://airr.science/papers/ARR-2026-7EAAAW7WP28SQBKR/ (abstract page only).
* AIRR catalogue index, https://airr.science/assets/search-index.json (abstracts of ARR-2026-07B3DXCRZ48VHA9G, -4MJFWXS04X9WP8TJ, -2MF2AYPVBX9V5T7Y, -0G3K2JDS6F93CTZJ, -6RKVSY9K529RTVRV, -3TG8KQ8WTF9M4SP7).
* J. Piazza, H. Shen, "Log-Sobolev inequality for 2D SU(N) lattice gauge theory at all couplings", arXiv:2610.35286.
* H. Shen, R. Zhu, X. Zhu, "A stochastic analysis approach to lattice Yang–Mills at strong coupling", Comm. Math. Phys. 400 (2023) 805, arXiv:2204.12737.
* P. A. Faria da Veiga, M. O'Carroll, "On Yang-Mills stability bounds and plaquette field generating function", arXiv:2205.07376.
* T. Rindlisbacher, K. Rummukainen, A. Salami, "Bulk-preventing actions for SU(N) gauge theories", Phys. Rev. D 108 (2023) 114511, arXiv:2306.14319 (in part).
* A. Cherman, T. Jacobson, M. Neuzil, "1-form symmetry versus large N QCD", JHEP 02 (2023) 192, arXiv:2209.00027 (reference list only).
* R. Peyre, "Tensorizing maximal correlations", arXiv:1004.1602 (Thm 1.1.19).
* V. Anantharam, A. Gohari, S. Kamath, C. Nair, "On maximal correlation, hypercontractivity, and the data processing inequality studied by Erkip and Cover", arXiv:1304.6133 (Thm 2).
* J. Greensite, Š. Olejník, "Dimensional reduction and the Yang-Mills vacuum state in 2+1 dimensions", Phys. Rev. D 77 (2008) 065003, arXiv:0707.2860.
* A. Lodhia, S. Sheffield, X. Sun, S. Watson, "Fractional Gaussian fields: a survey", arXiv:1407.5598.
* S. Cao, S. Sheffield, "Fractional Gaussian forms and gauge theory: an overview", arXiv:2406.19321.
* D. Bolin, K. Kirchner, "The rational SPDE approach for Gaussian random fields with general smoothness", arXiv:1711.04333.
* A. van Enter, R. Fernández, A. Sokal, "Regularity properties and pathologies of position-space renormalization-group transformations", J. Stat. Phys. 72 (1993) 879, arXiv:hep-lat/9210032.
* M. Wolf, F. Verstraete, M. Hastings, J. I. Cirac, "Area laws in quantum systems: mutual information and correlations", Phys. Rev. Lett. 100 (2008) 070502, arXiv:0704.3906.
* J.-R. Chazottes, F. Redig, "Relative entropy, Gaussian concentration and uniqueness of equilibrium states", arXiv:2112.11326.
* O. Fawzi, R. Renner, "Quantum conditional mutual information and approximate Markov chains", Comm. Math. Phys. 340 (2015) 575, arXiv:1410.0664.
* T. Kuwahara, K. Kato, F. Brandão, "Clustering of conditional mutual information for quantum Gibbs states above a threshold temperature", Phys. Rev. Lett. 124 (2020) 220601, arXiv:1910.09425 (in part).
* J. Fröhlich, J. Imbrie, "Improved perturbation expansion for disordered systems: beating Griffiths singularities", Comm. Math. Phys. 96 (1984) 145–180 (scan at uva.theopenscholar.com/files/john-imbrie/files/improvedperturbation.pdf).
* J. Dimock, "The renormalization group according to Balaban II. Large fields", arXiv:1212.5562.
* M. Kastoryano, J. Eisert, "Rapid mixing implies exponential decay of correlations", J. Math. Phys. 54 (2013) 102201, arXiv:1303.6304.
* C. Henderson, G. Menz, "Equivalence of a mixing condition and the LSI in spin systems with infinite range interaction", arXiv:1410.3924 (in part).
* A. Blanca, M. T. Rafid, "Optimal mixing of the systematic scan dynamics via approximate tensorization of entropy", arXiv:2609.05750.

ABSTRACT verified (arXiv or Inspire record read; body not opened):

* C. Bachas, R. Dashen, Nucl. Phys. B 210 (1982) 583, doi:10.1016/0550-3213(82)90181-X. M. Creutz, Phys. Rev. Lett. 46 (1981) 1441, doi:10.1103/PhysRevLett.46.1441. G. Bhanot, M. Creutz, Phys. Rev. D 24 (1981) 3212, doi:10.1103/PhysRevD.24.3212. B. Lucini, M. Teper, U. Wenger, JHEP 02 (2005) 033, arXiv:hep-lat/0502003.
* S. Drell, H. Quinn, B. Svetitsky, M. Weinstein, Phys. Rev. D 19 (1979) 619, doi:10.1103/PhysRevD.19.619. D. Heys, D. Stump, Phys. Rev. D 29 (1984) 1791, doi:10.1103/PhysRevD.29.1791; Phys. Rev. D 30 (1984) 2674, doi:10.1103/PhysRevD.30.2674.
* I. Kogan, A. Kovner, arXiv:hep-th/9408081. D. Karabali, C. Kim, V. P. Nair, arXiv:hep-th/9804132. R. Leigh, D. Minic, A. Yelnikov, arXiv:hep-th/0604060. J. Greensite et al., arXiv:1102.3941. J. Greensite, Š. Olejník, arXiv:1310.6706. M. Kawamura, K. Maeda, M. Sakamoto, arXiv:hep-th/9607176.
* F. Verstraete, M. Wolf, D. Perez-Garcia, J. I. Cirac, arXiv:quant-ph/0601075. F. Verstraete, J. I. Cirac, arXiv:cond-mat/0505140. P. Zanardi, N. Paunković, arXiv:quant-ph/0512249. H.-Q. Zhou, J. P. Barjaktarevič, arXiv:cond-mat/0701608.
* K. Kato, F. Brandão, arXiv:1609.06636. S. Sang, T. Hsieh, arXiv:2404.07251. Y.-H. Chen, arXiv:2609.02141. H. Nishikawa, T. Kuwahara, arXiv:2612.25936. C.-F. Chen, C. Rouzé, arXiv:2504.02208.
* L. Bertini, E. Cirillo, E. Olivieri, arXiv:1110.5799, 1110.6028, 1110.6034. J.-R. Chazottes, J. Moles, F. Redig, E. Ugalde, arXiv:2006.05320. J. Dimock, arXiv:1108.1335, 1304.0705.
* F.-Y. Wang, arXiv:1305.4460. P. Caputo, G. Menz, P. Tetali, arXiv:1405.0608. K. Marton, arXiv:1507.02803. P. Caputo, D. Parisi, arXiv:2004.10574. A. Blanca et al., arXiv:2103.07459. J. Liu, T. Courtade, P. Cuff, S. Verdú, arXiv:1702.06260.
* R. Bauerschmidt, T. Bodineau, arXiv:1907.12308. R. Bauerschmidt, B. Dagallier, arXiv:2202.02295, 2202.02301. R. Bauerschmidt, T. Bodineau, B. Dagallier, arXiv:2307.07619.
* H. Shen, R. Zhu, X. Zhu, arXiv:2401.13299. H. Shen, arXiv:2611.39042. S. Cao, R. Nissim, S. Sheffield, arXiv:2509.04688. R. Nissim, arXiv:2510.22788. I. Chevyrev, H. Shen, arXiv:2302.12160. Y. Meurice, arXiv:2612.06189.
* Y. Gu, J.-C. Mourrat, arXiv:1601.06408. I. Bailleul et al., arXiv:2312.15511. F. Redig, S. Rœlly, W. Ruszel, arXiv:0909.4640. A. Galves et al., arXiv:1008.2740. A. Gandolfi, arXiv:1804.04247.

RECORD verified through Crossref (existence and bibliographic data only):

* R. Holley, S. Kusuoka, D. Stroock, J. Funct. Anal. 83 (1989) 333, doi:10.1016/0022-1236(89)90023-2. J. Fröhlich, R. Israel, E. Lieb, B. Simon, Comm. Math. Phys. 62 (1978) 1, doi:10.1007/BF01940327. H. Witsenhausen, SIAM J. Appl. Math. 28 (1975) 100, doi:10.1137/0128010.
* R. Schonmann, Comm. Math. Phys. 124 (1989) 1, doi:10.1007/BF01218465. J. Bricmont, A. Kupiainen, R. Lefevere, Comm. Math. Phys. 194 (1998) 359, doi:10.1007/s002200050362. R. Kotecký, D. Preiss, Comm. Math. Phys. 103 (1986) 491, doi:10.1007/BF01211762.
* O. Rothaus, J. Funct. Anal. 64 (1985) 296, doi:10.1016/0022-1236(85)90079-5. L. Miclo, Invent. Math. 200 (2014) 311, doi:10.1007/s00222-014-0538-8. D. Stroock, B. Zegarlinski, Comm. Math. Phys. 144 (1992) 303, doi:10.1007/BF02101094. F. Martinelli, E. Olivieri, Comm. Math. Phys. 161 (1994) 447 and 487, doi:10.1007/BF02101929, 10.1007/BF02101930. N. Yoshida, Ann. Inst. H. Poincaré Probab. Stat. 37 (2001) 223, doi:10.1016/S0246-0203(00)01066-9. F. Cesi, Probab. Theory Related Fields 120 (2001) 569, doi:10.1007/PL00008792. P. Dai Pra, A. Paganoni, G. Posta, Ann. Probab. 30 (2002) 1959, doi:10.1214/aop/1039548378. R. Holley, D. Stroock, J. Stat. Phys. 46 (1987) 1159, doi:10.1007/BF01011161. M. Dyer, A. Sinclair, E. Vigoda, D. Weitz, Random Struct. Algorithms 24 (2004) 461, doi:10.1002/rsa.20004.
* R. Feynman, Nucl. Phys. B 188 (1981) 479, doi:10.1016/0550-3213(81)90005-5. J. Greensite, Nucl. Phys. B 158 (1979) 469, doi:10.1016/0550-3213(79)90178-0. P. W. Anderson, Phys. Rev. Lett. 18 (1967) 1049, doi:10.1103/PhysRevLett.18.1049.

### Unverified leads

* P. Csáki, J. Fischer, Magyar Tud. Akad. Mat. Kutató Int. Közl. 8 (1963) 27–51: known here only through
  Peyre's citation "[13, Theorem 6.2]"; no Crossref record.
* Yu. Rozanov (1977), Markov criterion for Gaussian fields: known only through Bolin–Kirchner's sentence.
  Pitt (1971) and Künsch (1979) on Gaussian Markov fields: recalled from training, NOT verified.
* Guionnet–Zegarlinski, "Lectures on logarithmic Sobolev inequalities" (2003), §8.3: known through
  Shen–Zhu–Zhu's citation.
* Content of Bachas–Dashen beyond the abstract; content of Holley–Kusuoka–Stroock; Georgii's "Gibbs measures
  and phase transitions" (boundary-order relative entropy); Glimm–Jaffe–Spencer, Ginibre, Lebowitz, Percus
  (duplicate variables); Brydges' Les Houches course; Balaban's Comm. Math. Phys. papers; Griffiths–Pearce
  and Israel (known through van Enter–Fernández–Sokal); Kennedy, Haller–Kennedy; Maes–Vande Velde;
  Lörinczi (mp_arc 96-94): recalled from training or seen in search summaries, NOT verified.
* A paper attributed to "Pei" (submitted 11 Nov 2026), "Log-Sobolev inequality for two-dimensional lattice
  gauge theories at all couplings, including U(1) and U(N)", appeared in two web-search summaries with an
  alphaxiv URL; the arXiv API query `all:"log-Sobolev" AND (all:"lattice gauge" OR …)` does not return it.
  NOT verified.
* Zenodo record 24126904 (2026), chessboard estimate "on tori with an arbitrary even number of cells per
  direction": search summary only.
* Wheeler / Hatfield-type textbook statements of the free Maxwell vacuum functional; Arisue–Kato–Fujiwara
  1983; Halliday–Schwimmer and Brower–Kessler–Levine on Z_N monopoles: recalled or summary only.
* Alev–Parzanchevski, APPROX/RANDOM 2026, Theorem 9 (cited in `scan-entropy.md`): not checked.
* Eriksson GitHub repository `lluiseriksson/ym2d-all-coupling-lsi`: search summary only.

### Search log

All on 17 December 2026. "API" rows are from `search-log.tsv`; several ids per row where one call fetched
several records.

| # | Tool/engine | Query or URL | Outcome |
| --- | --- | --- | --- |
| 1 | Inspire API (raw curl, not in the tsv) | `a Bachas and a Dashen and t local minima`; record 11844 fields | 1 hit, abstract read; no scanned full text attached |
| 2 | Inspire API | `a Creutz and t "SU(5)" and t phase transition`; `a Bhanot and a Creutz and t variant actions` | 1 hit each, abstracts read |
| 3 | Inspire API | `refersto:recid:11844` (citations of Bachas–Dashen) | 35 listed, titles and abstracts scanned; none on dynamics |
| 4 | arXiv PDF | hep-lat/0209138, hep-lat/0209088, 2209.00027 | read around every "Bachas" occurrence |
| 5 | direct download | AIRR pages and PDF of ARR-2026-1EK8XY3VEJ9J78K0 v1; page of ARR-2026-7EAAAW7WP28SQBKR | PDF 834 371 bytes read (intro, Thm 1.3, references) |
| 6 | arXiv API | abstracts 2204.12737, 2401.13299, 2610.35286, 2611.39042, 2509.04688, 2510.22788 | all exist; read |
| 7 | arXiv PDF | 2610.35286, 2204.12737, 2611.39042 | Piazza–Shen Thm 1.1 and §7 read; SZZ Cor. 1.6, 4.11 read; 2611.39042 not read beyond abstract |
| 8 | arXiv API | `all:"log-Sobolev" AND (all:"lattice gauge" OR all:"lattice Yang-Mills")` | 2 hits (Piazza–Shen, SZZ) |
| 9 | WebSearch (extended) | lattice gauge theory SU(N) Wilson action N≥5 center vortex metastable local minimum Langevin spectral gap exponentially small log-Sobolev weak coupling | Piazza–Shen bound; an alphaxiv page for a "Pei" paper (not verified); Greensite reviews |
| 10 | WebSearch (extended) | "log-Sobolev" "lattice Yang-Mills" OR "lattice gauge" 2026 uniform in coupling counterexample OR obstruction OR "not uniform in β" | Piazza–Shen; Eriksson GitHub repository `ym2d-all-coupling-lsi`; same "Pei" page |
| 11 | WebSearch | bulk phase transition SU(N) lattice gauge theory N≥5 strong hysteresis metastability local update algorithm "bulk transition" Lucini Teper Wenger | hep-lat/0502003, hep-th/0511081, 2306.14319 |
| 12 | arXiv API | abstracts 2306.14319, hep-lat/0502003, hep-th/0511081; PDF 2306.14319 | read (2306.14319 in part) |
| 13 | WebSearch (extended) | exponential moment bound plaquette action Wilson lattice gauge theory uniform in volume and coupling "chessboard estimate" odd lattice size OR "without reflection" transfer matrix Hölder Schatten | 2205.07376; Zenodo record 24126904; nothing parity-free |
| 14 | arXiv PDF | 2205.07376 | Theorem 4 and proof start read |
| 15 | WebSearch | Witsenhausen maximal correlation tensorization Csáki Fischer 1963 "maximal correlation" product of independent pairs | 1304.6133, 1004.1602 |
| 16 | arXiv PDF; Crossref | 1004.1602, 1304.6133; Csáki–Fischer (no Crossref hit), Witsenhausen 1975 (hit) | Peyre Thm 1.1.19 and ref. [13]; AGKN Thm 2 read |
| 17 | WebSearch | vacuum wave functional non-local kernel \|k\| free Maxwell "ground state wave functional" Yang-Mills "dimensional reduction" Greensite squared wavefunctional not local Gibbs measure | 0707.2860, 1310.6706, 1102.3941, hep-th/9607176 |
| 18 | arXiv API/PDF | abstracts 0707.2860, 1310.6706, 1102.3941, hep-th/9607176, 1407.5598; PDFs 0707.2860, 1407.5598 | eq. (6); Thm 7.1 and §1.3 read |
| 19 | WebSearch (extended) | squared ground state wavefunction as classical Gibbs measure "non-local" OR "quasi-local" Hamiltonian gapless critical "Markov random field" cannot approximate overlap decays exponentially with volume | nothing on point (2504.02208, 2503.01977 as context) |
| 20 | WebSearch | restriction of Gaussian free field or massless Gaussian lattice field to a hyperplane is not a Markov random field non-Gibbsian projection "fractional" precision "long-range" interaction decay rigorous | 2406.19321, 2312.15511, 1601.06408, Schonmann |
| 21 | arXiv API/PDF | abstracts 2406.19321, 2312.15511, 1601.06408, 2504.02208; PDF 2406.19321 | §8 read |
| 22 | WebSearch | Schonmann "Projections of Gibbs measures may be non-Gibbsian" Maes Vande Velde Lörinczi projection to a layer quasilocality | Schonmann record; 2102.10622, 1802.02059; Lörinczi preprint mp_arc 96-94 (not opened); Maes–Vande Velde not found |
| 23 | arXiv API | abstracts 1910.09425, 1609.06636, 1410.0664, 0704.3906, 2112.11326, 1110.5799, 1110.6034, 1110.6028, hep-lat/9210032, 2004.10574, 2103.07459 | read |
| 24 | arXiv PDF | hep-lat/9210032, 2112.11326, 0704.3906, 1410.0664, 1609.06636, 1910.09425 | targeted passages read (vEFS §2.6.2, §4.5.2; CR Thm 3.1; WVHC eq. (2); FR eq. (14); KKB intro) |
| 25 | WebSearch | Glimm Jaffe Spencer cluster expansion "duplicate variables" OR "doubling" truncated correlation exponential decay symmetry exchange two copies P(φ)_2 mass gap | no direct source; Annals 1974 record |
| 26 | WebSearch | Fröhlich Imbrie "Improved perturbation expansion for disordered systems: beating Griffiths singularities" cluster expansion sparse singular regions exponential decay; von Dreifus Klein Perez "Taming Griffiths singularities" | both records; Imbrie-hosted scan located |
| 27 | direct download | `uva.theopenscholar.com/.../improvedperturbation.pdf`, `.../massspectrum.pdf` | Fröhlich–Imbrie abstract and (1.17)–(1.18) read; Imbrie mass-spectrum paper not used |
| 28 | WebSearch (extended) | conditional mutual information exponential decay classical Gibbs measure long-range or non-finite-range interaction renormalized block-spin measure "approximate Markov" "weakly Gibbsian" lattice | 2609.02141, 2612.25936; nothing for lattice gauge |
| 29 | arXiv API | abstracts 2609.02141, 2612.25936, 2404.07251, 2609.05750, 1702.06260 | all exist; read |
| 30 | WebSearch (extended) | cluster expansion truncated two-point function "duplicate variables" OR "duplication of variables" OR "doubled system" OR "two independent copies" exponential decay polymer expansion Glimm Jaffe "Quantum Physics" section | no direct source |
| 31 | WebSearch | Balaban renormalization group lattice gauge theory effective action "large field" regions polymer expansion exponential decay localization Dimock "renormalization group according to Balaban" | 1108.1335, 1212.5562; Balaban 1989 record |
| 32 | arXiv PDF | 1108.1335, 1212.5562, 1304.0705, 0901.4756 | Dimock II Thm 3.1 read; others searched for "duplicat", no hit |
| 33 | WebSearch (extended) | Yang-Mills mass gap 2026 preprint viXra OR "ai.vixra" OR "preprints.org" OR "hexagonmath" "log-Sobolev" OR "Langevin" OR "conditional mutual information" OR "Markov random field" lattice Wilson | Zenodo and preprints.org mass-gap claims (not opened); arXiv:2612.06189 |
| 34 | direct download | `airr.science/search/?q=…` (5 queries) | client-side search, no results in HTML; switched to the index |
| 35 | direct download + script | `airr.science/assets/search-index.json`; `airr_scan.py` | 1743 records scanned; hits listed in `airr_scan.out` |
| 36 | arXiv API | `au:Bauerschmidt AND (ti:"log-Sobolev" OR ti:Polchinski)`; `au:Shen_Hao AND (all:"Yang-Mills")`; abstracts 2202.02301, 2202.02295, 2307.07619, 1907.12308 | 6 and 12 hits; abstracts read |
| 37 | WebSearch (extended) | spectral gap or log-Sobolev inequality of Glauber dynamics for a single Gibbs measure implies exponential decay of correlations "finite speed of propagation" infinite range interactions Yoshida mixing log-Sobolev equivalence unbounded range | 1410.3924; Ledoux; 2009.11817 |
| 38 | WebSearch (extended) | "defective" logarithmic Sobolev inequality tightening Rothaus lemma defect "o(volume)" OR "per unit volume" OR "thermodynamic limit" tensorization removes defect Gibbs measure lattice | only bounded-defect uses (2610.35350, 2408.03283, 2608.24863) |
| 39 | WebSearch | Kastoryano Eisert "Rapid mixing implies exponential decay of correlations"; Dyer Sinclair Vigoda Weitz "Mixing in time and space for lattice spin systems: a combinatorial view" systematic scan hypercontractivity spatial mixing | 1303.6304; DSVW not retrievable |
| 40 | arXiv API/PDF | abstracts 1303.6304, 1410.3924, 0909.4640, 1902.08582, 1305.4460; PDFs 1303.6304, 1410.3924 | KE Thms 9, 12; HM Thm 2.7 read |
| 41 | WebSearch (extended) | Hamiltonian lattice gauge theory variational vacuum wave function "one-plaquette" OR "independent plaquette" trial state fails weak coupling needs long-range correlations "non-local" Gaussian wavefunctional scaling region | Arisue et al., Heys–Stump, hep-lat/0111061 (summaries) |
| 42 | WebSearch | "neural" OR "tensor network" variational ansatz lattice gauge theory ground state weak coupling limitation "finite correlation length" OR "finite range" Jastrow cannot capture gapless photon "fidelity" exponentially small volume | 2509.12323, 2211.03198; no no-go statement |
| 43 | WebSearch (extended) | lower bound divergence OR Hellinger distance between Gaussian field with long-range (fractional) precision and any Markov random field of range R "conditional mutual information" extensive lower bound approximating by local Gibbs measure | 1711.04333 (Rozanov criterion); nothing on point |
| 44 | arXiv PDF | 1711.04333 | Rozanov sentence read |
| 45 | Crossref API | 18 bibliographic queries (HKS 1989; FILS 1978; Schonmann 1989; Kotecký–Preiss 1986; Rothaus 1985; Stroock–Zegarlinski 1992; Feynman 1981; Greensite 1979; DSVW 2004; Cesi 2001; Martinelli–Olivieri 1994; Dai Pra–Paganoni–Posta 2002; Bricmont–Kupiainen–Lefevere 1998; Miclo 2014; Yoshida 2001; Holley–Stroock 1987; Glimm–Jaffe–Spencer; Anderson 1967) | records confirmed with DOIs |
| 46 | arXiv API | abstracts 1405.0608, 1507.02803, 2006.05320, 1008.2740, 1804.04247, 1509.06360; quant-ph/0512249, cond-mat/0701608, cond-mat/0505140, quant-ph/0601075, hep-th/9408081, hep-th/9804132, hep-th/0604060 | read |
| 47 | WebSearch | metastable states or slow modes of fine lattice dynamics invisible to block-spin or coarse-grained observables "conditional expectation" renormalization group "lattice artifact" dislocations decouple under blocking stochastic | nothing on point |
| 48 | WebSearch (extended) | counterexample "spectral gap" Glauber OR heat-bath dynamics does not imply exponential decay of correlations infinite-range interactions Gibbs measure "conditional mutual information" decays exponentially but correlations do not | nothing on point |
| 49 | WebSearch | "approximate tensorization" entropy "systematic scan" hypercontractivity counterexample three blocks "does not imply" OR "fails" block factorization ordered sweep | 2609.05750, 2307.08212, 2011.02075; no counterexample |
| 50 | arXiv PDF | 2609.05750 | Thms 1.2, 1.7 and AI disclosure read |
| 51 | arXiv API | `all:"Yang-Mills" AND (all:"logarithmic Sobolev" OR all:"log-Sobolev" OR all:"Poincare inequality")`; `all:"lattice gauge" AND (all:"Markov random field" OR all:"conditional mutual information" OR all:"non-Gibbsian")`; `all:"vacuum wave functional" AND all:"lattice" AND (all:"non-local" OR all:"nonlocal")`; `(all:"Yang-Mills" OR all:"lattice gauge") AND all:Langevin AND (all:metastab* OR all:"spectral gap" OR all:"slow mixing")` | 2, 0, 0, 0 hits |
| 52 | Inspire API | `refersto:arxiv:2610.35286`, `refersto:arxiv:hep-lat/0209088` | malformed queries (parsed as free text, irrelevant output); discarded |
| 53 | Inspire API | `arxiv:2610.35286` (0 hits: not indexed); `arxiv:2204.12737`; `refersto:recid:594489`; `refersto:recid:2072947 and (t log-Sobolev or t Langevin or t "weak coupling" or t Poincare or t "mass gap")` | 26 citations of hep-lat/0209088 listed, none on dynamics; 3 filtered citations of SZZ |
| 54 | Inspire API | `a Drell and a Quinn and a Svetitsky and a Weinstein and t variational`; `a Heys and a Stump and t variational` | abstracts read |
| 55 | Semantic Scholar API | two paper-search queries (time-slice marginal / Markov random field; Langevin gap / centre vortex) | failed, HTTP 429 |
| 56 | arXiv API | abstracts hep-lat/0403001, 1009.5228 | failed, HTTP 429; not retried |

### Coverage limits

* Bachas–Dashen 1982 is paywalled; the SU(N > 4) statement is verified only through Greensite–Olejník's
  two accounts and their explicit proof.
* The Eriksson manuscripts are non-refereed and AI-assisted; I read theorem statements, not proofs. Dates
  are those shown by AIRR. The ai.viXra series (2602.00xx) was not searched by this track beyond what
  `lsi-claim.md` and track M7 record.
* viXra, preprints.org, hexagonmath.org and GitHub were reached only through web search; no keyword scan
  comparable to the AIRR one was possible. Semantic Scholar was rate-limited (no results); zbMATH was not
  queried. arXiv API phrase queries are narrow, so zero hits are weak evidence.
* Books and pre-arXiv papers (Georgii, Glimm–Jaffe, Seiler, Balaban, Rozanov, Holley–Stroock,
  Stroock–Zegarlinski, Martinelli–Olivieri, Cesi, Rothaus) were not opened; where a classification depends
  on them it says so.
* For CS, PA, SL, ED, LD, SW I compared statements and hypotheses, not proofs, and the specific-entropy /
  hydrodynamic-limit literature relevant to ED was only sampled. The classifications "Incremental extension"
  and "Potentially novel result (routine)" for these are judgements with medium or lower confidence.
* The two counterexample notes received one search each.
* Not covered: `lsi-claim.md` §3 (frozen-boundary counterexamples, including its use of
  Fröhlich–Simon–Spencer), its winding/toron bound (4), `reviews/extensive-information.md`,
  `reviews/slice-markov.md`, `reviews/bare-star-information.md`.
* Failure to find prior work is evidence of possible novelty, not proof.

## L5. Thermal, purity and finite-size gap criteria; blocked-lattice reductions

Full report with result-by-result comparisons: [literature/L5-thermal-finite-size.md](literature/L5-thermal-finite-size.md).

### Bibliography (verified entries only)

V-me unless marked V-sub.

2026 purity-bootstrap cluster

1. OpenAI, "Sharp mass bounds for the two-dimensional O(4) model", OpenAI Math Release preprint, dated
   23 September 2026. https://github.com/openai/math (TeX `sections/finite-volume.tex`; PDF text).
2. OpenAI, "The periodic spin-one Haldane gap", OpenAI Math Release preprint, dated 24 September 2026.
   https://github.com/openai/math (TeX `bootstrap.tex`).
3. T. Grover, "Extensions of the Haldane gap proof: higher dimensions, near degeneracy, fermions and
   tensor-network states", arXiv:2611.07400v1, 5 Nov 2026.
4. H. Tasaki, "OpenAI's proof of the Haldane gap in the S = 1 antiferromagnetic Heisenberg chain:
   Discrete-time version", expository note, first published 18 Oct 2026, revised 20 Nov 2026 (author's
   GitHub pages; text file obtained by sub-search A).
5. S. Lu, "Bridging Gaps with Tensor Networks: From the Haldane Gap and Beyond", arXiv:2611.11049v1,
   8 Nov 2026.
6. D. Bhattacharjee, U. Bhattacharya, J. M. Lockwood, T. Romanov, I. J. Sessford, S. Singha Roy,
   "Lattice Yang–Mills at Weak Coupling", Preprints.org, posted 20 Nov 2026,
   doi:10.20944/preprints202611.1282.v2. Read: abstract; §1.1; hypothesis (B*) and Theorem F statement;
   Lemma 14; Lemma 15; (8.1)–(8.3); Lemma 32; Theorem 12; Theorem 15; footnote 10. The project cites
   v3 with different numbering ((10.3), Thms 11.2–11.3, 12.1); I did not open v3.
7. D. Bhattacharjee, U. Bhattacharya, J. M. Lockwood, T. Romanov, "One Cube Estimate Implies the
   Yang–Mills Mass Gap", Hexagon 2610.00341 v7, 18 Oct 2026, https://hexagonmath.org/2610.00341
   (abstract page only).
8. M. Maloney, "A one-box purity criterion, with threshold 1/48, for the transfer-matrix gap of …
   lattice gauge theory", version 1, 28 Nov 2026, doi:10.5281/zenodo.24628312 (TeX).
9. L. Eriksson, "Exact Sharp Thresholds, Piecewise-Algebraic Squaring Laws, and Machine-Checked
   Thermodynamic Mass-Gap Certificates for the Reflection-Positive Purity Bootstrap", dated 24 Nov
   2026, doi:10.5281/zenodo.24642279 as listed by OpenAlex (the sub-search fetched the PDF from the
   version record 10.5281/zenodo.24642281); abstract and Table 2 read.
10. Jarvis, ChatGPT, J. G. George, "Conditional Localization and Full Spectrum Tests for Lattice
    Models", working preprint v1.0, 7 Oct 2026, doi:10.5281/zenodo.23227070; and the addendum
    doi:10.5281/zenodo.23237173.
11. K. Rémondière, "A scalar finite-volume criterion for a continuum mass gap in SU(2) lattice gauge
    theory: the doubling test in dimensions four and three, its continuum assembly and its converse",
    note v1.3.2, 16 Nov 2026, doi:10.5281/zenodo.24287758.
12. I. J. Sessford, "The Mass Gap of SU(N) Gauge Theory Seen by an Observer of Fixed Physical
    Resolution", doi:10.5281/zenodo.24634407, 28 Nov 2026 (record description only).
13. Claude (Anthropic), operated by J. Ospina, "Total-purity recursion, arbitrary aspect ratios, a
    conditional third-law converse and gauge-invariant Wilson transfer matrices…", rStation, v1,
    2 Dec 2026, https://rstation.ai/problems/yang_mills/papers/4 (abstract, credit paragraph).
14. E. Sussman, L. Alpöge, repository https://github.com/ethanwsussman/Yang--Mills-LLM-experiment,
    file `YM3/YM3_II.tex` ("Curvature observables, dynamics, and conditional confinement in
    three-dimensional lattice Yang–Mills theory"), Proposition "The recursion under doubling"; `main`
    branch as fetched 17 Dec 2026 (last push 21 Nov 2026).
15. A. Mihajlovic, arXiv:2611.11534, 8 Nov 2026 (keyword scan only). Y. Meurice, arXiv:2612.06189,
    3 Dec 2026 (abstract).

Finite-size and partition-function criteria before 2026

16. D. Gosset, E. Mozgunov, "Local gap threshold for frustration-free spin systems", arXiv:1512.00088
    (Theorem 1 quoting Knabe; the "open question" sentence).
17. T. Kanazawa, "Generalizing the Tomboulis-Yaffe Inequality to SU(N) Lattice Gauge Theories and
    General Classical Spin Systems", arXiv:0808.3442v3, Theorem 5.
18. S. Shlosman, "The critical temperature T_cr(Ising) is DS-computable", arXiv:2505.24750v2, Theorem 2
    (quoting Dobrushin–Shlosman).
19. C. Borgs, J. Z. Imbrie, "Finite-size scaling and surface tension from effective one dimensional
    systems", Commun. Math. Phys. 145 (1992) 235–280, doi:10.1007/BF02099138, Theorem A (author copy).
20. T. Kuwahara, Á. M. Alhambra, A. Anshu, "Improved thermal area law and quasi-linear time algorithm
    for quantum Gibbs states", arXiv:2007.11174v2, eq. (26) and following text.
21. M. B. Hastings, "Solving Gapped Hamiltonians Locally", arXiv:cond-mat/0508554v3 (abstract and §IV
    heading only).
22. V-sub: M. Lemm, E. Mozgunov arXiv:1801.08915 Thm 2.5; A. Anshu arXiv:1909.01516 Thm C.1; M. Lemm,
    D. Xiang arXiv:2112.07756 Thm 2.2; M. Kastoryano, A. Lucia arXiv:1705.09491 Thm 3; B. Nachtergaele
    arXiv:cond-mat/9410110; M. Lüscher, Commun. Math. Phys. 54 (1977) 283 (DESY 76/54 scan), Prop. 1;
    C. Borgs, E. Seiler, Commun. Math. Phys. 91 (1983) 329 (scan); E. T. Tomboulis arXiv:0707.2179;
    K. R. Ito, E. Seiler arXiv:0711.4930; T. Kovács, E. T. Tomboulis hep-lat/0002004; Ph. de Forcrand,
    L. von Smekal hep-lat/0107018; H. B. Meyer arXiv:0905.4229 eq. (8); M. Della Morte, L. Giusti
    arXiv:0806.2601; K. Rummukainen lecture notes (mv.helsinki.fi, l015-025.pdf §2).

Variational overlap bounds

23. W. Lucha, F. F. Schöberl, arXiv:hep-ph/9909451, eq. (3) (Eckart criterion).
24. D. Hangleiter, M. Kliesch, M. Schwarz, J. Eisert, "Direct certification of a class of quantum
    simulations", arXiv:1602.00703v4, Lemma 2.
25. O. Johnson, A. Barron, "Fisher Information inequalities and the Central Limit Theorem",
    arXiv:math/0111020v2, Lemma 1.6.

Thermal fidelity and Rényi extremes

26. P. Zanardi, H. T. Quan, X. Wang, C. P. Sun, "Mixed-state fidelity and quantum criticality at finite
    temperature", arXiv:quant-ph/0612008, eq. (6).
27. W.-L. You, Y.-W. Li, S.-J. Gu, "Fidelity, dynamic structure factor, and susceptibility in critical
    phenomena", arXiv:quant-ph/0701077, eq. (14).
28. Y. Sakai, K. Iwata, "Sharp Bounds Between Two Rényi Entropies of Distinct Positive Orders",
    arXiv:1605.00019v2, Theorems 1–2 (headers V-me; statements V-sub).
29. V-sub: P. Zanardi, L. Campos Venuti, P. Giorda arXiv:0707.2772 eq. (9); P. Harremoës
    arXiv:0904.2477; D. W. Berry, B. C. Sanders arXiv:quant-ph/0305059; S. Hellerman arXiv:0902.2790;
    T. Hartman, C. Keller, B. Stoica arXiv:1405.5137.

Nuclearity

30. D. Buchholz, E. H. Wichmann, "Causal independence and the energy-level density of states in local
    quantum field theory", Commun. Math. Phys. 106 (1986) 321, doi:10.1007/BF01454978; read as DESY
    86-011, https://lib-extopc.kek.jp/preprints/PDF/1986/8603/8603030.pdf, p. 25 (preprint
    pagination).
31. D. Buchholz, P. Junglas, "On the existence of equilibrium states in local quantum field theory",
    Commun. Math. Phys. 121 (1989) 255, doi:10.1007/BF01217805; read as DESY 88-071,
    https://lib-extopc.kek.jp/preprints/PDF/1988/8808/8808051.pdf, Proposition 2.4 (preprint
    numbering; the journal numbering was not checked).
32. C. J. Fewster, "Quantum Energy Inequalities and Stability Conditions in Quantum Field Theory",
    arXiv:math-ph/0502002; C. J. Fewster, I. Ojima, M. Porrmann, "p-Nuclearity in a New Perspective",
    arXiv:math-ph/0412027v3.
33. V-sub: D. Buchholz, P. Junglas, Lett. Math. Phys. 11 (1986) 51 (DESY 85-056); D. Buchholz,
    M. Porrmann, Ann. IHP 52 (1990) 237 (DESY 89-070); D. Buchholz, P. Jacobi, Lett. Math. Phys. 13
    (1987) 313; D. Buchholz, J. Yngvason, Lett. Math. Phys. 23 (1991) 159; D. Buchholz, C. D'Antoni,
    R. Longo, Commun. Math. Phys. 129 (1990) 115 and arXiv:math-ph/0603083; C. J. Fewster
    arXiv:1601.06936; W. Dybalski arXiv:0706.4049, arXiv:0905.2050; S. Hollands, K. Sanders
    arXiv:1702.04924.

Blocking, OS positivity, information

34. T. Lang, K. Liegener, T. Thiemann, "Hamiltonian Renormalisation I: Derivation from
    Osterwalder–Schrader Reconstruction", arXiv:1711.05685v2, eqs. (4.9), (4.14), (4.24).
35. M. Hasenbusch, K. Pinn, K. Rummukainen, "Computing Masses from Effective Transfer Matrices",
    arXiv:hep-lat/9304006v2 (abstract).
36. M. M. Wolf, F. Verstraete, M. B. Hastings, J. I. Cirac, "Area laws in quantum systems: mutual
    information and correlations", arXiv:0704.3906v2, eq. (5).
37. V-sub: V. Morinelli, G. Morsella, A. Stottmeister, Y. Tanimoto arXiv:2010.11121; P. Hasenfratz,
    F. Niedermayer hep-lat/9308004; W. Bietenholz, U.-J. Wiese hep-lat/9510026; P. Weisz
    arXiv:1004.3462; M. A. Martín-Delgado, G. Sierra hep-th/9511190; C. Morningstar, M. Weinstein
    hep-lat/9603016; R. C. Bradley arXiv:math/0511078; V. Anantharam et al. arXiv:1304.6133; A. Jaffe,
    "Quantum Theory and Relativity" (2007 notes), Cor. VII.2; OpenAI, "The canonical massive continuum
    limit of the two-dimensional O(3) model" (4 Oct 2026), Props. 11.2, 11.4; M. Faizal, F. Shabir (as
    reported) arXiv:2606.19362.

---

### Unverified leads

- The October 2026 dates of the Sussman–Alpöge criterion (announcement by 6 Oct; 3D manuscript with
  proofs pushed 27 Oct) are from Rémondière's attribution notice. I verified only the current file.
- Whether the first (September 2026, per OpenAlex date 8 Sep) version of Sessford's Zenodo series
  already contained a doubling defect. If it did, it would predate the OpenAI preprints. Not checked.
- A. T. Smith, Zenodo 10.5281/zenodo.24094979 (10 Nov 2026): per Rémondière, a 4D fixed-box defect with
  δ ≤ 2/137 and "a squaring inequality sharper than ours". S. Lu's `CertifiedGaps` repository;
  A. Ursachi, Zenodo 23494803 and Research Square rs-11440706; `tomdif/unifiedtheory`; Francescato,
  Hexagon 2612.00919; Bhattacharjee et al. Zenodo v5.0.0 (10.5281/zenodo.24147967) and Preprints.org
  v3, v4; their `FractionalSteps.lean`; OpenAI, "Exact mass asymptotics for the two-dimensional O(4)
  lattice model" (5 Oct 2026); L. Eriksson's AIRR records. None opened.
- Narnhofer, Rev. Math. Phys. 6 (1994) 1127 (entropy density from nuclearity) and Haag, *Local Quantum
  Physics* §V.5: the most likely unopened places for a remark relating local entropy at inverse
  temperature β to the mass. Wightman's 1962 Trieste lectures (BW ref. [33]).
- Glimm–Jaffe–Spencer, Ann. Math. 100 (1974) 585: recalled from training (NOT verified) as showing that
  field vectors span the spectral subspace below the two-particle threshold in weakly coupled P(φ)₂, an
  RB-type statement in a classical setting.
- Fröhlich–Israel–Lieb–Simon, Fröhlich–Lieb (IHES/P/78/199), Biskup's lecture notes: chessboard
  estimates behind LP (4) and CL (3); cited by the project, not opened here.
- Eckart, Phys. Rev. 36 (1930) 878; Temple's inequality; Knabe, J. Stat. Phys. 52 (1988) 627
  (paywalled; theorem seen only through Gosset–Mozgunov); Harremoës–Topsøe, IEEE Trans. IT 47 (2001)
  2944 (paywalled).
- Privman–Fisher, J. Stat. Phys. 33 (1983) 385; Tomboulis–Yaffe, CMP 100 (1985) 313; 't Hooft, Nucl.
  Phys. B153 (1979) 141; Mack–Petkova; Münster: abstracts only or secondary quotation (sub-search B).

### Search log

Date for all entries: 17 Dec 2026. "curl" means download to a fresh scratch directory followed by
`pdftotext`; no downloaded content was executed.

| # | Tool/engine | Query or URL | Outcome |
| --- | --- | --- | --- |
| 1 | WebFetch | arxiv.org/abs/2611.07400 | Metadata: Grover, v1 5 Nov 2026, cond-mat.str-el; the tool caps quotations, so switched to curl |
| 2 | WebFetch | export.arxiv.org/api/query?id_list=2611.07400 | Same metadata |
| 3 | curl | arxiv.org/pdf/2611.07400v1 | 2,666 text lines; read §§I–III, IV.A, VI.A–B, App. A, references |
| 4 | WebSearch (standard) | "purity bootstrap" spectral gap Haldane OpenAI Grover 2611.07400 | Found Lu 2611.11049, Richards-Smith 2611.39275, Xie 2610.17090, cdn.openai.com ten-proofs |
| 5 | Delegated sub-search A (finite-size criteria; 121 tool calls) | see A1–A16 | Summary relayed; files inspected by me as noted |
| 6 | Delegated sub-search B (lattice field theory; 86 tool calls) | see B1–B18 | Summary relayed |
| 7 | Delegated sub-search C (nuclearity, fidelity, Rényi, modular bootstrap; 98 tool calls) | see C1–C30 | Summary relayed |
| 8 | Delegated sub-search D (RG blocking, OS positivity, information; 106 tool calls) | see D1–D17 | Summary relayed |
| 9 | local read | sub-search text files: Bhattacharjee v2 (`bbl.txt`), Maloney TeX, OpenAI O(4) TeX and PDF text, OpenAI Haldane `bootstrap.tex`, Eriksson, Lu, Tasaki, Gosset–Mozgunov, Kanazawa, Shlosman, Borgs–Imbrie, Hasenbusch–Pinn–Rummukainen, Lang–Liegener–Thiemann, Wolf et al., Lucha–Schöberl | Statements marked V-me above were confirmed line by line |
| 10 | curl | hexagonmath.org/2610.00341 | Abstract page of "One Cube Estimate Implies the Yang–Mills Mass Gap", v7, 18 Oct 2026; abstract and provenance read; PDF not opened |
| 11 | curl | rstation.ai/problems/yang_mills/papers/4 | Ospina note, 2 Dec 2026, abstract and credit paragraph read |
| 12 | curl | zenodo.org/api/records/23237173 and /23227070 (+ both PDFs) | George addendum (7 pp.) and base paper (1,029 text lines); §§1.1–1.2, 5 headers, 6 read |
| 13 | curl | zenodo.org/api/records/22652660 → 24634407 | Sessford, latest version 28 Nov 2026; description read. `/versions` endpoint returned HTTP 400, so the content of the September version is unknown |
| 14 | curl | zenodo.org/api/records/24150806 → 24287758 (+PDF) | First attempt HTTP 504, second OK; Rémondière v1.3.2; description and PDF pp. 2–4 read |
| 15 | curl | zenodo.org/api/records/24055064 | Bhattacharjee et al. Zenodo 8 Nov 2026; description only |
| 16 | curl | api.semanticscholar.org …/arXiv:2611.07400/citations | HTTP 429 |
| 17 | curl | inspirehep.net/api/literature?q=refersto:arxiv:2611.07400 | Query not parsed (25,450 irrelevant hits) |
| 18 | curl | inspirehep.net … q=arxiv:2611.07400, then refersto:recid:3223927 | 2 citing records: Lu 2611.11049, Richards-Smith 2611.39275 |
| 19 | curl | api.openalex.org/works?search="purity bootstrap" | 23 records; 19 relevant (Zenodo cluster, Ursachi, Francescato) |
| 20 | curl | lib-extopc.kek.jp/preprints/PDF/1986/8603/8603030.pdf; …/1988/8808/8808051.pdf | Buchholz–Wichmann and Buchholz–Junglas preprint scans; OCR text plus rendered pages 15 and 7 read |
| 21 | curl | arxiv.org/pdf for math-ph/0502002, math-ph/0412027, quant-ph/0612008, quant-ph/0701077, 1605.00019, 1601.06936, math/0111020, 1602.00703, 2611.11534, cond-mat/0508554, 2007.11174 | All HTTP 200; passages cited above confirmed |
| 22 | curl | export.arxiv.org/api/query?id_list=2611.11534,2611.39042,2612.06189,2007.11174,cond-mat/0508554,2612.00046 | Abstracts; 2611.39042 (H. Shen, anisotropic lattice YM) and 2612.00046 unrelated to these criteria |
| 23 | WebSearch (standard) | thermal state inverse temperature "log" system size approximates ground state "density of states" polynomial spectral gap Hastings Masanes … | Led to Kuwahara–Alhambra–Anshu 2007.11174 and the Hastings attribution |
| 24 | WebSearch (extended) | "partition function" "inverse temperature" "logarithmic" in volume lattice "mass gap" criterion "translation invariance" state counting "log Tr" transfer matrix … | Only preprints.org 202611.1282; nothing matching LP |
| 25 | WebSearch (extended) | Yang–Mills mass gap 2026 preprint "thermal trace" OR "normalized trace" OR "fidelity" OR "nuclearity" OR "mutual information" finite-volume criterion lattice Wilson "log L" | Bhattacharjee series, Mihajlovic 2611.11534, Meurice 2612.06189, H. Shen 2611.39042; nothing matching LP/TF/NE/CL |
| 26 | curl (GitHub API, raw) | api.github.com/repos/ethanwsussman/Yang--Mills-LLM-experiment (+ /contents, /contents/YM3, /contents/YM4, /contents/YM4/LP, /CL); raw `YM3_main.tex`, `YM3_I.tex`, `YM3_II.tex`, `YM3_alt.tex`, `YM3_supplement.tex`, `YM4_1400.tex`, `YM4_LP.tex`, `README.md` | Repo created 6 Oct 2026, pushed 21 Nov 2026. grep "19.669|0.069" hit `YM3_II.tex`, `YM3_alt.tex`, `YM3_supplement.tex`; Prop. "The recursion under doubling" read. No 4D one-box criterion found in `YM4_1400.tex` by pattern search. `YM4/LP` is "Periodic Wilson states and reflection positivity", unrelated to the ledger's LP |
| 27 | local grep | project tree for Maloney, Eriksson, Tasaki, George, O(4), Ospina, Zenodo, etc. | Used for the credit assessment |

Delegated sub-search logs (as reported back; condensed).

**A (finite-size criteria).** A1 arxiv abs pages for 1512.00088, 1801.08915, 1909.01516, 1705.09491
(metadata only, then curl). A2 arXiv API title search → Lemm–Xiang 2112.07756. A3 curl of 25 arXiv
PDFs, all 200. A4 WebSearch (extended) "purity bootstrap" + Haldane/OpenAI. A5 GitHub code search in
`openai/math` → both OpenAI TeX sources. A6 WebSearch (extended) purity bootstrap + lattice gauge →
Maloney, Bhattacharjee. A7 Zenodo record pages (Maloney, Rémondière, Eriksson, George, Sessford,
Bhattacharjee v4.30.0). A8 preprints.org page blocked (Akamai); Crossref metadata for v1/v3/v4; the
`download_pub` link returned the v2 PDF. A9 arXiv API all:"purity bootstrap" (2 hits), "Haldane gap"
since 24 Sep 2026 (6 hits). A10 OpenAlex "purity bootstrap" (20 hits), "purity criterion transfer
matrix" (8 hits). A11 Semantic Scholar 429; INSPIRE refersto not parsed. A12 Tasaki page and PDFs.
A13 five searches for pre-2026 purity/Rényi-2/Z(2β)/Z(β)²/quantum-transfer-matrix/modular-bootstrap gap
criteria: no pre-2026 hit. A14 Project Euclid blocked; Springer login redirect. A15 Eckart,
Dobrushin–Shlosman, Simon–Lieb, Temple searches. A16 researchsquare rs-11440706: title only.

**B (lattice field theory).** B1 Project Euclid blocked (Incapsula). B2 arXiv abs pages: 0707.2179,
0711.4930, 0905.4229, hep-lat/0007034, 0905.1663, 0806.2601, 1012.2562, quant-ph/0612008, 2611.07400,
2611.11049, 2610.17090, 2612.06189, hep-lat/9209016, hep-lat/9412003, 2204.12737. B3 ar5iv for eleven
of these. B4 about 45 INSPIRE queries. B5 KEK scans (Lüscher 1977, Borgs–Seiler, Lüscher 1986,
Mack–Petkova). B6 Springer paywalls. B7 WebSearch → Borgs–Imbrie author copies. B8 WebSearch (extended)
"ratio of partition functions" "mass gap" "reflection positivity". B9 WebSearch (extended) mass gap
criterion "log L" number of states: nothing matching LP. B10 preprints.org v2 PDF. B11 WebSearch
(extended) Haldane purity bootstrap. B12 WebSearch fidelity / log-convexity of Tr T^t as gap
diagnostic: nothing. B13 WebSearch (extended) LP wording with Gram matrix: only the Bhattacharjee
Zenodo records. B14 sixteen arXiv API phrase queries: nothing beyond B8/B11. B15 Kogut RMP copy: SSL
failure. B16 INIS Dobrushin–Shlosman: HTTP 402. B17 Rummukainen notes. B18 Z(2β)/Z(β)² in gauge
theory; "entropy at β ~ log N implies gap": nothing.

**C (nuclearity etc.).** C1–C3 BW title searches; Hamburg server retired; Euclid/Springer blocked;
DESY library 404. C4–C7 INSPIRE metadata and KEK scans for BW, Buchholz–Junglas (1986, 1989),
Buchholz–Porrmann, Buchholz–Jacobi, Buchholz–Yngvason, Buchholz–D'Antoni–Longo II. C8 24 arXiv PDFs.
C9–C12 WebSearch (extended/standard) nuclearity + mass gap / lower bound / low temperature / local
partition function. C13 arXiv API (unusable stemming). C14 INSPIRE refersto BW: 160 titles. C15–C22
INSPIRE full-text queries (hit counts 7, 1, 0, 0, 0, 0, 0, 2, 1, 1, 3, 11). C23 Narnhofer preprints:
403. C24–C25 arXiv metadata. C26 Harremoës–Topsøe paywalled → Harremoës 0904.2477. C27 Narnhofer 1994,
Haag §V.5: no primary text. C28–C30 WebSearch on lattice space–time exchange, nuclearity "implies" mass
gap 2024–2026, specific-heat converse: nothing rigorous.

**D (RG blocking).** D1–D3 arXiv PDFs (19 files). D4 WebSearch "reflection positivity" + "block spin"
→ Faizal–Shabir 2606.19362, Lang–Liegener–Thiemann. D5 WebSearch MI decay ⇒ spectral gap: no direct
theorem. D6 WebSearch Balaban, Gawędzki–Kupiainen, Teper, Lüscher–Weisz, MCRG. D7 about 25 INSPIRE
queries. D8 Crossref for Balaban. D9 Project Euclid blocked. D10 further PDFs and Jaffe's notes.
D11 hexagonmath 2611.00543. D12 arXiv:2506.00284 withdrawn. D13 WebSearch perfect-action positivity,
smearing, tensor RG, OS reconstruction from a subalgebra. D14 eight more PDFs. D15 GitHub: Armstrong
informalization, `openai/math` listing, O(4) and O(3) PDFs. D16 arXiv 2612.00046, 2612.06189.
D17 arXiv API phrase queries (rate-limited; not a reliable negative).

---

### Coverage limits

- The decisive prior art for P lives on venues that are not indexed by arXiv, INSPIRE or Semantic
  Scholar (Zenodo, GitHub, Preprints.org, Hexagon, rStation, AIRR). I found it through OpenAlex, one
  author's attribution notice and direct repository reads. Further unindexed items may exist; in
  particular I cannot exclude that a single-site (n→n+1) or Rényi-order propagation with a threshold
  near 0.94 appears in a repository I did not open (the Bhattacharjee `FractionalSteps.lean`, Smith,
  Sessford's Lean files).
- Bhattacharjee et al. was read in v2 only; the project cites v3. Their Theorem numbers differ.
- Semantic Scholar's citation API was rate-limited (429) throughout; INSPIRE `refersto:arxiv:` did not
  parse. Forward citation tracing was done for Grover (INSPIRE recid) and Buchholz–Wichmann (by the
  sub-search) only. No forward trace for Borgs–Imbrie, Zanardi et al., Lang–Liegener–Thiemann.
- Project Euclid and Springer were blocked. Journal versions of the Buchholz papers, Lüscher 1977,
  Borgs–Seiler and Borgs–Imbrie were read as preprint scans or author copies; equation and page numbers
  are those of the copies read.
- Entries marked V-sub rest on a delegated reader's report. I re-read the ones that carry the
  comparisons (marked V-me) and none of the others.
- Textbooks (Glimm–Jaffe, Montvay–Münster, Seiler LNP 159, Haag) were not accessible; where a textbook
  statement is needed I cite an opened set of notes or a paper instead.
- "Not found" for LP, TF (b)–(c), NE's rate, CL's per-length form, SG's and RB's quantitative
  statements is evidence of possible novelty, not proof. The 2026 AI-generated literature on this
  problem is large (hundreds to thousands of pages per item) and was searched by keyword, not read.


---
Assembled by `scripts/lead/build_literature.py`. Numbered search-log rows across the five tracks: 243.

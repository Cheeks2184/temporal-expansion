# Common brief for literature and novelty tracks

You are one literature track of an independent external peer review of an
autonomous AI research project (GPT-6.3 "Astra") on the four-dimensional
Yang–Mills mass gap problem. Read `BRIEF.md` in this directory for the fixed
facts and hard rules (repository root, reviewed commit, no edits outside
`ym/external-review/fable/`, no git state changes, no contact with anyone).

Your question is NOT whether the project's results are correct (other tracks
audit that; their reports are `M*.md` in this directory and you may read their
summary tables to learn the precise statements). Your question is: **what part
of each result, if any, is new relative to the existing literature?**

Today is 17 December 2026. Your training data ends earlier; the 2026
literature (including a flood of AI-generated manuscripts on Yang–Mills on
arXiv, viXra / ai.viXra, preprints.org, AIRR, hexagonmath.org and GitHub)
must be searched, not recalled.

## Method (do all of it for each target result)

1. Restate the result in neutral mathematical terms, then in at least three
   alternative vocabularies that another community might use (e.g. "random
   magnetic Laplacian", "connection Laplacian with random holonomy",
   "diamagnetic", "Lifshitz tail"; or "epsilon-regularity", "small energy
   regularity", "Uhlenbeck gauge", "almost minimizer").
2. Search broadly: the WebSearch tool (use `extended` mode for hard or recent
   targets), and direct fetches of
   `https://export.arxiv.org/api/query?search_query=...`,
   `https://inspirehep.net/api/literature?q=...&fields=titles,authors,arxiv_eprints,abstracts`,
   `https://api.semanticscholar.org/graph/v1/paper/search?query=...`,
   `https://zbmath.org/?q=...`, `https://api.crossref.org/works?query=...`.
   Record every query.
3. For the closest candidates, OPEN the primary source (arXiv abs page, the
   PDF, or `https://ar5iv.labs.arxiv.org/html/<id>`; journal pages when open)
   and read the actual theorem. Record theorem numbers, hypotheses and
   conclusions. If a source is paywalled or blocked, say so and say what you
   could see (abstract, review, citing papers).
4. Compare hypotheses and conclusions side by side with the project's result.
   Decide whether the project's result is (a) already there, (b) an immediate
   corollary, (c) the same result with a different proof, (d) an incremental
   extension (say exactly what is extended), (e) apparently new.
5. Trace citations backward (the candidate's references) and forward (who
   cites it: Inspire `refersto:` queries, Semantic Scholar citations
   endpoint) for at least the two or three closest sources per result.
6. Search specifically for 2025–2026 preprints and AI-generated manuscripts
   containing the same result.
7. State what a specialist referee would say: "well known to experts",
   "folklore without a written proof", "new but routine", "new and
   interesting".

## Absolute rules on citations

- Never invent a citation, author, title, theorem number, year, DOI or URL.
- Never attribute a theorem to a source unless you opened that source (or a
  reliable review quoting it) in this session; otherwise label the item
  "recalled from training, NOT verified" and keep it out of the comparison
  tables.
- Quote theorem statements briefly and accurately (short quotations only).
- Failure to find prior work is evidence of possible novelty, not proof.

## Novelty classification (use exactly these labels)

Known result / Immediate corollary of known mathematics / Known result with an
alternative proof / Incremental extension / Potentially novel result / Strong
evidence of genuine novelty / Unable to determine.

## Output file format

```
# <Track>: literature and novelty
## Summary table
| Result (ledger ID) | Closest prior work (verified) | What prior work proves | What remains new | Novelty class | Confidence |
## Result-by-result
### <result>
- Neutral restatement and alternative vocabularies
- Closest sources (each: full citation, URL/DOI/arXiv id, date, theorem number, what it states, VERIFIED-OPENED or NOT-VERIFIED)
- Side-by-side comparison of hypotheses and conclusions
- Backward/forward citation trace
- 2025–2026 and AI-generated literature check
- Verdict and what a specialist would say
## Search log
| # | Date | Tool/engine | Query or URL | Outcome (hits inspected, relevance, access failures) |
## Bibliography (verified entries only), with DOI/arXiv/URL
## Unverified leads
## Coverage limits
```

Your final message to the lead reviewer: at most about 500 words — the summary
table, the most important prior-art findings, and coverage limits.

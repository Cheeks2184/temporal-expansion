# Disposition of the V1 fact-check

`V1-factcheck.md` checked about 1,120 claim units in the top-level review
documents against the track reports and project files, and listed 142 items
that were not plainly supported. It found no fabricated number, date,
identifier or theorem number. This note records what the lead reviewer did
with those items. The corrections are in commit `05a948c` and the commit that
adds this file.

## Applied

All items classed DISCREPANCY, OVERSTATED, UNDERSTATED, UNSUPPORTED or
INTERNAL INCONSISTENCY were corrected in the documents, except the two listed
under "Kept". The corrections with the most weight:

- D had one full referee, a partial second reading and the lead's reading, not two referees (ES1, MA4, MA5, RT1).
- The retracted external theorem is ambiguous in isolation and reads literally as β-uniform; the paper's other passages limit it; the two review tracks disagreed on whether the project's wording was fair (ES4, MA11, RT6, PC5).
- "Published" became "self-published, not peer reviewed" for the 13 December source (ES5, NV7, RT7, PC4).
- The purity prior art: the method is in five manuscripts, the same ratio on the same box in two, with a three-dimensional analogue; the project's credit is partial, not absent (ES2, ES3, NV1, NV2, RT2, LI1).
- The project did compile the external public statement files; only the proofs were not replayed (MA13, ED4, RP1, YP3).
- The trace-anomaly asymptotic is asserted for the selected phase only; a committee quotation was completed (ED1, ED2).
- Two author attributions were corrected (LI2, NV3, NV10).
- The corrections list: credit for items 1, 2, 3 and 9 moved to the project's own audits; items 4, 6, 7, 10, 11 and 14 reworded or relocated; items 19–21 added (MA18–MA26).
- Qualifiers restored for TF-t, CL, SG, RF, EV, PA and the multimodality remark (MA1, MA6–MA10, RT3–RT5, YP1, YP2, YP4, YP5, CI1).
- The statement-first protocol is now described as followed only in part (MA2).
- Smaller counts and descriptions (ME2, ME5–ME7, RP2–RP11, RP14, RP15, CI2–CI12, NV4–NV6, NV8, NV9, NV12, PC1–PC3, PC7, RT8, RT9).

Findings that no document carried (the fact-check's list G1–G15) were added:
the unproved step in the committee's November record and the committee's
formation (G1, G2); the disclosure that the committee's October assessment
used Anthropic's Fable (G2); the fifth attribution overlap (G5); the deeper
dependency of LP (G6); the larger thresholds for WE and MC (G7); the necessary
growth of the log-Sobolev constant (G8); dependence of constants on the
representation (G9); no rejected or superseded ledger rows (G10); the ledger
row CL (G11); SG's hypothesis being stronger than the gap (G12); the scope of
Xu's paper (G13); local minimisers not covered (G14); the kernel-check scope
and receipt dates (G15).

## Kept as written

- **CI14** ("seven further files were uncommitted … when this review began"). The lead observed the seven untracked files directly with `git status` in the research worktree at the start of the review.
- **ME8** ("one commit every 8.1 minutes (median)"). It matches track G1's figure; the alternative computation gives 7.98.

## Not acted on

- NOTE items needing no change (ED13, ED14, LI3, RP12).
- **CI13** (paraphrases that drop detail in five inventory rows). The rows point to the proof files, and `RESEARCH-HANDOFF.md` §3 gives the exact statements for the principal results.

## Limits of the fact-check itself

It did not open any primary external source, did not check Part II of
`LITERATURE.md`, did not check the lead's account of his own reading, and did
not re-examine ratings or the mathematics. It was run before the corrections
were applied; the corrected documents were re-checked for table structure,
links and leftover phrasings, not re-submitted to a second full fact-check.
`RESEARCH-HANDOFF.md` was written afterwards from the corrected documents and
was not fact-checked by a separate track.

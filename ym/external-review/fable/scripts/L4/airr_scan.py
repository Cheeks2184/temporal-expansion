#!/usr/bin/env python3
"""Track L4: offline keyword scan of the AIRR.SCIENCE public catalogue.

Input: the catalogue's own client-side search index, downloaded with
  lit.py url https://airr.science/assets/search-index.json airr_search_index
(titles, abstracts, authors, dates of every record; untrusted data, parsed as
JSON only).  Run with `python3 -I airr_scan.py` and L4_SCRATCH set.

Purpose: find AI-generated manuscripts that state the same results as the
project's ledger rows BS, SB, EX/LR, CS/PA, SL, ED/LD/SW.  A hit is a record
whose title+abstract matches ALL regular expressions of a query.
"""
import collections
import json
import os
import re

d = json.load(open(os.path.join(os.environ["L4_SCRATCH"], "txt", "airr_search_index.txt")))
auth = collections.Counter(", ".join(x["authors"]) if isinstance(x["authors"], list) else str(x["authors"]) for x in d)
print("records:", len(d), "| date range:", min(x["date"] for x in d), "to", max(x["date"] for x in d))
print("top authors:", auth.most_common(5))


def find(label, pats, maxn=14):
    hits = [x for x in d if all(re.search(p, x["title"] + " " + x["abstract"], re.I) for p in pats)]
    hits.sort(key=lambda x: x["date"])
    print(f"\n## {label}: {len(hits)} hits")
    for x in hits[:maxn]:
        a = ", ".join(x["authors"]) if isinstance(x["authors"], list) else str(x["authors"])
        print(f"  {x['date']} {x['id']} {x['version']} | {a[:30]} | {x['title'][:160]}")


YM = r"Yang.?Mills|lattice gauge"
find("BS: YM + (log-Sobolev|Langevin|spectral gap) + (metastab|center vortex|Arrhenius|collapse)",
     [YM, r"log.?Sobolev|Langevin|spectral gap", r"metastab|cent(er|re).vort|Arrhenius|collapse"], 40)
find("CS: YM/Wilson + (Markov random field|conditional mutual information|quasilocal|non-Gibbs)",
     [YM + "|Wilson", r"Markov random field|conditional mutual information|quasi.?local|non.?Gibbs|Hammersley"], 20)
find("EX/LR: wavefunctional / time slice / affinity / fidelity / trial state",
     [YM + "|Maxwell|Wilson", r"wave.?functional|time.?slice|affinity|Hellinger|fidelity|Bhattacharyya|trial state"], 20)
find("SB: blocking / maximal correlation / data processing / invisible",
     [YM + "|Wilson", r"maximal correlation|data.processing|invisible|block.?spin|coarse.?grain"], 20)
find("PA: Renyi / relative entropy / surface order",
     [YM + "|Wilson", r"R.nyi|relative entropy|surface (cost|bound|order)"], 20)
find("BS(i): chessboard / tilt / exponential moment",
     [YM + "|Wilson", r"chessboard|exponential moment|Gaussian domination|\btilt"], 20)
find("SW: systematic scan / approximate tensorization / entropy factorization",
     [r"systematic scan|approximate tensori[sz]ation|entropy factori[sz]ation"], 20)
find("ED: defective log-Sobolev / Rothaus", [r"defective|Rothaus"], 10)
find("LD: log-Sobolev + mass gap", [r"log.?Sobolev", r"mass gap"], 30)

# Narrow phrase checks added after the first pass (whole catalogue, no Yang-Mills filter).
find("phrase: maximal correlation", [r"maximal correlation"], 5)
find("phrase: Markov random field", [r"Markov random field"], 5)
find("phrase: wavefunctional", [r"wave.?functional"], 5)
find("phrase: non-Gibbsian", [r"non.?Gibbs"], 5)
find("phrase: Hellinger|Bhattacharyya|affinity + gauge", [r"Hellinger|Bhattacharyya|\baffinity", YM + "|Wilson"], 5)
find("phrase: invisible to / conditional expectation given the block|coarse|retained",
     [r"invisible to|conditional expectation given the (block|coarse|retained)"], 5)
find("phrase: defect ... volume|sublinear", [r"defect.{0,60}(volume|sublinear)|sublinear.{0,40}defect"], 5)

#!/usr/bin/env python3
"""Semantic Scholar paper search. Usage: s2.py 'query' [limit]"""
import sys, json, urllib.request, urllib.parse, time
q = sys.argv[1]; n = sys.argv[2] if len(sys.argv) > 2 else "12"
url = "https://api.semanticscholar.org/graph/v1/paper/search?" + urllib.parse.urlencode({"query": q, "limit": n, "fields": "title,year,authors,externalIds,venue"})
for attempt in range(4):
    try:
        d = json.load(urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "literature-check/1.0"}), timeout=60)); break
    except Exception as e:
        d = {"error": str(e)}; time.sleep(6)
print("S2 TOTAL", d.get("total"), d.get("error", ""), "| query:", q)
for p in d.get("data", []) or []:
    ex = p.get("externalIds") or {}
    print("- %s | %s | %s | %s | %s" % (p.get("year"), p.get("title"), ", ".join(a["name"] for a in (p.get("authors") or [])[:3]), p.get("venue"), ex.get("ArXiv") or ex.get("DOI")))
